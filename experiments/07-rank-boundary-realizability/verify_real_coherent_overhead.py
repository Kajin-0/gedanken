import math, platform
import numpy as np
from scipy.special import gammaln
from numpy.polynomial.chebyshev import Chebyshev
from datetime import datetime, timezone
# Factorial tail bound: sum_{j>L} 1/sqrt(j!) <= 2/sqrt((L+1)!) for L>=2.
for L in range(2,101):
    s=sum(math.exp(-.5*gammaln(j+1)) for j in range(L+1, max(L+100,180)))
    assert s <= 2*math.exp(-.5*gammaln(L+2))*(1+1e-12)
print('factorial tail checks',99)
# Cutoff satisfying sqrt(r)*tail <= L^-2.
for r in (1e2,1e4,1e8,1e16,1e32,1e64,1e128,1e256):
    L=2
    while math.log(2)+.5*math.log(r)-.5*gammaln(L+2)>-2*math.log(L): L+=1
    print('ratio',format(r,'.3g'),'degree',L,'r-scaled lower shape',format(1/L**2,'.9g'))
# Finite product normalized linear source unnormalized coefficients.
count=0; worst=0
for N in (1,2,3,8,32,128,1024,1000000):
    coeff=1.
    for j in range(1,min(N,60)+1):
        coeff*=math.sqrt((1-(j-1)/N)/j)
        limit=math.exp(-.5*gammaln(j+1)); assert coeff<=limit*(1+1e-12)
        worst=max(worst,coeff/limit);count+=1
print('finite-product coefficient checks',count,'maximum ratio',format(worst,'.9g'))
# Scalar and vector polynomial division bounds with a growth envelope B|t|+b.
# Construct random Q in Chebyshev basis; P=b0+t Q, then compare with computed B.
rng=np.random.default_rng(20261208);count=0; maxratio=0.
for L in (2,4,8,16,32,64):
    x=np.cos(np.linspace(0,np.pi,4001)); h=1/(8*L)
    for _ in range(40):
        Q=Chebyshev(rng.normal(size=L)); y=Q(x); S=np.max(abs(y)); out=np.max(abs(y[abs(x)>=h]));
        assert S<=2*out+1e-12
        inside=abs(x)<=.5
        assert np.max(abs(Q.deriv()(x[inside])))<=2*L*S+1e-10
        maxratio=max(maxratio,S/out);count+=1
print('polynomial division localization checks',count,'max sampled norm ratio',format(maxratio,'.9g'))
# Factorization of exact one-mark intensity multiplier for finite and Poisson cases.
count=0; worst=0.
for N in (1,3,20,1000):
 for M in (1,2,10,100):
  if N<M:continue
  r=N/M
  for t in (.01,.1,.25,.5,1.):
   for lam in (.1,1.,3.):
    if lam*t*t/N>1:continue
    a=math.exp(N*math.log1p(t*t/N))*(1-lam*t*t/N)**(M-1)
    # e^(t²)-1 <= (e-1)t², 1-(1-lambda*t²/N)^(M-1)<=lambda*t²/r
    assert abs(a-1)<=((math.e-1)+math.e*lam)*t*t+1e-12
    worst=max(worst,abs(a-1)/t**2);count+=1
print('one-mark multiplier checks',count,'max difference/t²',format(worst,'.9g'))
print('Python',platform.python_version(),'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
