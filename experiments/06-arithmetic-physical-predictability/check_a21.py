import hashlib, platform, datetime
import numpy as np
import scipy
from scipy.linalg import expm, eigvalsh
rng=np.random.default_rng(20261208)
counts={k:0 for k in ('weighted_cone','cut_endpoint','fourier_schur','rank_mass','code_fidelity','cantor_cover')}
for _ in range(180):
    n=int(rng.integers(2,15)); j=rng.uniform(.01,1,n-1); J=max(j)
    H=np.diag(rng.uniform(-2,2,n))+np.diag(j,1)+np.diag(j,-1)
    t=rng.uniform(0,.8); a=rng.uniform(.05,1.4)
    U=expm(-2j*np.pi*t*H); i,k=rng.integers(0,n,2)
    assert abs(U[i,k])<=np.exp(-a*abs(i-k)+4*np.pi*J*np.sinh(a)*t)+1e-10
    counts['weighted_cone']+=1
    m=int(rng.integers(1,n)); Hc=H.copy(); Hc[m-1,m]=Hc[m,m-1]=0
    Uc=expm(-2j*np.pi*t*Hc)
    bound=2*np.pi*j[m-1]*t*np.exp(-a*(m-1)+4*np.pi*J*np.sinh(a)*t)
    assert np.linalg.norm((U-Uc)[:,0])<=bound+1e-10
    counts['cut_endpoint']+=1
for _ in range(120):
    n=int(rng.integers(3,35)); E=np.sort(rng.uniform(-2,2,n)); w=rng.random(n); w/=w.sum()
    T=10**rng.uniform(-1,2); s=rng.uniform(-10,10); D=E[:,None]-E
    G=np.sqrt(w[:,None]*w)*np.sinc(T*D)*np.exp(-2j*np.pi*(s+T/2)*D)
    B=min(1,2*np.max(np.sinc(T*D)**2@w))
    assert eigvalsh(G)[-1]<=B+1e-10
    counts['fourier_schur']+=1
    r=int(rng.integers(1,n+1)); V=np.linalg.qr(rng.normal(size=(n,r))+1j*rng.normal(size=(n,r)))[0]
    assert np.trace(V.conj().T@G@V).real<=min(1,r*B)+1e-10
    counts['rank_mass']+=1
for _ in range(160):
    n=12; d=int(rng.integers(1,7)); m=int(rng.integers(1,n)); k=int(rng.integers(1,n))
    V=np.linalg.qr(rng.normal(size=(n,d))+1j*rng.normal(size=(n,d)))[0]
    U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    C=(U@V)[:m]; low=(U[:,:k]@V[:k])[:m]; high=(U[:,k:]@V[k:])[:m]
    f=lambda A:(1+np.linalg.svd(A,compute_uv=False).sum())**2/(d+1)**2
    assert np.linalg.norm(C-low-high)<1e-10
    assert f(C)<=f(V[:k])+2*np.sqrt(d)*np.linalg.norm(high,'fro')/(d+1)+1e-10
    counts['code_fidelity']+=1
for n in range(1,13):
    intervals=np.array([[0.,1.]])
    for k in range(1,n+1):
        ell=2.**(-k)/(k+1); a,b=intervals[:,0],intervals[:,1]
        intervals=np.vstack((np.column_stack((a,a+ell)),np.column_stack((b-ell,b))))
    ell=2.**(-n)/(n+1); prev=2.**(-(n-1))/n
    assert np.allclose(intervals[:,1]-intervals[:,0],ell)
    for _ in range(40):
        r=rng.uniform(ell,prev); x=rng.uniform(-r,1+r)
        hits=np.sum((intervals[:,0]<=x+r)&(intervals[:,1]>=x-r))
        assert hits<=2*r/ell+2+1e-9
        assert hits<=10
        counts['cantor_cover']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__)
print('seed',20261208,counts,'total',sum(counts.values()),'PASS')
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
