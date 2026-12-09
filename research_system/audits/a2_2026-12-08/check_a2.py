"""Exact rational checks of A2 robust arc criterion (finite test, not proof)."""
from fractions import Fraction as F
from itertools import product, combinations
from math import floor, ceil


def centered(x):
    return x - floor(x + F(1, 2))


def good_arc(xs, r):
    ys = sorted(x % 1 for x in xs)
    gaps = [b-a for a,b in zip(ys,ys[1:])] + [1 + ys[0] - ys[-1]]
    return max(gaps) >= 1-r


def brute_continuous(b, v, delta, r):
    # The shortest arc test changes truth value only when a pair difference
    # crosses an integer or an integer +/- r. Include exact boundary points.
    cuts = {-delta, delta}
    for i,j in combinations(range(len(b)), 2):
        a, slope = b[i]-b[j], v[i]-v[j]
        if not slope:
            continue
        lo, hi = sorted((a-slope*delta, a+slope*delta))
        for k in range(floor(lo)-1,ceil(hi)+2):
            for z in (F(k), k-r, k+r):
                e = (z-a)/slope
                if -delta <= e <= delta:
                    cuts.add(e)
    pts = sorted(cuts)
    probes = pts + [(a+b)/2 for a,b in zip(pts,pts[1:])]
    return all(good_arc([a+s*e for a,s in zip(b,v)],r) for e in probes)


def criterion(b,v,delta,r):
    x = [centered(a) for a in b]
    return max(x[i]-x[j]+delta*abs(v[i]-v[j]) for i,j in product(range(len(b)),repeat=2)) <= r


count = 0
for x,y in product([F(i,8) for i in range(8)], repeat=2):
    for u,v in product(range(-2,3), repeat=2):
        for r,delta in product([F(1,8), F(1,3),F(3,8)], [F(0),F(1,16),F(1,4),F(3,4)]):
            b, slopes = [F(0),x,y], [0,u,v]
            assert brute_continuous(b,slopes,delta,r) == criterion(b,slopes,delta,r), (b,slopes,delta,r)
            count+=1
print('continuous scalar uncertainty exact rational cases:',count)
prod_count=0
for N in range(1,5):
    subsets=list(product([0,1],repeat=N))
    for xs in product([F(i,8) for i in range(8)],repeat=N):
        phases=[sum((a*b for a,b in zip(xs,bits)), F(0)) for bits in subsets]
        for r in (F(1,8),F(1,3),F(3,8)):
            assert good_arc(phases,r)==(sum(abs(centered(x)) for x in xs)<=r), (xs,r)
            prod_count+=1
print('product spin nominal exact rational cases:',prod_count)
print('PASS')
