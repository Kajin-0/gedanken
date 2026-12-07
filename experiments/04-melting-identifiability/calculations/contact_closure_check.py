import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from math import pi,sqrt,exp
p0=11.5712; rf=.9392; rs=1.0376; mu0=16.0758; R=.05
zmax=exp(mu0+R); pmax=p0+sqrt(2)*R

def q(t):
 u=(t-.5)/.25
 return exp(1-1/(1-u*u)) if abs(u)<1 else 0.
def h(t,x):return -np.expm1(-x*q(t))
def dh(t,x):
 u=(t-.5)/.25
 return x*exp(-x*q(t))*q(t)*(-8*u/(1-u*u)**2) if abs(u)<1 else 0.
def integ(f,points=()):return quad(f,0,1,points=sorted(set([.25,.5,.75,*[p for p in points if 0<p<1]])),epsabs=2e-13,epsrel=2e-12)[0]
def geom(e,x,k):
 b3=1+3*e*integ(lambda t:(1+e*t)**2*h(t,x)); b=b3**(1/3); t0=np.clip((b-1)/e,0,1)
 rr=lambda t:np.expm1(k*e*abs(t-t0))
 A=rr(0)+integ(lambda t:(1+e*t)**3*rr(t)*abs(dh(t,x)),[t0])
 C=e*integ(lambda t:(1+e*t)**2*abs(1-h(t,x)-float(t>=t0))*rr(t),[t0])
 F=3*C/(b3-A) if b3>A else np.inf
 return b3,A,F
print('zmax',zmax)
# analytic insertion modulus in three dimensions
for e in [1e-3,1e-7,1e-8,1e-9,1e-10,1e-11]:
 x=2;k=zmax*pi*(1+e)**2*(1+2*(-np.expm1(-x)))
 if k*e>100:
  print('unconditional',e,k,'not useful: k*e',k*e); continue
 b3,A,F=geom(e,x,k); delta=pmax*F;m=(rs-rf)/(2*b3); E=delta*(1+2*sqrt(2)/m);signal=p0*(b3-1)/b3
 print('unconditional',e,k,'A',A,'delta',delta,'marker/signal',E/signal,'gate',bool(2*delta<m*R and E<signal))
# exact comparator root along physical lambda path x=x0*p/p0; compare fixed x at baseline.
for e in [.01,.005,.001,.0001]:
 def b3(x):return 1+3*e*integ(lambda t:(1+e*t)**2*h(t,x))
 p=brentq(lambda p:p*b3(2*p/p0)-p0,p0/(1+e)**3,p0,xtol=1e-14)
 fixed=p0/b3(2)
 print('fixed physical lambda',e,p,fixed,'difference',p-fixed,'T increase %',100*(p0/p-1))
