import numpy as np
from scipy.linalg import eigh, svdvals

def matrices(M,w):
    assert M%4==0 and w%2 and w<=M//8
    j=np.arange(1,M); l=4*np.sin(np.pi*j/(2*M))**2
    s=np.arange(-w//2+1,w//2+1) # odd w
    sx=M//4+s; sy=M//2+s
    X=np.sqrt(2/M)*np.sin(np.pi*j[:,None]*sx[None,:]/M)
    Y=np.sqrt(2/M)*np.sin(np.pi*j[:,None]*sy[None,:]/M)
    U=np.einsum('ja,kb->jkab',X,Y).reshape((M-1)**2,w*w)
    V=U*np.repeat((-1.)**(j+1),M-1)[:,None]
    # receiver coordinates reflected, not in ascending x
    lam=(l[:,None]+l[None,:]).ravel()
    return U,V,lam

def score(U,V,lam,omega,kappa=0,J=1,D=.4):
    r=1/((D/2+1j*J)*lam+kappa/2+1j*omega)
    A=U.T@(r.real[:,None]*U)
    C=U.T@(r[:,None]*V)
    e,Q=eigh(A); assert e[0]>0
    W=(Q/e**.5)@Q.T
    rho=svdvals(W@C@W)[0]
    f=np.ones(A.shape[0])/np.sqrt(A.shape[0]); uniform=abs(f@C@f)/(f@A@f)
    return rho,uniform
if __name__=='__main__':
    for M,w in [(16,1),(32,1),(32,3),(64,1),(64,3),(64,7),(128,1),(128,3),(128,7),(256,1),(256,3)]:
        U,V,l=matrices(M,w)
        assert np.max(abs(U.T@U-np.eye(w*w)))<1e-12
        assert np.max(abs(U.T@V))<1e-12
        ws=np.r_[0, np.geomspace(.01/M**2, 10, 30),-np.geomspace(.01/M**2,10,30)]
        r=np.array([score(U,V,l,x) for x in ws]); iz=r[:,0].argmax(); r0=r[0]
        print(M,w,*r0,*r[iz],ws[iz], 'max advantage',max(r[:,0]/np.maximum(r[:,1],1e-20)),flush=True)
        assert np.all(r[:,0]+1e-10>=r[:,1])
