import numpy as np
from scipy.special import gammaln, logsumexp
from scipy.optimize import brentq
from scipy.integrate import quad
from itertools import combinations
from math import ceil, sqrt, log, exp, pi, comb

def rod_poly(m,r):
    ns=np.arange((m-1)//r+2); avail=m-(r-1)*(ns-1)
    coeff=np.zeros(len(ns)); n=ns[1:]; A=avail[1:]
    coeff[1:]=gammaln(A+1)-gammaln(n+1)-gammaln(A-n+1)
    return ns,coeff

def Q(ns,co,mu,h):return logsumexp(co+ns*(mu+log(h)))
def mean(ns,co,mu,h):
    v=co+ns*(mu+log(h));return np.dot(ns,np.exp(v-logsumexp(v)))
# Lattice free-box tile with r-1 empty layers. h=1/k exactly.
max_ratio=0;minmargin=1e9;count=0
for k in [10,20,100,200]:
    h=1/k; bp=1+h;bm=1-h
    for L in [4,16,64]:
        m=k*L;ns,co=rod_poly(m,k);tile=L+(k-1)*h
        for p in [.5,2,10]:
            mu=log(p)+p
            lo=bm*Q(ns,co,mu-log(bm),h)/tile
            hi=bp*Q(ns,co,mu-log(bp),h)/L
            plainlo=bm*Q(ns,co,mu,h)/tile;plainhi=bp*Q(ns,co,mu,h)/L
            assert plainlo-1e-10<=lo<=p+1e-10 and p<=hi+1e-10<=plainhi+1e-10
            # independent infinite grid EOS
            ph=brentq(lambda u: np.expm1(h*u)-exp(mu)*h*exp(-(k-1)*h*u),0,p*2+1)
            assert Q(ns,co,mu,h)/tile-1e-10<=ph<=Q(ns,co,mu,h)/L+1e-10
            minmargin=min(minmargin,p-lo,hi-p);count+=1
            if L==64 and p==10: print('pressure',k,L,p,lo,hi,(hi-lo)/p,plainhi-plainlo)
print('pressure cases',count,'min margin',minmargin)
# Canonical Legendre brackets. Lower pressure envelope pL = b-/tile log Q(...), upper pU similarly.
count=0;minmargin=1e9
for k in [10,20,100,200]:
    h=1/k;L=64;m=k*L;ns,co=rod_poly(m,k)
    def conjugate(rho,b,vol):
        fac=b/vol
        if rho>=fac*ns[-1]:return np.inf
        shift=log(b)
        mu=brentq(lambda mu:fac*mean(ns,co,mu-shift,h)-rho,-100,1000)
        return rho*mu-fac*Q(ns,co,mu-shift,h)
    for rho in [.2,.5,.8,.9,.95]:
        lo=conjugate(rho,1+h,L);hi=conjugate(rho,1-h,L+(k-1)*h)
        f=rho*(log(rho/(1-rho))-1)
        assert lo-1e-10<=f<=hi+1e-10
        count+=1;minmargin=min(minmargin,f-lo,hi-f)
        print('canonical',k,rho,lo,hi,f,(hi-lo)/rho)
print('canonical cases',count,'min margin',minmargin)
# Restrict conjugation to an independent compact interval containing the exact maximizer.
# Rod cells with site density rstar>rho and free interval length v.
for k,rho in [(10,.9),(10,.95),(20,.95)]:
    h=1/k; L=64; ns,co=rod_poly(k*L,k); rstar=(1+rho)/2; v=(1/rstar-1)/2
    left=-2/rho;right=(2-rstar*log(v))/(rstar-rho)
    def restricted(b,vol):
        fac=b/vol;shift=log(b)
        deriv=lambda mu:rho-fac*mean(ns,co,mu-shift,h)
        mu=left if deriv(left)<=0 else (right if deriv(right)>=0 else brentq(deriv,left,right))
        return rho*mu-fac*Q(ns,co,mu-shift,h)
    lo=restricted(1+h,L);hi=restricted(1-h,L+(k-1)*h)
    f=rho*(log(rho/(1-rho))-1)
    assert lo<=f+1e-10 and f<=hi+1e-10
    print('compact repair',k,rho,left,right,lo,hi,(hi-lo)/rho)
# 2D independent count polynomial by bitmask deletion recursion; distance-restricted n=2 exact continuum reference.
from functools import lru_cache

def graph_coeff(m,h,b):
    pts=np.array([(i*h,j*h) for i in range(m) for j in range(m)])
    d=np.linalg.norm(pts[:,None,:]-pts[None,:,:],axis=2)
    masks=[sum(1<<j for j in range(len(pts)) if d[i,j]<b-1e-12) for i in range(len(pts))]
    for i in range(len(masks)):masks[i]|=1<<i
    @lru_cache(None)
    def rec(mask):
        if not mask:return (1,)
        i=(mask&-mask).bit_length()-1
        a=rec(mask&~(1<<i));c=rec(mask&~masks[i]);out=[0]*max(len(a),len(c)+1)
        for j,v in enumerate(a):out[j]+=v
        for j,v in enumerate(c):out[j+1]+=v
        return tuple(out)
    return rec((1<<len(pts))-1),d

def pair_below(L,R):
    if R<=0:return 0.
    if R>=sqrt(2)*L:return L**4/2
    # unordered two-particle volume; difference coordinates in 4 quadrants
    f=lambda x:(L-x)*(L*min(L,sqrt(max(0,R*R-x*x)))-min(L,sqrt(max(0,R*R-x*x)))**2/2)
    pts=[sqrt(R*R-L*L)] if L<R<sqrt(2)*L else None
    return 2*quad(f,0,min(L,R),points=pts,epsabs=1e-12,epsrel=1e-12)[0]
count=0;minmargin=1e9
for m in [3,4,5,6]:
    for h in [.2,.35,.5]:
        L=m*h;delta=sqrt(2)*h
        minus,dist=graph_coeff(m,h,1-delta);plus,_=graph_coeff(m,h,1+delta)
        mid,_=graph_coeff(m,h,1)
        get=lambda x,i:x[i] if i<len(x) else 0
        n2=L**4/2-pair_below(L,1)
        lo=h**4*get(plus,2);hi=h**4*get(minus,2)
        assert lo-1e-10<=n2<=hi+1e-10
        # count phase-like order Q=pair distance >= R. Both exclusion and threshold shifted.
        d=dist[np.triu_indices(m*m,1)]
        for R in [1.,1.2,1.5,2.]:
            exact=L**4/2-pair_below(L,max(1,R));lo=h**4*np.sum(d>=max(1,R)+delta-1e-12);hi=h**4*np.sum(d>=max(1,R)-delta-1e-12)
            assert lo-1e-10<=exact<=hi+1e-10
            minmargin=min(minmargin,exact-lo,hi-exact);count+=1
        print('2D graph',m,h,'mid coefficients',mid,'N2 interval',h**4*get(plus,2),n2,h**4*get(minus,2))
print('restricted 2D pair cases',count,'min margin',minmargin)
# Illustrative dense 3D relative bound using pressure scale only (not actual counts)
# Given unknown pressure p, simple common-Q bracket ratio R=((1+delta)/(1-delta))^d*(tile/L)^d.
# exact geometric upper bound on width relative to p: R-1.
for h,L in [(0.001,100),(0.0001,1000),(0.00001,10000)]:
    d=3;delta=sqrt(d)*h;pad=(ceil(1/h)-1)*h
    R=((1+delta)/(1-delta)*(1+pad/L))**d
    print('3D planning',h,L,'vertices',(round(L/h))**3,'ratio minus one',R-1,'pressure width at 11.5712',11.5712*(R-1))
# FCC cell lower pressure, canonical compact search interval at rho=1.0376
rho=1.0376;site=sqrt(2)/1.05**3;vol=4*pi/3*(.025)**3
print('FCC',site,vol,'mu upper',(2-site*log(vol))/(site-rho),'mu lower',-2/rho)
