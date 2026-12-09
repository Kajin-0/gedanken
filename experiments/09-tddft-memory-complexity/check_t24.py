import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
import platform, scipy
rng=np.random.default_rng(20261208)
print('versions',platform.python_version(),np.__version__,scipy.__version__)
count=0; positivity=0; max_ratio=0.; max_schur_error=0.; max_dyson=0.; max_static=0.; max_scaled={}
for d in (1,3,6):
 for V in (8.,16.,32.,64.,128.,256.):
  c=2/V; a=16*(c/(2/np.pi))**2; Delta=V/4
  if a>Delta**2/8: continue
  for rep in range(3):
   ns=3*d; nt=4*d
   O,_=np.linalg.qr(rng.normal(size=(ns,ns))); Asys=O@np.diag(np.linspace(a/10,a,ns))@O.T
   As=Asys[:d,:d]; Bs=Asys[d:,:d]; Cs=Asys[d:,d:]
   # independently chosen positive gapped target oscillator
   O,_=np.linalg.qr(rng.normal(size=(nt,nt))); At=O@np.diag(np.linspace(Delta**2,4*Delta**2,nt))@O.T
   Ac=At[:d,:d]; Bc=At[d:,:d]; Cc=At[d:,d:]
   Csi=np.linalg.solve(Cs,Bs); Cci=np.linalg.solve(Cc,Bc)
   schur=Ac-Bc.T@Cci-Bs.T@Csi
   assert np.linalg.eigvalsh(schur)[0]>=Delta**2-a-1e-9
   assert np.linalg.norm(Bs.T@Csi,2)<=a+1e-12
   H=np.block([[Ac,Bc.T,Bs.T],[Bc,Cc,np.zeros((nt-d,ns-d))],[Bs,np.zeros((ns-d,nt-d)),Cs]])
   eig,U=eigh(H); assert eig[0]>0; positivity+=1
   # Schur direct comparison to inverse of output, not via unstable high-frequency subtraction.
   for gamma in (.5,1.,2.):
    q=8*a*a/(gamma**2*Delta**2)
    for im in (gamma,2*gamma):
     for re in (0.,gamma,Delta/2,Delta,2*Delta,4*Delta,100*Delta):
      z=re+1j*im; x=z*z
      Ts=Bs.T@np.linalg.solve(x*np.eye(ns-d)-Cs,Bs)/c
      Xc=c*np.linalg.solve(x*np.eye(nt)-At,np.eye(nt))[:d,:d]
      E=-Xc@Ts; p=np.linalg.norm(E,2); assert p<=q*(1+1e-10)
      # Stable evaluation of (Xhat-Xc)Xc^-1.
      R=-np.linalg.solve(np.eye(d)+E,E); rel=np.linalg.norm(R,2)
      max_scaled[V]=max(max_scaled.get(V,0),rel*V**6)
      if q<1:
       assert rel<=q/(1-q)*(1+1e-10); max_ratio=max(max_ratio,rel/(q/(1-q)))
      Xnew=(U[:d,:]*(c/(x-eig)))@U[:d,:].T
      Xdy=np.linalg.solve(np.eye(d)+E,Xc)
      err=np.linalg.norm(Xnew-Xdy,2)/max(1,np.linalg.norm(Xdy,2)); max_dyson=max(max_dyson,err);assert err<1e-9
      count+=1
print('positive cases',positivity,'frequency checks',count,'max perturbation / bound',max_ratio,'max Dyson error',max_dyson)
print('max sampled V^6 relative errors',sorted(max_scaled.items()))
# Lower-bound relative inverse perturbation lemma: arbitrary complex mixing.
n=0; ratio=0.
for d in (2,4,8,16):
 for eps in (.01,.1,.5):
  for _ in range(25):
   D=-np.diag(np.exp(rng.uniform(-3,10,d))); E=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); E*=eps/np.linalg.norm(E,2)
   Dh=D@np.linalg.inv(np.eye(d)+E); pidx=np.sort(rng.choice(d,max(1,d//2),replace=False));err=abs(np.trace((Dh-D)[np.ix_(pidx,pidx)]));bound=len(pidx)*np.max(abs(D.diagonal()[pidx]))*eps/(1-eps)
   assert err<=bound*(1+1e-10);ratio=max(ratio,err/bound);n+=1
print('relative inverse trace tests',n,'max actual/bound',ratio)
# Five-point target filter general gamma (positive scalar spectra).
n=0; ratio=0.
for V in (16.,32.,64.,128.):
 for gamma in (.5,1.,2.):
  for _ in range(10):
   c=2/V; Delta=V/4; l=np.sort(Delta**2+rng.uniform(0,4*Delta**2,16));a=rng.uniform(.1,1,16);a*=c/a.sum();R2=np.dot(a,l)/c
   mu=np.array([brentq(lambda x:np.sum(a/(x-l)),np.nextafter(lo,np.inf),np.nextafter(hi,-np.inf)) for lo,hi in zip(l[:-1],l[1:])]); residues=1/np.sum(a[None,:]/(mu[:,None]-l[None,:])**2,axis=1)
   y=gamma**2+np.arange(5)/4; a0=4*np.pi**2; w=np.prod((a0+y)/(mu[:,None]+y),axis=1);actual=np.dot(residues,w)
   upper=(a0+gamma**2+1)**5*(R2+gamma**2)/(c*(Delta**2+gamma**2)**4)
   assert actual<=upper*(1+1e-10);ratio=max(ratio,actual/upper);n+=1
print('five-filter tests',n,'max actual/bound',ratio)
