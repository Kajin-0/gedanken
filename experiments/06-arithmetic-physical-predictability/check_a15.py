"""Finite diagnostics for resonant capture and boundary-defect spectral weights.
Not a test of an infinite-volume optimal-control theorem.
"""
import datetime, hashlib, sys
import numpy as np
import scipy
from scipy.linalg import eigh_tridiagonal, expm
from scipy.integrate import quad
rng=np.random.default_rng(20261208)
counts=dict(spectral_weight=0,bound_state=0,primitive_bound=0,averaging=0,start_shift=0,coherent_capture=0)
for J in (.7,1.,1.25):
 for v in (-3,-2,-1.25,-1,-.5,0,.5,1,1.25,2,3):
  V=v*J
  p=max(0.,1-1/v**2) if abs(v)>1 else 0.
  # x=2J cos(theta), stable denominator even at threshold
  def integrand(th):
   den=(abs(v)-1)**2+4*abs(v)*np.sin((th if v>=0 else np.pi-th)/2)**2
   return 2*np.sin(th)**2/(np.pi*den)
  ac=quad(integrand,0,np.pi,epsabs=1e-11,epsrel=1e-11)[0]
  assert abs(ac+p-1)<1e-9; counts['spectral_weight']+=1
  if abs(v)>1:
   diag=np.zeros(256);diag[0]=V
   E,U=eigh_tridiagonal(diag,np.full(255,J));k=-1 if v>0 else 0
   assert abs(E[k]-(V+J*J/V))<1e-10 and abs(U[0,k]**2-p)<1e-10
   counts['bound_state']+=1

def unitary(E,c,j,eps,slow,s0,phase=1j):
 # In rotating chain frame relative to selected eigenvalue, ancilla is last.
 # K = phase |a><c| + conjugate(phase) |c><a|.
 D=np.r_[E-E[j],0.]; n=len(D); B=np.zeros((n,n),complex)
 B[-1,:-1]=phase*c;B[:-1,-1]=np.conj(phase)*c
 R=slow/eps
 actual=np.exp(2j*np.pi*D*R)[:,None]*expm(-2j*np.pi*(np.diag(D)+eps*B)*R)
 shift=np.exp(2j*np.pi*D*s0)
 actual=shift[:,None]*actual*shift.conj()[None,:]
 Bbar=np.zeros_like(B);Bbar[-1,j]=phase*c[j];Bbar[j,-1]=np.conj(phase)*c[j]
 ideal=expm(-2j*np.pi*slow*Bbar)
 return actual,ideal
for _ in range(60):
 n=int(rng.integers(3,12)); E=np.sort(rng.uniform(-2,2,n)); c=np.sqrt(rng.dirichlet(np.ones(n))); j=int(rng.integers(n));slow=rng.uniform(.1,.7); eps=10**rng.uniform(-4,-1); s0=rng.uniform(0,1000)
 D=np.delete(E-E[j],j); w=np.delete(c*c,j)
 bound=np.sqrt(np.sum(w*np.minimum(slow**2,(eps/(np.pi*D))**2)))
 for u in np.linspace(0,slow,11):
  prim=u*np.sqrt(np.sum(w*np.sinc(D*u/eps)**2))
  assert prim<=bound+1e-12;counts['primitive_bound']+=1
 U,V=unitary(E,c,j,eps,slow,s0); err=np.linalg.norm(U-V,2)
 assert err<=2*np.pi*(1+4*np.pi*slow)*bound+1e-9;counts['averaging']+=1
 U0,_=unitary(E,c,j,eps,slow,0.)
 assert abs(err-np.linalg.norm(U0-V,2))<1e-10;counts['start_shift']+=1
for _ in range(24):
 n=8;E=np.sort(rng.uniform(-3,3,n));c=np.sqrt(rng.dirichlet(np.ones(n)));chosen=rng.choice(n,size=3,replace=False)
 exact=np.r_[c,0.].astype(complex); actual=exact.copy(); b=0.; start=rng.uniform(0,100)
 for j in chosen:
  theta=np.arctan2(c[j],b); slow=theta/(2*np.pi*c[j]);D=np.delete(E-E[j],j);w=np.delete(c*c,j)
  C=2*np.pi*(1+4*np.pi*slow)*np.sqrt(np.sum(w/(np.pi*D)**2))
  eps=min(.001,1e-3/max(C,1e-12))
  U,V=unitary(E,c,j,eps,slow,start); actual=U@actual;exact=V@exact;b=np.hypot(b,c[j]);start+=slow/eps
 assert abs(exact[-1]-np.sqrt(np.sum(c[chosen]**2)))<1e-12
 assert np.linalg.norm(actual-exact)<.00301;counts['coherent_capture']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
