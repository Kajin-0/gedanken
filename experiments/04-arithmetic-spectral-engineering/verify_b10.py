"""B10 diagnostics of hard photon codes, passive scalar spectra and dark ladder.
No full-wave or nonlinear continuous-mode simulation is claimed.
"""
import math
import numpy as np
from scipy.special import xlogy
from scipy.integrate import quad
from scipy.stats import binom
from scipy.optimize import brentq

LN2=math.log(2)
def h2(p): return float((-xlogy(p,p)-xlogy(1-p,1-p))/LN2)
def bose(u):
    u=np.asarray(u,dtype=float)
    return (np.log1p(u)+xlogy(u,1+1/np.maximum(u,1e-300)))/LN2

def compressed_phase(n,eta):
    q=.5*(binom.pmf(1,n,eta)+binom.pmf(1,n-1,eta))
    c=.5*math.sqrt(n*eta)*(1-eta)**(n-1)
    small=max(0,2*(q*(1-q)-c*c)/(1+math.sqrt((1-2*q)**2+4*c*c)))
    return h2(q)-h2(small)

rat=[]
for n in (1,2,5,32,256,4096):
    for mu in (1e-8,1e-5,.001,.02,.1,.25):
        eta=mu/n
        chi=compressed_phase(n,eta)
        assert chi>0 and chi<=bose(mu)+1e-12
        rat.append(chi/bose(mu))
assert min(rat)>.04
print(f'PASS: {len(rat)} hard-support adjacent-Fock phase pairs; min compressed chi/g(mu)={min(rat):.9g}')

# Hard number code: closest binomial mean, exactly integrate decision tails.
for n,eta in ((8192,.5),(65536,.1),(100000,.5),(1000000,.01)):
    mu=n*eta; step=math.ceil(8*math.sqrt(n/eta)); ns=np.arange(0,n+1,step)
    means=ns*eta; edges=np.floor((means[:-1]+means[1:])/2).astype(int)
    lo=np.r_[-1,edges]; hi=np.r_[edges,n]
    err=1-(binom.cdf(hi,ns,eta)-binom.cdf(lo,ns,eta))
    assert err.max()<=1/16+1e-12
    pe=err.mean(); fano=(1-pe)*math.log2(len(ns))-h2(pe)
    assert fano>.05*bose(mu)
    print(f'number code n={n}, eta={eta:g}, levels={len(ns)}, max error={err.max():.6g}, Fano/g(mu)={fano/bose(mu):.6g}')

# Uniform scalar construction for arbitrary target number of modes k.
def resources(x,y,z):
    r=min(1,x/(1+z))*min(1,y/(1+z)); m=1+z+min(x,y)
    return r,m

def env(r,m,xy,k): return min(r,r*m/k,xy/k**2)
def design(x,y,z,k):
    x,y=sorted((x,y)); yp=min(y,max(x,1+z,k)); delta=(x+yp+z)/2
    # Exact root lies below pi*k, so this is rigorous lower.
    return x*yp/(delta**2+(math.pi*k)**2),delta,x*yp

rat=[]; cnt=0
for x in (1e-3,.1,1,10,1e3):
  for y in (1e-3,.1,1,10,1e3):
    for z in (0,.1,10,1e3):
      r,m=resources(x,y,z)
      for M in (1,10,1000,1000000):
        d0=m if M*r<=m else max(m,min(math.sqrt(M*r*m),(M*x*y)**(1/3)))
        for D in (1,4,100,10000,float('inf')):
          d=min(D,d0); k=max(1,math.floor(d)); e=env(r,m,x*y,k)
          eta,delta,prod=design(x,y,z,k)
          assert eta<=1+1e-12 and eta>=.01*e
          assert k<=D and k>=d/2
          # selected mode design scale compared with stated law
          target=d*bose(M*env(r,m,x*y,d)/d)
          lower=k*bose(M*eta/k)
          rat.append(lower/target);cnt+=1
          if M*r>m and D>=d0:
            assert .24<=M*env(r,m,x*y,d0)/d0<=4.1
assert min(rat)>.01
print(f'PASS: {cnt} scalar resource constructions including finite rank; min design entropy scale/target={min(rat):.9g}')

# Distinguish true regimes using exact finite-mode scalar Bose water fill (mean cap upper).
# This is not hard-code optimization; hard lower tested separately above.
for x,y,z,M,D in ((.2,.4,.1,1,128),(.2,200,0,1000,512),(.2,200,0,1000000,2048),(10,10,0,100000,1024),(2,20,2,100,4)):
    r,m=resources(x,y,z); d0=m if M*r<=m else max(m,min(math.sqrt(M*r*m),(M*x*y)**(1/3)))
    d=min(D,d0); k=max(1,int(d)); _,delta,prod=design(x,y,z,k)
    # use exact Robin roots, bounded by midpoint and integer multiples pi
    j=np.arange(1,D+1); lo=(j-.5)*np.pi
    theta=np.array([brentq(lambda t:t*np.cos(t)+delta*np.sin(t),a,a+np.pi/2) for a in lo]) if delta else lo
    eta=prod/(delta**2+theta**2)
    def occ(loglam):
        q=np.exp(loglam)/eta; res=np.zeros_like(q); good=q<700;res[good]=1/np.expm1(q[good]);return res
    lam=brentq(lambda l: np.sum(occ(l)/eta)/M-1,-70,30)
    v=occ(lam); chi=float(np.sum(bose(v)))
    scale=float(d*bose(M*env(r,m,x*y,d)/d))
    assert abs(np.sum(v/eta)/M-1)<1e-8
    assert .01<chi/scale<5
    print(f'scalar mean-cap upper: x={x:g},y={y:g},M={M},D={D},d={d:.6g},chi/scale={chi/scale:.6g}')

# Explicit no-output branch of a dark single-excitation ladder; rectangle pulses.
# p is exact probability of final |1>, source vacuum, receiver one photon in last interval.
ks,a,b=1.,2.,3.
def branch_probability(T):
    A1=math.sqrt(ks/T)*quad(lambda s:math.exp(-ks*(T-s)/2),0,T,epsabs=1e-14)[0]
    A2=math.sqrt(a/T)*A1*quad(lambda s:math.exp(-(a+b)*(T-s)/2-ks*s/2),0,T,epsabs=1e-14)[0]
    p=A2*A2*b*quad(lambda s:math.exp(-(a+b)*s-ks*(T-s)),0,T,epsabs=1e-14)[0]
    return p
T=np.array([.01,.005,.0025,.00125]); p=np.array([branch_probability(t) for t in T])
slope=np.polyfit(np.log(T),np.log(p),1)[0]
assert np.all(p>0) and abs(slope-3)<.05 and abs(p[-1]/(ks*a*b*T[-1]**3)-1)<.02
print(f'PASS: dark ladder two-photon branch probability positive; short-time exponent={slope:.9g}; smallest-window coefficient/limit={p[-1]/(ks*a*b*T[-1]**3):.9g}')
print('PASS: all B10 diagnostics')
