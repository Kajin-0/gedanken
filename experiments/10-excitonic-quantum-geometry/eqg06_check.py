"""Filled-band independent-particle optical emulator. NumPy only."""
import numpy as np

alpha=.71; U=.8; t=1.; Eg=4.; ED=6.; d=1.; beta=1.
A=np.sqrt(U/np.hypot(U,2*t)); EX=Eg+2*t-np.hypot(U,2*t)
# four central pairs: y0, z0, z+2, z-2; one side pair
I=np.eye(10); pairs=[(I[2*j]+I[2*j+1])/np.sqrt(2) for j in range(5)]
ty,t0,tp,tm,o=[(I[2*j]-I[2*j+1])/np.sqrt(2) for j in range(5)]
e=pairs[4]; v=pairs[0]/np.sqrt(2)+pairs[1]/2+(pairs[2]+pairs[3])/(2*np.sqrt(2))
w1=np.cos(alpha)*ty+np.sin(alpha)*o
w2=t0/np.sqrt(2)+(tp+tm)/2
w3=(tp-tm)/2+e/np.sqrt(2)
W=np.column_stack([w1,w2,w3]); P=W@W.T; P0=np.outer(v,v)
h=EX*P+ED*(I-P-P0)
y0=z0=np.sqrt(2)*beta*A
x=np.array([0]*8+[np.sqrt(2)*d,-np.sqrt(2)*d]); y=np.array([y0,-y0]+[0]*8); z=np.array([0,0]+[z0,-z0]*3+[0,0]); n=np.array([0,0,0,0,2,2,-2,-2,0,0])
D=np.diag(x); perm=[1,0,3,2,7,6,5,4,9,8]; inv=I[:,perm]
assert np.max(abs(inv@h@inv-h))<1e-12
assert np.max(abs(W.T@W-np.eye(3)))<1e-12 and np.max(abs(W.T@v))<1e-12
assert np.max(abs(D@v))==0
assert np.max(abs(np.linalg.eigvalsh(h)-np.array([0]+[EX]*3+[ED]*6)))<1e-12

def matrices(q):
    V=np.column_stack([y*v,z*v])*np.exp(1j*q*n[:,None]); K=P@V
    G=K.conj().T@K; C=K.conj().T@D@K
    b=np.diag([np.cos(alpha),np.cos(q)]); dx=np.array([[0,1j*d*np.sin(alpha)*np.sin(q)],[-1j*d*np.sin(alpha)*np.sin(q),0]])
    return G,C,beta**2*A**2*b@b,beta**2*A**2*b@dx@b

# Explicit N-cell second-quantized one-pair transition amplitudes: physical site basis
# translated clusters partition all 10*N orbitals. Filled valence = one occupied orbital/cluster.
def ring(N,m):
    q=2*np.pi*m/N; dim=10*N
    F=np.zeros((dim,N)); Z=np.zeros((dim,3*N)); xx=np.zeros(dim); yy=np.zeros(dim); zz=np.zeros(dim); phase=np.zeros(dim,complex)
    for R in range(N):
        inds=((R+n)%N)*10+np.arange(10)
        F[inds,R]=v; Z[np.ix_(inds,np.arange(3*R,3*R+3))]=W
        xx[inds]=x; yy[inds]=y; zz[inds]=z; phase[inds]=np.exp(1j*q*(R+n))
    assert np.max(abs(F.T@F-np.eye(N)))<1e-12
    assert np.max(abs(Z.T@Z-np.eye(3*N)))<1e-12
    assert np.max(abs(F.T@Z))<1e-12
    K=np.stack([Z.T@((phase*p)[:,None]*F) for p in [yy,zz]],axis=-1)
    DX=Z.T@(xx[:,None]*Z); DV=F.T@(xx[:,None]*F); assert np.max(abs(DV))==0
    G=np.einsum('ahi,ahj->ij',K.conj(),K)/N
    C=np.einsum('ahi,ab,bhj->ij',K.conj(),DX,K)/N
    return G,C

if __name__=='__main__':
    err=np.zeros(2); rerr=np.zeros(2); cases=0
    for q in np.linspace(-np.pi,np.pi,257):
        G,C,G0,C0=matrices(q); err=np.maximum(err,[np.max(abs(G-G0)),np.max(abs(C-C0))])
    for N in [5,7,16,32]:
        for m in range(N):
            G,C=ring(N,m); _,_,G0,C0=matrices(2*np.pi*m/N); rerr=np.maximum(rerr,[np.max(abs(G-G0)),np.max(abs(C-C0))]); cases+=1
    print('A^2',A*A,'EX',EX,'local spectrum',np.linalg.eigvalsh(h))
    print('257 local Q checks: G/C errors',err)
    print(cases,'filled-band ring checks: G/C errors',rerr)
    print('max physical orbital hopping offset',max(abs(n[i]-n[j]) for i,j in zip(*np.where(abs(h)>1e-12))))
    assert max(err)<1e-12 and max(rerr)<1e-12
