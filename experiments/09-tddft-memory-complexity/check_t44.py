import numpy as np
from itertools import combinations
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,expm_multiply
from scipy.linalg import eigh_tridiagonal
from math import ceil

def comm(A,B):
    C=(A@B-B@A).tocsr(); C.eliminate_zeros(); return C

def norm(A):return np.max(np.abs(A.data),initial=0.)
def decomp(A,u):
    a=A.tocoo(); delta=u[a.row]-u[a.col]; mask=delta!=0
    S=coo_matrix((a.data[mask]/delta[mask],(a.row[mask],a.col[mask])),shape=A.shape).tocsr()
    D=coo_matrix((a.data[~mask],(a.row[~mask],a.col[~mask])),shape=A.shape).tocsr()
    assert norm(S+S.T)<1e-11 and norm(D-D.T)<1e-11
    return S,D
for L in (6,10,14):
    basis=[sum(1<<i for i in c) for c in combinations(range(L),L//2)]; ix={x:j for j,x in enumerate(basis)};n=len(basis)
    u=np.array([sum(((x>>i)&1)*((x>>((i+1)%L))&1) for i in range(L)) for x in basis],float); U=diags(u,format='csr');rr=[];cc=[]
    for j,x in enumerate(basis):
        for i in range(L):
            k=(i+1)%L
            if ((x>>i)&1)!=((x>>k)&1):rr.append(ix[x^(1<<i)^(1<<k)]);cc.append(j)
    K=coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(n,n)).tocsr();A=-K
    S1,D1=decomp(A,u);C1=comm(S1,U)
    H2=comm(S1,A)+.5*comm(S1,C1);S2,D2=decomp(H2,u);C2=comm(S2,U)
    H3=comm(S2,A)+.5*(comm(S1,C2)+comm(S2,C1)+comm(S1,comm(S1,A)))+comm(S1,comm(S1,C1))/6
    S3,D3=decomp(H3,u)
    errs=[norm(H+comm(S,U)-D) for H,S,D in ((A,S1,D1),(H2,S2,D2),(H3,S3,D3))]
    assert max(errs)<1e-10 and max(norm(comm(U,D)) for D in (D1,D2,D3))<1e-10
    cat=(u==0).astype(float)/np.sqrt(2)
    for D in (D1,D2,D3): assert np.linalg.norm(D@cat-cat@(D@cat)*cat)<1e-10
    for V in (8.,16.,32.,64.):
        s=1/V; Z=U+s*A; E,g=eigsh(Z,k=1,which='SA',v0=np.ones(n),tol=1e-14);g=g[:,0]; T=s*S1+s*s*S2+s**3*S3; g1=expm_multiply(T,g); p=np.dot(u,g1*g1)/L
        z0=U+s*D1+s*s*D2+s**3*D3; residual=expm_multiply(T,Z@expm_multiply(-T,cat))-z0@cat
        print('SW',L,V,'u_rot',p,'u_rot/s8',p/s**8,'remainder/s4',np.linalg.norm(residual)/s**4,'coeff_error',max(errs),flush=True)

def gauss(y,p,k):
    if len(y)<=k:return y,p
    mass=p.sum();v=np.sqrt(p/mass);old=[];diag=[];off=[]
    for j in range(k):
        old.append(v.copy());w=y*v;a=v@w;diag.append(a)
        for _ in range(2):
            for q in old:w-=q*(q@w)
        if j==k-1:break
        b=np.linalg.norm(w)
        if b<1e-14:break
        off.append(b);v=w/b
    e,Q=eigh_tridiagonal(diag,off);return e,mass*Q[0]**2

def compression(V,s,k):
    t=np.pi*(np.arange(1024)+.5)/1024; y=2*s*np.cos(t);p=np.sin(t)**2;p/=p.sum()
    # Multiple low poles (not a rank-one exceptional band); deliberately synthetic.
    lo=np.array([1e-10,.05,1.,4.,V*V/32]);lw=np.array([.1,.2,.3,.4,.5])/V**3
    lam=np.r_[V*V+2*V*y,lo,2*V*V];p=np.r_[p*(1-lw.sum()-.1/V**3),lw,.1/V**3];y=(lam-V*V)/(2*V)
    low=lam<V*V/16; ids=np.clip(np.floor((y+5)/.1).astype(int),0,99);groups=[low]+[(~low)&(abs(y)<=5)&(ids==j) for j in range(100)]+[(~low)&(y<-5),(~low)&(y>5)];Y=[];P=[]
    for j,mask in enumerate(groups):
        if mask.any():
            a,b=gauss(y[mask],p[mask],2 if j==0 or j>100 else k);Y.extend(a);P.extend(b)
    Y=np.array(Y);P=np.array(P);assert min(P)>0;assert len(P)<=100*k+6
    mom=max(abs(P@Y**j-p@y**j)/max(1,abs(p@y**j)) for j in range(3));assert mom<1e-10
    lamc=V*V+2*V*Y;assert min(lamc)>=-1e-10
    z=np.r_[V+np.linspace(-8,8,161)+1j,np.linspace(0,3*V,241)+1j,1j*np.geomspace(1,4*V,60),np.sqrt(lo)+1j]
    g=np.sum(p/(z[:,None]**2-lam),axis=1);gc=np.sum(P/(z[:,None]**2-lamc),axis=1);err=abs(gc/g-1);far=abs(z.real)<V/5
    return max(err),max(err[far]),mom,len(P),len(z),V**2*p[low].sum()
rows=[compression(V,s,k) for V in (32.,64.,128.,256.,512.) for s in (.5,1.,2.) for k in (2,3,5)]
print('synthetic',len(rows),'samples',sum(r[4] for r in rows),'maxerr',max(r[0] for r in rows),'maxfar',max(r[1] for r in rows),'maxmom',max(r[2] for r in rows),'maxnodes',max(r[3] for r in rows))
