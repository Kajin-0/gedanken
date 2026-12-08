from fractions import Fraction as F
from functools import lru_cache
from datetime import datetime, timezone
import sys

print('Python', sys.version.split()[0], 'start UTC', datetime.now(timezone.utc).isoformat())
S = F(1)

def hinge(x, a):
    return max(F(0), x-a)

def rounded(x, a, w):
    t=x-a
    if t <= -w: return F(0)
    if t >= w: return t
    return (t+w)**2/(4*w)

def locate(f, width, noisy):
    # Every rejected closed cell has a certified strict upper bound < S.
    # All point evaluations are rational; actual error is no larger than delta.
    calls=0
    for k in range(1, 20):
        n=2**k; h=F(1,n); delta=S*h*h/16 if noisy else F(0)
        @lru_cache(None)
        def oracle(i):
            return f(i*h) + (delta if i%2==0 else -delta)
        cells=[]
        for i in range(n):
            upper=(oracle(i+2)-oracle(i+1)-oracle(i)+oracle(i-1)+4*delta)/h
            if upper>=S: cells.append(i)
        calls+=oracle.cache_info().misses
        assert cells
        lo=F(min(cells),n); hi=F(max(cells)+1,n)
        if hi-lo<=width:
            return lo,hi,k,calls,len(cells)
    raise AssertionError('test cap reached; no claim of general finite cap')

count=0; maxcalls=0; maxstage=0
for a in (F(1,3),F(1,2),F(5,7)):
    for q in (0,1,8):
        def f(x): return hinge(x,a)+F(3,4)*hinge(x,F(1,8))+q*x*x/2
        for width in (F(1,16),F(1,64),F(1,256)):
            lo,hi,k,calls,retained=locate(f,width,True)
            assert lo<=a<=hi and hi-lo<=width
            count+=1; maxcalls=max(maxcalls,calls); maxstage=max(maxstage,k)
            print('regular',str(a),q,str(width),'bracket',str(lo),str(hi),'stage',k,'calls',calls,'retained',retained)
print('regular cases',count,'max stage',maxstage,'max calls',maxcalls)
prev=-1
for w in (F(1,8),F(1,32),F(1,128),F(1,512)):
    a,b=F(1,4),F(3,4)
    def f(x): return hinge(x,a)+rounded(x,b,w)
    def g(x): return rounded(x,a,w)+hinge(x,b)
    r=locate(f,F(1,16),False); t=locate(f,F(1,16),True)
    for lo,hi,*_ in (r,t): assert lo<=a<=hi and hi-lo<=F(1,16)
    assert t[2]>=prev; prev=t[2]
    points=sorted(set([F(-1),F(2),a-w,a,a+w,b-w,b,b+w]))
    err=max(abs(f(x)-g(x)) for x in points)
    assert err==w/4
    print('distractor',str(w),'exact stage',r[2],'noisy stage',t[2],'exact calls',r[3],'noisy calls',t[3],'sup gap',str(err))
print('all frozen gates passed; 27 regular, 8 distractor runs, 4 swap checks')
print('end UTC',datetime.now(timezone.utc).isoformat())
