"""Exact modular checks of A3 diagonal local recurrence; no floating point."""
from itertools import product, combinations
from random import Random
import sys, hashlib, datetime
Q=128
rng=Random(20261208)
def center(z): return (z+Q//2)%Q-Q//2
def arc(z):
    z=sorted(set(t%Q for t in z))
    return Q-max([b-a for a,b in zip(z,z[1:])]+[z[0]+Q-z[-1]])
def bits(n): return range(1<<n)
def width(N,terms,coef,A):
    B=((1<<N)-1)^A
    def energy(x): return sum(c for s,c in zip(terms,coef) if x&s==s)
    return max(arc([energy(y|x) for x in bits(N) if x&A==x]) for y in bits(N) if y&B==y)
counts={"mobius_necessary":0,"l1_sufficient":0,"star_exact":0,"local_vs_global":0,"pauli_wrap":0}
for N in range(2,6):
    terms=[sum(1<<i for i in S) for k in range(1,min(N,3)+1) for S in combinations(range(N),k)]
    for _ in range(300):
        A=rng.randrange(1,1<<N)
        # uniform broad coefficients plus deliberately small values for nonvacuous tests
        coeff=[rng.randrange(Q) if _%2 else rng.randrange(-3,4) for s in terms]
        w=width(N,terms,coeff,A)
        # Exact equivalence of zero radius and touching terms vanishing mod Q.
        active=[(s,c) for s,c in zip(terms,coeff) if s&A]
        if w<Q/2:
            assert all(abs(center(c))<=2**s.bit_count()*w for s,c in active)
            counts['mobius_necessary']+=1
        l1=sum(abs(center(c)) for s,c in active)
        if l1<Q/2:
            assert w<=l1
            counts['l1_sufficient']+=1
for N in range(2,7):
    terms=[1]+[1|(1<<i) for i in range(1,N)]
    for _ in range(600):
        coef=[rng.randrange(-6,7) if _%2 else rng.randrange(Q) for s in terms]
        w=width(N,terms,coef,1)
        b=[center(c) for c in coef]
        # exact star formula below quarter-circle threshold
        pred=max(abs(b[0]+sum(min(c,0) for c in b[1:])),abs(b[0]+sum(max(c,0) for c in b[1:])))
        assert (w<=31)==(pred<=31)
        if w<=31: assert w==pred
        counts['star_exact']+=1
for N in range(2,11):
    terms=[1<<i for i in range(N)]; coef=[Q//8]*N
    assert width(N,terms,coef,1)==Q//8
    if N>=4: assert width(N,terms,coef,(1<<N)-1)>=Q//2
    counts['local_vs_global']+=1
# (Z1+Z2+Z1Z2)/4 gives global phase despite noninteger Pauli coefficients.
vals=[Q//4*(z1+z2+z1*z2) for z1,z2 in product((-1,1),repeat=2)]
assert arc(vals)==0 and Q//4%Q!=0
counts['pauli_wrap']+=1
print('python',sys.version.split()[0], 'seed',20261208,'denominator',Q)
print('timestamp_utc',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('sha256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print(counts,'total',sum(counts.values()))
print('PASS')
