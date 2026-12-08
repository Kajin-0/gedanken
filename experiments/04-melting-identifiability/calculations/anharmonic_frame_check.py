import numpy as np
from scipy.integrate import quad
from scipy.signal import fftconvolve
from scipy.special import roots_hermitenorm, logsumexp
from scipy.linalg import null_space
from math import log,sqrt,pi

# F/(kBT), scalar displacement, beta*k=1; tau=g*kBT/k^2
# I(a)=E exp(-a Z^4/4), standard Gaussian Z.
def A(a):
    val,err=quad(lambda x:np.exp(-x*x/2-a*x**4/4),0,np.inf,epsabs=2e-13,epsrel=2e-13)
    return -log(2*val/sqrt(2*pi))

def bounds(c,tau):
    c=np.asarray(c); t=np.broadcast_to(tau,c.shape); rank=c.sum()
    lower=sum(ci*A(ti*ci) for ci,ti in zip(c,t))
    corr=sum(A(ti*ci*ci) for ci,ti in zip(c,t))
    jensen=.75*np.sum(t*c*c)
    # scaled Gaussian trial, covariance r times reference
    a=3*np.sum(t*c*c)/rank
    r=2/(1+sqrt(1+4*a))
    var=.5*rank*(r-1-log(r))+jensen*r*r
    return lower,min(corr,var),corr,var,jensen

