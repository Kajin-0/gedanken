import numpy as np
from datetime import datetime, timezone
from math import sqrt
rng=np.random.default_rng(20261208)
print('start_utc',datetime.now(timezone.utc).isoformat())
# Direct operator commutator + dyadic identity on full joint states. Virtual
# broadcasting is simulated as covariant isometries/channels with qubit outputs.
# charge-bounded memory, initial state arbitrary; use random charge-block unitary
# between memory and stationary qubit. This tests general covariant emission,
# not specifically the subset from detection instruments. 
def hermrand(n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return x@x.conj().T

def Ucov(E):
    U=np.zeros((len(E),len(E)),complex)
    for e in sorted(set(E)):
        idx=np.where(E==e)[0];x=rng.normal(size=(len(idx),len(idx)))+1j*rng.normal(size=(len(idx),len(idx)));q,r=np.linalg.qr(x); U[np.ix_(idx,idx)]=q
    return U

def lift(A,others):return np.kron(A,np.eye(others))
raiseop=np.array([[0,0],[1,0]],complex)
def blockZ(indices,N):
    Z=np.zeros((2**N,2**N),complex)
    for i in indices:Z+=np.kron(np.kron(np.eye(2**i),raiseop),np.eye(2**(N-i-1)))
    return Z/len(indices)
def Q(r,Z):return float(np.trace(r@(Z.conj().T@Z+Z@Z.conj().T)).real/2)
def emit(r,d,pre,U,anc):
    # order: prior remotes, C, fresh R -> prior remotes, C, R -> prior remotes, R, C
    X=np.kron(r,anc); V=np.kron(np.eye(pre),U);X=V@X@V.conj().T
    return X.reshape(pre,d,2,pre,d,2).transpose(0,2,1,3,5,4).reshape(pre*2*d,pre*2*d)
maxvi=0.;cutcount=0;cases=0;minratio=1e99
# 32 full four-step random covariant sequences incl degeneracy and non-equally-spaced spectra.
for k in range(32):
    energies=np.array(([0,1],[0,0,1,1],[0,1,2],[0,.3,1,1.3,2])[k%4]);d=len(energies);W=energies.max()-energies.min();N=4
    r=hermrand(d);r/=np.trace(r);states=[r];Us=[];ancs=[]
    for t in range(N):
        U=Ucov((energies[:,None]+np.arange(2)).reshape(-1));anc=np.diag([.65,.35])
        Us.append(U);ancs.append(anc);r=emit(r,d,2**t,U,anc);states.append(r)
    # final remote density
    out=r.reshape(2**N,d,2**N,d).trace(axis1=1,axis2=3)
    z=[blockZ([t],N) for t in range(N)];av=[float(np.trace(out@x).real) for x in z]
    for n in [1,2]:
        for l in range(0,N,2*n):
            cut=l+n;end=l+2*n; left=blockZ(range(l,cut),cut);ZL=lift(left,d)
            right=blockZ(range(n),n); B=np.kron(right,np.eye(d))
            # Future pullback by direct channel basis evaluation (linear).
            A=np.zeros((d,d),complex)
            for i in range(d):
                for j in range(d):
                    x=np.zeros((d,d),complex);x[i,j]=1
                    for t in range(n):x=emit(x,d,2**t,Us[cut+t],ancs[cut+t])
                    A[j,i]=np.trace(x@B)
            H=np.diag(energies-(energies.max()+energies.min())/2)
            assert np.linalg.norm(H@A-A@H-A)<1e-10
            A0=np.kron(np.eye(2**cut),A);rr=states[cut]
            zleft=blockZ(range(l,cut),N);zright=blockZ(range(cut,end),N)
            D=Q(out,zleft-zright);local=Q(rr,ZL-A0)
            expectation=abs(np.trace(rr@A0));rhs=expectation**2/W**2
            maxvi=max(maxvi,local-D,rhs-local)
            assert D+1e-10>=local>=rhs-1e-10
            cutcount+=1
    # exact dyadic identity and global sum of actual cut lower bounds
    lhs=0.; q0=.5
    for n in [1,2]:
        diffs=[Q(out,blockZ(range(l,l+n),N)-blockZ(range(l+n,l+2*n),N)) for l in range(0,N,2*n)]
        lhs+=sum(diffs)/len(diffs)/4
    assert abs(lhs-(q0-Q(out,blockZ(range(N),N))))<1e-10
    cases+=1
print(f'{cases} random full covariant emission sequences; {cutcount} cut pullback/commutator checks; dyadic identities PASS; max positive violation {maxvi:.3g}')
# width <2 gap: exact trace norm of the first mode, arbitrary output degeneracy.
def mode1(r,E):
    X=r.copy();X[np.abs(E[:,None]-E[None,:]-1)>1e-9]=0
    return np.linalg.svd(X,compute_uv=False).sum()
maxvi=0.
for i in range(300):
    E=np.array(([0,1],[0,0,1,1],[0,.3,1,1.3],[0,0,.3,1,1,1.3])[i%4]);d=len(E)
    r=hermrand(d);r/=np.trace(r);U=Ucov((E[:,None]+np.arange(2)).reshape(-1));anc=np.diag(rng.dirichlet([1,1]));out=U@np.kron(r,anc)@U.conj().T
    rc=out.reshape(d,2,d,2).trace(axis1=1,axis2=3);rs=out.reshape(d,2,d,2).trace(axis1=0,axis2=2)
    u=mode1(r,E);v=mode1(rc,E);a=abs(rs[1,0]);err=v*v+a*a-u*u
    maxvi=max(maxvi,err);assert u<=.5+1e-10 and err<1e-10
print(f'300 narrow-span covariant joint-emission mode-tradeoff checks PASS; max positive violation {maxvi:.3g}')
print('end_utc',datetime.now(timezone.utc).isoformat())
