import sys
import numpy as np
import scipy
from scipy.stats import poisson,binom
from scipy.optimize import minimize
from scipy.linalg import eigvalsh
from math import pi
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)

def objective(p,B,u,grad=False):
    A=B@p; C=B@(p*u)
    d=np.sqrt(np.maximum(0,A*A-abs(C)**2))
    if not grad:return d.sum()
    num=B*(A[:,None]-np.real(C.conj()[:,None]*u[None,:]))
    return d.sum(),np.sum(np.divide(num,d[:,None],out=np.zeros_like(num),where=d[:,None]>1e-15),axis=0)

def optimize(B,u):
    def fun(p):
        f,g=objective(p,B,u,True);return -f,-g
    n=len(u);p0=np.full(n,1/n)
    res=minimize(fun,p0,jac=True,bounds=[(0.,1.)]*n,constraints=[{'type':'eq','fun':lambda p:p.sum()-1,'jac':lambda p:np.ones(n)}],method='SLSQP',options={'ftol':1e-12,'maxiter':800})
    p=np.maximum(res.x,0);p/=p.sum();f,g=objective(p,B,u,True)
    # Concave tangent bound for nonzero block distances. Diagnostic, not interval-certified.
    A=B@p;C=B@(p*u);d2=A*A-abs(C)**2
    gap=max(g)-f
    return p,f,gap,res.success

# Check exact finite block formula against explicit density matrix difference.
rng=np.random.default_rng(4701)
for M in (3,6,9):
    p=rng.dirichlet(np.ones(M+1)); r=.23; theta=.19
    n=np.arange(M+1); B=binom.pmf(n[:,None],n[None,:],r); u=np.exp(-1j*theta*n*(n-1))
    direct=0.
    for k in range(M+1):
        a=np.sqrt(p*B[k]);b=a*u
        direct+=.5*np.sum(abs(eigvalsh(np.outer(a,a)-np.outer(b,b.conj()))))
    f=objective(p,B,u);assert abs(direct-f)<1e-7
    print(f'M={M} block formula error={abs(direct-f):.3g}')
# Poisson limit and two-branch comparison on fixed grid.
x=np.linspace(0,1,101)
for lam,a in [(0.,1.4),(1.,pi),(3.,pi),(5.,2*pi),(10.,2*pi),(30.,2*np.sqrt(30))]:
    K=int(poisson.ppf(1-1e-12,lam))+1 if lam else 0
    B=poisson.pmf(np.arange(K+1)[:,None],lam*x);u=np.exp(-1j*a*x*x)
    p,f,gap,ok=optimize(B,u)
    affinity=np.sqrt(B).T@np.sqrt(B)
    best=np.max(affinity*abs(np.sin(a*(x[:,None]**2-x[None,:]**2)/2)))
    assert f+2e-7>=best and f<=1+1e-8
    print(f'lambda={lam:g} a={a:.9g} grid_opt={f:.9f} two_branch={best:.9f} gap_diagnostic={gap:.3g} solver_success={ok} support_gt_1e-4={np.sum(p>1e-4)}')
# Compare finite binomial to Poisson at common grid points (not continuum optimization).
lam=3.;a=pi
p,fp,_,_=optimize(poisson.pmf(np.arange(25)[:,None],lam*x),np.exp(-1j*a*x*x))
for M in (100,400,1600,6400):
    n=np.rint(M*x).astype(int);k=np.arange(M+1)[:,None];B=binom.pmf(k,n,lam/M)
    u=np.exp(-1j*a*n*(n-1)/M**2); f=objective(p,B,u)
    print(f'M={M} finite_fixed_prior={f:.9f} poisson_fixed_prior={fp:.9f} error={abs(f-fp):.3g}')
    assert abs(f-fp)<.04
print('PASS: finite block identities, grid optimization and Poisson convergence diagnostics')
# Explicit finite-support witness versus entire continuous two-branch family.
# Rounded prior, then independently evaluate Poisson series and bound pair grid interpolation.
lam=10.;a=2*pi
B=poisson.pmf(np.arange(60)[:,None],lam*x);u=np.exp(-1j*a*x*x)
p,_,_,_=optimize(B,u)
ids=np.flatnonzero(p>1e-4); rounded=np.round(p[ids],4);rounded/=rounded.sum()
f=objective(rounded,B[:,ids],u[ids]);print('explicit prior x=',x[ids].tolist(),'weights=',rounded.tolist(),'truncated TV=',format(f,'.9f'))
t=np.linspace(0,1,2001); delta=t[:,None]-t[None,:]
pair=np.exp(-lam*delta*delta/2)*abs(np.sin(a*(t[:,None]**4-t[None,:]**4)/2))
# derivative wrt each t <= sqrt(lam/e)+2a; closest-grid L1 distance <=1/2000.
upper=pair.max()+(np.sqrt(lam/np.e)+2*a)/2000
print('continuous pair upper (analytic Lipschitz + numerical grid)',format(upper,'.9f'),'witness margin',format(f-upper,'.9f'))
assert f-upper>.02
