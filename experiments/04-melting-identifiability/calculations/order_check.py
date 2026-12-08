from fractions import Fraction as F
from math import isqrt
from datetime import datetime,timezone
import sys
print('Python',sys.version.split()[0], 'start',datetime.now(timezone.utc).isoformat())
def sqrt_interval(n,scale=10**16):
    k=isqrt(n*scale**2)
    return F(k,scale),F(k+1,scale)
a,b=sqrt_interval(10); c,d=sqrt_interval(6); e,f=sqrt_interval(15)
# theta = log((sqrt(10)+sqrt(6))/2); r = exp(-2 theta) = 4-sqrt(15)
rlo,rhi=4-f,4-e
xlo,xhi=(a+c)/2,(b+d)/2
preflo=2*(1+1/b)*(xlo-1)/(xlo+1)
prefhi=2*(1+1/a)*(xhi-1)/(xhi+1)
def bounds(N):
    lo,hi=preflo,prefhi
    for n in range(1,N+1):
        lo*=((1-rhi**n)/(1+rhi**n))**2
        hi*=((1-rlo**n)/(1+rlo**n))**2
    lo*=max(F(0),1-4*rhi**(N+1)/(1-rhi))
    return lo,hi
previous=(F(0),F(2))
for n in (1,2,4,8,16):
    lo,hi=bounds(n)
    assert previous[0]<=lo<=hi<=previous[1]
    previous=(lo,hi)
    print('N',n,'D interval (rounded display)',float(lo),float(hi),'width',float(hi-lo))
assert F(1,2)<lo<=hi<1
assert hi-lo<F(1,10**12)
assert 2*lo>1 and hi<1
print('primary jump interval',float(2*lo),float(2*hi))
print('coincident jump interval',float(3*lo),float(3*hi))
# exact geometric relative separation and Lipschitz pressure bound in units beta_c
for k in (2,4,8,12,16,32):
    t=F(1,2**k)
    rel=t/(1-t)
    assert rel>0 and rel<=F(1,3)
    assert (1-t)*hi<1
    print('t',str(t),'relative temperature separation in beta',str(rel),'relative T separation',str(t),'norm per site',str(2*t))
print('end',datetime.now(timezone.utc).isoformat())