def cyclic(n,tau,dx):
    # exact ratio of constrained edge integrals, approximate convolution by grid
    L=12.;k=round(L/dx);x=np.arange(-k,k+1)*dx
    raw=np.exp(-x*x/2-tau*x**4/4)/sqrt(2*pi)
    h=raw.copy()
    for _ in range(n-1):h=fftconvolve(h,raw)*dx
    ratio=h[len(h)//2]*sqrt(2*pi*n)
    return -log(ratio)

def graph(n,edges,tau,order):
    B=np.zeros((len(edges),n));
    for e,(i,j) in enumerate(edges):B[e,i]=1;B[e,j]=-1
    S=null_space(np.ones((1,n)));K=(B@S).T@(B@S)
    U=(B@S)@np.linalg.inv(np.linalg.cholesky(K).T)
    c=np.sum(U*U,axis=1)
    z,w=roots_hermitenorm(order);w=w/sqrt(2*pi)
    # loop first dimension to bound memory, use all other 1 or 2 dims
    grids=np.meshgrid(*([z]*(n-2)),indexing='ij');tail=np.stack([v.ravel() for v in grids],axis=1)
    wt=np.prod(np.array(np.meshgrid(*([w]*(n-2)),indexing='ij')),axis=0).ravel()
    integral=0.
    for zz,ww in zip(z,w):
        y=np.column_stack((np.full(len(tail),zz),tail))@U.T
        integral+=ww*np.dot(wt,np.exp(-np.sum(np.asarray(tau)*y**4,axis=1)/4))
    return -log(integral),c,np.max(np.abs(U.T@U-np.eye(n-1)))

maxdiff=0.; minmargin=1.;cases=0
print('cycle N,tau, exact/n, lower/n, upper/n, abs difference/n')
for n in [3,4,8,16,32,64]:
    c=np.full(n,(n-1)/n)
    for tau in [.01,.1,.5,1,5,10]:
        v=cyclic(n,tau,.01);v2=cyclic(n,tau,.005);L,U,*_=bounds(c,tau)
        assert L-1e-10<=v2<=U+1e-10
        maxdiff=max(maxdiff,abs(v-v2)/n);minmargin=min(minmargin,(v2-L)/n,(U-v2)/n);cases+=1
        print(n,tau,v2/n,L/n,U/n,abs(v-v2)/n)
print('cycle cases',cases,'max grid difference/site',maxdiff,'min margin/site',minmargin)
print('small graph, tau, actual, lower, upper, quadrature discrepancy')
maxdiff=0.;maxframe=0.;cases=0
for name,n,edges in [('triangle',3,[(0,1),(1,2),(2,0)]),('K4',4,[(i,j) for i in range(4) for j in range(i+1,4)]),('diamond',4,[(0,1),(1,2),(2,3),(3,0),(0,2)])]:
    for t in [.01,.1,.5,1.]:
        tau=t*np.linspace(.5,1.5,len(edges));v,c,e=graph(n,edges,tau,64);v2,c,e=graph(n,edges,tau,96);L,U,*_=bounds(c,tau)
        assert L-1e-9<=v2<=U+1e-9
        maxdiff=max(maxdiff,abs(v-v2));maxframe=max(maxframe,e);cases+=1
        print(name,t,v2,L,U,abs(v-v2))
print('graph cases',cases,'max quadrature difference',maxdiff,'max frame residual',maxframe)
print('3D bulk scalar: tau, L, U, width*3kBT meV/atom, upper methods')
T=1687.;kB=8.617333262145e-5
for t in [.001,.003,.01,.03,.05,.1,.2,.5,1.,5.,10.]:
    L,U,C,V,J=bounds(np.full(3,1/3),t)
    print(t,L,U,3*kB*T*1000*(U-L),C,V,J)
print('first-order local slope',.75/3,'small tau width coefficient predicted',.75/9)
# Boundary hierarchy: cyclic blocks with fixed endpoint displacements.
print('cycle block tests N=64: ell,tau,lower/site,actual/site,upper/site')
maxratio=0.;cases=0
for ell in [4,8,16,32]:
    for tau in [.01,.1,.5,1,5,10]:
        n=64;c=1-1/n;h=1/ell-1/n
        lo=cyclic(ell,tau,.005)/ell;actual=cyclic(n,tau,.005)/n
        width=.75*tau*h*(2*c-h)
        assert lo-1e-10<=actual<=lo+width+1e-10
        maxratio=max(maxratio,(actual-lo)/width);cases+=1
        print(ell,tau,lo,actual,lo+width)
print('block cycle cases',cases,'max observed fraction of width',maxratio)
# General graph boundary constraints in whitened displacement coordinates.
from itertools import combinations

def moment_integral(U,tau,order=96):
    d=U.shape[1]
    if not d:return 0.
    z,w=roots_hermitenorm(order);w=w/sqrt(2*pi)
    grids=np.meshgrid(*([z]*d),indexing='ij');X=np.stack([v.ravel() for v in grids],axis=1)
    wt=np.prod(np.array(np.meshgrid(*([w]*d),indexing='ij')),axis=0).ravel()
    return -log(wt@np.exp(-np.sum(np.asarray(tau)*(X@U.T)**4,axis=1)/4))

cases=0;maxratio=0.;maxtrace=0.;maxdisc=0.
for name,n,edges in [('triangle',3,[(0,1),(1,2),(2,0)]),('K4',4,[(i,j) for i in range(4) for j in range(i+1,4)]),('diamond',4,[(0,1),(1,2),(2,3),(3,0),(0,2)])]:
    B=np.zeros((len(edges),n))
    for e,(i,j) in enumerate(edges):B[e,i]=1;B[e,j]=-1
    S=null_space(np.ones((1,n)));K=(B@S).T@(B@S);A=S@np.linalg.inv(np.linalg.cholesky(K).T);U=B@A;c=np.sum(U*U,axis=1)
    for t in [.01,.1,.5,1.]:
        tau=t*np.linspace(.5,1.5,len(edges));actual=graph(n,edges,tau,96)[0]
        for sz in range(2,n+1):
            for boundary in combinations(range(n),sz):
                P=null_space(A[list(boundary[1:])]-A[boundary[0]]);UI=U@P;cI=np.sum(UI*UI,axis=1);h=np.maximum(c-cI,0.)
                lo=moment_integral(UI,tau);lo2=moment_integral(UI,tau,64)
                width=.75*np.sum(tau*h*(2*c-h))
                assert lo-1e-9<=actual<=lo+width+1e-9
                maxtrace=max(maxtrace,abs(h.sum()-(sz-1)));maxdisc=max(maxdisc,abs(lo-lo2));maxratio=max(maxratio,(actual-lo)/width);cases+=1
print('general graph boundary cases',cases,'max trace residual',maxtrace,'max quadrature difference',maxdisc,'max observed fraction of width',maxratio)
print('3D block width, three components, meV/atom at 1687 K')
for t in [.1,.5,1.]:
    for ell in [8,32,128,256,512,1024,2048]:
        width=3*kB*T*1000*.5*t*(1-(1-1/ell)**3)
        print(t,ell,width)
