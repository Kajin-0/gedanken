import sys, math
import numpy as np
import scipy
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
from scipy.stats import binom
from scipy.special import gammaln
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
g=1.; delta=2.; Om=math.hypot(delta,2*g); T=2*math.pi/Om
C=3*g**4*delta*T/Om**4; lam=-np.exp(-1j*delta*T/2)
def rhs(t,y):
    ph=np.exp(-1j*delta*t/2); x=Om*t/2
    u=ph*(np.cos(x)+1j*delta/Om*np.sin(x)); v=-1j*ph*2*g/Om*np.sin(x)
    z=ph*(np.cos(x)-1j*delta/Om*np.sin(x)); w=v
    f=-g/2*(2*v.conjugate()*z.conjugate()*v*u+(w.conjugate()*v.conjugate()+u.conjugate()*z.conjugate())*v*v)
    c2=-g/4*abs(v)**4*np.real(v.conjugate()*u)
    return [-1j*f, -np.real(y[0].conjugate()*f)-c2]
sol=solve_ivp(rhs,[0,T],np.zeros(2,complex),rtol=2e-12,atol=2e-13)
assert sol.success
alpha,chi=sol.y[:,-1];chi=chi.real
print(f'C_K={C:.12g} alpha_1={alpha.real:.12g}{alpha.imag:+.12g}j chi_1={chi:.12g}')
K=24
ks=np.arange(K+1)
def psi(s):
    s=np.asarray(s); a=alpha*s**1.5
    return np.exp(1j*chi*s**3-abs(a)**2/2)[...,None]*a[...,None]**ks*np.exp(-gammaln(ks+1)/2)
def exact(N,n):
    if n==0: return np.array([1.+0j])
    k=np.arange(n+1,dtype=float)
    E,V=eigh_tridiagonal(delta*k,g*np.sqrt((n-k[:-1])*(k[:-1]+1)*(1-k[:-1]/N)))
    return V@(V[0]*np.exp(-1j*T*E))*np.exp(1j*C*n*(n-1)/N)/lam**n
# Gauge comparison after optical phase calibration; common lambda^k absorbed in env basis.
# For each sampled n compute squared norm including omitted k tails by normalization:
# both vectors exactly unit, so 2-2 Re(overlap), approximate overlap by k<=K.
for N in (512,4096,32768):
    scale=N**(2/3); M=round(1.25*scale)
    ns=sorted(set([0,1,2]+[round(M*j/8) for j in range(1,9)]))
    vals=[]; residual=[]; naked=[]; tails=[]
    for n in ns:
        x=exact(N,n); xx=np.pad(x[:K+1],(0,max(0,K+1-len(x))))
        v=psi(n/scale)
        tailx=max(0.,1-np.sum(abs(xx)**2)); tailv=max(0.,1-np.sum(abs(v)**2))
        residual.append(np.sqrt(max(0,2-2*np.real(np.vdot(v,xx))+2*np.sqrt(tailx*tailv))))
        naked.append(np.sqrt(max(0,2-2*xx[0].real)))
        for r in (.2,.5,.8):
            L=np.arange(n+1); p=binom.pmf(L,n,r); q=np.zeros((n+1,K+1))
            for k in range(min(n,K)+1): q[k:,k]=binom.pmf(L[k:]-k,n-k,r)
            V=psi(np.clip(L/r,0,M)/scale)
            ov=np.sum(np.conj(V)*xx[None,:]*np.sqrt(p[:,None]*q))
            tailg=max(0.,1-np.sum(p[:,None]*abs(V)**2))
            err=np.sqrt(max(0,2-2*ov.real+2*np.sqrt(tailg*tailx)))
            vals.append((r,n,err));tails.append(max(tailg,tailx))
    for r in (.2,.5,.8):
        row=[(n,e) for rr,n,e in vals if rr==r]; n,e=max(row,key=lambda z:z[1])
        print(f'N={N} M={M} r={r:.1f} sampled_n={len(ns)} max_gauge_norm_upper={e:.9g} argmax_n={n}')
        assert e<.5
    print(f'  max_material_vector_error_upper={max(residual):.9g} max_ungauged_vacuum_error={max(naked):.9g} max_tail_mass={max(tails):.3g}')
    assert max(tails)<1e-10
# Check shifted-binomial smoothing against exact TV for multiple sizes.
for r in (.2,.5,.8):
    for n in (50,200,800):
        L=np.arange(n+1); p=binom.pmf(L,n,r)
        for k in (1,2,5):
            q=np.r_[np.zeros(k),binom.pmf(np.arange(n-k+1),n-k,r)]
            tv=.5*np.sum(abs(p-q)); bound=k*np.max(binom.pmf(np.arange(n-k+1),n-k,r))
            assert tv<=bound+1e-12
print('PASS: 33 exact spin sectors, 99 sector-gauge comparisons, 27 shifted-binomial bounds; sampled diagnostics, not diamond optimization')
