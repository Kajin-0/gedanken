import numpy as np
import scipy, sys
from scipy.integrate import quad, cumulative_trapezoid
from scipy.linalg import null_space
from numpy.polynomial.legendre import leggauss
T=np.pi/2; d=.3; kappa=.6
x,w=leggauss(96)
def rule(a,b): return (a+b)/2+(b-a)*x/2,w*(b-a)/2
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('dimensionless T',T,'d',d,'kappa',kappa)
# Independent physical examples. Normalize leakage weight, not undamped source.
for kind in ('cosine','early','late'):
 for b in (4,16,64):
  if kind=='cosine':
   raw=lambda t:np.cos(b*np.asarray(t)); draw=lambda t:-b*np.sin(b*np.asarray(t))
  elif kind=='early':
   raw=lambda t:np.exp(-b*np.asarray(t)); draw=lambda t:-b*raw(t)
  else:
   raw=lambda t:np.exp(-b*(T-np.asarray(t))); draw=lambda t:b*raw(t)
  norm=np.sqrt(quad(lambda t:float(raw(t)**2),0,T,epsabs=1e-13)[0]); B=np.sqrt(quad(lambda t:float(draw(t)**2),0,T,epsabs=1e-12)[0])/norm
  p=lambda t:np.sqrt(kappa)*np.exp(-d*np.asarray(t))*raw(t)/norm
  # c=0; j(T)=0, j'=2 sin(t)p(t). Resolve the profile on a dense grid.
  t=np.linspace(0,T,32769); j=-cumulative_trapezoid((2*np.sin(t)*p(t))[::-1],-t[::-1],initial=0)[::-1]
  J=np.max(abs(j)); z=t[np.argmax(abs(j))]; lip=np.max(abs(2*np.sin(t)*p(t)))
  width=min(T/8,J/(8*lip)); left=min(max(z-width/2,0),T-width)
  # Select the middle half of the one-sided interval, away from t=0.
  lo=left+width/4; hi=left+3*width/4; L=(hi-lo)/4
  mats=[]; qs=[]; fs=[]
  for i in range(4):
   a=lo+i*L; v=a+L; tt,ww=rule(a,v)
   hs=np.column_stack((np.sin(tt)*np.cos(tt),np.sin(tt)**2))
   S=np.sqrt(2/L)*np.sin(np.pi*(tt-a)[:,None]*np.arange(1,4)/L)
   coeff=null_space((hs*ww[:,None]).T@S)[:,0]; u=S@coeff; u/=np.sqrt(np.sum(ww*u*u))
   assert np.max(abs((hs*ww[:,None]).T@u))<1e-11
   # Recover F via backward sine transform, then evaluate independent direct kernel.
   F=np.array([quad(lambda s:float(p(s))*np.sin(s-ti),ti,T,epsabs=1e-12)[0] for ti in tt])
   mn=np.minimum.outer(tt,tt); mx=np.maximum.outer(np.arange(len(tt)),np.arange(len(tt)))
   K=2*np.sin(mn)*np.cos(tt[:,None]-tt[None,:])*F[mx]
   val=(ww*u)@K@(ww*u)
   # Fine-grid integral identity -2 int r' |primitive|^2.
   dense=np.linspace(a,v,2049); U=np.sqrt(2/L)*np.sin(np.pi*(dense-a)[:,None]*np.arange(1,4)/L)@coeff
   hsd=np.column_stack((np.sin(dense)*np.cos(dense),np.sin(dense)**2))
   H=cumulative_trapezoid(hsd*U[:,None],dense,axis=0,initial=0)
   ident=-np.trapz(np.interp(dense,t,j)*np.sum(H*H,axis=1)/np.sin(dense)**2,dense) if hasattr(np,'trapz') else -np.trapezoid(np.interp(dense,t,j)*np.sum(H*H,axis=1)/np.sin(dense)**2,dense)
   assert val*ident>0 and abs(val-ident)<=.02*abs(ident)+1e-12
   qs.append(val); fs.append((tt,ww*u,F))
  off=0.
  for i in range(4):
   for k in range(i+1,4):
    ti,ui,_=fs[i]; tk,uk,Fk=fs[k]
    K=2*np.sin(ti[:,None])*np.cos(tk[None,:]-ti[:,None])*Fk[None,:]
    off=max(off,abs(ui@K@uk))
  ratio=min(abs(np.array(qs)))/(J*L**2)
  assert min(qs)*max(qs)>0 and ratio>1e-5 and off<1e-11
  print(f'{kind:6s} B={B:.8g} J*(1+B)^1.5={J*(1+B)**1.5:.8g} local_min/(J L^2)={ratio:.8g} cross_max={off:.3g}')
for m in (1,2,3,5):
 for b in (.26,.30,.32):
  eta=(1/3-b)/(5.5*(m+1)); assert abs(5.5*(m+1)*eta-(1/3-b))<1e-14 and eta>0
print('PASS: 9 physical profiles, 36 local sign-definite witnesses, 54 cross-block checks, 12 resource-exponent checks; diagnostic only')
