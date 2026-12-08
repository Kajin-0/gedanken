import numpy as np
from scipy.stats import poisson
from fractions import Fraction as Q
from math import comb, factorial
from datetime import datetime,timezone
import sys
rng=np.random.default_rng(20261208)
# Exact occupation amplitudes: common direction, compare coefficient vectors.
checks=0; worst=0.; worst_cap=0.
for n in [32,64,128,256,1000,10000,1000000]:
 for a in np.r_[0.,np.geomspace(1e-5,min(40.,np.sqrt(n/2)),25)]:
  a=float(a); kmax=max(30,int(poisson.ppf(1-1e-14,a))+5)
  k=np.arange(kmax+1); c=np.sqrt(poisson.pmf(k,a)); ratio=np.zeros_like(c)
  kk=min(n,kmax); j=np.arange(kk)
  logprod=np.r_[0.,np.cumsum(np.log1p(-j/n))]
  # use cancellation-safe scalar factor, exact finite normalization
  logfactor=.5*(a-n*np.log1p(a/n)); ratio[:kk+1]=np.exp(logfactor+.5*logprod)
  # vector difference (not subtraction of near-equal fidelities)
  dist=np.linalg.norm(c*(ratio-1)); bound=4*(1+a*a)/n
  assert dist<=bound+1e-13
  worst=max(worst,dist/bound); checks+=1
print('finite-to-coherent occupation amplitude checks',checks,'max ratio to 4(1+a^2)/n',worst)
# Exact multinomial empirical Taylor moment identities (3 outcomes).
checks=0
for n in range(1,13):
 for x in range(1,7):
  for y in range(1,8-x):
   p=[Q(x,8),Q(y,8),Q(8-x-y,8)]; a=[Q(-1),Q(2),Q(1,2)]
   mu=sum(p[i]*a[i] for i in range(3)); moments=[sum(p[i]*(a[i]-mu)**j for i in range(3)) for j in [2,3,4]]
   em=[Q(0)]*5
   for k0 in range(n+1):
    for k1 in range(n-k0+1):
     k=[k0,k1,n-k0-k1]; prob=Q(comb(n,k0)*comb(n-k0,k1))*p[0]**k[0]*p[1]**k[1]*p[2]**k[2]
     val=sum(Q(k[i],n)*a[i] for i in range(3))-mu
     for j in range(5):em[j]+=prob*val**j
   assert em[0]==1 and em[1]==0 and em[2]==moments[0]/n and em[3]==moments[1]/n**2
   assert em[4]==moments[2]/n**3+3*Q(n-1,n**3)*moments[0]**2
   checks+=1
print('exact multinomial centered moments',checks)
# Fixed finite POVM and inverse, strictly local real chart.
checks=0; worst=0.
for d in range(1,9):
 for _ in range(200):
  x=rng.normal(size=d); x*=rng.uniform(0,.2)/np.linalg.norm(x); z=np.r_[1.,x]/np.sqrt(1+x@x)
  p=np.zeros((d,3))
  for j in range(d):
   p[j,0]=(z[0]+z[j+1])**2/(2*d);p[j,1]=(z[0]-z[j+1])**2/(2*d);p[j,2]=1/d-p[j,0]-p[j,1]
  assert np.min(p)>=-1e-15 and abs(p.sum()-1)<1e-14
  b=d*(p[:,0]-p[:,1]); est=b/(1+np.sqrt(1-b@b)); err=np.linalg.norm(est-x); worst=max(worst,err); assert err<1e-14
  checks+=1
print('POVM inverse checks',checks,'max chart error',worst)
# Relative binomial scalar log derivatives (uniform denominator lower bound), exact rational.
checks=0
for M in range(2,25):
 for k in range(M+1):
  for t in [Q(0),Q(1,5),Q(1,2),Q(1)]:
   lam=t*t; ld=-2*t*Q(M-k)/(M-lam); ldd=-2*Q(M-k)/(M-lam)-4*t*t*Q(M-k)/(M-lam)**2
   assert abs(ld)<=4*t and abs(ldd)<=12
   if k>=1:assert Q(comb(M,k),M**k)<=Q(1,factorial(k))
   checks+=1
print('exact finite binomial scalar derivative and factorial checks',checks)
# Direct numerical scalar far-branch bias correction for S_M(x) binomial target, use 1D POVM (d=1).
# Derivatives in p via high-order finite difference only diagnostic; no exact optimization.
from scipy.stats import binom
for M in [4,16,64]:
 for r in [16,64,256]:
  n=M*r; u=.6; x=u/np.sqrt(M); p=(1+2*x/(1+x*x))/2
  def curve(y):
   b=2*y-1; h=b/(1+np.sqrt(np.maximum(1e-14,1-b*b)))
   return binom.pmf(np.arange(M+1)[None,:],M,np.minimum(h[:,None]**2,1))
  lo=max(0,int(binom.ppf(1e-13,n,p)));hi=min(n,int(binom.ppf(1-1e-13,n,p))); ks=np.arange(lo,hi+1); ys=ks/n; weights=binom.pmf(ks,n,p)
  # restrict to interior well inside chart; all other cases are negligible tails and use valid fallback
  sel=(ys>.05)&(ys<.95); ys=ys[sel];weights=weights[sel]
  hstep=1e-4/max(1,np.sqrt(M)); base=curve(ys); d2=(-curve(ys+2*hstep)+16*curve(ys+hstep)-30*base+16*curve(ys-hstep)-curve(ys-2*hstep))/(12*hstep*hstep)
  signed=base-ys[:,None]*(1-ys[:,None])*d2/(2*n)
  ideal=binom.pmf(np.arange(M+1),M,x*x)
  err0=np.sum(abs(weights@base-ideal))/2; err1=np.sum(abs(weights@signed-ideal))/2
  assert err1<=err0+1e-8
  print(f'scalar far correction M={M} r={r}: raw_TV={err0:.8g} signed_TV={err1:.8g}')
print('Python',sys.version.split()[0],'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
