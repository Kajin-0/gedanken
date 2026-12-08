"""Finite diagnostics for weak multiphoton noise coefficient, not channel optimization."""
import math, platform
import numpy as np
import scipy
from scipy.linalg import expm
from scipy.stats import binom, poisson
from itertools import product
rng=np.random.default_rng(20261208)
def power(A,k):
    X=np.ones((1,1),complex)
    for _ in range(k): X=np.kron(X,A)
    return X
def sqrt_psd(A):
    l,v=np.linalg.eigh(A);return (v*np.sqrt(np.maximum(l,0)))@v.conj().T
# Check probability of losing every particle using the tensor isometry,
# against the second-quantized effect, on random symmetric states.
worst=0;count=0
for _ in range(10):
    M=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));R=M@M.conj().T; R*=rng.uniform(.1,.95)/np.linalg.norm(R,2)
    V=np.vstack([sqrt_psd(R),sqrt_psd(np.eye(2)-R)])
    for k in range(1,6):
        strings=np.array(list(product(range(2),repeat=k)))
        n=strings.sum(axis=1); coeff=rng.normal(size=k+1)+1j*rng.normal(size=k+1)
        v=coeff[n]/np.sqrt([math.comb(k,int(j)) for j in n]); v/=np.linalg.norm(v)
        out=power(V,k)@v
        all_lost=np.array([all(j>=2 for j in s) for s in product(range(4),repeat=k)])
        prob=np.linalg.norm(out[all_lost])**2
        theory=np.vdot(v,power(np.eye(2)-R,k)@v).real
        err=abs(prob-theory);worst=max(worst,err);assert err<1e-12;count+=1
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__)
print('multiparticle loss-effect checks',count,'max absolute error',format(worst,'.9g'))
# For scalar coherent-to-count, use a finite oscillator to test the
# constructed passive counting channel, with mean occupation s for every k.
D=72;a=np.diag(np.sqrt(np.arange(1,D)),1);worst=0.;cases=0
for eta in (.25,.5,1.):
    # thinning matrix: output row n, input column j
    n,j=np.indices((D,D)); thin=binom.pmf(n,j,eta)
    for k in (1,2,4,8):
        for s in (.001,.01):
            p=np.zeros(D);p[0]=1-s/k;p[k]=s/k
            coefficient=(1-(1-eta)**k)/k
            for z in (0.,.2,.8,1.2):
                U=expm(z*(a.T-a));diag=(abs(U)**2)@p;actual=thin@diag
                target=poisson.pmf(np.arange(D),eta*z*z)
                tv=.5*(np.abs(actual-target).sum()+poisson.sf(D-1,eta*z*z))
                assert tv<=s*coefficient+1e-12
                if z==0: worst=max(worst,abs(tv-s*coefficient));assert abs(tv-s*coefficient)<1e-12
                cases+=1
print('constructed passive channel count-TV checks',cases,'max baseline error',format(worst,'.9g'))
for k in (1,2,4,8,16,100):
    print('equal mean occupation coefficient, eta=.5, k',k,format((1-2.**(-k))/k,'.10g'))
print('PASS')
