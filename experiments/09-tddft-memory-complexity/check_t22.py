import numpy as np
from scipy.linalg import eigh, null_space
from itertools import combinations
import platform, scipy
rng=np.random.default_rng(20261208)
print('versions',platform.python_version(),np.__version__,scipy.__version__)
# independent microscopic moment calculation from commutator and transitions
cases=0; checks=0; max_identity=0.; max_moment_ratio=0.; max_mass_error=0.; max_grid_ratio=0.; max_grid_mass=0.; max_filter_ratio=0.
for L in (6,10):
 p=L//2; states=[sum(1<<i for i in a) for a in combinations(range(L),p)]; idx={a:i for i,a in enumerate(states)}; occ=np.array([[(a>>i)&1 for i in range(L)] for a in states]); n=len(states)
 K=np.zeros((n,n))
 for j,a in enumerate(states):
  for i in range(L):
   k=(i+1)%L
   if ((a>>i)&1)!=((a>>k)&1):K[idx[a^(1<<i)^(1<<k)],j]=-1
 G=2*np.eye(L)-np.roll(np.eye(L),1,axis=0)-np.roll(np.eye(L),-1,axis=0); Q=null_space(np.ones((1,L))); T=Q@np.linalg.inv(np.linalg.cholesky(Q.T@G@Q).T)
 for V in (1.,4.,16.):
  H=K+np.diag(V*np.sum(occ*np.roll(occ,1,axis=1),axis=1)); E,U=eigh(H); g=U[:,0]; Om=E[1:]-E[0]; l=Om**2; W=np.sqrt(2*Om)[:,None]*(U[:,1:].T@(g[:,None]*occ))@T; M=W.T@W; c=-g@K@g/L; M1=W.T@(l[:,None]*W)
  mass_err=np.linalg.norm(M-c*np.eye(L-1),2); max_mass_error=max(max_mass_error,mass_err);assert mass_err<1e-10
  ratio=np.linalg.norm(M1,2)/(48*(1+V));max_moment_ratio=max(max_moment_ratio,ratio);assert ratio<=1
  for _ in range(10):
   v=rng.normal(size=L-1);v/=np.linalg.norm(v); dv=occ@(T@v); Cg=1j*(H@(dv*g)-dv*(H@g)); direct=2*np.vdot(Cg,(H-E[0]*np.eye(n))@Cg).real; spectral=v@M1@v; error=abs(direct-spectral)/max(1,abs(spectral));assert error<1e-10;max_identity=max(max_identity,error);checks+=1
  cases+=1
# Positive mass preserving spectral quantization (no Krylov); check exact quadrature bound.
qchecks=0
for d in (1,3,8):
 for _ in range(12):
  l=rng.exponential(20,size=90); W=rng.normal(size=(90,d));W/=np.linalg.norm(W,2);S=np.linalg.norm(W.T@W,2);M1=np.linalg.norm(W.T@(l[:,None]*W),2)
  for b in (4.,16.,64.):
   for step in (.2,1.):
    # positive right grid point on [0,b], clip outside
    lc=np.minimum(l,b);lg=np.maximum(step,np.ceil(lc/step)*step)
    for z in (1j,.5+1j,2+1j,5+.5j):
     gamma=z.imag;X=W.T@(W/(z*z-l)[:,None]);Xc=W.T@(W/(z*z-lg)[:,None]);err=np.linalg.norm(X-Xc,2);bound=2*M1/(b*gamma**2)+S*step/gamma**4;assert err<=bound+1e-12;max_grid_ratio=max(max_grid_ratio,err/bound);qchecks+=1
    R=np.zeros((d,d))
    for a in np.unique(lg):
     Z=W[lg==a];R+=Z.T@Z
    error=np.linalg.norm(R-W.T@W,2);max_grid_mass=max(max_grid_mass,error);assert error<1e-12
# five point filter using scalar random gapped response and inverse roots
from scipy.optimize import brentq
fchecks=0
for _ in range(120):
 c=rng.uniform(.02,1); Delta=rng.uniform(8,64); l=np.sort(Delta**2+rng.uniform(0,4*Delta**2,16));a=rng.uniform(.1,1,16);a*=c/a.sum(); R2=np.dot(a,l)/c
 mu=np.array([brentq(lambda x:np.sum(a/(x-l)),np.nextafter(lo,np.inf),np.nextafter(hi,-np.inf)) for lo,hi in zip(l[:-1],l[1:])]); R=1/np.sum(a[None,:]/(mu[:,None]-l[None,:])**2,axis=1)
 y=np.linspace(1,2,5); a0=4*np.pi**2; w=np.prod((a0+y[None,:])/(mu[:,None]+y[None,:]),axis=1);actual=np.dot(R,w);deriv=np.sum(a/(l+1)**2)/np.sum(a/(l+1))**2; upper=(a0+2)**5*(R2+1)/(c*(Delta**2+1)**4);assert actual<=upper*(1+1e-10);assert deriv<=(R2+1)/(c*(Delta**2+1))*(1+1e-10);max_filter_ratio=max(max_filter_ratio,actual/upper);fchecks+=1
print('interacting cases',cases,'moment checks',checks,'max moment identity discrepancy',max_identity,'max moment/bound',max_moment_ratio,'max mass discrepancy',max_mass_error)
print('spectral grid checks',qchecks,'max grid error/bound',max_grid_ratio,'max grid mass error',max_grid_mass)
print('five point filter checks',fchecks,'max filter/bound',max_filter_ratio)
