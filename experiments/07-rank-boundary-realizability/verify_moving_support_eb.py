"""Component tests for moving-support EB obstruction and split synthesis.
Not channel optimization or a numerical proof of asymptotics.
"""
import math, platform
from datetime import datetime, timezone
import numpy as np
from numpy.linalg import norm, eigh, eigvalsh
from itertools import product
rng=np.random.default_rng(20261208)

def trnorm(x): return np.abs(eigvalsh((x+x.conj().T)/2)).sum()
def vec(n):
    x=rng.normal(size=n)+1j*rng.normal(size=n)
    return x/norm(x)
def density(n):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    x=a@a.conj().T
    return x/np.trace(x).real

def projector(v): return np.outer(v,v.conj())
# Two-setting lemma: arbitrary classical laws (not necessarily quantum-realizable),
# arbitrary subnormalized prepared positive blocks, and explicit valid targets.
# All failure/nonmark weight is represented by the vacuum scalar.
max_violation=-1.; max_bound=0.; count=0
for _ in range(1500):
    n=int(rng.integers(2,16)); p=rng.dirichlet(np.ones(n))
    q=(1-rng.random())*p # overwritten below with normalized mixture
    mix=rng.uniform(0,.2); q=(1-mix)*p+mix*rng.dirichlet(np.ones(n))
    a=vec(2); b=vec(2); gamma=1-abs(np.vdot(a,b)); P0=projector(a); P1=projector(b)
    masses=rng.uniform(.05,.98,size=n); X=np.array([w*density(2) for w in masses])
    s0=np.einsum('i,ijk->jk',p,X); s1=np.einsum('i,ijk->jk',q,X)
    b0,b1=rng.uniform(.1,.9,size=2); B0=b0*P0; B1=b1*P1
    eps=max((trnorm(s0-B0)+abs(np.trace(s0-B0)))/2,(trnorm(s1-B1)+abs(np.trace(s1-B1)))/2)
    D=np.abs(p-q).sum()/2; beta=min(b0,b1); lb=gamma*max(beta-D,0)/(2+gamma)
    wrong=(np.trace((np.eye(2)-P0)@s0)+np.trace((np.eye(2)-P1)@s1)).real
    common=np.dot(np.minimum(p,q),masses)
    assert wrong>=gamma*common-1e-12
    assert common>=beta-eps-D-1e-12
    assert eps>=lb-1e-12
    max_violation=max(max_violation,lb-eps);max_bound=max(max_bound,lb);count+=1
print('random two-setting subchannel cases',count,'maximum bound minus actual error',max_violation,'largest lower bound',max_bound)
# Verify spectral identity (kernel projector sum in 2D) with complex directions.
max_res=0.
for _ in range(500):
    a,b=vec(2),vec(2); expected=1-abs(np.vdot(a,b)); actual=eigvalsh(projector(a)+projector(b))[0]
    max_res=max(max_res,abs(expected-actual));assert abs(expected-actual)<1e-12
print('kernel projector sum spectral checks',500,'max residual',max_res)
# Normalized pure finite-iid source product overlap bound; stable using exact
# wedge identity for small separation, so no catastrophic overlap subtraction.
count=0; max_ratio=0.
for M in (1,4,16,1024):
    for N in (M,4*M,100*M,1000000*M):
        for _ in range(32):
            u=rng.normal(size=3); u=u/max(1.,norm(u)); v=u+rng.normal(size=3)*10**rng.uniform(-5,-.1)
            x=u/math.sqrt(M); y=v/math.sqrt(M)
            # 1-|<psi(x),psi(y)>|^2 = (||x-y||^2 + ||x wedge y||^2)/((1+||x||^2)(1+||y||^2)).
            wedge=norm(np.cross(x,y))**2
            single=(norm(x-y)**2+wedge)/((1+norm(x)**2)*(1+norm(y)**2))
            dist=math.sqrt(-math.expm1(N*math.log1p(-single)))
            bound=math.sqrt(N/M)*norm(u-v)
            assert dist<=bound*(1+1e-12);max_ratio=max(max_ratio,dist/bound);count+=1
