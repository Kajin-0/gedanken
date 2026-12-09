"""EQG-03: deterministic nine-channel Frenkel fiber, numpy/scipy."""
import numpy as np
from scipy.linalg import eigh, null_space
Y=np.array([1.,1.,2.,2.]); Z=np.array([1.,-1.,2.,-2.]); a=8.; d=1.
pos=np.vstack([np.column_stack([np.zeros(4),Y,Z]),np.column_stack([np.zeros(4),-Y,-Z]),[[d,0,0],[-d,0,0]]])
def odd(w):
    w=np.r_[w,-w,0,0]; return w/np.linalg.norm(w)
def even(w):
    w=np.r_[w,w,0,0]; return w/np.linalg.norm(w)
v=even(np.ones(4)); by=odd(Y); bz=odd(Z)
w=odd(np.array([-2.,-2.,1.,1.])); c=even(np.array([-1.,-1.,1.,1.]))
o=(np.eye(10)[8]-np.eye(10)[9])/np.sqrt(2)
e=(np.eye(10)[8]+np.eye(10)[9])/np.sqrt(2)
A=np.column_stack([by,bz,(w+o)/np.sqrt(2),(c+e)/np.sqrt(2),(w-o)/np.sqrt(2),(c-e)/np.sqrt(2)])
A=np.column_stack([A,null_space(np.column_stack([v,A]).T)])
assert np.max(abs(A.T@A-np.eye(9)))<1e-14
T=v[:,None]*A; D=A.T@np.diag(pos[:,0])@A
V=np.column_stack([A.T@(v*pos[:,1]),A.T@(v*pos[:,2])])
assert np.max(abs(V[2:]))<1e-14
H0=np.diag([4.,4.,5.,5.,7.,7.,8.,8.,8.])
def J(q,ell=5.,N=40):
    K=np.zeros((10,10),complex)
    for n in range(1,N+1):
        r=np.linalg.norm(pos[:,None,:]-pos[None,:,:]-np.array([0,0,n*a]),axis=-1)
        W=np.exp(-r/ell)/r
        K+=np.exp(1j*q*n)*W+np.exp(-1j*q*n)*W.T
    return T.T@K@T
def coefficient(q,ell=5.):
    j=J(q,ell)
    L=-j[2:,:2]/(np.diag(H0)[2:,None]-4)
    C=L.conj().T@D[2:,2:]@L
    return -C[0,1].imag
if __name__=="__main__":
    for q in [.2,.5,.8,-.5,0.]:
        j=J(q)
        print("q",q,"K",coefficient(q))
        for g in [.1,.03,.01,.003]:
            w,X=eigh(H0+g*j)
            P=X[:,:2]@X[:,:2].conj().T
            vopt=V@np.array([1,1j]); psi=P@vopt
            R=np.vdot(psi,D@psi).real/np.vdot(psi,psi).real
            print(g,R,R/g**2,w[:2],np.vdot(psi,psi).real/np.vdot(vopt,vopt).real)
    q=.5
    for ell in [.5,.2,.1]:
        k=coefficient(q,ell); W=np.exp(-4/ell)/4
        asym=(1-1/3)**2/4*(W*np.cos(q)/20)*(W*np.sin(q)/np.sqrt(160))
        print("ell, K, asym, ratio",ell,k,asym,k/asym)
