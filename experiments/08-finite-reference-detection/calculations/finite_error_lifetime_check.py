import numpy as np
from fractions import Fraction as F
from datetime import datetime, timezone
from math import comb, pi, cos, sqrt, ceil, log
print('start_utc',datetime.now(timezone.utc).isoformat())
# Exact rational translation of positive adjacent coherences, probabilities
# and diagonal energy moments; unnormalized rational amplitude states.
from random import Random
rng=Random(20261208)
for _ in range(150):
    L=rng.randint(2,10); N=rng.randint(1,35)
    a=[rng.randint(1,9) for i in range(L)]; Z=sum(x*x for x in a)
    q=[F(x*x,Z) for x in a]; f=[F(a[i]*a[i+1],Z) for i in range(L-1)]
    c=sum(f); mu=sum(i*x for i,x in enumerate(q)); var=sum((i-mu)**2*x for i,x in enumerate(q))
    for n in range(1,N+1):
        q=[(x+y)/2 for x,y in zip(q+[F(0)],[F(0)]+q)]
        f=[(x+y)/2 for x,y in zip(f+[F(0)],[F(0)]+f)]
        assert sum(q)==1 and sum(f)==c
        m=sum(i*x for i,x in enumerate(q)); v=sum((i-m)**2*x for i,x in enumerate(q))
        assert m==mu+F(n,2) and v==var+F(n,4)
print('150 exact rational growing-ladder trajectories PASS')
# QFI energy variance, homogeneous convention QFI/4.
def I(rho):
    lam,U=np.linalg.eigh(rho);lam=np.maximum(lam,0.);H=U.conj().T@(np.arange(len(lam))[:,None]*U)
    sm=lam[:,None]+lam[None,:];diff=lam[:,None]-lam[None,:]
    return float(np.sum(np.divide(diff**2,sm,out=np.zeros_like(sm),where=sm>1e-14)*abs(H)**2)/2)
max_increase=0.;min_gap=1e99;num=0
for L in [2,3,5,10,20]:
    a=np.sqrt(2/(L+1))*np.sin(pi*(np.arange(L)+1)/(L+1));rho=np.outer(a,a);c=cos(pi/(L+1));low=c*c/(4*(1-c*c));prev=I(rho)
    initial=prev
    for n in range(1,81):
        rho=(np.pad(rho,((0,1),(0,1)))+np.pad(rho,((1,0),(1,0))))/2
        assert abs(np.trace(rho)-1)<1e-12
        assert abs(np.trace(rho,offset=1)-c)<1e-12
        i=I(rho); max_increase=max(max_increase,i-prev);min_gap=min(min_gap,i-low);num+=1
        assert i<=prev+1e-10 and i>=low-1e-10
        prev=i
    print('L=%d eps=%.9g I0=%.9g I80=%.9g QFI_lower=%.9g'%(L,(1-c)/2,initial,prev,low))
print('%d floating QFI diffusion checks PASS; max positive increase %.3g; min lower slack %.3g'%(num,max_increase,min_gap))
# Finite ladder: positive bond mass, alternating up/down, killed at boundaries.
# Exact rational transitions and exact centered path tail via DP (not the analytic bound).
for N in [10,30,80,160]:
    for P in [1,3,5,10]:
        L=5;D=L+2*P; f=[F(0)]*(D-1)
        for j in range(P,P+L-1): f[j]=F(1,L)
        mass=sum(f); prev=mass
        for t in range(1,N+1):
            f=[(x+y)/2 for x,y in zip(f,([F(0)]+f[:-1]) if t%2 else (f[1:]+[F(0)]))]
            assert sum(f)<=prev;prev=sum(f)
        # For any bond, survival if centered walk stays strictly inside +/- P.
        # union bound maximal Hoeffding: 2 exp(-2 P^2/N).
        import math
        loss=1-float(sum(f)/mass);bound=min(1,2*math.exp(-2*P*P/N))
        assert loss<=bound+1e-12
print('16 exact rational fixed-ladder bond-diffusion trajectories PASS (floating tail-bound comparison)')
# Explicit detector matrix on growing ladders: random positive density matrices.
for d in range(2,11):
    X=np.random.default_rng(d).normal(size=(d,d))+1j*np.random.default_rng(d+100).normal(size=(d,d));r=X@X.conj().T;r/=np.trace(r)
    J=np.eye(d+1,d);S=np.eye(d+1,d,k=-1)
    Ks=[np.hstack([J,s*S])/sqrt(2) for s in [1,-1]]
    assert np.linalg.norm(sum(K.conj().T@K for K in Ks)-np.eye(2*d))<1e-12
    H=np.r_[np.arange(d),1+np.arange(d)]
    for K in Ks: assert np.linalg.norm(np.arange(d+1)[:,None]*K-K*H[None,:])<1e-12
    a,b=[K@np.kron(np.eye(2)/2,r)@K.conj().T for K in Ks]
    assert np.linalg.norm(a-b)<1e-12 and abs(np.trace(a)-.5)<1e-12
    sig=Ks[0]@np.kron(np.ones((2,2))/2,r)@Ks[0].conj().T
    assert abs(np.trace(sig)-(1+np.trace(r,offset=1).real)/2)<1e-12
print('9 explicit matrix completeness, energy covariance, null-history and signal checks PASS')
print('end_utc',datetime.now(timezone.utc).isoformat())
