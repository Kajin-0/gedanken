"""Finite terminal-replacement diagnostics; no infinite-time assertion tested."""
import numpy as np
from scipy.linalg import expm
import sys
rng=np.random.default_rng(20261208)
counts={'contraction':0,'replacement':0,'spectator':0,'prefix_budget':0}
max_ratio=0.; max_spectator=0.; max_contraction=0.
for _ in range(240):
    n=int(rng.integers(2,9)); m=n+1
    J=np.diag(rng.uniform(-2,2,n))
    j=rng.uniform(.1,1.5,n-1);J+=np.diag(j,1)+np.diag(j,-1)
    gamma=float(10**rng.uniform(-3,1)); peak=float(rng.uniform(.1,5)); p=float(rng.uniform(1,2))
    cells=int(rng.integers(1,9)); dts=rng.uniform(.001,.25,cells)
    D=np.zeros((m,m)); D[0,0]=gamma/2
    drift=np.zeros((m,m),complex);drift[:n,:n]=J
    F=np.eye(m,dtype=complex); cost=0.
    for dt in dts:
        K0=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));K0=(K0+K0.conj().T)/2
        K0*=peak*rng.random()/np.linalg.norm(K0,2)
        K=np.zeros((m,m),complex);K[np.ix_([0,n],[0,n])]=K0
        F=expm((-1j*(drift+K)-D)*dt)@F
        norm=float(np.linalg.norm(F,2));max_contraction=max(max_contraction,norm)
        assert norm<=1+2e-13;counts['contraction']+=1
        cost+=dt*np.linalg.norm(K0,2)**p
        assert np.linalg.norm(K0,2)<=peak+1e-12;counts['prefix_budget']+=1
    assert cost<=sum(dts)*peak**p+1e-11
    v=rng.normal(size=m)+1j*rng.normal(size=m);v*=rng.uniform(.01,1)/np.linalg.norm(v)
    terminal=v.copy(); terminal[:n]=0
    before=F.conj().T@v; after=F.conj().T@terminal
    err=np.linalg.norm(before[:n]-after[:n]);bound=np.linalg.norm(v[:n]);max_ratio=max(max_ratio,err/bound)
    assert err<=bound+1e-12;counts['replacement']+=1
    # Add an uncoupled, lossless memory mode. The terminal vector has unit norm;
    # its original memory entry is exactly the possibly subunit m(T).
    extended=np.eye(m+1,dtype=complex);extended[:m,:m]=F
    vec=np.r_[terminal,np.sqrt(max(0,1-abs(terminal[-1])**2))]
    assert abs(np.linalg.norm(vec)-1)<1e-12
    out=extended.conj().T@vec
    delta=np.linalg.norm(out[:n]-after[:n]);max_spectator=max(max_spectator,delta)
    assert delta<1e-12;counts['spectator']+=1
print('Python',sys.version.split()[0], 'NumPy',np.__version__)
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
print('max replacement ratio',max_ratio)
print('max spectator discrepancy',max_spectator)
print('max propagator spectral norm',max_contraction)
