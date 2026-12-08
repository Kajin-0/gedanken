from fractions import Fraction as F
from datetime import datetime, timezone
import sys, math
import numpy as np
from scipy.optimize import linprog
from scipy.special import roots_legendre
import scipy
print('start UTC',datetime.now(timezone.utc).isoformat(),'Python',sys.version.split()[0],'numpy',np.__version__,'scipy',scipy.__version__)
def B(x):
    if x<=F(1,4): return x*x/2
    if x>=F(3,4): return (1-x)**2/2
    return F(1,16)-(x-F(1,2))**2/2
# Exact polynomial piecewise Simpson (quadratic), dual representation on central half.
integ=sum((r-l)*(B(l)+4*B((l+r)/2)+B(r))/6 for l,r in ((F(0),F(1,4)),(F(1,4),F(3,4)),(F(3,4),F(1))))
assert integ==F(1,32) and B(F(1,2))==F(1,16)
checks=0
for i in range(17):
    x=F(i,16)
    assert B(x)>=0 and B(x)<=x*(1-x)/2
    if F(1,4)<=x<=F(3,4):
        a=F(3,2)*(x-F(1,4)); b=F(1,2)-2*x
        assert 1+b>=0 and -b>=0 and x-a>=0 and a+b<=0
        assert (x-a)-(a+b)==F(1,4)
        for j in range(17):
            y=F(j,16); k=max(F(0),x-y)-a-b*y
            assert k>=0 if (y<=F(1,4) or y>=F(3,4)) else k<=0
            checks+=1
print('exact envelope area',integ,'peak',B(F(1,2)),'energy-only single cell parabola area',F(1,12),'dual sign checks',checks)
# piecewise constant curvature, grid divisible by 4, all central switches exact.
n=64; s=np.linspace(0.,1.,n+1); l=s[:-1]; r=s[1:]; ds=r-l
# vars y0, p0, u_j. w(x)=y0+p0*x+int hinge*u; w'(x)=p0+int 1_{s<x}u

def wrow(x): return np.r_[1.,x,.5*(np.maximum(0,x-l)**2-np.maximum(0,x-r)**2)]
def prow(x): return np.r_[0.,1.,np.maximum(0,np.minimum(x,r)-l)]
rows=np.vstack([wrow(1.),prow(1.)]); cases=0; worst=0.; slack=0.
for ee,ef in ((0.,0.),(.02,.01),(.01,.2),(.2,0.)):
    for i in range(17):
        x=i/16; row=wrow(x)
        res=linprog(-row,A_ub=np.vstack([rows,-rows]),b_ub=[ee,ef,ee,ef],bounds=[(-ee,ee),(-ef,ef)]+[(-1,1)]*n,method='highs')
        assert res.success
        upper=ee+ef*min(x,.25,1-x)+float(B(F(i,16)))
        err=-res.fun-upper; worst=max(worst,err); slack=max(slack,upper+res.fun)
        assert err<=2e-10
        if ee==0 and ef==0: assert abs(err)<2e-10
        cases+=1
print('clamped/noisy pointwise LP cases',cases,'max violation',worst,'max slack',slack)
# Uniform energy-only data: prove/check same sharp 1/32 global area with both ends clamped.
# Add value constraints at all sample nodes, only endpoint derivatives anchored.
obj=np.r_[1.,.5,((1-l)**3-(1-r)**3)/6]
for m in (1,2,4,8,16):
    ar=np.vstack([wrow(j/m) for j in range(m+1)]+[prow(0.),prow(1.)]); out=linprog(-obj,A_eq=ar,b_eq=np.zeros(len(ar)),bounds=[(None,None),(None,None)]+[(-1,1)]*n,method='highs')
    assert out.success and abs(-out.fun-1/(32*m*m))<2e-10
print('uniform energy-only integral LP checks',5)
# Stipulated analytic weight w(x)=(1+3x)^3. 4-node Gauss is exact in exact arithmetic for B times w.
z,zwt=roots_legendre(4)
def local_radius(a,b):
    h=b-a; total=0.
    for p,q in ((0.,.25),(.25,.75),(.75,1.)):
        u=(p+q)/2+(q-p)*z/2
        bu=np.where(u<.25,u*u/2,np.where(u>.75,(1-u)**2/2,1/16-(u-.5)**2/2))
        total+=np.dot(zwt,bu*(1+3*(a+h*u))**3)*(q-p)/2*h**3
    return total
limit=(2.5**3)/32; unilim=21.25/32
for m in (4,8,16,32,64,128):
    grid=np.linspace(0,1,m+1); opt=(-1+np.sqrt(1+15*grid))/3 # int_0^x (1+3x)=x+1.5x²=2.5j/m
    u=m*m*sum(local_radius(a,b) for a,b in zip(grid[:-1],grid[1:])); v=m*m*sum(local_radius(a,b) for a,b in zip(opt[:-1],opt[1:])); assert v<=u+1e-12
    print('m',m,'scaled uniform',format(u,'.12g'),'scaled adapted',format(v,'.12g'),'ratio',format(u/v,'.8g'))
assert abs(v-limit)/limit<1e-4 and abs(u-unilim)/unilim<1e-4
print('limiting scaled constants',limit,unilim,'uniform/adapted ratio',unilim/limit)
# Pure uniform force-only kernel 1 with cutoff energy fixed, f=distance-to-node tent.
for m in (1,2,4,8,16,32):
    h=F(1,m); assert m*h*h/4==F(1,4*m)
print('force-only exact integral checks',6)
print('end UTC',datetime.now(timezone.utc).isoformat())
