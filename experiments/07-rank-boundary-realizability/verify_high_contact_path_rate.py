import numpy as np
from scipy.stats import binom
from scipy.special import betainc
from fractions import Fraction as Q
from math import comb
from datetime import datetime, timezone
import sys
# Majority polynomial derivative identity on exact rational biases.
checks=0
for j in range(1,40,2):
 n=(j-1)//2
 for mu in [Q(0),Q(1,20),Q(1,3),Q(3,4)]:
  p=(1+mu)/2; q=1-p
  B=2*sum(Q(comb(j,i))*p**i*q**(j-i) for i in range(n+1,j+1))-1
  deriv=sum(Q(comb(j,i))*(i*p**(i-1)*q**(j-i)-(j-i)*p**i*q**(j-i-1)) if i<j else Q(j)*p**(j-1) for i in range(n+1,j+1))
  assert deriv==j*comb(j-1,n)*(p*q)**n
  assert 0<=B<=1 and mu*deriv<=B
  checks+=1
print('exact majority derivative and elasticity cases',checks)
# Construct exact mark-to-coin means and check t recovery formula on rational paths.
checks=0
for m in range(1,7):
 p=2**m;n=m+1;h=n*(n+1)+n*(n-1)//2+m
 for den in range(2,13):
  t=Q(1,den); S=1+sum(t**(2**i) for i in range(1,m+1))
  for sign in [-1,1]:
   A00=1/(2*S);A01=t/(2*S);cross=sign*t**p/(2*S)
   for ell in [A00,A01,cross]:
    plus=(1+ell/4)/(2*h);minus=(1-ell/4)/(2*h)
    assert plus-minus==ell/(4*h)
   assert A01/A00==t and A00>=Q(3,8)
   assert cross/(4*h)==sign*t**p/(8*h*S)
   checks+=1
print('exact path/coin reduction cases',checks)
# Deterministic numerical integration over two independent binomial estimates of A00,A01.
# Each raw mark becomes a +/-1 coin by fair randomization except at feature pair.
# n_est samples per feature, odd j sign samples. Truncate binomial tails with <=4e-12 missing mass.
def grid(n,mu):
 p=(1+mu)/2
 lo=int(binom.ppf(1e-12,n,p)); hi=int(binom.ppf(1-1e-12,n,p))
 x=np.arange(lo,hi+1); return (2*x/n-1),binom.pmf(x,n,p)
def Sfun(t,m):
 return 1+sum(t**(2**i) for i in range(1,m+1))
def Bfun(mu,j):
 return np.maximum(0,2*betainc((j+1)//2,(j+1)//2,(1+mu)/2)-1)
def multiplier(t,m,h,j):
 S=Sfun(t,m);a=t/S;B=Bfun(t**(2**m)/(8*h*S),j)
 return np.divide(a,B,out=np.ones_like(a),where=B>0).clip(0,1)
for m in [1,2,3]:
 p=2**m;n=m+1;h=n*(n+1)+n*(n-1)//2+m;alpha=1/(2*(p-1))
 for k in [90,900,9000]:
  n_est=k//3;j=k-2*n_est;j-=1-j%2
  ts=np.unique(np.r_[0,np.geomspace(1e-5,.5,18),np.linspace(0,.5,12)])
  err=[];oracle=[]
  for t in ts:
   S=Sfun(t,m);a=t/S;B=float(Bfun(t**p/(8*h*S),j))
   x,px=grid(n_est,1/(8*h*S));y,py=grid(n_est,t/(8*h*S))
   th=np.clip(4*h*y[None,:]/np.maximum(4*h*x[:,None],.25),0,.5)
   ef=float(px@multiplier(th,m,h,j)@py)
   err.append(abs(a-B*ef)/2);oracle.append(max(0,a-B)/2)
  v=max(err);o=max(oracle)
  assert v+1e-10>=o and v<=.25+1e-9
  print(f'm={m} p={p} k={k} grid_max_TV={v:.9g} oracle_max_TV={o:.9g} scaled={v*k**alpha:.9g}')
# Group allocation inequality (conditional k,l) and exact hypergeometric second moment.
checks=0
for N in range(1,20):
 for M in range(1,N+1):
  for k in range(N+1):
   pr=[(l,Q(comb(k,l)*comb(N-k,M-l),comb(N,M))) for l in range(max(0,M-N+k),min(k,M)+1)]
   assert sum(q for l,q in pr)==1
   assert sum(l*q for l,q in pr)==Q(k*M,N)
   assert sum(l*(l-1)*q for l,q in pr)<=Q(k*(k-1)*M*M,N*N)
   for l,q in pr:
    if l: assert Q(k//l)>=Q(k,2*l)
   checks+=1
print('exact hypergeometric and group-size cases',checks)
print('Python',sys.version.split()[0],'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
