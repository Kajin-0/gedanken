import numpy as np
from scipy.optimize import brentq
import platform, scipy
print('versions',platform.python_version(),np.__version__,scipy.__version__)
# Signed inverse cancellation example: all roots isolated in analytically certified intervals.
nu=2.; A=5.; g=A-nu; alpha=1.; checks=0; worst_err=0.; worst_neg=0.; max_mass_err=0.
for N in (2,8,32,128,512):
 for width in (1e-2,1e-4,1e-6,1e-8):
  lam=nu-width*(np.arange(N)+.5)/N; lam=np.sort(lam); gap=nu-lam
  def D(x): return x-A+np.mean(gap/((x-nu)*(x-lam)))
  def Dp(x): return 1-np.mean(gap*(2*x-nu-lam)/((x-nu)**2*(x-lam)**2))
  intervals=[(0.,np.nextafter(lam[0],-np.inf))]+[(np.nextafter(a,np.inf),np.nextafter(b,-np.inf)) for a,b in zip(lam[:-1],lam[1:])]+[(np.nextafter(nu,np.inf),nu+g/4),(nu+g/4,A)]
  roots=np.array([brentq(D,a,b,xtol=5e-15,rtol=1e-15) for a,b in intervals]); residue=1/np.array([Dp(x) for x in roots]); assert len(roots)==N+2 and np.all(roots>0); assert np.count_nonzero(residue<0)==1
  neg=-residue[-2]; negbound=2/g*np.sqrt(4*alpha*width/(3*g)); assert neg<=negbound*(1+1e-8); worst_neg=max(worst_neg,neg/negbound); max_mass_err=max(max_mass_err,abs(residue.sum()-1))
  z=np.linspace(-8,8,801)+1j; x=z*z; delta=np.mean(gap[None,:]/((x[:,None]-nu)*(x[:,None]-lam)),axis=1); approx=1/(x-A+delta); exact=1/(x-A); err=np.max(abs(approx-exact)); errbound=width/(1-width); assert err<=errbound; worst_err=max(worst_err,err/errbound)
  # signed inverse curvature identity and positive lower obstruction, at x=-1,-2,-3
  K=np.dot([1,-2,1],[D(-y) for y in (1.,2.,3.)]); Kref=np.mean(2/((lam+1)*(lam+2)*(lam+3))); Kneg=1/30
  assert abs(K-(Kref-Kneg))<2e-14; assert Kref>=Kneg
  checks+=1
  if N==512: print('N,width,negative residue,max sampled error,negative inverse curvature',N,width,neg,err,Kneg)
print('cases',checks,'pole roots',sum((N+2)*4 for N in (2,8,32,128,512)),'frequency checks',checks*801,'max negative/bound',worst_neg,'max error/bound',worst_err,'max mass sum error',max_mass_err)
# Matrix residue-rank inequality for signed output atoms.
rng=np.random.default_rng(20261208); num=0; min_slack=1e9
for d in (2,4,8,16):
 for r in range(d+1):
  for _ in range(20):
   X=rng.normal(size=(d,d));R=X@X.T;Y=rng.normal(size=(d,r));S=R-Y@Y.T; e,U=np.linalg.eigh(S); neg=(U*np.maximum(-e,0))@U.T; Z,_=np.linalg.qr(rng.normal(size=(d,max(1,d//2))));Rp=Z.T@R@Z
   slack=np.trace(Z.T@(S+neg)@Z)-np.trace(Rp)+r*np.linalg.norm(Rp,2);assert slack>=-1e-9;min_slack=min(min_slack,slack);num+=1
print('matrix rank tests',num,'minimum slack',min_slack)
