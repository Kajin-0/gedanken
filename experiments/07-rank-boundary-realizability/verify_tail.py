import numpy as np
from math import factorial
from datetime import datetime, timezone
import sys
rng=np.random.default_rng(20261208)
# One-mark Stinespring contraction, with an orthogonal total-number flag.
# Scalar signal direction suffices for testing the truncation/norm ingredient.
checks=0; worst=0.; gram_worst=0.
for trial in range(120):
    kmax=16; nmax=36; r=10.**rng.uniform(0,5)
    j=int(rng.integers(0,6)); W=int(rng.integers(0,10))
    keep=(np.arange(kmax+1)>=j)&(np.arange(kmax+1)<=j+W)
    f=rng.normal(size=kmax+1)+1j*rng.normal(size=kmax+1); f/=np.linalg.norm(f)
    q=np.sum(abs(f[~keep])**2)
    blocks=[]
    for l in range(kmax+nmax+1):
        ns=np.arange(max(0,l-kmax),min(nmax,l)+1)
        V=rng.normal(size=(4,len(ns)))+1j*rng.normal(size=(4,len(ns)))
        V/=np.linalg.norm(V,2)
        blocks.append((ns,l-ns,V))
    for t in np.linspace(-2,2,17):
        coef=np.array([t**n/np.sqrt(float(factorial(n))) for n in range(nmax+1)])
        A=np.array([np.sqrt(r)*V@(coef[ns]*f[ks]) for ns,ks,V in blocks]); B=np.array([np.sqrt(r)*V@(coef[ns]*f[ks]*keep[ks]) for ns,ks,V in blocks])
        cap=np.sqrt(r*q)*np.exp(t*t/2); err=np.linalg.norm(A-B); ratio=err/cap
        assert ratio<=1+1e-12; worst=max(worst,ratio)
        # Block Gram difference bound after summing over the flag.
        GA=A.T@A.conj(); GB=B.T@B.conj()
        cap2=(np.linalg.norm(A)+np.linalg.norm(B))*err
        if cap2>0:
            gr=np.linalg.svd(GA-GB,compute_uv=False).sum()/cap2
            assert gr<=1+1e-12; gram_worst=max(gram_worst,gr)
        checks+=1
print('random sector truncation cases',checks,'max norm ratio',worst,'max Gram ratio',gram_worst)
# Algebraic stretched exponential implication (normalized constants only).
for p in [2,3,4,8]:
    for L in [16,64,256,1024]:
        W=int(np.ceil((2*L)**(1/p)))
        # exp(-W**p) <= exp(-2 L), use logs to avoid underflow.
        assert W**p>=2*L
        print('p',p,'log r',L,'W',W,'normalized width lower proxy',L/(W+1)**2)
print('completed',datetime.now(timezone.utc).isoformat(),'Python',sys.version.split()[0],'NumPy',np.__version__)