print('normalized linear finite iid distance checks',count,'maximum distance/bound',max_ratio)
# Angular-positive Choi F_delta and a moving-rank non-SOS target. Check moving
# support both before and after a fixed nonunitary, nonorthogonal mixing.
def choi(u):
    x,y,z=u
    return np.array([[x*x+z*z,-x*y,-x*z],[-x*y,y*y+x*x,-y*z],[-x*z,-y*z,z*z+y*y]])+.1*np.dot(u,u)*np.eye(3)
def F(u):
    out=np.zeros((6,6));out[:3,:3]=choi(u);out[3:,3:]=np.outer(u,u);return out
T=np.eye(6);T[:3,3:]=np.array([[.3,-.2,.1],[.1,.2,.4],[-.3,.1,.2]]);T[3:,:3]=np.array([[.1,.2,-.1],[.2,-.1,.1],[.1,0,.2]])
assert abs(np.linalg.det(T))>.1
for _ in range(100):
    u=rng.normal(size=3);u/=norm(u)
    for L in (np.eye(6),T):
        vals=eigvalsh(L@F(u)@L.T);assert vals[0]>=-1e-12 and vals[1]>=-1e-12 and vals[2]>1e-3
print('rank-four target PSD/rank checks',200)
# Explicit rotating nullvector q(t)=T^{-T}(0,-sin(t),cos(t),0), normalized.
# At t=0, W_h compression has positive weight and exactly one kernel at both settings.
a=.7; invT=np.linalg.inv(T).T; count=0; min_mass=1.; min_motion=1.
for L in (np.eye(6),T):
    invT=np.linalg.inv(L).T
    for h in (1e-1,1e-2,1e-3,1e-4,1e-5,1e-6):
        u0=a*np.array([1.,0.,0.]); u1=a*np.array([math.cos(h),math.sin(h),0.])
        q0=invT@np.array([0.,0.,0.,0.,1.,0.]);q0/=norm(q0)
        q1=invT@np.array([0.,0.,0.,-math.sin(h),math.cos(h),0.]);q1/=norm(q1)
        v=q1-q0*np.dot(q0,q1);s=norm(v);v/=s;W=np.column_stack([q0,v]); gamma=s*s/(1+abs(np.dot(q0,q1)))
        b=[]
        for u,q in ((u0,q0),(u1,q1)):
            X=L@F(u)@L.T;A=np.exp(-np.trace(X))*X
            assert norm(X@q)<1e-12
            C=W.T@A@W; vals=eigvalsh(C);assert abs(vals[0])<1e-12 and vals[1]>0
            b.append(vals[1]);count+=1
        min_mass=min(min_mass,*b);min_motion=min(min_motion,gamma/(h*h))
print('rotating-kernel compression checks',count,'minimum mass',min_mass,'minimum gamma/angle^2',min_motion)
# Poisson superposition algebra: for arbitrary noncommuting PSD intensities,
# sum over ordered words equals (H+G)^tensor k. This is the unnormalized
# operator identity behind the deterministic interleaving channel.
def kronall(xs):
    out=np.ones((1,1),dtype=complex)
    for x in xs:out=np.kron(out,x)
    return out
count=0;max_res=0.
for _ in range(30):
    H=.3*density(2);G=.8*density(2)
    for k in range(1,5):
        merged=sum((kronall(word) for word in product((H,G),repeat=k)))
        expected=kronall([H+G]*k);res=norm(merged-expected)
        assert res<1e-12;max_res=max(max_res,res);count+=1
print('noncommuting ordered Poisson superposition checks',count,'max residual',max_res)
# Explicit lower-bound coefficient from two settings at fixed norm.
# b=e^-a^2 a^2 after extracting the pure marked register, theta=b/(2a sqrt(r)).
for r in (1.,10.,1e2,1e4,1e8,1e16):
    a=.7; b=a*a*math.exp(-a*a); theta=b/(2*a*math.sqrt(r))
    gamma=2*math.sin(theta/2)**2
    D=math.sqrt(-math.expm1(-4*r*a*a*math.sin(theta/2)**2))
    assert D<=b/2*(1+1e-12)
    exact=gamma*(b-D)/(2+gamma)
    analytic=b**3/(96*a*a*r)
    assert exact>=analytic*(1-1e-12)
    print('ratio',format(r,'.1e'),'r times EB witness',format(r*exact,'.9g'),'r times certified simple bound',format(r*analytic,'.9g'))
print('Python',platform.python_version(),'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
