"""Finite component diagnostics for no-mark filter and mixed Gaussian/Poisson law.
Not a proof or arbitrary-channel numerical optimization."""
import math, platform
from itertools import product
from datetime import datetime, timezone
import numpy as np
from scipy.special import factorial
from scipy.linalg import expm
rng=np.random.default_rng(20261208)
def psqrt(A):
    v,U=np.linalg.eigh(A); return (U*np.sqrt(np.maximum(v,0)))@U.conj().T
def tensor(A,k):
    out=np.ones((1,1),complex)
    for _ in range(k):out=np.kron(out,A)
    return out
# Direct tensor coefficients, compare no-mark operator (S^2)^tensor k
err=0.; count=0
for j in range(60):
    B=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); R=B.conj().T@B;R*=rng.uniform(0,1)/np.linalg.norm(R,2)
    S=psqrt(np.eye(2)-R);T=np.vstack([S,psqrt(R)])
    z=(rng.normal(size=2)+1j*rng.normal(size=2))*.3
    for k in range(1,5):
        strings=list(product(range(4),repeat=k)); keep=[i for i,w in enumerate(strings) if max(w)<2]
        psi=tensor(z.reshape(2,1),k).ravel()/math.sqrt(math.factorial(k));out=tensor(T,k)@psi
        expected=tensor((S@z).reshape(2,1),k).ravel()/math.sqrt(math.factorial(k))
        diff=np.linalg.norm(out[keep]-expected);err=max(err,diff);assert diff<1e-12
        count+=1
print('tensor no-mark checks',count,'max error',format(err,'.9g'))
# Truncated coherent no-mark vector: exact infinite coefficient tested with tail control.
N=64;k=np.arange(N);err=0.;count=0
for _ in range(200):
    eta=rng.uniform(0,1); z=(rng.normal()+1j*rng.normal())*.7
    psi=np.exp(-abs(z)**2/2)*z**k/np.sqrt(factorial(k)); filt=(1-eta)**(k/2)*psi
    target=np.exp(-eta*abs(z)**2/2)*np.exp(-(1-eta)*abs(z)**2/2)*(math.sqrt(1-eta)*z)**k/np.sqrt(factorial(k))
    diff=np.linalg.norm(filt-target);err=max(err,diff);assert diff<1e-12;count+=1
print('coherent filter checks',count,'max vector error',format(err,'.9g'))
# Two independently controlled modes, first vacuum, second thermal; scalar isotropic target.
J=np.array([[0.,1.],[-1.,0.]]); Om=np.kron(np.eye(2),J);err=0.;count=0
for _ in range(1000):
    eta=rng.uniform(0,.95);g,h=rng.uniform(0,2,2); nin=rng.uniform(.01,3); nout=rng.uniform(0,8)
    t=g/math.sqrt(1-eta); X=np.hstack([t*np.eye(2),h*np.eye(2)]); Vin=np.diag([.5,.5,nin+.5,nin+.5]);Vout=(nout+.5)*np.eye(2)
    P=Vout-X@Vin@X.T+ .5j*(J-X@Om@X.T)
    th=h*h*nin+max(0,t*t+h*h-1)
    e=np.linalg.eigvalsh(P)[0];diff=abs(e-(nout-th));err=max(err,diff);assert diff<1e-12
    count+=1
print('two-mode covariance / scalar threshold checks',count,'max eigenvalue error',format(err,'.9g'))
# Independent marginals feasible, joint infeasible.
eta=.5;g=1.;nout=.25;t=g/math.sqrt(1-eta)
assert g*g<=1+nout and 0<=eta<=1 and nout<t*t-1
print('marginal counterexample: eta',eta,'gain',g,'target occupation',nout,'joint minimum',t*t-1)
for e in (.1,.25,.5,.75,.9): print('unit gain minimum occupation',e,format(e/(1-e),'.9g'))
print('Python',platform.python_version(),'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
