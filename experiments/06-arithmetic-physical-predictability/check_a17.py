"""Finite diagnostics for coherent capture, prefix decoding and cut comparison.
Not an infinite-system proof or a certified recovery-time exponent."""
import datetime, hashlib, itertools, sys
import numpy as np
import scipy
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(20261208)
counts=dict(norm_conservation=0,amplitude_damping=0,stability=0,cut_comparison=0,decoder=0,full_swap=0)

def propagator(x,J,t):
    E,V=eigh_tridiagonal(x,np.full(len(x)-1,J))
    return (V*np.exp(-2j*np.pi*t*E))@V.T

def capture(x,J,t,dt,N):
    U=propagator(x,J,dt); v=propagator(x,J,t)[:,0].copy(); b=np.zeros(N,complex)
    for i in range(N):
        v=U@v; b[i]=v[0];v[0]=0
    return b,v

for m in range(2,9):
    for _ in range(15):
        a=rng.uniform(4,5);h=rng.uniform(1,3);J=rng.uniform(1,1.25);x=a+h*rng.integers(0,2,m); B=a+h+2*J;dt=1/(8*B);t=rng.uniform(0,50);N=int(rng.integers(10,100))
        U=propagator(x,J,dt); K=U.copy();K[0,:]=0
        assert np.linalg.norm(U-np.eye(m),2)<1 and max(abs(np.linalg.eigvals(K)))<1;counts['stability']+=1
        b,v=capture(x,J,t,dt,N);assert abs(np.vdot(b,b)+np.vdot(v,v)-1)<1e-11;counts['norm_conservation']+=1
        # explicitly track single-excitation full local memory with physical swaps
        full=np.r_[propagator(x,J,t)[:,0],np.zeros(N,complex)]
        for j in range(N):
            full[:m]=U@full[:m];full[0],full[m+j]=full[m+j],full[0]
        assert np.linalg.norm(full-np.r_[v,b])<1e-12;counts['full_swap']+=1
        q=np.vdot(b,b).real;f=(1+np.sqrt(q))**2/4
        if q>0:
            w=b/np.sqrt(q)
            c=np.vdot(w,b); assert abs((1+abs(c)**2+2*c.real)/4-f)<1e-12
        counts['amplitude_damping']+=1
        n=int(rng.integers(1,m)); bh,_=capture(x[:n],J,t,dt,N)
        eps=np.linalg.norm(b-bh);w=bh/np.linalg.norm(bh) if np.linalg.norm(bh)>1e-15 else np.eye(N)[0];lam=np.vdot(w,b)
        assert abs(1-lam)<=1-q+2*eps+1e-11
        # random entangled input, exact output difference from ideal
        psi=rng.normal(size=4)+1j*rng.normal(size=4);psi/=np.linalg.norm(psi);rho=np.outer(psi,psi.conj());A=rho[:2,:2];C=rho[:2,2:];D=rho[2:,2:];p=abs(lam)**2
        diff=np.block([[(1-p)*D,(lam.conjugate()-1)*C],[(lam-1)*C.conj().T,-(1-p)*D]])
        assert sum(abs(np.linalg.eigvalsh(diff)))/2<=2.5*(1-q+2*eps)+1e-11;counts['decoder']+=1
        # compare full one-excitation vector with cut after n, same head and swaps
        bh,vh=capture(x[:n],J,t,dt,N);delta=np.linalg.norm(np.r_[v[:n]-vh,v[n:],b-bh]); z=4*np.pi*J*(t+N*dt)
        # simple factorial tail bound, useful only for short horizons/large cuts
        if z<n:
            import math
            tail=math.exp(n*math.log(z)-math.lgamma(n+1))/(1-z/(n+1))
            assert delta<=2*tail+1e-10
        counts['cut_comparison']+=1
# Explicit short-horizon deep cuts, test nonvacuous deterministic Dyson bound.
for m in (16,24,32):
    for _ in range(30):
        x=4+2*rng.integers(0,2,m);J=1.;dt=.01;t=rng.uniform(.001,.2);N=5;n=m//2
        b,v=capture(x,J,t,dt,N);bh,vh=capture(x[:n],J,t,dt,N)
        import math
        z=4*np.pi*J*(t+N*dt);tail=math.exp(n*math.log(z)-math.lgamma(n+1))/(1-z/(n+1))
        delta=np.linalg.norm(np.r_[v[:n]-vh,v[n:],b-bh]);assert delta<=2*tail+1e-11;counts['cut_comparison']+=1
# Illustrative finite ensemble; no extrapolation to infinite chain.
print('Finite ensemble example: M=8, a=4,h=2,J=1, dt=1/64, t=20')
for N in (64,256,1024):
    q=[]
    for bits in itertools.product((0,1),repeat=8):
        b,v=capture(4+2*np.array(bits),1.,20,1/64,N);q.append(np.vdot(b,b).real)
    print('N',N,'mean_capture',float(np.mean(q)),'min_capture',float(np.min(q)))
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
