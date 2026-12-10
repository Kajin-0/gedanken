"""Deterministic finite channel-order/cyclic-lift checks for D02.
Analytic direct integral and Cauchy averaging are not replaced by sampling.
"""
from pathlib import Path
import hashlib,json,math
import numpy as np


def reduce(X,d,D):return np.trace(X.reshape(d,D,d,D),axis1=1,axis2=3)


def check(eigenvalues):
    d=len(eigenvalues);sigma=np.diag(eigenvalues);threshold=sum(1/x for x in eigenvalues)
    N=math.ceil(threshold-1e-12);I=np.eye(d);v=I.ravel()
    JP=np.kron(sigma,I)
    Jpsi=(N*JP-np.outer(v,v))/(N-1)
    e,V=np.linalg.eigh(Jpsi)
    assert e.min()>-1e-12
    kraus=[math.sqrt(float(e[k]))*V[:,k].reshape(d,d) for k in range(d*d) if e[k]>1e-12]
    r=len(kraus);D=1+(N-1)*r
    code=[]
    V0=np.zeros((d*D,d),complex);V0[np.arange(d)*D,np.arange(d)]=1;code.append(V0)
    for n in range(1,N):
        W=np.zeros_like(V0)
        for a,K in enumerate(kraus):W[np.arange(d)*D+1+(n-1)*r+a,:]=K
        code.append(W)
    stacked=np.concatenate(code,axis=1)
    orth=float(np.linalg.norm(stacked.conj().T@stacked-np.eye(N*d),2))
    # Spectral isometries of the cyclic shift, one rank-d block per k.
    F=[sum(np.exp(2j*math.pi*k*n/N)*code[n] for n in range(N))/math.sqrt(N) for k in range(N)]
    error=0.
    for a in range(d):
        for b in range(d):
            X=np.outer(V0[:,a],V0[:,b].conj())
            pinched=sum(W@(W.conj().T@X@W)@W.conj().T for W in F)
            target=sigma*(a==b)
            error=max(error,float(np.linalg.norm(reduce(pinched,d,D)-target,2)))
    below=float(np.linalg.eigvalsh((N-1)*JP-np.outer(v,v)).min())
    assert orth<1e-11 and error<1e-11 and below < -1e-10
    return {'target_eigenvalues':list(eigenvalues),'Tr_sigma_inverse':threshold,'N':N,
        'Kraus_rank_Psi':r,'finite_bath_dimension':D,'isometry_orthogonality_error':orth,
        'replacement_error_all_matrix_units':error,'N_minus_1_CP_min_eigenvalue':below,
        'N_CP_min_eigenvalue':float(np.linalg.eigvalsh(N*JP-np.outer(v,v)).min())}


if __name__=='__main__':
    reports=[check([.25,.75]),check([math.sqrt(2)-1,2-math.sqrt(2)]),check([1/3,1/3,1/3])]
    print(json.dumps({'status':'PASS finite cyclic construction and Choi threshold checks; not independent validation',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'numpy_version':np.__version__,'reports':reports,
        'limits':'Infinite-dimensional self-adjointness and exact Cauchy integral are analytic. No actual experiment or stable-law classification established.'},indent=2))
