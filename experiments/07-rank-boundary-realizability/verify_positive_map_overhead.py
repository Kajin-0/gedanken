import numpy as np
from fractions import Fraction as Q
from math import comb
from datetime import datetime,timezone
import sys
rng=np.random.default_rng(20261208)
# Exact conditional hypergeom second moment bounds, including N=1.
ncase=0
for n in range(1,31):
 for m in range(1,n+1):
  for k in range(n+1):
   prob=[(l,Q(comb(k,l)*comb(n-k,m-l),comb(n,m))) for l in range(max(0,m-n+k),min(k,m)+1)]
   assert sum(p for l,p in prob)==1
   assert sum(l*p for l,p in prob)==Q(k*m,n)
   assert sum(l*(l-1)*p for l,p in prob)==(Q(k*(k-1)*m*(m-1),n*(n-1)) if n>1 else 0)
   assert sum(l*l*p for l,p in prob)<=Q(k*m,n)+Q(k*(k-1)*m*m,n*n)
   ncase+=1
print('exact hypergeometric moment cases',ncase)
# Exact coefficient and lower-bound algebra for gap values in (0,1].
for j in range(1,101):
 g=Q(j,100); s=g/10
 assert g-5*s==g/2
 assert (g-5*s)/(3/s+4*s)>=5*g*g/304
print('exact lower coefficient cases 100')
# Explicit normalized positive non-SOS Choi map (delta=.1) and CP witness.
delta=.1

def choi_map(a):
 b=-a.copy(); diag=np.diag(a).real
 np.fill_diagonal(b,diag+np.roll(diag,1)+delta*np.trace(a).real)
 return b/(2+3*delta)
# Complex extension on non-Hermitian basis matrices (trace complex).
def linear_map(a):
 b=-a.copy(); diag=np.diag(a)
 np.fill_diagonal(b,diag+np.roll(diag,1)+delta*np.trace(a))
 return b/(2+3*delta)
C=np.block([[linear_map(np.outer(np.eye(3)[:,i],np.eye(3)[:,j]).astype(complex)) for j in range(3)] for i in range(3)])
v=np.eye(3).ravel()/np.sqrt(3); ev=float(np.real(v.conj()@C@v)); expected=(delta-1)/(2+3*delta)
assert abs(ev-expected)<1e-14
worst=1.; norm=0.
for _ in range(3000):
 z=rng.normal(size=3)+1j*rng.normal(size=3); z/=np.linalg.norm(z); P=np.outer(z,z.conj()); f=choi_map(P)
 worst=min(worst,np.linalg.eigvalsh(f).min()); norm=max(norm,abs(np.trace(f)-1)); assert np.linalg.eigvalsh(f).min()>-1e-12
print('Choi positivity cases 3000 min eig',worst,'trace residual',norm,'Choi witness',ev,'gap lower',-ev/5,'overhead lower coefficient',5*(-ev/5)**2/304)
# Tensor second-order remainder for arbitrary valid states, including mixed Choi outputs.
trace_norm=lambda x:np.sum(abs(np.linalg.eigvalsh((x+x.conj().T)/2)))
maxratio=0.
for _ in range(250):
 z=rng.normal(size=3)+1j*rng.normal(size=3); z/=np.linalg.norm(z)
 w=rng.normal(size=3)+1j*rng.normal(size=3); w/=np.linalg.norm(w)
 a=choi_map(np.outer(z,z.conj())); b=choi_map(np.outer(w,w.conj())); D=b-a
 l=int(rng.integers(2,5))
 def power(a,n):
  t=np.ones((1,1),complex)
  for j in range(n): t=np.kron(t,a)
  return t
 t=power(b,l)-power(a,l)
 for j in range(l):t-=np.kron(np.kron(power(a,j),D),power(a,l-1-j))
 bound=l*(l-1)/2*trace_norm(D)**2
 actual=trace_norm(t); assert actual<=bound+1e-10;maxratio=max(maxratio,actual/bound)
print('tensor Taylor checks 250 max observed / bound',maxratio)
# Exact beta moments of covariant pure-state estimator.
count=0
for d in range(2,8):
 for k in range(61):
  # beta(k+1,d-1), mean of squared overlap; covariance follows unitary stabilizer
  assert Q(comb(k+d-1,d-1),comb(k+d,d-1))==Q(k+1,k+d)
  assert 1-Q(k+1,k+d)==Q(d-1,k+d)
  count+=1
print('exact estimation moment cases',count)
print('Python',sys.version.split()[0],'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
