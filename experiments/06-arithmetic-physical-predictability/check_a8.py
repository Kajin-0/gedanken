"""A8 finite-matrix diagnostics; not a test of the uniform large-deviation theorem."""
import hashlib, itertools, sys, datetime
import numpy as np
from scipy.linalg import eigh_tridiagonal
import scipy
rng=np.random.default_rng(20261208)
counts=dict(shear=0, orthogonality=0, transfer=0, mass_bound=0, taper=0)
def A(E,x,J):
    return np.array([[(E-x)/J,-1/J],[J,0.]])
for _ in range(500):
    E=rng.uniform(1.5,10.5); a=rng.uniform(4,5,2); h=rng.uniform(1,3,2); J=rng.uniform(1,1.25,2)
    B=A(E,a[1],J[1])@A(E,a[0],J[0]); C=A(E,a[1],J[1])@A(E,a[0]+h[0],J[0]); D=A(E,a[1]+h[1],J[1])@A(E,a[0],J[0])
    U=np.linalg.solve(B,C); V=np.linalg.solve(B,D); A0=A(E,a[0],J[0]); S=np.array([[1,0],[h[1],1.]])
    assert np.allclose(U,[[1,0],[h[0],1]],atol=1e-10) and np.allclose(V,np.linalg.solve(A0,S@A0),atol=1e-10)
    assert abs(V[0,1])>1e-3 and abs(np.linalg.det(B)-1)<1e-10
    counts['shear']+=1
for M in range(2,10):
    for _ in range(20):
        a=rng.uniform(4,5,M); h=rng.uniform(1,3,M); x=a+h*rng.integers(0,2,M); J=rng.uniform(1,1.25,M-1)
        E,U=eigh_tridiagonal(x,J); w=U[0]**2; p0=np.ones(M); pm=np.zeros(M); polys=[p0]
        for i in range(M-1):
            p=((E-x[i])*p0-(J[i-1]*pm if i else 0))/J[i]; polys.append(p); pm,p0=p0,p
        P=np.array(polys); assert np.max(abs((P*w)@P.T-np.eye(M)))<1e-8; counts['orthogonality']+=1
        for i in range(M-1):
            e=rng.uniform(1.5,10.5); eps=rng.uniform(1e-10,1e-5); v=np.array([1.,0.]); v2=v.copy()
            for j in range(i+1):
                v=A(e,x[j],J[j])@v; v2=A(e+eps,x[j],J[j])@v2
            n=i+1
            assert np.linalg.norm(v-v2)<=n*8**(n-1)*eps+1e-9; counts['transfer']+=1
            sel=abs(E-e)<=.5
            if np.any(sel):
                norm2=P[n,sel]**2+J[n-1]**2*P[n-1,sel]**2
                assert np.sum(w[sel])*min(norm2)<=1+J[n-1]**2+1e-9; counts['mass_bound']+=1
        T=rng.uniform(.5,100); s=rng.uniform(0,100); dif=E[:,None]-E[None,:]; ww=w[:,None]*w[None,:]
        exact=np.sum(ww*np.exp(-2j*np.pi*(s+T/2)*dif)*np.sinc(T*dif)**2).real
        scale=np.pi*T*abs(dif); kernel=np.ones_like(scale); mask=scale>1; kernel[mask]=scale[mask]**-2; cap=np.sum(ww*kernel)
        assert -1e-12<=exact<=cap+1e-12; counts['taper']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
