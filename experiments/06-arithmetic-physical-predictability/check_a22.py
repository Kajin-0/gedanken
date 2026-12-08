"""Finite diagnostics only: no simulation of infinite singular-continuous dynamics."""
import datetime, hashlib, platform
import numpy as np
import scipy
rng = np.random.default_rng(20261208)
counts = dict(renewal=0, delayed_capture=0, tail_bound=0, radial_identity=0, poisson_bound=0, cantor_cover=0)
for _ in range(160):
    d=int(rng.integers(2,13)); theta=rng.uniform(-1.4,1.4,d)
    u=np.exp(-1j*theta); w=rng.uniform(.1,1,d); w/=w.sum(); e=np.sqrt(w)
    m=int(rng.integers(0,30)); N=int(rng.integers(1,80)); M=m+N+1
    c=(u[None,:]**np.arange(M+1)[:,None])@w
    b=np.zeros(M+1,dtype=complex)
    for k in range(1,M+1): b[k]=c[k]-np.dot(c[1:k],b[k-1:0:-1])
    v=e.copy(); seq=[]
    for k in range(M):
        v=u*v; q=np.vdot(e,v); seq.append(q); v-=q*e
    assert np.max(np.abs(np.array(seq)-b[1:]))<2e-12
    counts['renewal']+=1
    v=(u**m)*e; out=[]
    for k in range(N):
        v=u*v; q=np.vdot(e,v); out.append(q); v-=q*e
    pred=np.convolve(c[:m+1],b)[m+1:m+1+N]
    assert np.max(np.abs(pred-out))<3e-12
    assert abs(np.vdot(v,v).real+sum(abs(np.array(out))**2)-1)<3e-12
    counts['delayed_capture']+=1
    tau=max(0,1-np.sum(abs(b[1:N+1])**2))
    assert np.vdot(v,v).real <= (np.sum(abs(c[:m+1])))**2*tau+3e-11
    counts['tail_bound']+=1
    rho=rng.uniform(.1,.95); z=rho*np.exp(1j*rng.uniform(-np.pi,np.pi,100))
    F=(1/(1-z[:,None]*u[None,:]))@w
    P=((1-rho*rho)/abs(1-z[:,None]*u[None,:])**2)@w
    B=1-1/F
    assert np.max(abs(1-abs(B)**2-P/abs(F)**2))<2e-13
    assert np.all(1-abs(B)**2<=np.minimum(1,4*P)+2e-13)
    counts['radial_identity']+=1
# Analytic Poisson tail integral vs upper estimate (angular distance in radians).
for _ in range(180):
    rho=rng.uniform(.5,.9999); delta=rng.uniform(.001,np.pi)
    # normalized mass outside angular interval [-delta,delta], exact via arctan
    outside=2/np.pi*np.arctan((1-rho)/((1+rho)*np.tan(delta/2)))
    bound=np.pi*(1-rho)/delta  # conservative bound from 1-cos(theta)>=2theta^2/pi^2
    assert 0<=outside<=min(1,bound)+1e-13
    counts['poisson_bound']+=1
# Finite covers of middle-thirds Cantor set; all radii below are finite stage.
for k in range(1,13):
    lo=np.array([0.]); ell=1.
    for j in range(k):
        ell/=3; lo=np.concatenate((lo,lo+2*ell))
    lo.sort(); D=np.log(2)/np.log(3)
    for _ in range(20):
        delta=rng.uniform(ell,3*ell)
        # union of delta-neighborhoods of level-k intervals in real line
        a,b=lo[0]-delta,lo[0]+ell+delta; total=0.
        for x in lo[1:]:
            l,r=x-delta,x+ell+delta
            if l<=b: b=max(b,r)
            else: total+=b-a; a,b=l,r
        total+=b-a
        assert total<=len(lo)*(ell+2*delta)+1e-12
        assert total<=7*delta**(1-D)+1e-12
        counts['cantor_cover']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__)
print('seed',20261208,counts,'total',sum(counts.values()),'PASS')
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
