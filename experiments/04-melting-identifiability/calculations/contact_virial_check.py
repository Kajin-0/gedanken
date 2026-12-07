import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from math import exp,log,pi,sqrt

def q(t):
    u=(t-.5)/.25
    return exp(1-1/(1-u*u)) if abs(u)<1 else 0.
def h(t,x):return -np.expm1(-x*q(t))
def dh(t,x):
    u=(t-.5)/.25
    return x*exp(-x*q(t))*q(t)*(-8*u/(1-u*u)**2) if abs(u)<1 else 0.
def integ(f,points=()):return quad(f,0,1,points=sorted(set([.25,.5,.75,*[p for p in points if 0<p<1]])),epsabs=2e-13,epsrel=2e-12)[0]
def bound(D,e,x,k):
    b=(1+D*e*integ(lambda t:(1+e*t)**(D-1)*h(t,x)))**(1/D); t0=(b-1)/e
    R=lambda t:np.expm1(k*e*abs(t-t0))
    A=R(0)+integ(lambda t:(1+e*t)**D*R(t)*abs(dh(t,x)),[t0])
    C=e*integ(lambda t:(1+e*t)**(D-1)*abs(1-h(t,x)-float(t>=t0))*R(t),[t0])
    den=b**D-A
    return b,A,C,D*C/den if den>0 else np.inf
print('1D p0,x,e,actual difference, bound,ratio')
ratios=[]
for p0 in [.5,2,10]:
 for x in [.5,2,5]:
  for e in [.01,.005,.0025,.00125]:
   b,A,C,F=bound(1,e,x,p0); z=p0*exp(p0)
   f=lambda p:log(z)-p-log(p)+np.log1p(-p*e*integ(lambda t:h(t,x)*exp(-p*e*t)))
   pc=brentq(f,p0/2,p0,xtol=1e-14); pb=brentq(lambda p:log(z)-b*p-log(p),p0/2,p0,xtol=1e-14)
   d=abs(pc-pb); val=F*p0; assert d<=val+1e-12; ratios.append(d/val); print(p0,x,e,d,val,d/val)
print('MAX',max(ratios))
p0=11.5712; rho_f=.9392;rho_s=1.0376;R=.05;zmax=exp(16.0758+R); pmax=p0+sqrt(2)*R
print('3D k,e,b,A,F,delta,marker_error,shift,ratio,old_delta')
for k in [5,10,20]:
 for e in [.01,.005,.001,.0001]:
  x=2;b,A,C,F=bound(3,e,x,k);m=(rho_s-rho_f)/(2*b**3);delta=F*pmax; marker=delta*(1+2*sqrt(2)/m);shift=p0*(1-b**-3)
  t0=(b-1)/e; JJ=4*pi*e**2*integ(lambda t:(1+e*t)**2*abs(t-t0)*abs(1-h(t,x)-float(t>=t0)),[t0]); L=4*pi*(1+e)**2*(1+2*(-np.expm1(-x)));old=.5*zmax*zmax*sqrt(2)*L*JJ
  print(k,e,b,A,F,delta,marker,shift,marker/shift,old)
