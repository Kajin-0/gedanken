import numpy as np
from scipy.linalg import eigh_tridiagonal
from math import floor
from scipy.special import expit

def model(K):
    j=np.arange(K+1,dtype=float); L=K+2
    f=((j+1)*(K+1-j))**2
    pi=f*f/np.dot(f,f)
    p=np.r_[1.,pi[1:]/(pi[1:]+pi[:-1]),0.]
    q=1-p
    w=np.sqrt(pi[1:]*pi[:-1])
    h=.5*((np.sqrt(p[1:])-np.sqrt(p[:-1]))**2+(np.sqrt(q[1:])-np.sqrt(q[:-1]))**2)
    loss=(h[:-1]+h[1:])/2
    d=.5*(np.sqrt(p[1:-1]*p[:-2])+np.sqrt(q[2:]*q[1:-1]))
    up=.5*np.sqrt(p[2:-1]*p[1:-2]); down=.5*np.sqrt(q[2:-1]*q[1:-2])
    # up[j] from bond j to j+1, down[j] reverse
    T=np.diag(d)+np.diag(up,-1)+np.diag(down,1)
    assert np.max(np.abs(T.sum(axis=0)-(1-loss)))<1e-14
    assert np.max(np.abs(T@w - w*(1-loss)))<1e-14
    # detailed balance for null populations
    assert np.max(np.abs(pi[:-1]*p[1:-1]-pi[1:]*q[1:-1]))<1e-14
    Z=np.dot(f,f)
    assert w@loss <=18*L**5/Z*(1+1e-12)
    assert 1-w.sum()<= L**7/(8*Z)*(1+1e-12)
    return pi,p,w,loss,d,np.sqrt(up*down),T

max_tp=max_cov=max_mode=max_stationary=0.
cases=0
for K in range(1,13):
    pi,p,w,loss,d,o,T=model(K)
    D=K+1; H=np.arange(D); Hin=np.r_[H,H+1]
    Kset=[]
    for sign in (1,-1):
        for b in (0,1):
            A=np.zeros((D,2*D))
            for e in range(b,K+b+1):
                amp=np.sqrt((p[e] if b==0 else 1-p[e])/2)
                if e<=K:A[e-b,e]=amp
                if e>=1:A[e-b,D+e-1]=sign*amp
            Kset.append(A)
            max_cov=max(max_cov,np.max(np.abs(H[:,None]*A-A*Hin[None,:]+b*A)))
    max_tp=max(max_tp,np.max(np.abs(sum(A.T@A for A in Kset)-np.eye(2*D))))
    rho=np.outer(np.sqrt(pi),np.sqrt(pi)); plus=np.ones((2,2))/2; null=np.eye(2)/2
    for _ in range(20):
        B=[sum(A@np.kron(null,rho)@A.T for A in Kset[i:i+2]) for i in (0,2)]
        eta=sum(np.trace(A@np.kron(plus,rho)@A.T) for A in Kset[:2]); c=np.diag(rho,1).sum()
        assert abs(eta-(.5+.5*c))<1e-13 and abs(np.trace(B[0])-.5)<1e-13
        assert np.max(np.abs(B[0]-B[1]))<1e-13
        nxt=2*B[0]; max_stationary=max(max_stationary,np.max(np.abs(nxt.diagonal()-pi)))
        max_mode=max(max_mode,np.max(np.abs(np.diag(nxt,1)-T@np.diag(rho,1))))
        assert np.diag(nxt,1).min()>=-1e-13
        rho=nxt;cases+=1
assert max(max_tp,max_cov,max_mode,max_stationary)<1e-12
print(dict(full_channel_steps=cases,max_tp=max_tp,max_cov=max_cov,max_mode=max_mode,max_stationary=max_stationary))
for K in (8,16,32,64,128,256,512):
    pi,p,w,loss,d,o,T=model(K)
    # S = symmetric conjugate, C_t = sum weights*lambda^t.
    vals,vec=eigh_tridiagonal(d,o)
    weights=(vec.T@np.sqrt(w))**2
    # eigenvalue near 1 loses precision at very large K; not interval-certified.
    def coherence(t):return float(weights@(vals**t))
    target=.5 # a=.25, eta=.75
    lo,hi=0,1
    while coherence(hi)>=target:hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if coherence(mid)>=target:lo=mid
        else:hi=mid
    cert=max(0,1+floor((w.sum()-target)/(w@loss)))
    print(dict(K=K,initial=float(w.sum()),weighted_loss=float(w@loss),loss_K4=float((w@loss)*K**4),linear_lower=cert,spectral_lifetime=lo+1,ratio=(lo+1)/K**4,lambda_max=float(vals[-1])))
