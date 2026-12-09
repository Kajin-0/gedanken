import json, math
from fractions import Fraction as Q
from scipy.stats import binom, poisson
from scipy.special import logsumexp
import numpy as np
from datetime import datetime, timezone
from itertools import product
# Exact squared normalization identity and condition for complex-domain bound.
checks=0
for N,x,y in product((1,2,8,32,100,1000),map(Q,(-2,-1,0,1,2)),(Q(0),Q(1,4),Q(1,2),Q(1),Q(2))):
    A=1+(x*x+y*y)/N
    B=(1+(x*x-y*y)/N)**2+(2*x*y/N)**2
    assert B==A*A-4*y*y/N
    if 8*y*y<=N:
        v=4*y*y/(N*A*A)
        assert 0<=v<=Q(1,2)
    checks+=1
# For finite occupation envelope, verify R_K^2*(1+t²/N)^N<=1
# via the weaker elementary bound (1-a)^(-2K)>=(1+t²/N)^N,
# in numerics separately; exact lower bound R_K>=1-t²/2.
damp=0
for K,N,t in product((1,2,5,10,20),(1,2,5,10,20,100),(Q(0),Q(1,12),Q(1,6),Q(1,2),Q(1))):
    if t*t>K: continue
    R=(1-t*t/(2*K))**K
    assert R>=1-t*t/2
    assert R*R*(1+t*t/N)**N<=1
    damp+=1
# Exact finite-target one-mark factor and discrepancy via Bernoulli.
target=0
for N,M,t,L in product((10,100,1000),(1,2,5,10),(Q(0),Q(1,8),Q(1,2),Q(1)),(Q(1,3),Q(1),Q(2))):
    r=Q(N,M); a=L*t*t/N
    f=(1-a)**(M-1)
    assert 0<=1-f<=L*t*t/r
    target+=1
# Numerical diagnostic of same-mean binomial/coherent overlap and KL upper.
# Only k<=N needed for affinity; omitted Poisson mass is included implicitly.
num=0; maxratio=0.; maxkl=0.
for N,q in product((1,2,5,20,100,1000,10000),(1e-4,1e-3,.01,.05,.1,.25,.5)):
    k=np.arange(N+1); b=binom.logpmf(k,N,q); p=poisson.logpmf(k,N*q)
    affinitylog=logsumexp((b+p)/2)
    dist=math.sqrt(max(0.,-math.expm1(2*min(0.,affinitylog))))
    kl=float(np.dot(np.exp(b),b-p))
    bound=q/math.sqrt(1-q)
    assert dist<=bound+1e-9
    assert kl<=bound**2+1e-9
    maxratio=max(maxratio,dist/bound); maxkl=max(maxkl,kl/bound**2); num+=1
print(json.dumps({'status':'PASS','exact_complex_identity_cases':checks,'exact_damping_cases':damp,'exact_target_multiplier_cases':target,'numerical_binomial_overlap_cases':num,'max_trace_to_entropy_bound_ratio':maxratio,'max_kl_to_bound_ratio':maxkl,'completed_utc':datetime.now(timezone.utc).isoformat()},indent=2))
