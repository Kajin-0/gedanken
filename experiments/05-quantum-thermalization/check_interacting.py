"""Diagnostics for the interacting XXZ remote-erasure construction.
Exact rational Pauli algebra and a small finite contraction-semigroup check.
Not an infinite-volume time simulation or an independent proof.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import math, platform
import numpy as np
import scipy
from scipy.linalg import expm

# Pauli codes I=0,X=1,Y=2,Z=3. K=i[H,.] on Hermitian Pauli coefficients.
J=(F(1,2), F(1,2), F(1)); t=F(1,4); c=1-t

def add(dst,key,val):
    if val:
        dst[key]=dst.get(key,0)+val
        if not dst[key]: del dst[key]

@lru_cache(None)
def Kstring(s):
    out={}
    for j in range(len(s)-1):
        for a,J_a in enumerate(J,1):
            u,v=s[j:j+2]
            anti=[b for b in (u,v) if b and b!=a]
            if len(anti)!=1: continue
            b=anti[0]
            sign=1 if (a,b) in ((1,2),(2,3),(3,1)) else -1
            x=list(s); x[j]=a^u; x[j+1]=a^v
            add(out,tuple(x),-2*sign*J_a)
    return tuple(out.items())

def K(A):
    out={}
    for s,v in A.items():
        for s2,w in Kstring(s): add(out,s2,v*w)
    return out

def G(A,r,gamma):
    out=K(A)
    for s,v in A.items(): add(out,s,-gamma*sum(x!=0 for x in s[r:])*v)
    return out

def norm2(A): return sum(v*v for v in A.values())

# All non-overlapping ordered pairs before endpoint b; disjoint consecutive blocks.
def end_terms(n):
    # normalized coefficient before endpoint: Fendley X=Y=1/2.
    # each unpaired preceding site contributes r^2=1/4 to amplitude;
    # pair block length l contributes -(1-r^2)*r^(l-1).
    if n==0:
        yield (), F(1)
        return
    for tail,val in end_terms(n-1): yield (0,)+tail,t*val
    for l in range(2,n+1):
        for a in (1,2):
            for tail,val in end_terms(n-l):
                yield (a,)+(0,)*(l-2)+(a,)+tail,-(1-t)*F(1,2)**(l-1)*val

f=[F(1),t*t]; A=t+t*t; B=2*t*(1-t)**2-t**3
for n in range(2,81): f.append(A*f[-1]+B*f[-2])
for n in range(11):
    terms=dict(end_terms(n)); assert norm2(terms)==f[n]
assert abs(float(sum(f))-1/float(c*c))<1e-12
lam=(5+math.sqrt(297))/32
assert all(float(w)<=lam**n*(1+1e-12) for n,w in enumerate(f))
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__)
print('11 exact endpoint norm checks; generating function normalization and geometric envelope pass')
print('lambda',format(lam,'.12g'),'log slope',format(-math.log(lam),'.12g'),'overlap',float(c))

# Finite-volume truncation residual: explicit Pauli coefficients, no assumed zero commutator.
for N in range(2,10):
    Q={}
    for b in range(1,N+1):
        for s,v in end_terms(b-1): Q[s+(3,)+(0,)*(N-b)]=c*v
    assert norm2(Q)==c*c*sum(f[:N])
    kq=K(Q)
    print('finite SZM truncation',N,'norm2',format(float(norm2(Q)),'.10g'),'commutator norm',format(math.sqrt(float(norm2(kq))),'.10g'))

# Exact Taylor derivative difference through order 2r inclusive, first nonzero at 2r+1.
# Need enough sites to avoid a spurious boundary; r+2 is enough for first difference.
count=0
for r in range(1,7):
    N=r+2; O=(3,)+(0,)*(N-1); U={O:F(1)}; V=dict(U); gamma=F(3,7)
    for k in range(2*r+1):
        assert U.get(O,0)==V.get(O,0),(r,k)
        count+=1
        U=K(U); V=G(V,r,gamma)
    Kr={O:F(1)}
    for _ in range(r): Kr=K(Kr)
    expected=(-1)**(r+1)*gamma*sum(v*v for s,v in Kr.items() if any(s[r:]))
    actual=V.get(O,0)-U.get(O,0)
    assert actual==expected and actual!=0,(r,actual,expected)
    print('first differing derivative',r,2*r+1,str(actual))
print('exact shared derivative assertions',count,'first-difference assertions 6/6')

# Independent small matrix tests of finite-time dissipative Mazur inequality.
# Construct real skew K with K Q=0, positive D; augmented block exponential integrates T_t O.
rng=np.random.default_rng(20261208); worst=0.
for _ in range(100):
    n=6; Q=rng.normal(size=n); Q/=np.linalg.norm(Q); O=rng.normal(size=n); O/=np.linalg.norm(O)
    P=np.eye(n)-np.outer(Q,Q); X=rng.normal(size=(n,n)); K0=P@(X-X.T)@P
    Y=rng.normal(size=(n,n)); D=Y.T@Y/n; G0=K0-D; T=10**rng.uniform(-2,1)
    M=np.zeros((n+2,n+2)); M[:n,:n]=G0; M[n,:n]=O; M[n+1,n]=1
    W=2*(expm(T*M)@np.r_[O,0.,0.])[-1]/T**2
    lower=max(0,abs(Q@O)-(2/3)*math.sqrt(T*(Q@D@Q)/2))**2
    worst=max(worst,lower-W); assert W>=lower-2e-12
print('100 finite contraction matrix inequalities; max positive violation',format(worst,'.5g'))
print('PASS')
