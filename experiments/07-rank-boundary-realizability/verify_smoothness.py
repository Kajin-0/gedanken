"""Finite numerical checks of regularity tradeoff and product tangent bound.
Not a channel optimization or a proof of the universal lower bound.
"""
import math, platform
import numpy as np
from scipy.optimize import brentq
import scipy
rng=np.random.default_rng(20261208)
delta=.1; lam=2+3*delta; radius=.25

def F(u):
    x,y,z=u; r2=u@u
    a=np.diag([x*x+z*z,y*y+x*x,z*z+y*y])- (np.outer(u,u)-np.diag(u*u))
    return a+delta*r2*np.eye(3)

def sqrtF(u):
    w,v=np.linalg.eigh(F(u)); return (v*np.sqrt(np.maximum(w,0)))@v.T

def Liso(u):
    return np.sqrt(lam/3)*np.kron(np.eye(3),u.reshape(1,3))

def theta(s):
    z=np.clip(s-1,0,1); return math.pi/2*(10*z**3-15*z**4+6*z**5)

def amp(u,h):
    r=np.linalg.norm(u); a=theta(r/h)
    return np.concatenate((math.cos(a)*Liso(u),math.sin(a)*sqrtF(u)),axis=1)

def psi(u,h):
    return np.r_[math.sqrt(1-lam*(u@u)),amp(u,h).ravel()]

def error(u,h):
    a=amp(u,h); return .5*np.abs(np.linalg.eigvalsh(a@a.T-F(u))).sum()

gap=brentq(lambda e:delta+5*e-1+2*math.sqrt((delta+e)*(1+delta+e)),0,1)
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__)
print('nine-direction gap',format(gap,'.12g'))
print('cutoff h | max sampled error/h^2 | h*max sampled directional second derivative')
for h in (.03,.015,.0075,.00375):
    em=0.; hm=0.
    # Identical dimensionless points at each scale; independent direction checks.
    gen=np.random.default_rng(12345)
    for _ in range(240):
        u=gen.normal(size=3); u*=h*gen.uniform(0,3)/np.linalg.norm(u)
        v=gen.normal(size=3); v/=np.linalg.norm(v)
        d=h*1e-3
        err=error(u,h); em=max(em,err/h**2)
        a=amp(u,h); assert abs(np.trace(a@a.T)-lam*(u@u))<1e-12
        assert err<=4*lam*h*h+1e-12
        b=(psi(u+d*v,h)-2*psi(u,h)+psi(u-d*v,h))/d**2
        hm=max(hm,h*np.linalg.norm(b))
    assert np.linalg.norm(psi(np.zeros(3),h)-np.r_[1.,np.zeros(36)])<1e-14
    print(format(h,'.6g'),format(em,'.9g'),format(hm,'.9g'))
# Exact overlap formula for normalized product of psi0 + a/sqrt(N) tangent.
# Squared residual to vacuum plus linear collective tangent = (f-1)^2*(1+a^2)+P(k>=2).
# Use direct binomial survival for numerical stability.
from scipy.stats import binom
worst=0.; count=0
for N in (1,2,3,10,100,10000,1000000):
    for a in np.geomspace(1e-4,1,101):
        f=math.exp(-.5*N*math.log1p(a*a/N)); p=a*a/(N+a*a)
        tail=binom.sf(1,N,p)
        res=math.sqrt((f-1)**2*(1+a*a)+tail)
        assert res<=2*a*a*(1+1e-8)
        worst=max(worst,res/(a*a)); count+=1
print('product tangent checks',count,'max remainder/a^2',format(worst,'.9g'))
# Conservative constants for quantitative lower bound; confirm contradiction margin.
M=math.sqrt(lam)+1; zeta=min(.25,gap/(16*(M+1)))
bound=zeta*zeta+(2*math.sqrt(lam+zeta*zeta)+2*zeta)*2*zeta
assert bound+gap/4<gap
print('zeta',format(zeta,'.9g'),'upper gap incl. Poisson correction',format(bound+gap/4,'.9g'))
print('PASS')
