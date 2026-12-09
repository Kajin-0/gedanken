import numpy as np
import mpmath as mp
from scipy.linalg import eigh, null_space
import platform, scipy
print('versions',platform.python_version(),np.__version__,scipy.__version__,mp.__version__)
mp.mp.dps=65
checks=0; max_err=mp.mpf(0)
for V in (16,256,65536,2**24):
 for K in (1,3,5):
  for n in (1,3,6):
   v=mp.mpf(V); h=v**mp.mpf('1.75'); g=mp.mpf(1)
   centers=[k*k*v*v for k in range(1,K+1)]
   p=[-g]; coeff=[mp.fprod((g+a)**2/((g+a)**2+(j*h)**2) for a in centers for j in range(1,n+1))]
   for k,a in enumerate(centers):
    for j in range(1,n+1):
     for sign in (1,-1):
      z=a+sign*1j*j*h
      r=(z-a)/2/(z+g)
      for l,b in enumerate(centers):
       for i in range(1,n+1):
        if (l,i)==(k,j):continue
        r*=(z-b)**2/((z-b)**2+(i*h)**2)
      p.append(z);coeff.append(r)
      if V>=65536: assert abs(mp.im(mp.sqrt(z)))>=1
   for x in [mp.mpf(0),v**-2,v*v/16,v*v,2*v*v,100*v*v]+[a+v**mp.mpf('1.5') for a in centers]:
    w=mp.fprod((x-a)**2/((x-a)**2+(j*h)**2) for a in centers for j in range(1,n+1))/(x+g)
    y=sum(b/(x-z) for b,z in zip(coeff,p));err=abs(w-y);max_err=max(max_err,err);assert err<mp.mpf('1e-45');checks+=1
   assert abs(sum(coeff)-1)<mp.mpf('1e-45')
   if K==3 and n==3:print('V',V,'low coefficient',float(coeff[0]),'high coefficient sum',float(sum(abs(b) for b in coeff[1:])))
print('notch checks',checks,'max absolute error',mp.nstr(max_err,8))
rng=np.random.default_rng(20261208)
cases=0; moments=0; max_mom_err=0
for d in (5,9,13):
 for _ in range(5):
  diag=np.resize(np.array([1.,4.,9.,16.]),d);diag[0]=1.
  H=rng.normal(size=(d,d));H=(H+H.T)/2;H/=np.linalg.norm(H,2)
  for s in (.01,.03,.1):
   A=np.diag(diag)+s*H;v=np.eye(d)[:,0]+s*rng.normal(size=d);v/=np.linalg.norm(v)
   Q=null_space(v.reshape(1,-1));C=Q.T@A@Q;B=Q.T@A@v;lm,U=eigh(C);w=abs(U.T@B)**2
   l,W=eigh(A);mw=abs(W.T@v)**2
   m=[np.longdouble(1)]+[np.sum(mw.astype(np.longdouble)*l.astype(np.longdouble)**k) for k in range(1,8)]
   inv=[np.longdouble(1)]
   for k in range(1,8):inv.append(-sum(m[j]*inv[k-j] for j in range(1,k+1)))
   for j in range(6):
    expected=np.sum(w*lm**j);actual=-inv[j+2];err=abs(actual-expected)/max(1,abs(expected));max_mom_err=max(max_mom_err,float(err));assert err<1e-6;moments+=1
   P=np.prod(lm[:,None]-np.array([1.,4.,9.,16.])[None,:],axis=1)
   dist=np.min(abs(lm[:,None]-np.array([1.,4.,9.,16.])),axis=1)
   assert max(abs(P))<=np.max(dist)*32**3+1e-12
   cases+=1
print('synthetic oscillator cases',cases,'inverse moment identities',moments,'max relative error',max_mom_err)
