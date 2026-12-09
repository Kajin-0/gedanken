import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.chebyshev import chebvander
from scipy.integrate import simpson
import scipy, platform, math
rng=np.random.default_rng(20261208)
print('versions',platform.python_version(),np.__version__,scipy.__version__)
Cg=128*np.pi*(np.pi/4+64*np.pi**2/3)
assert Cg<100000
# Independent check of weighted Jacobian and variation derivative on reference domain.
lam=np.linspace(0,12,20001)
w=2/((lam+1)*(lam+2)*(lam+3)); jac=np.sqrt(lam)*(1+lam)
wd=w*jac*(1/(lam+1)+1/(lam+2)+1/(lam+3))
assert np.max(w*jac)<=.25 and np.max(wd)<=.5
print('C_G exact sufficient',Cg,'max weighted Jacobian',max(w*jac),'max weight angular derivative',max(wd))
# Variation estimates from direct differentiation of trig polynomials.
nth=np.linspace(0,2*np.arctan(np.sqrt(12)),16385); lam=np.tan(nth/2)**2
w=2/((lam+1)*(lam+2)*(lam+3)); jac=np.sqrt(lam)*(1+lam)
wtheta=-w*jac*(1/(lam+1)+1/(lam+2)+1/(lam+3))
checks=0; max_integral_ratio=0; max_var_ratio=0
for k in (1,2,4,8,16,32,64,128,256):
 j=np.arange(k); V=np.cos(nth[:,None]*j)/np.sqrt(k); D=-np.sin(nth[:,None]*j)*j/np.sqrt(k)
 C=rng.normal(size=(k,12))+1j*rng.normal(size=(k,12))
 C=np.column_stack((C,np.ones(k),(-1.)**j,np.cos(j*1.2),np.cos(j*2.5)))
 C/=np.linalg.norm(C,axis=0)
 P=V@C; Pp=D@C
 integ=simpson(w[:,None]*jac[:,None]*abs(P)**2,x=nth,axis=0)
 variation=simpson(abs(wtheta[:,None]*abs(P)**2+2*w[:,None]*np.real(np.conj(P)*Pp)),x=nth,axis=0)
 assert max(integ)<=np.pi/(4*k)+1e-10
 assert max(variation)<=2*np.pi/3+1e-9
 max_integral_ratio=max(max_integral_ratio,max(integ)*4*k/np.pi);max_var_ratio=max(max_var_ratio,max(variation)/(2*np.pi/3)); checks+=C.shape[1]
print('variation checks',checks,'max integral/bound',max_integral_ratio,'max variation/bound',max_var_ratio)
# Finite reference Gram from exact interlacing roots, including k of order L.
gchecks=0; max_ratio=0; max_scaled=0; maxgapratio=0
for L in (130,258,514,1026):
 mom=2*np.pi*np.arange(L)/L; eps=-2*np.cos(mom); occ=(eps<0).astype(float)
 for qi in sorted(set((int(np.ceil(L/4)),int((L/4+L/3)/2),int(np.floor(L/3))))):
  q=2*np.pi*qi/L; g=4*np.sin(q/2)**2; D=np.roll(eps,-qi)-eps; a=D*(occ-np.roll(occ,-qi))/L/g; lam=D**2
  _,idx=np.unique(np.round(lam,10),return_inverse=True);aa=np.bincount(idx,weights=a);ll=np.bincount(idx,weights=lam)/np.bincount(idx);mask=aa>1e-14;aa=aa[mask];ll=ll[mask]
  mus=[];rs=[]
  for lo,hi in zip(ll[:-1],ll[1:]):
   mu=brentq(lambda x:np.sum(aa/(x-ll)),lo+1e-13,hi-1e-13); rr=1/np.sum(aa/(mu-ll)**2);assert rr<=128*np.pi*(hi-lo)+1e-12;maxgapratio=max(maxgapratio,rr/(hi-lo));mus.append(mu);rs.append(rr)
  mus=np.array(mus);rs=np.array(rs);ww=2/((mus+1)*(mus+2)*(mus+3))
  for k in (1,2,4,8,16,32,64,L//2,L):
   V=chebvander(2/(1+mus)-1,k-1)/np.sqrt(k); T=np.sqrt(ww*rs)[:,None]*V
   # Compute largest singular value squared on the smaller side.
   G=T@T.T if T.shape[0]<T.shape[1] else T.T@T
   val=np.linalg.eigvalsh(G)[-1]; bound=128*np.pi*(np.pi/(4*k)+64*np.pi**2/(3*L))
   assert val<=bound and k*val<=100000
   max_ratio=max(max_ratio,val/bound);max_scaled=max(max_scaled,k*val);gchecks+=1
print('Gram checks',gchecks,'max Gram/bound',max_ratio,'max k*Gram',max_scaled,'max residue/gap',maxgapratio)
