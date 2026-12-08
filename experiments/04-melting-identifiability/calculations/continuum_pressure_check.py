from fractions import Fraction as F
from math import comb, factorial, floor
from random import Random
from collections import Counter
from datetime import datetime, timezone
import sys, mpmath as mp
mp.mp.dps=60
print('start',datetime.now(timezone.utc).isoformat(),'python',sys.version.split()[0],'mpmath',mp.__version__)
def m(x): return mp.mpf(x.numerator)/x.denominator if isinstance(x,F) else mp.mpf(x)
def terms(L,b,z):
    out=[F(1)]
    for n in range(1,L+1):
        integ=sum(F(comb(n-1,j)*b**(n-1-j)*(1-b)**j)*max(F(0),F(L-n+1)-F(j,2))**n for j in range(n))/factorial(n)
        assert integ>0
        out.append(z**n*integ)
    return out
count=tailcount=0; maxwidth=mp.mpf(0)
for b in (1,2,4):
    e=mp.log(b); B=1+e; R=mp.mpf('1.5')
    for z in (F(1,4),F(1),F(4)):
        zz=m(z); lo=mp.mpf(0);hi=zz*mp.exp(B)+1
        for _ in range(240):
            mid=(lo+hi)/2
            if zz*(b*mp.exp(-mid)+(1-b)*mp.exp(-R*mid))>mid:lo=mid
            else:hi=mid
        p=(lo+hi)/2
        for L in (4,8,16,32,64):
            t=terms(L,b,z); Z=sum(t); pL=mp.log(m(Z))/L
            lower=L/(m(L)+R)*pL
            upper=pL+zz*mp.exp(B)*e*5*R/(2*L)
            assert lower-p<=mp.mpf('1e-45') and p-upper<=mp.mpf('1e-45')
            count+=1;maxwidth=max(maxwidth,upper-lower)
            for k in range(min(L,5)+1):
                lam=zz*mp.exp(B)*L
                actual=m(sum(t[k+1:]))
                # Taylor remainder <= exp(lam)*lam^(k+1)/(k+1)!
                bound=mp.exp(lam)*lam**(k+1)/factorial(k+1)
                assert actual<=bound
                tailcount+=1
            if L==64: print('rod',b,str(z),'bulk',mp.nstr(p,12),'finite',mp.nstr(pL,12),'lower',mp.nstr(lower,12),'upper',mp.nstr(upper,12))
print('pressure cases',count,'tail cases',tailcount,'max width',mp.nstr(maxwidth,12))
# Exact phase average: a pair with coordinate separation t is split by random grid of period L with probability min(1,t/L).
# Enumerate all constant-partition phase intervals, independently in each axis.
from itertools import product, combinations
rng=Random(20261208); gcount=0; paircount=0
for d in (1,2):
    for trial in range(20):
        L=F(4);R=F(3,2);pts=[tuple(F(rng.randrange(0,80),10) for _ in range(d)) for _ in range(12)]
        occ=Counter(tuple(floor(t) for t in x) for x in pts); S2=sum(n*n for n in occ.values())
        pairs=[(x,y) for x,y in combinations(pts,2) if sum((a-b)**2 for a,b in zip(x,y))<=R**2]
        axes=[]
        for j in range(d):
            cuts=sorted({F(0),L,*[x[j]%L for x in pts]})
            axes.append([((a+b)/2,(b-a)/L) for a,b in zip(cuts,cuts[1:])])
        observed=[F(0)]*len(pairs)
        for phase in product(*axes):
            s=[v[0] for v in phase];weight=F(1)
            for _,w in phase:weight*=w
            for k,(x,y) in enumerate(pairs):
                if any(floor((a-h)/L)!=floor((b-h)/L) for a,b,h in zip(x,y,s)):observed[k]+=weight
        for (x,y),got in zip(pairs,observed):
            same=F(1)
            for a,b in zip(x,y):same*=max(F(0),1-abs(a-b)/L)
            assert got==1-same;paircount+=1
        assert sum(observed)<=F(5**d,2)*S2*min(F(1),d*R/L)
        gcount+=1
print('geometry configurations',gcount,'exact pair comparisons',paircount)
print('end',datetime.now(timezone.utc).isoformat())
