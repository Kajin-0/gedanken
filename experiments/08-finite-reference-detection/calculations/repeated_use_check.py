from fractions import Fraction as F
from random import Random
from math import comb
import numpy as np
from datetime import datetime, timezone
rng=Random(20261208)
print('start_utc', datetime.now(timezone.utc).isoformat())
# Pure reference: exact arbitrary zero-miss block effects; probabilities are rational.
for _ in range(1000):
    E=sorted(rng.sample(range(-9,20),rng.randint(1,12)))
    weights=[rng.randint(1,99) for _ in E]; q=dict(zip(E,[F(x,sum(weights)) for x in weights]))
    gap=rng.randint(1,5); mu=sum(e*x for e,x in q.items()); V=sum((e-mu)**2*x for e,x in q.items())
    B=[F(0),F(0)]; cov=[F(0),F(0)]
    for k in sorted(set(E)|{x+gap for x in E}):
        a,b=q.get(k,F(0)),q.get(k-gap,F(0)); t=F(rng.randint(0,10),10)
        den=a+b; r=[a*(a+t*b)/den,b*(b+t*a)/den]
        for i in range(2):
            B[i]+=r[i]; cov[i]+=(k-mu-i*gap)*r[i]
    assert B[0]==B[1]; beta=B[0]
    assert cov[1]-cov[0]==gap*(1-beta)
    if beta<1:
        loss=sum(c*c for c in cov)/(2*beta*(1-beta))
        assert gap*gap*(1-beta)/(4*beta)<=loss<=V
print('1000 rational arbitrary zero-miss effects: covariance and loss checks PASS')
# General invariant effects, finite miss: dense independently generated 2x2 PSD blocks.
rg=np.random.default_rng(9122026); max_violation=0.; min_slack=1e100
for _ in range(1000):
    E=sorted(rng.sample(range(-8,18),rng.randint(1,12))); w=rg.uniform(.01,1,len(E));w/=w.sum();q=dict(zip(E,w)); gap=rng.randint(1,4)
    mu=sum(e*x for e,x in q.items()); V=sum((e-mu)**2*x for e,x in q.items()); B=np.zeros(2);cov=np.zeros(2); eps=0.
    for k in sorted(set(E)|{x+gap for x in E}):
        a,b=q.get(k,0.),q.get(k-gap,0.);X=rg.normal(size=(2,2))+1j*rg.normal(size=(2,2));U,_=np.linalg.qr(X);M=(U*rg.uniform(0,1,2))@U.conj().T
        r=np.array([a,b])*M.diagonal().real;B+=r;cov+=(k-mu-gap*np.arange(2))*r
        v=np.sqrt([a,b])/np.sqrt(2);eps+=float(np.real(v.conj()@(np.eye(2)-M)@v))
    beta=B.mean(); loss=np.sum(cov**2/(B*(1-B)))/2
    rhs=max(0.,gap*(1-beta)-2*np.sqrt(max(0.,eps)*(V+gap**2/4)))**2/(4*beta*(1-beta))
    max_violation=max(max_violation,rhs-loss,abs(cov[1]-cov[0]-gap*(1-beta))-2*np.sqrt(eps*(V+gap**2/4)))
    min_slack=min(min_slack,loss-rhs)
    assert loss+1e-10>=rhs and abs(cov[1]-cov[0]-gap*(1-beta))<=2*np.sqrt(eps*(V+gap**2/4))+1e-10
print('1000 floating arbitrary finite-miss effects PASS; max positive violation %.3g; min loss slack %.3g'%(max_violation,min_slack))
# Binomial clock with full joint retained output: QFI via diagonalizing actual
# subnormalized density matrices, not the closed-form moment formula.
def I(A,energies):
    lam,U=np.linalg.eigh(A);lam=np.maximum(lam,0.); H=U.conj().T@(energies[:,None]*U);s=lam[:,None]+lam[None,:];d=lam[:,None]-lam[None,:]; rat=np.divide(d*d,s,out=np.zeros_like(s),where=s>1e-15)
    return float(np.sum(rat*abs(H)**2)/2)
err=0.
for m in range(61):
    n=m+1; q=np.array([comb(m,j)/2**m for j in range(n)]);c=np.sqrt(q);u=np.r_[c,np.zeros(n)];v=np.r_[np.zeros(n),c]; E=np.r_[np.arange(n),1+np.arange(n)].astype(float);P=np.zeros((2*n,2*n));psi=(u+v)/np.sqrt(2)
    for k in range(n+1):
        x=psi*(E==k); P+=np.outer(x,x)/np.dot(x,x)
    rho=(np.outer(u,u)+np.outer(v,v))/2;R=np.eye(2*n)-P;out0=P@rho@P;out1=R@rho@R;B=np.trace(out0);loss=m/4-I(out0,E)-I(out1,E);target=(1-B)/(4*B)
    err=max(err,abs(loss-target),abs(B-(n+1)/(2*n)))
    assert abs(loss-target)<1e-9 and abs(B-(n+1)/(2*n))<1e-12
print('61 full joint-state binomial QFI diagonalizations PASS; max abs error %.3g'%err)
print('end_utc',datetime.now(timezone.utc).isoformat())
