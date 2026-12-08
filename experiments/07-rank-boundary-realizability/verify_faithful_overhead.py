import numpy as np
from scipy.stats import binom
from scipy.optimize import linprog
import scipy, platform, math
from fractions import Fraction as F
from datetime import datetime,timezone
# Exact noncommuting qubit simplex representation, vertices I/2+eps X, I/2+eps Z, I/2-eps(X+Z).
# Coefficients for rho=I/2+x X+y Z.
checks=0; eps=F(1,4)
for i in range(-10,11):
 for j in range(-10,11):
  x,y=F(i,400),F(j,400)
  w3=(1-(x+y)/eps)/3; w1=w3+x/eps; w2=w3+y/eps
  assert min(w1,w2,w3)>0 and w1+w2+w3==1
  assert eps*(w1-w3)==x and eps*(w2-w3)==y
  checks+=1
print('exact noncommuting simplex coordinate checks',checks)
# Binary full rank source p=1/2+x; target single mark q=x^2. M fixed.
M=8; R=1.; t=.25; L=16.; print('N/M, finite grid binary-event lower, plug-in full-count max sampled TV, analytic lower')
for N in [32,128,512,2048]:
 r=N/M; A=t*t/r; lower=A/(68*math.exp(L*t*t))
 # check pointwise midpoint likelihood bound for every possible source count
 x=t/math.sqrt(N); k=np.arange(N+1)
 f=lambda z:k*np.log(.5+z)+(N-k)*np.log(.5-z)
 assert np.max(2*f(x)-f(0)-f(2*x))<=L*t*t+1e-12
 # finite grid including three witness points; objective binary nonvacuum only
 us=np.unique(np.r_[np.linspace(-R,R,161),0.,x*math.sqrt(M),2*x*math.sqrt(M)])
 ps=binom.pmf(k[None,:],N,.5+us[:,None]/math.sqrt(M)); targets=-np.expm1(M*np.log1p(-us**2/M))
 A_ub=np.vstack([np.c_[ps,-np.ones(len(us))],np.c_[-ps,-np.ones(len(us))]])
 res=linprog(np.r_[np.zeros(N+1),1.],A_ub=A_ub,b_ub=np.r_[targets,-targets],bounds=[(0,1)]*(N+2),method='highs')
 assert res.success and res.fun>=lower-1e-8
 # direct measure/prepare using unbiased physical estimator xhat=k/N-1/2
 q=(k/N-.5)**2; target_n=np.arange(M+1); P=binom.pmf(target_n[None,:],M,q[:,None]); actual=ps@P
 desired=binom.pmf(target_n[None,:],M,(us**2/M)[:,None]); tv=.5*np.abs(actual-desired).sum(axis=1)
 assert tv.max()<=min(1.,5/r)+1e-12
 assert tv.max()>=res.fun-1e-8
 print(f'{r:g} {res.fun:.9g} {tv.max():.9g} {lower:.9g}')
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__,'UTC',datetime.now(timezone.utc).isoformat())
print('PASS')
