import numpy as np
import math, mpmath as mp
from scipy.optimize import brentq
from numpy.polynomial.chebyshev import chebvander
K0=1/1365; alpha=K0/(1024*101)
# Pointwise trace lower and derivative bound; exact identity cos(2theta).
checks=0; mintrace=1.; maxder=0.
t=np.linspace(0,1,10001)
for k in (1,2,3,4,8,16,32,64,128):
    v=chebvander(2*t-1,k-1)/np.sqrt(k)
    tr=np.sum(v*v,axis=1); mintrace=min(mintrace,tr.min());assert tr.min()>=7/64-1e-14 and tr.max()<=1+1e-13
    checks+=len(t)
# Rational basis partial fraction identity at high precision, use smaller alpha for feasible demonstration.
# Full theoretical alpha has m0=32, tested too with precision scaling.
mp.mp.dps=250
maxerr=mp.mpf(0); maxcoef=mp.mpf(0); rationalchecks=0
for k in (1,4,8,16):
    m0=math.ceil(max(math.log(16/alpha,3),math.log2(16/alpha))); N=2*(k+m0+1)
    for offset in (mp.mpf(1)/3,mp.mpf(2)/3):
        delta=[mp.mpf(1)/16+(j+offset)/(16*N) for j in range(N)]
        P=[mp.mpf(1)]
        for z in delta:
            P=[P[0]]+[P[j]+z*P[j-1] for j in range(1,len(P))]+[z*P[-1]]
        P=P[:N//2+1]
        def pm(t):return mp.sqrt(mp.mpf(2)/3)*sum((-1)**j*mp.binomial(2*j,j)/4**j*((2*t-1)/3)**j for j in range(m0+1))
        fac=[]
        for j,z in enumerate(delta):
            x=-1/z; fac.append(pm(x)*mp.polyval(P[::-1],x)/mp.fprod(1-zz/z for l,zz in enumerate(delta) if l!=j))
        A=[[fac[l]*mp.chebyt(j,-2/delta[l]-1)/mp.sqrt(k) for l in range(N)] for j in range(k)]
        amax=max(abs(x) for row in A for x in row);maxcoef=max(maxcoef,mp.log10(amax)/N);assert amax<=mp.mpf(1000)**N
        for tt in (0,mp.mpf(1)/100,mp.mpf(1)/4,mp.mpf(1)/2,mp.mpf(3)/4,1):
            vals=[mp.sqrt(1+tt)*mp.fsum(A[j][l]/(1+delta[l]*tt) for l in range(N)) for j in range(k)]
            exact=[mp.chebyt(j,2*tt-1)/mp.sqrt(k) for j in range(k)]; er=mp.sqrt(mp.fsum((x-y)**2 for x,y in zip(vals,exact)));maxerr=max(maxerr,er);assert er<=alpha;rationalchecks+=1
# Finite free-ring Gram; small sampling subset across q, verify gap domination and norm.
gchecks=0; max_ratio=0.; max_Rgap=0.; max_Kerr=0.
for L in (130,258,514,1026):
    momentum=2*np.pi*np.arange(L)/L; eps=-2*np.cos(momentum); f=(eps<0).astype(float)
    for qi in sorted(set((int(np.ceil(L/4)),int((L/4+L/3)/2),int(np.floor(L/3))))):
        q=2*np.pi*qi/L; g=4*np.sin(q/2)**2; D=np.roll(eps,-qi)-eps; a=D*(f-np.roll(f,-qi))/L/g; lam=D**2
        _,inv=np.unique(np.round(lam,10),return_inverse=True);aa=np.bincount(inv,weights=a);ll=np.bincount(inv,weights=lam)/np.bincount(inv);sel=aa>1e-14;aa=aa[sel];ll=ll[sel]
        mus=[];rs=[]
        for lo,hi in zip(ll[:-1],ll[1:]):
            mu=brentq(lambda x:np.sum(aa/(x-ll)),lo+1e-13,hi-1e-13); rr=1/np.sum(aa/(mu-ll)**2);assert rr<=128*np.pi*(hi-lo)+1e-12;max_Rgap=max(max_Rgap,rr/(hi-lo));mus.append(mu);rs.append(rr)
        mus=np.array(mus);rs=np.array(rs); ww=2/((mus+1)*(mus+2)*(mus+3));K=np.dot(ww,rs);Kd=np.dot([1,-2,1],[-1/np.sum(aa/(ll+y)) for y in (1,2,3)]);max_Kerr=max(max_Kerr,abs(K-Kd))
        for k in (1,2,4,8,16,32):
            v=chebvander(2/(1+mus)-1,k-1)/np.sqrt(k); G=v.T@((ww*rs)[:,None]*v); tr=np.trace(G); assert tr>=7*K/64-1e-12
            bound=128*np.pi*(169*np.pi/(6*k)+12*32*np.pi*3*k*k/L)
            val=np.linalg.norm(G,2);assert val<=bound;max_ratio=max(max_ratio,val/bound);gchecks+=1
print('trace samples',checks,'min trace',mintrace,'rational basis checks',rationalchecks,'max basis error',mp.nstr(maxerr,10),'max log10 coeff/N',mp.nstr(maxcoef,10),'Gram checks',gchecks,'max Gram/bound',max_ratio,'max R/gap',max_Rgap,'max curvature error',max_Kerr)
