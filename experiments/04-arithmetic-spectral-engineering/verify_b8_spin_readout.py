"""Exact finite Tavis-Cummings diagnostics, no Maxwell or device simulation."""
import math
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.special import comb, xlogy

def entropy2(x):
    return (-xlogy(x,x)-xlogy(1-x,1-x))/math.log(2)
def bose(x):
    return ((1+x)*np.log1p(x)-xlogy(x,x))/math.log(2)

def simulate(N,K,lam,product=False):
    # Two symmetric subgroups; exact symmetry reduction, total excitations <=K.
    sizes=(K,N-K) if product else (N,0)
    states=[(a,b,n) for a in range(min(sizes[0],K)+1)
            for b in range(min(sizes[1],K-a)+1) for n in range(K-a-b+1)]
    idx={v:i for i,v in enumerate(states)}; row=[];col=[];val=[]
    for i,(a,b,n) in enumerate(states):
        for l,k in enumerate((a,b)):
            if k:
                v=(a-1,b,n+1) if l==0 else (a,b-1,n+1)
                j=idx[v]; w=math.sqrt(k*(sizes[l]-k+1)*(n+1))
                row.extend((i,j));col.extend((j,i));val.extend((w,w))
    H=coo_matrix((val,(row,col)),shape=(len(states),)*2).tocsr()
    psi=np.zeros(len(states),complex)
    if product:
        for a in range(K+1): psi[idx[a,0,0]]=math.sqrt(comb(K,a)/2**K)
        dipole=K/2; qj=K*(K+1)/4
    else:
        k=min(K,(N+1)//2); psi[idx[k,0,0]]=psi[idx[k-1,0,0]]=1/math.sqrt(2)
        dipole=math.sqrt(k*(N-k+1))/2
        qj=(k*(N-k+1)+(k-1)*(N-k+2))/2
    t=lam/math.sqrt(N*K); out=expm_multiply((-1j*t)*H,psi)
    assert abs(np.vdot(out,out)-1)<1e-11
    photon=sum(n*abs(out[i])**2 for i,(_,_,n) in enumerate(states))
    q=sum(abs(out[i])**2 for i,(_,_,n) in enumerate(states) if n==1)
    c=sum(out[i]*out[idx[a,b,1]].conjugate() for i,(a,b,n) in enumerate(states) if n==0 and (a,b,1) in idx)
    eig=(2*(q*(1-q)-abs(c)**2))/(1+math.sqrt((1-2*q)**2+4*abs(c)**2))
    eig=max(0,eig); chi=entropy2(q)-entropy2(eig)
    # equal phase +/- ensemble, after valid vacuum/one photon compression
    assert photon<=lam**2*(1+1e-10)
    assert photon<=2*t*t*qj*(1+1e-10)
    assert abs(c)>=.9*t*dipole
    scale=bose(t*t*(K*K if product else N*K))
    assert chi>=.05*scale and chi<=bose(photon)+1e-12
    return chi/scale,photon/(t*t*qj),abs(c)/(t*dipole)

for product in (False,True):
    ans=[]
    for N,K in [(1,1),(2,1),(3,2),(8,1),(8,4),(8,8),(24,2),(24,8),(64,4),(64,16)]:
        for lam in (.001,.01,.05,.1): ans.append(simulate(N,K,lam,product))
    a=np.array(ans)
    print(f'{"product" if product else "Dicke"}: {len(ans)} checks; min chi/scale={a[:,0].min():.9g}; max photon/leading={a[:,1].max():.9g}; min coherence/leading={a[:,2].min():.9g}')
print('PASS: 80 exact finite-dimensional evolutions and entropy/energy checks')
