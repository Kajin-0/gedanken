import numpy as np
from math import comb,factorial
import sympy as sp
rng=np.random.default_rng(20261208)
counts={'rank':0,'gram':0,'truncation':0,'hat':0,'symbolic':0}
maxrank=0; gramerr=0.; inverr=0.; maxhat=0.
# Second divided differences of an affine plus r-state realization.
def dd(fun,u,v,z):
    return fun(u)/((u-v)*(u-z))+fun(v)/((v-u)*(v-z))+fun(z)/((z-u)*(z-v))
for d in (2,4,8):
 for r in (0,1,3,7):
  for n in (2,4,6):
   for _ in range(4):
    a=rng.uniform(.2,8,r); B=rng.normal(size=(r,d)); C=rng.normal(size=(d,r)); L=rng.normal(size=(d,d)); H=rng.normal(size=(d,d))
    fun=lambda x:x*L+H+(C*(1/(x-a)))@B
    u=-np.linspace(1.,1.4,n);v=-np.linspace(1.6,2.,n);z=-3.
    Q=np.block([[dd(fun,x,y,z) for y in v] for x in u]); rank=np.linalg.matrix_rank(Q,tol=1e-10);assert rank<=r;maxrank=max(maxrank,rank);counts['rank']+=1
    # Positive measure, divided difference sign and factorization.
    W=rng.normal(size=(r,d)); fun=lambda x:x*L+H+(W.T*(1/(a-x)))@W
    Q=np.block([[2*dd(fun,x,y,z) for y in v] for x in u]); ww=2/((a+1)*(a+2)*(a+3));root=np.sqrt((a+1)*(a+2));f=root[None,:]/(a[None,:]-u[:,None]);g=root[None,:]/(a[None,:]-v[:,None]);
    exact=np.block([[(W.T*(ww*fi*gj))@W for gj in g] for fi in f]);err=np.max(abs(Q-exact));gramerr=max(gramerr,err);assert np.allclose(Q,exact,atol=1e-10,rtol=1e-10);counts['gram']+=1
# Negative mass truncation: fixed bad eigenspace; two-rank removal per sample.
for d in (4,8,16):
 for b in (0,1,2):
  for _ in range(10):
   V,_=np.linalg.qr(rng.normal(size=(d,d)));tau=.01;m=.2; eig=np.r_[rng.uniform(.1,1,b),rng.uniform(0,tau,d-b)];M=(V*eig)@V.T;Q=V[:,b:]@V[:,b:].T; X=rng.normal(size=(d,d));H=m*np.eye(d)+X@X.T; J=.5*M;Hp=H-Q@J@Q; Hhat=H-J
   # choose Hhat nonsingular (generic); invertibility not required uniformly.
   D=-np.linalg.inv(H);Dp=-np.linalg.inv(Hp);Dh=-np.linalg.inv(Hhat)
   err=np.linalg.norm(Dp-D,2);inverr=max(inverr,err);assert err<=tau/(m*(m-tau))+1e-12
   assert np.linalg.matrix_rank(Dh-Dp,tol=1e-9)<=2*b;counts['truncation']+=1
# Hat partition identity and small exact finite-difference formulas.
for k in (2,4,8,32):
 t=np.linspace(0,1,1001);f=np.maximum(0,1-np.abs(k*t[None,:]-np.arange(k+1)[:,None]));assert np.max(abs(f.sum(axis=0)-1))<1e-12;assert np.min(np.sum(f*f,axis=0))>=.5-1e-12;counts['hat']+=len(t)
t,h=sp.symbols('t h',positive=True)
for j in range(6):
 for off in (sp.Rational(1,3),sp.Rational(2,3)):
  lhs=sum((-1)**l*comb(j,l)/(factorial(j)*h**j*(1+(l+off)*h*t)) for l in range(j+1));rhs=t**j/sp.prod(1+(l+off)*h*t for l in range(j+1));assert sp.cancel(lhs-rhs)==0;counts['symbolic']+=1
print(counts,'max detected rank',maxrank,'max Gram discrepancy',gramerr,'max inverse perturbation',inverr)
