import numpy as np
rng=np.random.default_rng(20261209)
mn=np.inf; count=0
for J,beta,delta in 10**rng.uniform(-2,2,(100,3)):
 C0=J+beta**2/delta; W=max(16*C0,1); C1=(32/9)*beta**2*delta/max(1,delta**2)
 for M in (8,32,512,8192):
  l=np.r_[8/M**2, np.geomspace(8/M**2,8,19)]
  for om in (-W,-W*1e3,W,W*1e3):
   for k in (0,W,1e5*W):
    S=k/2+1j*om;c=1j*J+beta**2/(delta+1j*om)
    A=(k/2+c.real*l)/abs(S+c*l)**2
    lb=C1/(M*M*(1+om*om)*abs(S)**2)
    mn=min(mn,np.min(A/lb));count+=len(l)
assert mn>=1-1e-12
print('scalar high-frequency coercivity cases',count,'minimum ratio',mn)
mx=0.; count=0
for J,beta,delta in 10**rng.uniform(-2,2,(100,3)):
 for t in (1e-8,1e-5,1e-3,.1):
  k=t*min(delta,beta**2/J)
  a=k*J/2; b=beta**2*(delta+k/2); c0=a*delta**2
  om=2*c0/(b+np.sqrt(b*b-4*a*c0)); c=1j*J+beta**2/(delta+1j*om)
  z=(k/2+1j*om)/c
  e=abs(z.imag)/max(z.real,1e-300); mx=max(mx,e);count+=1
  assert z.real>0 and om>=0 and e<1e-8
print('tuning cases',count,'max relative imaginary residual',mx)
