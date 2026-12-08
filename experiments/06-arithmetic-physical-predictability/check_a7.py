"""Finite Jacobi and Fourier diagnostics for A7. Not a proof of atomlessness."""
import itertools, hashlib, sys, datetime
import numpy as np
from scipy.linalg import eigh_tridiagonal
import scipy
rng=np.random.default_rng(20261208)
counts=dict(pair_flip=0,distinct=0,collision=0,window=0,spectral_flow=0,phase_volume=0)
for m in range(2,8):
    for _ in range(5):
        a=rng.uniform(4,5,m); h=rng.uniform(1,3,m); j=rng.uniform(1,1.25,m-1)
        p=rng.uniform(.2,.8,m); ev=[]; wt=[]; ps=[]; sectors=[]
        for y in itertools.product([0,1],repeat=m):
            y=np.array(y); x=a+h*y; prob=np.prod(np.where(y,p,1-p))
            lam,u=eigh_tridiagonal(x,j); ev.extend(lam); wt.extend(prob*u[0]**2); ps.append(prob); sectors.append((lam,u,x))
            # Increasing two neighboring potentials strictly increases every ordered eigenvalue.
            i=int(rng.integers(0,m-1)); x2=x.copy(); x2[i:i+2]+=.2
            lam2=eigh_tridiagonal(x2,j,eigvals_only=True)
            assert np.min(lam2-lam)>0; counts['pair_flip']+=1
        E=np.array(ev); W=np.array(wt); assert np.min(np.diff(np.sort(E)))>0; counts['distinct']+=1
        assert W@W<=np.dot(ps,ps)+1e-13; counts['collision']+=1
        diff=E[:,None]-E[None,:]; ww=W[:,None]*W[None,:]
        for _ in range(4):
            T=rng.uniform(1,100); s=rng.uniform(0,1e4); eps=.03
            exact=np.sum(ww*np.exp(-2j*np.pi*(s+T/2)*diff)*np.sinc(T*diff)).real
            concentration=max(np.sum(W[abs(E-x)<=eps]) for x in E) # bound below uses pair average directly
            pair=np.sum(ww*(abs(diff)<=eps)); assert exact<=pair+1/(np.pi*T*eps)+1e-12
            counts['window']+=1
        # spectral flow identity: integral of endpoint spectral density over detuning is sum of eigenvalue swept lengths
        lam0=eigh_tridiagonal(a,j,eigvals_only=True); a1=a.copy(); a1[0]+=.6; lam1=eigh_tridiagonal(a1,j,eigvals_only=True)
        assert np.all(lam1>lam0) and abs(np.sum(lam1-lam0)-.6)<1e-11
        assert np.all(lam1[:-1]<lam0[1:]); counts['spectral_flow']+=1
for _ in range(1000):
    lo=rng.uniform(-10,10); B=rng.uniform(.05,10); t=rng.uniform(.01,100); r=rng.uniform(.0001,.49)
    k=np.arange(np.floor(t*lo)-2,np.ceil(t*(lo+B))+3)
    length=np.maximum(0,np.minimum(lo+B,(k+r)/t)-np.maximum(lo,(k-r)/t)).sum()
    assert length<=2*r*(B+2/t)+1e-10; counts['phase_volume']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
