import sys
import numpy as np
import scipy
from scipy.stats import binom
from scipy.integrate import quad
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
# Exact binomial likelihoods, equal prior over integer n in [uM,vM].
# Compare to analytically predicted uniform-prior limit; not optimize.
s=.7;u=.88;v=.98
for r in (.02,.2):
    tau=1-r
    target=quad(lambda x:np.sqrt(-np.expm1(-4*tau*s*s*x**3)),u,v)[0]/(v-u)
    optimum=np.sqrt(-np.expm1(-4*tau*s*s))
    for M in (2000,8000,32000):
        lam=r*M; n=np.arange(int(np.ceil(u*M)),int(np.floor(v*M))+1); p=np.ones(len(n))/len(n)
        phase=np.exp(-1j*s*np.sqrt(lam)*n*(n-1)/M**2)
        lo=max(0,int(r*n[0]-12*np.sqrt(lam))); hi=min(M,int(r*n[-1]+12*np.sqrt(lam))+1)
        tv=0.;mass=0.;overlap=0j
        for start in range(lo,hi+1,128):
            k=np.arange(start,min(start+128,hi+1)); B=binom.pmf(k[:,None],n[None,:],r)
            A=B@p; C=B@(p*phase);tv+=np.sqrt(np.maximum(0,A*A-abs(C)**2)).sum();mass+=A.sum()
            overlap+=np.sum(C*np.exp(1j*s*np.sqrt(lam)*(k/lam)**2))
        assert abs(mass-1)<1e-8 and tv<=np.sqrt(max(0,1-abs(overlap)**2))+1e-8
        print(f'r={r:g} M={M} lambda={lam:g} uniform_TV={tv:.9f} uniform_limit={target:.9f} optimal_limit={optimum:.9f} omitted_mass={1-mass:.3g}')
    assert abs(tv-target)<.055
print('PASS: six finite-binomial high-count diagnostics')
