import numpy as np, mpmath as mp
from datetime import datetime,timezone
from math import comb
import sys
mp.mp.dps=60
print('start',datetime.now(timezone.utc).isoformat(),'Python',sys.version.split()[0],'numpy',np.__version__,'mpmath',mp.__version__)
# Independent transverse spins: actual measurement probabilities from binomial law,
# independently derived filter energy from nearest off-diagonal matrix elements.
b=mp.mpf('.35'); d=mp.mpf('.2'); h=mp.mpf('.5')
def theta(x):return mp.pi/2*max(0,min(1,(x-b)/d))
def Hbin(q):return -q*mp.log(q)-(1-q)*mp.log(1-q) if 0<q<1 else mp.mpf(0)
count=0; strongest=mp.mpf(1)
for beta,J in [(mp.mpf(1),mp.mpf(1)),(mp.mpf(2),mp.mpf(1)),(mp.mpf(5),mp.mpf(1))]:
    m=mp.tanh(beta*J)
    gap=h*b-(mp.log(mp.cosh(mp.sqrt((beta*J)**2+h*h)))-mp.log(mp.cosh(beta*J)))
    assert gap>0
    for N in (8,32,128,512):
        q=sum(mp.mpf(comb(N,k))*mp.sin(theta(mp.mpf(2*k-N)/N))**2 for k in range(N+1))/2**N
        tail=mp.mpf(sum(comb(N,k) for k in range(N+1) if mp.mpf(2*k-N)/N>=b+d))/2**N
        E=J*m*N*sum(mp.mpf(comb(N-1,k))*(1-mp.cos(theta(mp.mpf(2*k-N+2)/N)-theta(mp.mpf(2*k-N)/N))) for k in range(N))/2**(N-1)
        Emax=J*m*mp.pi**2/(2*d*d*N)
        bound=mp.exp(1-N*gap/2)+2*beta*Emax/(N*gap)
        assert tail<=q+mp.mpf('1e-55') and E<=Emax+mp.mpf('1e-55')
        assert q*N*gap<=beta*E+Hbin(q)+mp.mpf('1e-55')
        assert tail<=bound+mp.mpf('1e-55')
        strongest=min(strongest,bound);count+=1
        if N==512:print('product beta',str(beta),'N',N,'gap',mp.nstr(gap,10),'tail',mp.nstr(tail,8),'bound',mp.nstr(bound,10))
print('product checks',count,'min conservative bound',mp.nstr(strongest,10))
# Dense interacting transverse-field Ising chain; direct Gibbs state and both filtered states.
def ent(r):
    v=np.linalg.eigvalsh((r+r.T)/2); v=v[v>1e-15]
    return -np.sum(v*np.log(v))
def logz(H,beta):
    v=-beta*np.linalg.eigvalsh(H);return np.max(v)+np.log(np.exp(v-np.max(v)).sum())
worst=0.; cases=0; pos=0
for N in (2,4,6,8):
    dim=2**N; idx=np.arange(dim); z=np.array([1-2*((idx>>j)&1) for j in range(N)]); A=z.sum(axis=0).astype(float); X=A/N
    f=np.sin(np.pi/2*np.clip((X-float(b))/float(d),0,1));g=np.cos(np.pi/2*np.clip((X-float(b))/float(d),0,1))
    for beta,K in [(1.,0.),(1.,.3),(2.,-.3)]:
        H=np.diag(-K*(z[:-1]*z[1:]).sum(axis=0).astype(float))
        for j in range(N):H[idx,idx^(1<<j)]-=1.
        ev,U=np.linalg.eigh(H); p=np.exp(-beta*(ev-ev.min()));p/=p.sum();rho=(U*p)@U.T
        S=ent(rho); E0=np.sum(rho*H); q=np.sum(np.diag(rho)*f*f)
        plus=f[:,None]*rho*f[None,:]/q;minus=g[:,None]*rho*g[None,:]/(1-q)
        E=q*np.sum(plus*H)+(1-q)*np.sum(minus*H)-E0
        Hb=-q*np.log(q)-(1-q)*np.log1p(-q)
        Sd=q*ent(plus)+(1-q)*ent(minus)
        gap=float(h*b)-(logz(H-float(h)/beta*np.diag(A),beta)-logz(H,beta))/N
        tail=np.sum(np.diag(rho)[X>=float(b+d)])
        err=max(S-Hb-Sd,q*N*gap-beta*E-Hb,tail-q,-E)
        worst=max(worst,err);assert err<1e-10
        if gap>0:
            pos+=1;bd=np.exp(1-N*gap/2)+2*beta*E/(N*gap);assert tail<=bd+1e-10
        cases+=1
print('dense cases',cases,'positive gap',pos,'max violation',worst)
print('end',datetime.now(timezone.utc).isoformat())
