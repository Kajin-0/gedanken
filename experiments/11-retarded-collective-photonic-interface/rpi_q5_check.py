import numpy as np
from scipy.sparse import coo_matrix, eye, bmat, csc_matrix
from scipy.sparse.linalg import splu
from scipy.linalg import eig, solve
J=1.; beta=.8; delta=.7

def lattice(M,w):
    n=M-1; N=n*n; rows=[];cols=[];vals=[];r=0
    def bond(i,j=None):
        nonlocal r
        rows.append(r); cols.append(i); vals.append(1.)
        if j is not None: rows.append(r);cols.append(j);vals.append(-1.)
        r+=1
    for x in range(n):
        for y in range(n):
            i=x*n+y
            if x+1<n:bond(i,i+n)
            else:bond(i)
            if y+1<n:bond(i,i+1)
            else:bond(i)
            if x==0:bond(i)
            if y==0:bond(i)
    B=coo_matrix((vals,(rows,cols)),shape=(r,N)).tocsc();L=B.T@B
    F=np.zeros((N,2));m=M//4;d=w//2
    for k,cx in enumerate([m,3*m]):
        for x in range(cx-d,cx+d+1):
            for y in range(2*m-d,2*m+d+1):F[(x-1)*n+y-1,k]=1/w
    assert np.max(abs(L.diagonal()-4))==0
    assert np.max(abs(F.T@F-np.eye(2)))<1e-14
    return L,B,F

def tune(k):
    # solve w*Re(c)=k/2*Im(c); root near 0 by stable quadratic expression
    if k==0:return 0.
    A=k*J/2; B=beta**2*(delta+k/2); C=k*J*delta**2/2
    return 2*C/(B+np.sqrt(B*B-4*A*C))

def check(M,w):
    L,B,F=lattice(M,w);N=L.shape[0];P=B.shape[0];err=0.;ad=0.;count=0
    for K in [0.,1.,10.]:
        k=K/M**2
        for omega in [0.,-1/M**2,20/M**2,-2.,2.,-20.,20.,-1000.,1000.]:
            c=1j*J+beta**2/(delta+1j*omega);S=k/2+1j*omega
            G=bmat([[S*eye(N)+1j*J*L,1j*beta*B.T],[1j*beta*B,(delta+1j*omega)*eye(P)]],format='csc')
            x=splu(G).solve(np.vstack((F,np.zeros((P,2)))))[:N]; y=splu((S*eye(N)+c*L).tocsc()).solve(F.astype(complex))
            er=np.linalg.norm(x-y)/np.linalg.norm(y);err=max(err,er)
            assert er<1e-10
            Z=F.T@x;assert np.linalg.eigvalsh((Z+Z.conj().T)/2)[0]>0
            frozen=splu((S*eye(N)+(1j*J+beta**2/delta)*L).tocsc()).solve(F.astype(complex))
            ad=max(ad,np.linalg.norm(x-frozen)/np.linalg.norm(x));count+=1
    print('resolvent',M,w,count,'max_relative',err,'max_frozen_relative',ad,flush=True)

def dynamic(M,w,K):
    k=K/M**2;omega=tune(k);c=1j*J+beta**2/(delta+1j*omega);z=(k/2+1j*omega)/c
    assert abs(z.imag)<1e-13 and z.real>=0
    j=np.arange(1,M);lam=4*np.sin(np.pi*j/(2*M))**2
    s=np.arange(-(w//2),w//2+1);x=M//4+s;y=M//2+s
    X=np.sqrt(2/M)*np.sin(np.pi*j[:,None]*x[None,:]/M).sum(axis=1)/np.sqrt(w)
    Y=np.sqrt(2/M)*np.sin(np.pi*j[:,None]*y[None,:]/M).sum(axis=1)/np.sqrt(w)
    u=(X[:,None]*Y[None,:]).ravel();l=(lam[:,None]+lam[None,:]).ravel();par=np.repeat((-1.)**(j+1),M-1)
    r=1/(c*l+k/2+1j*omega);zd=np.sum(u*u*r);zo=np.sum(par*u*u*r)
    ell=1+np.log(M/w);g=.04/(w*M*ell);T=1/(g*g*zd.real);ae=-np.exp(-zd/zd.real)*np.sinh(zo/zd.real)
    amps=[];err=0.
    # photon/aux singular pairs (uncoupled auxiliary nullspace remains empty)
    for p in [1,-1]:
        l1=l[par==p];v=np.sqrt(2)*u[par==p];N=len(v);G=np.zeros((1+2*N,1+2*N),complex)
        i=np.arange(N)+1; a=i+N
        G[i,i]=-k/2-1j*(J*l1+omega);G[a,a]=-delta-1j*omega
        G[i,a]=G[a,i]=-1j*beta*np.sqrt(l1);G[0,i]=G[i,0]=-1j*g*v
        ev,W=eig(G);rhs=np.zeros(1+2*N,complex);rhs[0]=1;co=solve(W,rhs)
        amps.append((W[0]*np.exp(T*ev))@co)
        err+=(np.linalg.norm(W@co-rhs)+T*np.linalg.norm(G@W-W*ev,'fro')*np.linalg.norm(co)*np.exp(max(0,ev.real.max())*T))/2
    act=(amps[0]-amps[1])/2;P=abs(act)**2;Pe=abs(ae)**2
    # exact intertwiner norm upper from spectral two columns
    wn=g*np.sqrt(2*np.sum(u*u*abs(r)**2*(1+beta**2*l/abs(delta+1j*omega)**2)))
    bound=wn*(1+max(abs(zd+zo),abs(zd-zo))/zd.real)
    assert abs(act-ae)<=bound+err+1e-10
    assert abs(P/Pe-1)<.01
    print('dynamics',M,w,K,'omega',omega,'g',g,'T',T,'P',P,'Pe',Pe,'ratio',P/Pe,'amplitude_error',abs(act-ae),'bound',bound,'float_residual',err,flush=True)
if __name__=='__main__':
    for M,w in [(8,1),(16,1),(24,3)]:check(M,w)
    for M,w in [(8,1),(24,3)]:
        for K in [0.,1.,10.]:dynamic(M,w,K)
