from fractions import Fraction
from itertools import product
from math import exp, log, log1p, sqrt, factorial
import numpy as np
from scipy.optimize import brentq

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def spectra(nodes,a=1):
    p=[0]*a+[1,-1]
    for c,m in nodes:
        for _ in range(m+1): p=mul(p,[-1,c])
    A=[max(v,0) for v in p]; B=[max(-v,0) for v in p]
    A[0]+=1; B[0]+=1
    return A,B

def raw(a,c,k): return sum(Fraction(v*n**k,c**n) for n,v in enumerate(a))
def lz(a,beta): return log(sum(v*exp(-beta*n) for n,v in enumerate(a)))
def tail_bound(u,m):
    if u==0:return 0.
    z=log(2)+2*u+(m+1)*log(u)-log(factorial(m+1))
    return min(2*u,float(np.logaddexp(0,z)))
q=10; kc=log(1+sqrt(q)); edges=[(0,1),(0,2),(1,3),(2,3)]
counts=[0]*5
for s in product(range(q),repeat=4): counts[sum(s[i]!=s[j] for i,j in edges)]+=1
assert sum(counts)==10000
cases=[[(2,m)] for m in [0,1,2,4,6,8]]+ [[(4,2)],[(8,2)],[(16,2)],[(2,2),(4,2)]]
checks=0; ratios=[]; maxrootres=0
for nodes in cases:
    A,B=spectra(nodes); D=len(A)-1; J=D+1
    assert A[0]==B[0]==1 and sum(A)==sum(B)
    for c,m in nodes:
        for k in range(m+1): assert raw(A,c,k)==raw(B,c,k)
        # independent finite graph: sum visible configurations by mismatch count;
        # calculate full density-of-states polynomials (hidden spectra traced).
        za=[0]*(4*(J+D)+1); zb=za.copy()
        for w,num in enumerate(counts):
            pa=[1]; pb=[1]
            for e in range(4):
                pa=mul(pa,A);pb=mul(pb,B if e<w else A)
            for i,val in enumerate(pa):za[i+w*J]+=num*val
            for i,val in enumerate(pb):zb[i+w*J]+=num*val
        for k in range(m+1):assert raw(za,c,k)==raw(zb,c,k)
        for beta in np.linspace(max(.001,log(c)-.7),log(c)+.7,141):
            err=abs(lz(A,beta)-lz(B,beta)); Bnd=tail_bound(abs(beta-log(c))*D/2,m)
            assert err<=Bnd+1e-12
            checks+=1
            if Bnd>1e-12:ratios.append(err/Bnd)
    K=lambda b:b*J+lz(A,b)-lz(B,b)
    r=brentq(lambda b:K(b)-kc,0,kc/(J-D)+1e-6,xtol=1e-14)
    r0=kc/J; maxrootres=max(maxrootres,abs(K(r)-kc))
    assert abs(r-r0)>1e-9
    print('case',nodes,'D',D,'states',sum(A),'J',J,'beta0',r0,'beta1',r,'T0',1/r0,'T1',1/r,'shift pct',100*(r0/r-1))
    if nodes==[(4,2)]:print('spectra',A,B,'Z',raw(A,4,0),'mean',raw(A,4,1)/raw(A,4,0),'var',raw(A,4,2)/raw(A,4,0)-(raw(A,4,1)/raw(A,4,0))**2)
print('exact graph mismatch counts',counts,'moment envelope checks',checks,'max ratio',max(ratios),'max root residual',maxrootres)
