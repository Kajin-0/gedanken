import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from math import exp,log,pi,sqrt

def q(t):
    u=(t-.5)/.25
    return exp(1-1/(1-u*u)) if abs(u)<1 else 0.
def h(t,x):return -np.expm1(-x*q(t))
def integ(f):return quad(f,.25,.75,epsabs=1e-13,epsrel=1e-13)[0]
# Hard rods: activity z chosen from reference diameter-one pressure.
print('1D check: p0 x e p_collar-p_b absolute/e^2 bound ratio')
ratios=[]; scaled=[]
for p0 in [.5,2,10]:
 for x in [.5,2,5]:
  I=integ(lambda t:h(t,x)); z=p0*exp(p0)
  for e in [.01,.005,.0025,.00125]:
   b=1+e*I
   # log(z Omega), evaluate subtractive part with log1p for stability
   f=lambda p:log(z)-p-log(p)+np.log1p(-p*e*integ(lambda t:h(t,x)*exp(-p*e*t)))
   pc=brentq(f,p0/2,p0,xtol=1e-14)
   pb=brentq(lambda p:log(z)-b*p-log(p),p0/2,p0,xtol=1e-14)
   # D=1: BV norm 2*(1+2*hmax), density <=1; radial first moment J.
   J=2*e**2*quad(lambda t: abs(t-I)*abs((1-h(t,x))-float(t>=I)),0,1,points=sorted(set([.25,.75,I])),epsabs=1e-13)[0]
   bound=.5*z*z*2*(1+2*(-np.expm1(-x)))*J
   ratio=abs(pc-pb)/bound; ratios.append(ratio);scaled.append(abs(pc-pb)/e**2)
   print(f'{p0:g} {x:g} {e:g} {pc-pb:.12g} {abs(pc-pb)/e**2:.9g} {bound:.9g} {ratio:.9g}')
print('max ratio',max(ratios),'scaled extrema',min(scaled),max(scaled))
print('3D example x=2')
for e in [.01,.001,.0001]:
 x=2; I=integ(lambda t:h(t,x)); b=(1+3*e*integ(lambda t:(1+e*t)**2*h(t,x)))**(1/3); t0=(b-1)/e
 J=4*pi*e**2*quad(lambda t:(1+e*t)**2*abs(t-t0)*abs(1-h(t,x)-float(t>=t0)),0,1,points=sorted(set([.25,.75,t0])),epsabs=1e-13)[0]
 K=.5*sqrt(2)*4*pi*(1+e)**2*(1+2*(-np.expm1(-x)))*J
 print(e,b, b-1-e*I,J,K, 'pressure signal',11.5727*(1-b**-3),'bound z=1,10,100',K,K*100,K*10000)
