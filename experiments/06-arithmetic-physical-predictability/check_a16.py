"""Finite diagnostics for A16 dispersive identification. Not a theorem proof."""
import datetime, hashlib, itertools, sys
from fractions import Fraction as F
import numpy as np
import scipy
from scipy.linalg import eigh
rng=np.random.default_rng(20261208)
counts=dict(prefix_separation=0,schur_shift=0,dressing=0,ramsey=0,instrument=0,phase_estimator=0)
# Exact rational prefix interval separation, all 2^k intervals, adversarial tails.
for a,h,J in [(4,1,1),(5,2,1),(4,3,F(5,4))]:
 a,h,J=map(F,(a,h,J)); B=abs(a)+h+2*J; D=max(J,2*J*J/h); z=B+D
 for k in range(1,10):
  d=h/(2*(z+B)**2)*(J*J/(z+B)**2)**(k-1)
  ints=[]
  for bits in itertools.product((0,1),repeat=k):
   lo,hi=F(0),1/D
   for y in reversed(bits):
    lo=1/(z-a-h*y-J*J*lo);hi=1/(z-a-h*y-J*J*hi)
   ints.append((lo,hi))
  ints.sort()
  for i in range(len(ints)-1):
   assert ints[i+1][0]-ints[i][1]>=d
   counts['prefix_separation']+=1

def lift(U):
 n=U.shape[0]; N=2**n; sets=[tuple(j for j in range(n) if i & (1<<(n-1-j))) for i in range(N)]
 V=np.zeros((N,N),complex)
 for i,a in enumerate(sets):
  for j,b in enumerate(sets):
   if len(a)==len(b): V[i,j]=np.linalg.det(U[np.ix_(a,b)]) if a else 1
 return V

def expH(H,t):
 E,U=eigh(H);return (U*np.exp(-2j*np.pi*t*E))@U.conj().T

for n in range(2,5):
 for _ in range(18):
  a=float(rng.uniform(4,5)); h=float(rng.uniform(1,3));J=float(rng.uniform(1,1.25));x=a+h*rng.integers(0,2,n);B=a+h+2*J;D=max(J,2*J*J/h);z=B+D
  H=np.diag(x)+np.diag(np.full(n-1,J),1)+np.diag(np.full(n-1,J),-1)
  g=D*float(rng.uniform(.02,.2)); e=np.eye(n)[:,0]; G=np.zeros((n+1,n+1));G[0,0]=z;G[1:,1:]=H;G[0,1]=G[1,0]=g
  lam=eigh(G,eigvals_only=True)[-1];v=g*np.linalg.solve(lam*np.eye(n)-H,e);theta=np.arctan(np.linalg.norm(v));w=v/np.linalg.norm(v)
  W=np.eye(n+1);W[0,0]=np.cos(theta);W[1:,0]=np.sin(theta)*w;W[0,1:]=-np.sin(theta)*w;W[1:,1:]+=(np.cos(theta)-1)*np.outer(w,w)
  K=W.T@G@W; m=e@np.linalg.solve(z*np.eye(n)-H,e); shift=(lam-z)/g**2
  assert abs(lam-z-g**2*e@np.linalg.solve(lam*np.eye(n)-H,e))<1e-11
  assert 0<shift<=1/D+1e-10 and abs(shift-m)<=g*g/D**3+1e-10;counts['schur_shift']+=1
  assert np.linalg.norm(K[0,1:])<1e-11 and theta<=g/D and np.linalg.norm(lift(W)-np.eye(2**(n+1)),2)<=g/D+1e-12;counts['dressing']+=1
  t=D/(8*g*g);U=lift(expH(G,t));chain=lift(expH(K[1:,1:],t));ideal=np.kron(np.diag([1.,np.exp(-2j*np.pi*t*lam)]),chain)
  assert np.linalg.norm(U-ideal,2)<=2*g/D+1e-9;counts['ramsey']+=1
  # Arbitrary chain-reference input, not necessarily in one-excitation sector.
  psi=rng.normal(size=(2**n,2))+1j*rng.normal(size=(2**n,2));psi/=np.linalg.norm(psi)
  inp=np.kron(np.array([1.,1.])[:,None]/np.sqrt(2),psi); phase=np.diag([1.,np.exp(2j*np.pi*t*z)])
  actual=(np.kron(phase,np.eye(2**n))@U@inp).reshape(2,-1)
  expected=(np.kron(phase,np.eye(2**n))@ideal@inp).reshape(2,-1)
  Y=np.array([[0.,1j],[-1j,0.]]) # -Pauli Y
  vals,vecs=eigh(Y);err=0.;means=0.
  for j in range(2):
   aa=vecs[:,j].conj()@actual;bb=vecs[:,j].conj()@expected
   err+=np.sum(np.abs(eigh(np.outer(aa,aa.conj())-np.outer(bb,bb.conj()),eigvals_only=True)))/2
   means+=vals[j]*np.vdot(bb,bb).real
  assert err<=2*g/D+1e-9 and abs(means-np.sin(2*np.pi*t*(lam-z)))<1e-10;counts['instrument']+=1
  # Worst-case deterministic sample mean perturbation, clipping before arcsin.
  r=float(rng.uniform(0,.02)); observed=means+r*rng.choice([-1,1]);estimate=4/(np.pi*D)*np.arcsin(np.clip(observed,0,1/np.sqrt(2)))
  assert abs(estimate-m)<=4*np.sqrt(2)*r/(np.pi*D)+g*g/D**3+1e-10;counts['phase_estimator']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
