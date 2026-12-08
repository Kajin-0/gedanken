"""B9 diagnostics: passive Markov one-excitation transfer, not full Maxwell."""
import numpy as np
from scipy.linalg import expm, svdvals
from scipy.optimize import brentq
from scipy.special import xlogy
from scipy.integrate import quad
import math


def scales(x,y,z):
    r=min(1,x/(1+z))*min(1,y/(1+z))
    m=1+z+min(x,y)
    return r,m


def roots(delta,n):
    lo=(np.arange(1,n+1)-.5)*np.pi
    if delta==0: return lo
    return np.array([brentq(lambda t:t*np.cos(t)+delta*np.sin(t),u,u+np.pi/2) for u in lo])


def h2(p):
    return (-xlogy(p,p)-xlogy(1-p,1-p))/np.log(2)


def phase_pair(eta):
    eta=min(eta,.5)
    det=eta*(1-eta)/4
    small=2*det/(1+np.sqrt(1-4*det))
    return h2(eta/2)-h2(small)

# Rates normalized to observation length L=1; lower chooses admissible couplings.
rat=[]
for x in (.001,.1,1,10,100):
    for y in (.001,.1,1,10,100):
        for z in (0,.1,1,10,100):
            r,m=scales(x,y,z); a,b=sorted((x,y)); b=min(b,max(a,1+z))
            delta=(a+b+z)/2; n=max(1,int(1+delta)); th=roots(delta,n)
            etas=a*b/(delta**2+th**2)
            assert 0<etas[-1]<=etas[0]<=1+1e-12
            assert etas[-1]>=.01*r and n>=m/5
            low0=max(etas[0]/2,etas[-1]*np.log2(n))
            low=max(low0,phase_pair(etas[0]))
            rat.append((low/(r*np.log2(1+m/r)),low0/(r*np.log2(1+m))))
            assert rat[-1][0]>.001 and rat[-1][1]>.001
print('PASS: 125 asymmetric rate/loss scalar cases; minimum lower/scale =',np.min(rat,axis=0))

# Exact cell-integrated Galerkin compression of causal kernel on [0,1].
def galerkin(A,b,c,n=128):
    dim=len(b); h=1/n; M=np.zeros((3*dim,3*dim),complex)
    M[:dim,:dim]=A; M[:dim,dim:2*dim]=np.eye(dim); M[dim:2*dim,2*dim:]=np.eye(dim)
    e=expm(h*M); Q=e[:dim,dim:2*dim]; R=e[:dim,2*dim:]; D=e[:dim,:dim]
    v=Q@Q@b/h; k=[np.vdot(c,R@b)/h]
    for _ in range(1,n):
        k.append(np.vdot(c,v)); v=D@v
    lag=np.arange(n)[:,None]-np.arange(n)[None,:]
    return np.where(lag>=0,np.array(k)[np.maximum(lag,0)],0)

rng=np.random.default_rng(230918); top_ratio=[]; hs_ratio=[]
for i in range(32):
    x,y=10**rng.uniform(-2,2,2); z=10**rng.uniform(-2,2) if i%2 else 0.
    d=1+i%5; b=rng.normal(size=d)+1j*rng.normal(size=d); c=rng.normal(size=d)+1j*rng.normal(size=d)
    b=b*np.sqrt(x)/np.linalg.norm(b); c=c*np.sqrt(y)/np.linalg.norm(c)
    H=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); H=(H+H.conj().T)*10**rng.uniform(-1,1)/2
    A=-1j*H-(np.outer(b,b.conj())+np.outer(c,c.conj())+z*np.eye(d))/2
    s=svdvals(galerkin(A,b,c)); r,m=scales(x,y,z)
    S=quad(lambda t:(1-t)*abs(np.vdot(c,expm(t*A)@b))**2,0,1,epsabs=1e-10)[0]
    assert s[0]**2<=min(1,9*r)+1e-9 and S<=2*r*m+1e-8
    assert np.sum(s*s)<=S+1e-8
    top_ratio.append(s[0]**2/r); hs_ratio.append(S/(r*m))
print(f'PASS: 32 passive random networks; max top/r={max(top_ratio):.9g}, max HS^2/(r m)={max(hs_ratio):.9g}')

# Orthogonal-port chain: first nonzero Markov parameter at j=d-1.
for d in (1,2,3,4):
    b=np.eye(d)[:,0]; c=np.eye(d)[:,-1]; H=np.eye(d,k=1)+np.eye(d,k=-1)
    A=-1j*H-(np.outer(b,b)+np.outer(c,c)+.2*np.eye(d))/2
    j=d-1; exact=np.vdot(c,np.linalg.matrix_power(A,j)@b)
    assert abs(exact)>0 and all(abs(np.vdot(c,np.linalg.matrix_power(A,k)@b))<1e-12 for k in range(j))
    # On rescaled [0,1] kernel L c^* exp(L A t)b; use exact cell formula.
    times=np.array([.02,.01,.005,.0025]); ss=np.array([svdvals(galerkin(A*t,b,c,96))[0]*t for t in times])
    slope=np.polyfit(np.log(times),np.log(ss**2),1)[0]
    assert abs(slope-2*d)<.04
    print(f'chain length={d}: observed photon-transmission exponent={slope:.8f}, expected={2*d}')
# Leading Holevo coefficient of the top-mode phase pair is 1/4 as eta->0.
for eta in (1e-4,1e-6,1e-8,1e-10):
    ratio=phase_pair(eta)/(eta*np.log2(1/eta))
    print(f'eta={eta:g} phase-pair normalized coefficient={ratio:.9g}')
assert abs(ratio-.25)<.03
print('PASS: four latency orders and weak-phase coefficient')
