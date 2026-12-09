import numpy as np
from scipy.optimize import brentq
import platform
rng=np.random.default_rng(20261208)
print('Python',platform.python_version(),'numpy',np.__version__)
r=np.sqrt(27)/8
u=np.linspace(-10,10,20001)
w=1/(u+1j)**2
assert np.max(abs(w+3/8))<=r+1e-12
assert abs(abs(1/(1/np.sqrt(3)+1j)**2+3/8)-r)<1e-14
print('circle samples',len(u),'radius',r)
filterchecks=0
for gamma in (.5,1.,2.):
 x=gamma**2*(-2/3+2j/np.sqrt(3))
 for Y in (10,100,1000,10000):
  y=gamma**2*Y*np.array([1,2,4]); poles=np.r_[x,x.conjugate(),-y]; N=abs(x)**2*np.prod(y)
  coeff=np.array([N/np.prod(p-np.delete(poles,i)) for i,p in enumerate(poles)])
  lam=np.geomspace(1e-7,1e5,301)*gamma**2
  exact=N/((lam-x)*(lam-x.conjugate())*np.prod(lam[:,None]+y,axis=1)); fit=np.sum(coeff/(lam[:,None]-poles),axis=1)
  assert np.max(abs(fit-exact))<1e-12
  assert abs(coeff.sum())<1e-10 and abs(coeff@poles)<1e-9
  A=sum(abs(coeff));assert abs(A/(gamma**2)-8*np.sqrt(3)/9)<1 if Y>=10 else True
  filterchecks+=len(lam)
  if gamma==1:print('Y',Y,'A',A)
print('filter samples',filterchecks)
checks=0; cases=0; max_taper=0.; max_identity=0.; min_res=1e99; min_pole=1e99
for V in (8.,16.,32.):
 c=2/V; a=16*(np.pi/V)**2
 for rep in range(3):
  lam=np.sort(V**2*rng.uniform(.9,1.1,8)); m=rng.uniform(.1,1,8);m*=c/m.sum()
  mu=np.array([brentq(lambda x:np.sum(m/(x-lam)),np.nextafter(lo,np.inf),np.nextafter(hi,-np.inf)) for lo,hi in zip(lam[:-1],lam[1:])]); R=1/np.sum(m[None,:]/(mu[:,None]-lam[None,:])**2,axis=1)
  As=m@lam/c**2
  ls=np.linspace(a/10,a/2,5); Rs=np.full(5,a*a/(100*c)); J=Rs.sum()
  B=2*max(lam); center=11*B; rad=10*B
  n=2048; th=np.pi*np.arange(1,n+1)/(n+1); lb=center+rad*np.cos(th); wb=2/(n+1)*np.sin(th)**2; wb/=np.sum(wb/lb)
  def f(x):return np.sum(wb/(lb-x))
  def D(x):return x/c-As+np.sum(R/(mu-x))
  eta=3*c*J/(8*V**2)
  rt=R*(1+eta*np.array([f(x) for x in mu])); rb=eta*wb*np.array([D(x) for x in lb]); assert np.min(rt)>0 and np.min(rb)>0
  min_res=min(min_res,rt.min(),rb.min()); assert (1+eta)*D(0)+np.sum(Rs/ls)<0
  poles=np.r_[mu,lb,ls]; residues=np.r_[rt,rb,Rs]; d0=(1+eta)*D(0)+np.sum(Rs/ls); const=d0-np.sum(residues/poles)
  lo=brentq(lambda x:x/c+const+np.sum(residues/(poles-x)),0,np.nextafter(poles.min(),0)); min_pole=min(min_pole,lo)
  for im in (1.,2.):
   for re in (0.,1/np.sqrt(3),1.,3.,V/2,V,2*V,np.sqrt(B),np.sqrt(center),np.sqrt(center+rad),10*V,100*V):
    x=(re+1j*im)**2; ft=f(x); max_taper=max(max_taper,abs(ft)); direct=(1+eta*ft)*D(x)+np.sum(Rs/(ls-x)); partial=x/c+const+np.sum(residues/(poles-x)); err=abs(direct-partial)/max(1,abs(direct));assert err<1e-8;max_identity=max(max_identity,err);checks+=1
  cases+=1
print('positive cases',cases,'frequency identities',checks,'max taper samples',max_taper,'max residue identity error',max_identity,'minimum residue',min_res,'minimum positive response pole',min_pole)
print('Lambda',1024*np.pi**4/45,'critical',128*np.sqrt(3)*np.pi**4/15)
