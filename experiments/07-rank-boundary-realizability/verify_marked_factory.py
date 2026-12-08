from fractions import Fraction as Q
from math import comb
from datetime import datetime, timezone
import numpy as np
import sys
rng=np.random.default_rng(20261208)
# Exact scalar race identity over a grid that includes zero intensity.
ncase=0
for C in [2,3,4,8,16,32]:
 for den in [4,8,16,32,64,128]:
  for i in range(den+1):
   t=Q(i,den*2*(1+C))
   for j in range(9):
    g=C*t*Q(j,8); q=t/(1+t); p=g/(C*(1+t))
    b=(q+C*p)/(1+C); a=Q(1,4)+b/2
    v=(1-2*(1+C)*(a-Q(1,4)))/C
    assert Q(1,4)<=a<=Q(1,4)+Q(1,4*(1+C))
    assert Q(1,2*C)<=v<=Q(1,C)
    assert p+v==1/(C*(1+t)) and p/(p+v)==g
    assert 1-(p+v)/2<=1-Q(1,4*C)
    ncase+=1
print('exact marked-race probabilities',ncase)
# Exact truncated race identity for abstract probabilities (not a factory implementation).
checks=0
for C in [2,4,8,16]:
 for t in [Q(0),Q(1,100),Q(1,200),Q(1,500)]:
  for g in [0,t,C*t/2,C*t]:
   if (1+C)*t>Q(1,2):continue
   q=t/(1+t);p=g/(C*(1+t));v=(1-q-C*p)/C;c=1-(p+v)/2
   for K in [1,2,3,8,16,32]:
    actual=sum(c**i*p/2 for i in range(K));assert actual==g*(1-c**K)
    assert g-actual<=c**K
    checks+=1
print('exact truncated race identities',checks)
# Finite quantum CP mark instrument: random complex Kraus, real normalized pure input.
checks=0;worst=0.
for d in range(2,6):
 for _ in range(250):
  e=3;A=rng.normal(size=(2,e,d))+1j*rng.normal(size=(2,e,d)); E=sum(a.conj().T@a for a in A)
  C=max(2.,np.linalg.eigvalsh(E).max());x=rng.normal(size=d);x*=rng.uniform(0,.2)/np.linalg.norm(x)
  psi=np.r_[1.,x]/np.sqrt(1+x@x); rho=np.outer(psi,psi)
  mark=sum(a@rho[1:,1:]@a.conj().T for a in A)/C; G=sum(np.outer(a@x,(a@x).conj()) for a in A)
  q=float(np.trace(rho[1:,1:]));p=float(np.trace(mark).real);v=(1-q)/C-p
  # g may exceed selected small-ball guarantee: shrink x if needed or omit; algebra equality still.
  if v<0:continue
  out=mark/(p+v);err=np.linalg.norm(out-G);worst=max(worst,err)
  assert err<1e-12 and np.linalg.eigvalsh(mark).min()>-1e-12
  checks+=1
print('numerical CP mark/race matrix identities',checks,'max Frobenius residual',worst)
# Noncommuting H,G site mixture: exact matrix word sum, no two-emission collision.
checks=0;worst=0.
from itertools import product
for M in [1,2,3,4]:
 for _ in range(30):
  def make():
   A=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));B=A@A.conj().T;return .1*B/np.trace(B).real
  H,G=make(),make()
  def sig(A):
   T=np.zeros((3,3),complex);T[0,0]=1-np.trace(A);T[1:,1:]=A;return T
  A,B=sig(2*H),sig(2*G); target=sig(H+G)
  def kron(seq):
   o=np.ones((1,1),complex)
   for z in seq:o=np.kron(o,z)
   return o
  mixed=sum(kron([A if j==0 else B for j in word]) for word in product([0,1],repeat=M))/2**M
  err=np.linalg.norm(mixed-kron([target]*M));worst=max(worst,err);assert err<1e-12
  checks+=1
print('noncommuting finite site-mixture tensor checks',checks,'max Frobenius residual',worst)
# Illustrate pooled budget exponential Chernoff scaling for a toy cost model.
# This is only an exact check of product-mgf algebra for geometric unit-cost repeats.
checks=0
for C in [2,4,8,16]:
 stop=Q(1,4*C); z=1+stop/2
 mgf=stop*z/(1-(1-stop)*z)
 for M in [1,2,4,16,64]:
  for r in [32*C,64*C,128*C]:
   n=M*r
   assert mgf**M/z**n<1
   assert mgf**M/z**n==(mgf/z**r)**M
   checks+=1
print('exact pooled Chernoff algebra (toy geometric cost)',checks)
print('Python',sys.version.split()[0],'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
