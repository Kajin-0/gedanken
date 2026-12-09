"""EQG-02 finite-ring check (numpy/scipy), no external data."""
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import diags, kron, eye, csr_matrix

def check(Q,U=1,t=1,Eg=4,L=121,alpha=np.pi/4):
    ey,ez,dp,dm=np.eye(4)
    o=(dp-dm)/np.sqrt(2); e=(dp+dm)/np.sqrt(2)
    Y=np.column_stack([np.cos(alpha)*ey+np.sin(alpha)*o,
                       np.cos(Q)*ez+1j*np.sin(Q)*e])
    P=Y@Y.conj().T
    D=np.diag([0,0,1,-1])
    S=np.array([[-1,0,0,0],[0,-1,0,0],[0,0,0,1],[0,0,1,0]])
    assert np.max(np.abs(S@P@S-P.conj()))<1e-14
    h=diags([-t*np.ones(L-1),np.full(L,Eg+2*t),-t*np.ones(L-1)],
            [-1,0,1],format="lil")
    h[0,-1]=h[-1,0]=-t
    R=csr_matrix(([1.],([0],[0])),shape=(L,L))
    H=kron(h.tocsr(),eye(4))-U*kron(R,csr_matrix(P))
    w,X=eigh(H.toarray(),subset_by_index=[0,2])
    V=np.zeros((4*L,2),complex); V[:2,:]=np.eye(2)
    A=X[:,:2].conj().T@V
    G=A.conj().T@A
    DD=X[:,:2].conj().T@(kron(eye(L),csr_matrix(D))@X[:,:2])
    C=A.conj().T@DD@A
    f0=U/np.hypot(U,2*t)
    G0=f0*np.diag([np.cos(alpha)**2,np.cos(Q)**2])
    c=f0*np.cos(alpha)*np.cos(Q)*np.sin(alpha)*np.sin(Q)
    C0=np.array([[0,1j*c],[-1j*c,0]])
    en=Eg+2*t-np.hypot(U,2*t)
    assert np.max(abs(w[:2]-en))<1e-8
    assert np.max(abs(G-G0))<1e-8 and np.max(abs(C-C0))<1e-8
    E=np.array([1/np.cos(alpha),1j/np.cos(Q)])
    r=np.vdot(E,C@E).real/np.vdot(E,G@E).real
    assert abs(r+np.sin(alpha)*np.sin(Q))<1e-8
    g=np.vdot(E,G@E).real/(f0*np.vdot(E,E).real)
    assert abs(r)+g<=1+1e-8
    return [Q,U,w[0],w[1]-w[0],r,g,np.max(abs(G-G0)),np.max(abs(C-C0))]

if __name__=="__main__":
    for q,u in [(0,1),(.37,1),(-.37,1),(np.pi/4,1),(.37,.5)]:
        print(check(q,u))
