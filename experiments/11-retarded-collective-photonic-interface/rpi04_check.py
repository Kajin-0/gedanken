import numpy as np
from scipy.linalg import eig,solve
from scipy.sparse import diags,kron,eye,bmat,csc_matrix

def data(M,w,J=1.,D=.4,K=0.):
    assert M%4==0 and w%2 and w<=M//8
    j=np.arange(1,M); l=4*np.sin(np.pi*j/(2*M))**2
    f=np.sin(np.pi*j*w/(2*M))/np.sin(np.pi*j/(2*M))/np.sqrt(w)
    ax=2/M*(f*np.sin(np.pi*j/4))**2; ay=2/M*(f*np.sin(np.pi*j/2))**2
    weights=ax[:,None]*ay[None,:]; signs=(-1.)**(j+1)
    assert abs(weights.sum()-1)<1e-12
    lam=l[:,None]+l[None,:]; c=D/2+1j*J;k=K/M**2
    def Z(omega):
        z=weights/(c*lam+k/2+1j*omega)
        return z.sum(),(signs[:,None]*z).sum()
    return Z,weights,lam

def prob(a,b):return abs(np.exp(-a/a.real)*np.sinh(b/a.real))**2

def exact(M,w):
    n=M-1;m=M//4;N=n*n;F=np.zeros((N,2));s=w//2
    for k,x in enumerate([m,3*m]):
        for i in range(x-s,x+s+1):
            for j in range(2*m-s,2*m+s+1): F[(j-1)*n+i-1,k]=1/w
    L1=diags([-np.ones(n-1),2*np.ones(n),-np.ones(n-1)],[-1,0,1],format='csc');L=kron(L1,eye(n))+kron(eye(n),L1)
    z,_,_=data(M,w);a,b=z(0);p0=prob(a,b);g=.03/(w*M*(1+np.log(M/w)));T=1/(g*g*a.real)
    H=bmat([[csc_matrix((2,2)),-1j*g*csc_matrix(F.T)],[-1j*g*csc_matrix(F),-(.2+1j)*L]],format='csc');ev,V=eig(H.toarray());amp=V@(np.exp(T*ev)*solve(V,np.eye(N+2)[:,0]));p=abs(amp[1])**2
    assert abs(p/p0-1)<.01
    print('exact',M,w,g,T,p,p0,p/p0,flush=True)

if __name__=='__main__':
    for M in [32,64,128,256,512]:
        for w in sorted(set([1, 2*int(np.sqrt(M)/2)+1, M//8-1])):
            if w>M//8:continue
            Z,W,lam=data(M,w);a,b=Z(0);ell=1+np.log(M/w);p=prob(a,b)
            fs=np.r_[0,np.geomspace(1e-4/M**2,100,60),-np.geomspace(1e-4/M**2,100,60)]
            rho=max(abs(b1)/a1.real for a1,b1 in map(Z,fs));print('scan',M,w,a.real/w**2,abs(b)/w**2,p,p*ell**2,rho,flush=True)
    for M in [64,256,512]:
        for K in [0,1,10]:
            w=M//8-1;Z,_,_=data(M,w,K=K);a,b=Z(K/(.4*M*M));print('scaled',M,w,K,prob(a,b),flush=True)
    for M,w in [(8,1),(24,3)]:exact(M,w)
