"""Diagnostic of abstract bosonic resource bounds; not a Maxwell or quantum-device simulation."""
import numpy as np
from scipy.optimize import brentq
from scipy.special import zeta
from scipy.integrate import quad
import math

def g(x):
    x=np.asarray(x,dtype=float)
    return np.log1p(x)+np.where(x>0,x*np.log1p(1/np.maximum(x,1e-300)),0.)

# Explicit feasible allocations and vacuum entropy dual; all nats here.
ratios=[]
for xi in (1e-6,.01,1.,100.,1e6):
  for delta in (0.,.3,10.,100.):
    for eta in (1e-7,.02,2.,1e9):
      r=min(eta,xi/(1+delta**2),xi**(1/3)); m=(xi/r)**.5
      # Analytic estimate of the lower using floor(m) equal-occupation modes,
      # avoid allocating huge arrays; upper cost uses theta_n<=pi*n.
      k=max(1,math.floor(m)); x=r/( (2+math.pi**2)*k )
      cost=k*x*(delta**2+math.pi**2*k*k)
      assert cost<=xi*(1+1e-12) and k*x<=eta
      low=k*g(x); scale=r*np.log1p(m/r)
      ratios.append(float(low/scale))
      assert low>=.03*scale
      # Integral upper of Gibbs sum for vacuum; decreasing summand, n>=1.
      lam=1/m**2
      if r==xi**(1/3):
        upper=lam*xi+math.sqrt(math.pi)*zeta(1.5)/(2*math.sqrt(lam))
      else:
        mu=np.log1p(m/r)
        upper=mu*r+lam*xi+math.sqrt(math.pi)/(2*math.sqrt(lam))/np.expm1(mu)
      assert low<=upper*(1+1e-12) and upper<=6*scale
      for b in (0.,1e-6,.01,1.):
        # Thermal lower bound using derivative at endpoint, avoids cancellation.
        low_t=k*x*np.log1p(1/(b+x))
        scale_t=r*np.log1p(1/(b+r/m))
        assert low_t>=.03*scale_t
print(f'PASS: 80 vacuum resource cases and 320 thermal lower diagnostics; minimum vacuum lower/scale={min(ratios):.8g}')
# Exact scalar vacuum optimization, no photon cap, zero damping.
# cost theta^2; Bose allocation. Compare asymptotic constant from integral.
c=3*(math.sqrt(math.pi)*zeta(1.5)/(4*math.pi))**(2/3)/math.log(2)
for xi in (1e-6,1e-3,1.,1e3,1e6):
    n=np.arange(1,max(2000,int(100*xi**(1/3)))+1); w=(np.pi*(n-.5))**2
    def occ(lam):
        z=lam*w; out=np.zeros_like(z); good=z<700; out[good]=1/np.expm1(z[good]); return out
    def cost(loglam): return np.dot(w,occ(np.exp(loglam)))/xi-1
    lam=np.exp(brentq(cost,-50,20,xtol=1e-13)); q=occ(lam)
    cap=np.sum(g(q))/np.log(2)
    assert abs(np.dot(w,q)/xi-1)<1e-9
    print(f'xi={xi:g} chi={cap:.12g} chi/xi^(1/3)={cap/xi**(1/3):.9g} asymptote={c:.9g}')
    if xi==1e6: assert abs(cap/xi**(1/3)/c-1)<.03
# Continuous inverse-square envelope: exact Gibbs integral in units K^2 P=1.
a=math.sqrt(math.pi)*zeta(1.5)/4; lam=a**(2/3)
q=quad(lambda t: t*t/np.expm1(lam*t*t) if lam*t*t<700 else 0.,0,np.inf,epsabs=1e-10)[0]
chi=quad(lambda t: -np.log(-np.expm1(-lam*t*t)) if t>0 else 0.,0,np.inf,epsabs=1e-10)[0]+lam*q
assert abs(q-1)<1e-8 and abs(chi-3*a**(2/3))<1e-8
print(f'PASS: 5 scalar Bose water-fills and continuum integral; continuum coefficient={chi/math.log(2):.12g}')
