import numpy as np
from math import sqrt, log
from datetime import datetime,timezone
rng=np.random.default_rng(20261208)
def cx(shape): return rng.normal(size=shape)+1j*rng.normal(size=shape)
def mnorm(rho,H):
    E=np.asarray(H); X=rho*(E[:,None]-E[None,:]==1)
    return np.linalg.svd(X,compute_uv=False).sum()
def frontier(r): return sqrt((1+sqrt(max(0,1-4*r*r)))/2)
def eval_instrument(rho,H,Ks,Hout):
    null=np.kron(np.eye(2)/2,rho); sig=np.kron(np.ones((2,2))/2,rho)
    B=0.; eta=0.; mout=0.; outputs=[]
    for ks in Ks:
        A=sum(K@null@K.conj().T for K in ks); outputs.append(A)
        mout+=mnorm(A,Hout)
    B=np.trace(outputs[0]).real; eta=sum(np.trace(K@sig@K.conj().T).real for K in Ks[0]); return B,eta,mout,outputs
print('start_utc',datetime.now(timezone.utc).isoformat())
max_v=0.;max_norm=0.;min_slack=1.
for trial in range(500):
    H=np.repeat([0,1],rng.integers(1,4,size=2)); Ho=np.repeat([0,1],rng.integers(1,4,size=2)); n=len(H); no=len(Ho); Htot=np.r_[H,H+1]
    keys=[(y,e,k) for y in range(2) for e in [-1,0,1,2] for k in range(3)]
    K={key:np.zeros((no,2*n),complex) for key in keys}
    for energy in range(3):
        cols=np.flatnonzero(Htot==energy); rows=[(key,j) for key in keys for j in range(no) if key[1]+Ho[j]==energy]
        Q,_=np.linalg.qr(cx((len(rows),len(cols))))
        for i,(key,j) in enumerate(rows): K[key][j,cols]=Q[i]
    Ks=[[K[k] for k in keys if k[0]==y] for y in range(2)]
    comp=np.linalg.norm(sum(k.conj().T@k for k in K.values())-np.eye(2*n)); max_norm=max(max_norm,comp); assert comp<1e-11
    X=cx((n,int(rng.integers(1,n+1)))); rho=X@X.conj().T; rho/=np.trace(rho)
    B,eta,mout,_=eval_instrument(rho,H,Ks,Ho); m=mnorm(rho,H); a=abs(eta-B); assert a<=m/2+1e-12
    bound=m*frontier(a/m) if m>1e-14 else 0.; max_v=max(max_v,mout-bound); min_slack=min(min_slack,bound-mout); assert mout<=bound+1e-11
print('500 random complex covariant instruments, variable input/output degeneracies PASS; max completeness error %.3g; max positive frontier violation %.3g; min slack %.3g'%(max_norm,max_v,min_slack))
err=0.
for t in np.linspace(.5,1,41):
    for c in [0.,.01,.1,.25,.49,.5]:
        rho=np.array([[.5,c],[c,.5]]); Ks=[]
        for s in [1,-1]:
            k0=np.array([[1,0,0,0],[0,sqrt(t),s*sqrt(1-t),0]])/sqrt(2)
            k1=np.array([[0,s*sqrt(1-t),sqrt(t),0],[0,0,0,1]])/sqrt(2)
            Ks.append([k0,k1])
        B,eta,mout,out=eval_instrument(rho,[0,1],Ks,[0,1]); a=c*sqrt(t*(1-t)); expected=np.array([[.5,sqrt(t)*c],[sqrt(t)*c,.5]])
        vals=[abs(B-.5),abs(eta-.5-a),abs(mout-sqrt(t)*c),np.linalg.norm(2*out[0]-expected),np.linalg.norm(2*out[1]-expected),np.linalg.norm(sum(k.conj().T@k for ks in Ks for k in ks)-np.eye(4))]
        if c>0: vals.append(abs(mout-c*frontier(a/c)))
        err=max(err,*vals); assert max(vals)<1e-11
print('246 explicit optimal four-Kraus instrument cases PASS; max absolute error %.3g'%err)
for a in [.25,.2,.15,.1,.05,.02,.01,.005,.001]:
    x0=1/(4*a*a);x=x0;n=0
    while x>=4-1e-12:
        x=(x+sqrt(max(0,x*(x-4))))/2;n+=1
    g=4.; k=0
    while g<=x0+1e-12:
        k+=1;g=g+1+1/(g-1)
    assert n==k; assert n<=x0-3+1e-10
    print('a=%.6g exact N=%d budget=%.6g gap=%.6g corrected_gap=%.6g'%(a,n,x0,x0-n,x0-n-log(x0)))
print('9 forward/backward lifetime recurrences PASS')
print('end_utc',datetime.now(timezone.utc).isoformat())
