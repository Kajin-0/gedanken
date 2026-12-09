import numpy as np
from scipy.linalg import expm, svdvals
from collections import defaultdict
I=np.eye(2); X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]); pauli=[X,Y,Z]; J=[.5,.5,1.]; h=sum(J); c=2*h

def site(r,i,A):
    return np.kron(np.kron(np.eye(2**i),A),np.eye(2**(r-i-1)))
def ham(r):
    d=2**r; H=np.zeros((d,d),complex)
    for i in range(r-1):
        for j,p in zip(J,pauli): H+=j*(site(r,i,p)@site(r,i+1,p))
    return H

def secular(r):
    d=2**r; H=ham(r); e,V=np.linalg.eigh(H); P=[V.conj().T@site(r,r-1,p)@V for p in pauli]; gaps=(e[:,None]-e[None,:]).ravel(); order=np.argsort(gaps); groups=[]
    for i in order:
        if not groups or abs(gaps[i]-gaps[groups[-1][0]])>1e-9: groups.append([i])
        else: groups[-1].append(i)
    m=1e100; minw=None; zero=None; nonzero=1e100
    for g in groups:
        a,b=np.divmod(g,d); D=2*sum(j*j for j in J)*np.eye(len(g),dtype=complex)
        for j,p in zip(J,P): D-=2*j*j*p[a[:,None],a[None,:]]*p[b[None,:],b[:,None]]
        vals=np.linalg.eigvalsh(D); w=gaps[g[0]]
        if abs(w)<1e-9:
            assert abs(vals[0])<1e-8 and vals[1]>0
            v=vals[1]; zero=float(v)
        else:
            v=vals[0]; nonzero=min(nonzero,v)
        if v<m:m=float(v);minw=float(w)
    return dict(r=r,lambda_min=m,half_time_over_gamma=float(np.log(2)/m),frequency=minw,zero_block_gap=zero,nonzero_block_gap=float(nonzero) if np.isfinite(nonzero) and nonzero<1e99 else None,groups=len(groups),largest_group=max(map(len,groups)))

# Superoperator in column-stacking order, Euclidean norm equals normalized HS induced norm.
def comm(H):
    d=len(H);return 1j*(np.kron(np.eye(d),H)-np.kron(H.T,np.eye(d)))
def damp(n,sites):
    d=2**n; D=np.zeros((d*d,d*d),complex)
    for i in sites:
        for p in pauli:
            S=site(n,i,p);D+=(np.eye(d*d)-np.kron(S.conj(),S))/4
    return D

def embedding(n,r):
    d=2**r; tail=2**(n-r); W=np.zeros((4**n,4**r),complex)
    for i in range(d):
        for j in range(d):
            a=np.zeros((d,d));a[i,j]=1; W[:,i+j*d]=np.kron(a,np.eye(tail)).ravel(order='F')/np.sqrt(tail)
    return W

def check():
    rows=[]; maxC=0; maxDef=0; maxRatio=0; maxErr=0
    for n,r in [(2,1),(3,1),(3,2),(4,2)]:
        W=embedding(n,r); P=W@W.conj().T; Q=np.eye(4**n)-P; K=comm(ham(n)); Kh=comm(ham(r)); D0=damp(n,range(r,n)); C=Q@K@W; De=C.conj().T@C
        Ddirect=sum(2*j*j*(np.eye(4**r)-np.kron(site(r,r-1,p).conj(),site(r,r-1,p))) for j,p in zip(J,pauli))
        maxC=max(maxC,np.linalg.norm(De-Ddirect)); assert np.linalg.norm(D0@C-C)<1e-10;assert np.linalg.norm(De-Ddirect)<1e-10
        defect=Q@K@Q@C-C@Kh;maxDef=max(maxDef,svdvals(defect)[0]);assert svdvals(defect)[0]<=5*c*c+1e-9
        for g in [8.,32.,128.]:
            for s in [.1,1.]:
                t=g*s/c**2; full=expm(t*(K-g*D0)); approx=W@expm(t*(Kh-De/g))@W.conj().T; err=svdvals(full-approx)[0];bound=np.exp(-g*t)+4*c/g+6*c**3*t/g**2
                assert err<=bound+1e-10
                maxRatio=max(maxRatio,err/bound);maxErr=max(maxErr,err);rows.append(dict(n=n,r=r,gamma=g,s=s,error=float(err),bound=float(bound)))
    return dict(approximation_cases=len(rows),max_boundary_dissipator_error=maxC,max_intertwining_defect=maxDef,max_error_over_bound=maxRatio,max_error=maxErr,rows=rows)
if __name__=='__main__':
    import json
    result={'secular':[secular(r) for r in range(1,8)],'uniform_approximation':check(),'status':'PASS'}
    print(json.dumps(result,indent=2))
