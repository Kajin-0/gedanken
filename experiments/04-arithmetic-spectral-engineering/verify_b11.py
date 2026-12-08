"""B11 diagnostics: exact finite Markov ladder master equations, not Maxwell."""
import math
import numpy as np
from scipy.sparse import csr_matrix, eye, kron, bmat
from scipy.sparse.linalg import expm_multiply
from scipy.special import gammaln
from scipy.stats import poisson


def design(x,y,z,M,K):
    b=1+z; n=M/K
    if y<=b:
        c=y
    elif n*min(x/b,1)<=b:
        c=b
    else:
        c=min(y,n,math.sqrt(x*n))
    a=min(x,b+c)
    return a,c


def scale(x,y,z,M,K):
    r=min(1,x/(1+z))*min(1,y/(1+z))
    return min(M*r,K*y,math.sqrt(K*M*x))

rat=[]
for x in (.001,.1,1,10,1000):
 for y in (.001,.1,1,10,1000):
  for z in (0,.1,10,1000):
   for K,M in ((1,1),(1,100),(4,100),(100,1000000)):
    a,c=design(x,y,z,M,K); B=1+a+c+z
    assert a<=x and c<=y
    val=c*min(K,M*a/B**2)
    rat.append(val/scale(x,y,z,M,K))
assert min(rat)>=1/25
print(f'PASS {len(rat)} port designs; minimum proxy/target={min(rat):.9g}')


def operators(K):
    a=csr_matrix(np.diag(np.sqrt(np.arange(1,K+1)),1)); ad=a.T
    I=eye(K+1,format='csr'); Q=ad@a
    left=lambda X:kron(I,X,format='csr')
    right=lambda X:kron(X.T,I,format='csr')
    D=kron(a, a,format='csr')-(left(Q)+right(Q))/2
    return a,ad,Q,left,right,D


def moments(rhos,K):
    p=np.real(np.diagonal(rhos,axis1=1,axis2=2)); n=p@np.arange(K+1)
    alpha=np.einsum('ij,tji->t',np.diag(np.sqrt(np.arange(1,K+1)),1),rhos)
    return p,n,alpha

minratio=1.; maxcap=0.
for K in (1,2,4,8,16):
 for G in (.01,1,10,100):
  for strength in (.001,1):
    a,ad,Q,left,right,D=operators(K); d=K+1
    h=(1+G)*math.sqrt(K/1024)*strength
    W=G*D+h*(left(ad-a)-right(ad-a))
    init=np.zeros(d*d); init[0]=1
    ts=np.linspace(0,1,201)
    rho=expm_multiply(W,init,start=0,stop=1,num=len(ts)).reshape(-1,d,d).transpose(0,2,1)
    p,n,alpha=moments(rho,K)
    u=h*(-np.expm1(-G*ts/2))/(G/2)
    assert np.max(abs(np.trace(rho,axis1=1,axis2=2)-1))<1e-9
    assert np.min(p)>-1e-9
    assert np.all(alpha.real>=u/2-1e-10)
    for j in range(1,K+1):
        w=np.array([math.prod(range(k-j+1,k+1)) if k>=j else 0 for k in range(d)],float)
        assert np.all(p@w<=u**(2*j)+1e-8*max(1,float(np.max(w))))
    cap=(K+1)*max(p[:,-1]); maxcap=max(maxcap,cap)
    assert cap<.5
    ratio=np.trapezoid(n,ts)/(h/(1+G))**2; minratio=min(minratio,ratio)
    assert ratio>=1/64
print(f'PASS 40 coherent ladder evolutions; min population integral/scale={minratio:.9g}; max boundary factor={maxcap:.9g}')

# Exact continuous-mode Fock-state hierarchy (rectangular single input mode).
# Input support <= M. No stochastic trajectory approximation.
minflux=1.; minamp=1.
for K,M,x,y,z in ((1,2,.1,1,0),(1,4,1,10,0),(2,4,10,.1,2),(2,6,.01,10,.1),(3,6,1,1,1),(4,8,5,20,.5)):
    a0,c0=design(x,y,z,M,K); G=a0+c0+z; B=1+G
    nb=min(M/4096,K*B**2/(1024*a0)); q0=a0*c0/B**2
    a,ad,Q,left,right,D=operators(K); d=K+1
    L=G*D; U=math.sqrt(a0)*(left(ad)-right(ad)); V=-math.sqrt(a0)*(left(a)-right(a))
    pairs=[(m,n) for m in range(M+1) for n in range(M+1)]; idx={p:i for i,p in enumerate(pairs)}
    blocks=[[None]*len(pairs) for _ in pairs]; init=np.zeros(len(pairs)*d*d)
    for i,(m,n) in enumerate(pairs):
        blocks[i][i]=L
        if m: blocks[i][idx[m-1,n]]=math.sqrt(m)*U
        if n: blocks[i][idx[m,n-1]]=math.sqrt(n)*V
        if m==n: init[i*d*d]=1
    W=bmat(blocks,format='csr'); ts=np.linspace(0,1,401)
    rs=expm_multiply(W,init,start=0,stop=1,num=len(ts)).reshape(len(ts),len(pairs),d,d).transpose(0,1,3,2)
    ps=poisson.pmf(np.arange(M+1),nb); ps/=ps.sum(); co=np.sqrt(ps)
    rho=np.einsum('p,tpij->tij',np.array([co[m]*co[n] for m,n in pairs]),rs)
    p,n,alpha=moments(rho,K)
    assert np.max(abs(np.trace(rho,axis1=1,axis2=2)-1))<1e-8
    assert np.min(p)>-1e-8
    F=c0*np.trapezoid(n,ts); amp2=c0*np.trapezoid(abs(alpha)**2,ts)
    assert F>=q0*nb/128 and F<=10*q0*nb and amp2>=q0*nb/81
    minflux=min(minflux,F/(q0*nb)); minamp=min(minamp,amp2/(q0*nb))
print(f'PASS 6 hard-cap Fock hierarchy evolutions; min flux/scale={minflux:.9g}; min squared coherent amplitude/scale={minamp:.9g}')
print('PASS all B11 diagnostics')
