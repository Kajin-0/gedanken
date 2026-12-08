import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
import itertools, hashlib, datetime, sys, scipy
rng=np.random.default_rng(20261208)
counts=dict(channel=0,weights=0,retiming=0,clock=0,omission=0)
for m in range(2,7):
    for _ in range(30):
        a=rng.uniform(4,5,m); h=rng.uniform(1,3,m); J=1.1
        p=rng.uniform(.1,.9,m); ys=np.array(list(itertools.product([0,1],repeat=m)))
        P=np.prod(np.where(ys,p,1-p),axis=1); W=[]; E=[]
        for y in ys:
            lam,U=eigh(np.diag(a+h*y)+J*(np.eye(m,k=1)+np.eye(m,k=-1)))
            W.append(U[0]**2); E.append(lam)
        W=np.array(W); E=np.array(E); w=P[:,None]*W
        t=rng.uniform(0,10); f=np.sum(W*np.exp(-2j*np.pi*t*E),axis=1); z=P@f; q=P@abs(f)**2
        assert -1e-13<=1-q<=2*(1-z.real)+1e-12
        counts['weights']+=1
        # Actual qubit+qubit pure input trace distances against the analytic upper bound.
        for _ in range(4):
            psi=rng.normal(size=4)+1j*rng.normal(size=4); psi/=np.linalg.norm(psi)
            rho=np.outer(psi,psi.conj()); A,B,D=rho[:2,:2],rho[:2,2:],rho[2:,2:]
            diff=np.block([[(1-q)*D,(z.conjugate()-1)*B],[(z-1)*B.conj().T,-(1-q)*D]])
            d=np.sum(abs(np.linalg.eigvalsh(diff)))/2
            assert d<=1-q+abs(1-z)/2+1e-12
            counts['channel']+=1
        keep=np.arange(len(P))%2==0; z2=P[keep]@f[keep]/P[keep].sum(); q2=P[keep]@abs(f[keep])**2/P[keep].sum()
        assert abs(z-z2)<=2*P[~keep].sum()+1e-12 and abs(q-q2)<=P[~keep].sum()+1e-12
        counts['omission']+=1
        # Retiming of arbitrary small residual phase vectors, not claimed actual recurrences.
        x=rng.uniform(-.005,.005,E.shape); R=np.max(abs(x)); lim=R/E.min()
        def Z(u):return np.sum(w*np.exp(-2j*np.pi*(x+u*E)))
        u=brentq(lambda u:Z(u).imag,-lim,lim,xtol=1e-15)
        assert abs(Z(u).imag)<1e-12 and 1-Z(u).real<=2*np.pi**2*(1+E.max()/E.min())**2*R**2+1e-12
        counts['retiming']+=1
        # Positive phase slope in the small error region.
        dz=-2*np.pi*np.sum(w*E*np.cos(2*np.pi*(x+u*E)))
        mu=np.sum(w*E)
        assert -dz>=2*np.pi*(mu-E.max()*(1-Z(u).real))-1e-12
        counts['clock']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
