"""Finite-prefix diagnostics: chiral hopping precision and boundary detuning.
No simulation of an infinite disordered chain or proof of asymptotic limits.
"""
import math, random, platform
import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import ndtr

rng=np.random.default_rng(20261208)
p=.75; q2=.25; alpha=p*q2

def pairs(L,eo,ee):
    k=np.arange(L,dtype=float)
    return (2*k+4)/(2*k+3)*np.exp(2*eo), (2*k+2)/(2*k+3)*np.exp(2*ee)

def yg(a,b,eta):
    y=2/(eta+math.hypot(eta,2))
    for ai,bi in zip(a[::-1],b[::-1]): y=(eta+bi*y)/(ai+eta*eta+eta*bi*y)
    return y

def bounds(a,b,eta):
    R=np.r_[1.,np.cumprod(b/a)]; L=len(a)
    yf=2/(eta+math.hypot(eta,2))
    c=R[:-1]/a
    H=c.sum(); V=R[-1]*yf+eta*H
    tail=np.r_[np.cumsum(c[::-1])[::-1],0.]
    D=eta*eta*np.sum(1/a)+eta*np.sum((R[-1]*yf+eta*tail[1:])/R[:-1])
    return R,V,D,H

def resolvent(m,a,b,z,h=0.):
    # z upper half-plane or central real axis, exact free lead
    g=(z-np.sqrt(z-2+0j)*np.sqrt(z+2+0j))/2
    for ai,bi in zip(a[::-1],b[::-1]):
        g=1/(z-bi*g); g=1/(z-ai*g)
    g=1/(z-q2*g)
    for _ in range(m): g=1/(z-g); g=1/(z-q2*g)
    return g/(1-h*g)

def window(m,a,b,eta):
    B=eta/(eta+q2*yg(a,b,eta))
    for _ in range(m): B=(B+eta**2)/(q2+B+eta**2)
    return B

print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__)
worst=0.
for j in range(200):
    L=int(rng.integers(1,180)); eo=rng.uniform(-.15,.15,L); ee=rng.uniform(-.15,.15,L)
    a,b=pairs(L,eo,ee); eta=10**rng.uniform(-8,-.1)
    R,V,D,H=bounds(a,b,eta); y=yg(a,b,eta)
    assert math.log(y/V)>=-D-1e-10 and y<=V*(1+1e-10)
    product=np.prod(b/a); expect=math.exp(2*np.sum(ee-eo))/(L+1)
    worst=max(worst,abs(product/expect-1)); assert abs(product/expect-1)<1e-12
print('200 exact-product floating checks and 200 envelope pairs; max product relative error',format(worst,'.6g'))
# deterministic systematic, pair common, and weak independent errors; scaled Cauchy windows
for kind in ('systematic','common','iid'):
    print(kind)
    for m in (4,6,8,10):
        L=2**m
        if kind=='systematic': eo=np.full(L,-.25/L); ee=-eo
        elif kind=='common': eo=rng.uniform(-.25,.25,L); ee=eo.copy()
        else: eo=.3/np.sqrt(L)*rng.choice([-1.,1.],L); ee=.3/np.sqrt(L)*rng.choice([-1.,1.],L)
        a,b=pairs(L,eo,ee); R=np.prod(b/a); w=4.**(-m)*R
        errors=[]
        for x in (.2,1.,5.): errors.append(abs(window(m,a,b,x*w)-p*x/(x+alpha)))
        print(m,L,'S_L',format(math.log(R*(L+1)),'.7g'),'max window error',format(max(errors),'.7g'))
        if m==10: assert max(errors)<2e-5
# boundary rank-one perturbation: independent real density integration in scaled units
print('detuned Cauchy window: scaled interval [-1,1]')
for m in (4,6,8,10):
    L=2**m; a,b=pairs(L,np.zeros(L),np.zeros(L)); w=4.**(-m)/(L+1)
    for t in (-2.,0.,3.):
        f=lambda s: -w*resolvent(m,a,b,complex(w*s),t*w).imag/math.pi
        actual=quad(f,-1,1,epsabs=1e-10,epsrel=1e-9)[0]
        target=p/math.pi*(math.atan((1-p*t)/alpha)-math.atan((-1-p*t)/alpha))
        err=abs(actual-target)
        print(m,t,format(actual,'.10g'),format(err,'.7g'))
        if m==10: assert err<3e-5
# Sample the exact terminal sum using binomial sufficient statistic, not random-chain propagation.
# S_L=2 sigma*(sum even minus sum odd) = 4 sigma*(B(2L,1/2)-L).
L=10000; sigma=.3/math.sqrt(L); samples=100000
z=4*sigma*(rng.binomial(2*L,.5,samples)-L)
expect_sd=math.sqrt(8)*.3
assert abs(z.mean())<.015 and abs(z.std()-expect_sd)<.015
print('terminal log-product CLT diagnostic samples',samples,'mean',format(z.mean(),'.6g'),'sd',format(z.std(),'.6g'),'target',format(expect_sd,'.6g'))
print('PASS')
