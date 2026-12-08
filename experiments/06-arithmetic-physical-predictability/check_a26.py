"""A26 finite diagnostics: exact reverse-path realization, suffix control, and code fidelity.
Do not treat finite atomic examples as evidence of pure AC spectral existence.
"""
import datetime, hashlib, platform
import numpy as np
import scipy
from scipy.linalg import null_space
rng = np.random.default_rng(20261208)
counts = dict(suffix_contraction=0, gram_conservation=0, local_unitary=0,
              reverse_realization=0, forward_capture=0, block_stitching=0,
              dual_certificate=0, finite_code_polar=0)

def sqrt_psd(A):
    w, V = np.linalg.eigh((A+A.conj().T)/2)
    assert min(w)>-2e-11
    return (V*np.sqrt(np.maximum(w,0.)))@V.conj().T

def random_matrix(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))

def unitary_map(A,B):
    G = (A.conj().T@A+B.conj().T@B)/2
    w,V = np.linalg.eigh((G+G.conj().T)/2)
    pos=w>1e-12
    if np.any(pos):
        R=V[:,pos]/np.sqrt(w[pos]); X=A@R; Y=B@R
        Xfull=np.column_stack([X,null_space(X.conj().T)])
        Yfull=np.column_stack([Y,null_space(Y.conj().T)])
        return Yfull@Xfull.conj().T
    return np.eye(A.shape[0],dtype=complex)

for trial in range(120):
    n=int(rng.integers(4,14)); d=int(rng.integers(1,min(5,n)+1)); N=int(rng.integers(3,20))
    e=random_matrix(n,1)[:,0]; e/=np.linalg.norm(e)
    theta=rng.uniform(-np.pi/2,np.pi/2,n); m=int(rng.integers(1,100))
    E=np.array([e*np.exp(1j*(m+j)*theta) for j in range(N)])
    a=random_matrix(N,d)
    inc=E[:,:,None]*a[:,None,:]
    S=np.concatenate([np.cumsum(inc[::-1],axis=0)[::-1],np.zeros((1,n,d),complex)])
    S*=rng.uniform(.15,.98)/max(np.linalg.norm(x,2) for x in S)
    assert max(np.linalg.norm(x,2) for x in S)<=1+1e-12
    counts['suffix_contraction']+=1
    M=[sqrt_psd(np.eye(d)-x.conj().T@x) for x in S]
    rev=[]; chain=np.zeros((n,d),complex); mem=np.eye(d,dtype=complex)
    for j in range(N-1,-1,-1):
        z=E[j]; old=np.vstack([z.conj()@S[j+1],M[j+1]]); new=np.vstack([z.conj()@S[j],M[j]])
        assert np.linalg.norm(old.conj().T@old-new.conj().T@new)<2e-11
        counts['gram_conservation']+=1
        W=unitary_map(old,new); rev.append((z,W))
        assert np.linalg.norm(W.conj().T@W-np.eye(d+1))<2e-10
        assert np.linalg.norm(W@old-new)<2e-10
        counts['local_unitary']+=1
        x=z.conj()@chain; out=W@np.vstack([x,mem]); chain+=np.outer(z,out[0]-x); mem=out[1:]
    assert np.linalg.norm(chain-S[0])<2e-9 and np.linalg.norm(mem-M[0])<2e-9
    counts['reverse_realization']+=1
    chain=np.eye(n,dtype=complex); mem=np.zeros((d,n),complex)
    for z,W in rev[::-1]:
        x=z.conj()@chain; out=W.conj().T@np.vstack([x,mem]); chain+=np.outer(z,out[0]-x); mem=out[1:]
    assert np.linalg.norm(mem-S[0].conj().T)<2e-9
    assert np.linalg.norm(chain.conj().T@chain+mem.conj().T@mem-np.eye(n))<2e-9
    counts['forward_capture']+=1

# Block stitching bound on synthetic paths with chosen endpoint approximants.
for _ in range(200):
    n,d=8,3; K=int(rng.integers(2,40)); eps=float(rng.uniform(.001,.1)); C=float(rng.uniform(1,5))
    T=random_matrix(n,d); T/=np.linalg.norm(T,2)
    chunks=[]
    for j in range(K):
        err=random_matrix(n,d); err*=eps/(K*np.linalg.norm(err,2))
        endpoint=T/K+err
        middle=random_matrix(n,d); middle*=C/K/np.linalg.norm(middle,2)
        chunks.append([endpoint-middle,middle])
    x=np.array([q for block in chunks for q in block]); suffix=np.cumsum(x[::-1],axis=0)[::-1]
    assert np.linalg.norm(suffix[0]-T,2)<=eps+1e-11
    assert max(np.linalg.norm(q,2) for q in suffix)<=1+eps+C/K+1e-11
    counts['block_stitching']+=1

# Finite BV annihilation certificate, direct summation by parts.
for _ in range(240):
    n=int(rng.integers(3,15)); N=int(rng.integers(2,40)); E=random_matrix(n,N); E/=np.linalg.norm(E,axis=0)
    g=random_matrix(n,1)[:,0]; g/=np.linalg.norm(g)
    h=np.array([g-E[:,j]*np.vdot(E[:,j],g) for j in range(N)])
    h=np.vstack([h,g]); lam=h[:-1]-h[1:]
    a=random_matrix(N,1)[:,0]; inc=(E*a).T; S=np.cumsum(inc[::-1],axis=0)[::-1]; S/=max(np.linalg.norm(q) for q in S)
    # <g,S_0> = <g-h_0,S_0> + sum <h_(j-1)-h_j,S_j> with appropriate telescoping bound.
    # General safe factor 2 via prefix rather than suffix summation.
    assert abs(np.vdot(g,S[0]))<=2*np.sum(np.linalg.norm(lam,axis=1))+1e-11
    counts['dual_certificate']+=1

for _ in range(160):
    n=12; d=int(rng.integers(1,7)); r=int(rng.integers(1,n+1));
    V=np.linalg.qr(random_matrix(n,d))[0]; A=np.linalg.qr(random_matrix(n,r))[0]; P=A@A.conj().T
    X=P@V; U,w,Yh=np.linalg.svd(X,full_matrices=False); pos=w>1e-10
    W=(U[:,pos])@Yh[pos,:]; Q=V.conj().T@P@V
    assert np.linalg.norm(W.conj().T@V-sqrt_psd(Q))<2e-7
    assert np.linalg.norm(W,2)<=1+1e-11
    counts['finite_code_polar']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__)
print('seed',20261208,counts,'total',sum(counts.values()),'PASS')
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
