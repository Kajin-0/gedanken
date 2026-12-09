import numpy as np
from scipy.linalg import null_space
from scipy.sparse.linalg import LinearOperator, eigsh
Y=np.array([1.,1.,2.,2.]); Z=np.array([1.,-1.,2.,-2.]); a=8.; d=1.
pos=np.vstack([np.column_stack([np.zeros(4),Y,Z]),np.column_stack([np.zeros(4),-Y,-Z]),[[d,0,0],[-d,0,0]]])
def emb(w,sign):
    w=np.r_[w,sign*w,0,0]; return w/np.linalg.norm(w)
v=emb(np.ones(4),1); by=emb(Y,-1); bz=emb(Z,-1)
w=emb(np.array([-2.,-2.,1.,1.]),-1); c=emb(np.array([-1.,-1.,1.,1.]),1)
o=(np.eye(10)[8]-np.eye(10)[9])/np.sqrt(2); e=(np.eye(10)[8]+np.eye(10)[9])/np.sqrt(2)
A=np.column_stack([v,by,bz,(w+o)/np.sqrt(2),(c+e)/np.sqrt(2),(w-o)/np.sqrt(2),(c-e)/np.sqrt(2)])
A=np.column_stack([A,null_space(A.T)])
T=v[:,None]*A[:,1:]; X=A.T@np.diag(pos[:,0])@A
def axis(u, mat, k):
    return np.moveaxis(np.tensordot(mat,u,axes=(1,k)),0,k)
def trans(u, mat):
    for k in range(u.ndim): u=axis(u,mat,k)
    return u
def W(n,ell):
    r=np.linalg.norm(pos[:,None,:]-pos[None,:,:]-np.array([0,0,n*a]),axis=-1)
    return np.exp(-r/ell)/r
def run(N, m, gap, ell=5., cutoff=40, exact=False):
    shape=(10,)*N; q=2*np.pi*m/N
    ene=np.array([0,gap,gap,gap+1,gap+1,gap+3,gap+3,gap+4,gap+4,gap+4.])
    E=np.zeros(shape); count=np.zeros(shape,dtype=np.int8); D=np.zeros(shape); O=np.zeros(shape,complex); V=np.zeros(shape)
    ws={n:W(n,ell) for n in range(-cutoff,cutoff+1) if n and n%N}
    for r in range(N):
        sh=[1]*N; sh[r]=10
        E+=ene.reshape(sh); count+=(np.arange(10)>0).astype(np.int8).reshape(sh); D+=pos[:,0].reshape(sh)
        O+=np.exp(1j*q*r)*(pos[:,1]+1j*pos[:,2]).reshape(sh)
        for s in range(r+1,N):
            k=sum(w for n,w in ws.items() if n%N==s-r)
            rho=abs(v)**2; k=k-(k@rho)[:,None]-(rho@k)[None,:]+rho@k@rho
            sh2=[1]*N; sh2[r]=sh2[s]=10; V+=k.reshape(sh2)
    zero=(0,)*N; ground=np.zeros(shape,complex);ground[zero]=1
    psi=np.zeros(shape,complex)
    for r in range(N):
        idx=[0]*N; idx[r]=1; psi[tuple(idx)]=np.exp(1j*q*r)/np.sqrt(2*N)
        idx[r]=2; psi[tuple(idx)]=1j*np.exp(1j*q*r)/np.sqrt(2*N)
    def vact(u): return trans(V*trans(u,A),A.T)
    def dip(u): return np.vdot(trans(u,A),D*trans(u,A)).real
    vp=vact(psi); dE=gap-E; good=abs(dE)>1e-12
    chi=np.zeros(shape,complex); chi[good]=vp[good]/dE[good]
    parts=[dip(np.where(count==j,chi,0)) for j in range(1,4)]
    k=sum(np.exp(1j*q*n)*w for n,w in ws.items()); J=T.T@k@T
    L=-J[2:,:2]/(ene[3:,None]-gap); C=L.conj().T@X[3:,3:]@L
    proj=-C[0,1].imag
    assert abs(parts[0]-proj)<1e-16, (parts[0],proj)
    print(N,m,gap,q,proj,parts,sum(parts),sum(parts)/proj,flush=True)
    if exact:
        dim=10**N
        def hact_flat(u,g):
            u=u.reshape(shape); return (E*u+g*vact(u)).reshape(-1)
        for g in [.1,.03,.01]:
            H=LinearOperator((dim,dim), matvec=lambda u:hact_flat(u,g), dtype=np.float64)
            ew,ev=eigsh(H,k=1+2*N,which='SA',tol=1e-12,ncv=min(dim, max(30,4*N+6)))
            ix=np.argsort(ew); ew=ew[ix]; ev=ev[:,ix]; gr=ev[:,0].reshape(shape)
            optical=trans(O*trans(gr,A),A.T).ravel(); low=ev[:,1:]; p=(low@(low.conj().T@optical)).reshape(shape); p/=np.linalg.norm(p)
            resp=dip(p)-dip(gr)
            print('exact',g,resp/g**2,'relative',resp/g**2/sum(parts)-1,'gap',ew[1]-ew[0],flush=True)
    return parts
if __name__=='__main__':
    for gap in [4.,10.,30.,100.]: run(5,1,gap)
    run(3,1,4.,exact=True)
    run(3,1,30.)
