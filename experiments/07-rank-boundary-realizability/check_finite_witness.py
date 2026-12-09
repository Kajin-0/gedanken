import numpy as np
from datetime import datetime, timezone
from scipy.stats import poisson
rng=np.random.default_rng(20261208)
# Sampling lemma: trigonometric Bernstein and a midpoint grid.
max_ratio=0.; min_node=1.; cases=0
for D in (1,2,3,4,8,16,32,64):
    M=4*(D+1)
    nodes=np.cos(np.pi*(np.arange(M)+.5)/M)
    dense=np.cos(np.linspace(0,np.pi,8193))
    min_node=min(min_node, M*np.min(abs(nodes)))
    assert M%2==0 and M*np.min(abs(nodes))>=1-1e-12
    cap=1/(1-np.pi*D/(2*M))
    for _ in range(24):
        c=rng.normal(size=(D+1,3))+1j*rng.normal(size=(D+1,3))
        y=np.polynomial.chebyshev.chebval(nodes,c)
        z=np.polynomial.chebyshev.chebval(dense,c)
        ratio=np.max(np.linalg.norm(z,axis=0))/np.max(np.linalg.norm(y,axis=0))
        assert ratio<=cap+1e-12
        max_ratio=max(max_ratio,ratio);cases+=1
print('sampled vector polynomial norming cases',cases,'max dense/grid ratio',max_ratio,'min M*min|node|',min_node)
# Finite axes and normalized pair sums determine a real-control matrix quadratic.
worst=0.;cases=0
for d in (2,3,5,8):
    for _ in range(24):
        m=3
        c=rng.normal(size=(d,d,m,m))+1j*rng.normal(size=(d,d,m,m))
        c=(c+c.swapaxes(0,1))/2
        c=(c+c.swapaxes(-1,-2).conj())/2
        def F(x):return np.einsum('i,j,ijab->ab',x,x,c)
        E=np.eye(d);rec=np.zeros_like(c)
        for i in range(d):rec[i,i]=F(E[i])
        for i in range(d):
            for j in range(i):rec[i,j]=rec[j,i]=F((E[i]+E[j])/np.sqrt(2))-(rec[i,i]+rec[j,j])/2
        err=np.linalg.norm(rec-c)/np.linalg.norm(c)
        assert err<1e-12;worst=max(worst,err);cases+=1
print('quadratic recovery cases',cases,'max relative coefficient error',worst)
# Explicit flat token variance; flag has number charge zero.
for W in (0,1,2,4,8,16,128,1024):
    n=np.arange(W+1,dtype=float)
    assert abs(4*np.mean((n-n.mean())**2)-W*(W+2)/3)<1e-8
print('flat token QFI identities 8 pass')
print('UTC',datetime.now(timezone.utc).isoformat(),'NumPy',np.__version__)
