import sys
import numpy as np
import scipy
from scipy.integrate import quad
from math import pi, sin, cos, exp, sqrt
T=pi/2; gamma=.2; d=.3; kappa=2*d
# Quintic cutoff chi: equals zero at x=0, one at x=1, C2 matching.
def chi(x):
    if x<=0: return 0.,0.,0.
    if x>=1: return 1.,0.,0.
    return x**3*(10-15*x+6*x*x),30*x*x*(1-x)**2,60*x*(1-x)*(1-2*x)
def F(t,a): return sin(t)*chi((T-t)/a)[0]
def p(t,a):
    _,c1,c2=chi((T-t)/a)
    return -2*cos(t)*c1/a+sin(t)*c2/a**2
def B(t): return quad(lambda s:sin(s)**2*cos(t-s)**2,0,t,epsabs=1e-13)[0]
def P(t): return quad(lambda s:2*exp(-gamma*(t-s)-2*d*s)*cos(s)*sin(s),0,t,epsabs=1e-13)[0]
w=2*quad(lambda t:cos(t)*P(t)*sin(t),0,T)[0]
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('g=1 gamma',gamma,'d',d,'T',T,'w_star',format(w,'.12g'))
# Algebraic rank-two equality checked on deterministic grid.
t=np.linspace(0,T,129); x=t[:,None]; y=t[None,:]
K=2*np.sin(x)*np.sin(y)*np.cos(x-y)
f1=np.sin(2*t); fs=2*np.sin(t)**2
err=np.max(np.abs(K-.5*(np.outer(f1,f1)+np.outer(fs,fs))))
print('rank-two identity max error',format(err,'.6g')); assert err<1e-14 and w>0
for a in [.25,.125,.0625,.03125,.015625]:
    lo=T-a
    norm=sqrt(quad(lambda t:p(t,a)**2*exp(2*d*t)/kappa,lo,T,epsabs=1e-8)[0])
    kerr=sqrt(8*quad(lambda t:B(t)*(F(t,a)-sin(t))**2,lo,T)[0])
    ferr=sqrt(quad(lambda t:(2*sin(t)*(F(t,a)-sin(t)))**2,lo,T)[0])
    wa=2*(quad(lambda t:cos(t)*P(t)*sin(t),0,lo)[0]+quad(lambda t:cos(t)*P(t)*F(t,a),lo,T)[0])
    rec=max(abs(quad(lambda t:p(t,a)*sin(t-s),max(s,lo),T,epsabs=1e-11)[0]-F(s,a)) for s in np.linspace(0,T,17))
    print('a',a,'norm*a^1.5',format(norm*a**1.5,'.9g'),'Kerr/sqrt(a)',format(kerr/sqrt(a),'.9g'),'ferr/sqrt(a)',format(ferr/sqrt(a),'.9g'),'w_a',format(wa,'.9g'),'reconstruction error',format(rec,'.6g'))
    assert rec<1e-9 and norm*a**1.5<20 and kerr/sqrt(a)<5 and ferr/sqrt(a)<2 and wa>0
# Representative strict exponent inequalities; these are algebraic, not a channel simulation.
b=.3; pexp=.695; alpha=.02
signal=1.5*pexp-1-1.5*alpha
noise_ratio=1-b-pexp-alpha/2
phase_ratio=1-b-pexp+1.5*alpha-(pexp-b)/2
print('example b,p,alpha',b,pexp,alpha,'signal exponent',format(signal,'.9g'),'residual/signal exponent',format(noise_ratio,'.9g'),'phase shot/signal exponent',format(phase_ratio,'.9g'))
assert signal>0 and noise_ratio<0 and phase_ratio<0
print('PASS: rank identity, five cutoff designs, exponent inequalities')
