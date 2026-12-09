import numpy as np
from scipy.linalg import expm, block_diag, solve_continuous_lyapunov
from scipy.integrate import solve_ivp
import json, sys, scipy
rng=np.random.default_rng(20261209)
ps=[1,1.25,4/3,1.5,1.75,2]
rows=[]
for case in range(18):
    n=int(rng.integers(3,8)); gamma=float(rng.choice([.3,1.,3.])); h=gamma/2
    diag=rng.uniform(-.6,.6,n); off=rng.uniform(.15,.65,n-1)
    J1=np.diag(diag)+np.diag(off,1)+np.diag(off,-1)
    db=float(rng.choice([.001,.01,.08,.25]))
    J2=J1.copy(); J2[0,0]+=db
    same_tail=(case%2==0)
    if not same_tail: J2[-1,-1]+=.1
    a=np.eye(n,dtype=complex)[:,0]; P=np.outer(a,a.conj()); D1=-1j*J1-h*P;D2=-1j*J2-h*P
    A=block_diag(D1,D2); c=np.r_[a,-a][None,:]; G=solve_continuous_lyapunov(A.conj().T,-c.conj().T@c)
    av=np.r_[a,a]; delta=np.sqrt(max(0,np.real(av.conj()@G@av)))
    x=a if case%3==0 else rng.normal(size=n)+1j*rng.normal(size=n); x=x/np.linalg.norm(x)
    xv=np.r_[x,x]; dq=np.sqrt(max(0,np.real(xv.conj()@G@xv)))
    T=float(rng.choice([1.,3.,10.,30.])); steps=12; dt=T/steps; cap=.85
    y1=np.r_[x,0j]; y2=y1.copy(); ks=[]
    # Augmented comparator: propagate plant 2 with plant 1's local source, memory copied from plant 1.
    zcomp=x.copy(); identity_res=0.; max_contract=0.; gram_res=np.linalg.norm(A.conj().T@G+G@A+c.conj().T@c)
    for _ in range(steps):
        H=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); H=(H+H.conj().T)/2
        H=H/np.linalg.norm(H,2)*rng.uniform(.02,cap); ks.append(np.linalg.norm(H,2))
        K=np.zeros((n+1,n+1),complex);K[np.ix_([0,n],[0,n])]=H
        L1=block_diag(D1,0)-1j*K; L2=block_diag(D2,0)-1j*K
        # y1, y2, zcomp, error E: E' = L2 E - i K (e,0), sign chosen E=y2-trial
        N=n+1; AA=np.zeros((3*N+n,3*N+n),complex)
        aa=slice(0,N);bb=slice(N,2*N);cc=slice(2*N,2*N+n);ee=slice(2*N+n,3*N+n)
        AA[aa,aa]=L1; AA[bb,bb]=L2;AA[cc,cc]=D2; AA[cc,aa]=-1j*K[:n,:]
        AA[ee,ee]=L2;AA[ee,cc]=-1j*K[:, :n];AA[ee,aa]=1j*K@np.diag(np.r_[np.ones(n),0])
        # K only acts on port and memory. E'=L2 E -iK(zcomp-z1,0)
        full=expm(dt*AA)@np.r_[y1,y2,zcomp, np.r_[y2[:n]-zcomp,y2[-1]-y1[-1]]]
        y1,y2,zcomp,E=full[aa],full[bb],full[cc],full[ee]
        identity_res=max(identity_res,np.linalg.norm(E-np.r_[y2[:n]-zcomp,y2[-1]-y1[-1]]))
        max_contract=max(max_contract,np.linalg.norm(y1),np.linalg.norm(y2))
    actual=abs(y2[-1]-y1[-1]); ks=np.array(ks); b2=dt*np.sum(ks**2); b43=dt*np.sum(ks**(4/3))
    bounds=[]
    for p in ps:
        B=dt*np.sum(ks**p)
        if p<=4/3: bound=np.sqrt(b2)*dq+(cap**(4/3-p)*B)**1.5*delta
        else:
            alpha=4/p-2; bound=np.sqrt(b2)*dq+B**(2/p)*delta**alpha*(1/h)**(1-alpha)
        assert actual<=bound+1e-10
        bounds.append(bound)
    impbound=None
    if same_tail: # both have identical initial vector, including tail, so impedance proof applies
        impbound=db/gamma;assert actual<=impbound+1e-10
    assert identity_res<1e-10 and max_contract<=1+1e-10
    rows.append(dict(case=case,n=n,gamma=gamma,T=T,delta=delta,dq=dq,actual=actual,bounds=bounds,impbound=impbound,identity_res=identity_res,gram_res=gram_res))
print(json.dumps(dict(seed=20261209,python=sys.version.split()[0],numpy=np.__version__,scipy=scipy.__version__,cases=len(rows),bounds_checked=len(rows)*len(ps),impedance_cases=sum(r['impbound'] is not None for r in rows),max_identity_res=max(r['identity_res'] for r in rows),max_gram_res=max(r['gram_res'] for r in rows),max_response_bound_ratio=max(r['actual']/b for r in rows for b in r['bounds'] if b>0),max_impedance_ratio=max(r['actual']/r['impbound'] for r in rows if r['impbound'] is not None),rows=rows),indent=2))
