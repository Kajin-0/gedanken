from fractions import Fraction as F
from math import isqrt
import numpy as np
# Exact rational endpoint operations; square roots enclosed on a 10^-30 grid.
S=10**30
class I:
    def __init__(self,a,b=None): self.a=F(a);self.b=F(a if b is None else b);assert self.a<=self.b
    def __add__(x,y):
        y=y if isinstance(y,I) else I(y);return I(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return I(-x.b,-x.a)
    def __sub__(x,y):return x+- (y if isinstance(y,I) else I(y))
    def __rsub__(x,y):return I(y)+-x
    def __mul__(x,y):
        y=y if isinstance(y,I) else I(y);p=[a*b for a in (x.a,x.b) for b in (y.a,y.b)];return I(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=y if isinstance(y,I) else I(y);assert y.a*y.b>0;return x*I(1/y.b,1/y.a)
    def __rtruediv__(x,y):return I(y)/x
    def sqrt(x):
        assert x.a>=0
        def floorroot(v):return isqrt(v.numerator*S*S//v.denominator)
        return I(F(floorroot(x.a),S),F(floorroot(x.b)+1,S))
x=I(F(3,2));a=I(F(11,10));budget=(1/(a*a)+1/(a*(x*x+a*a).sqrt()))/20
lower=[]
for j in range(200):
    s=I(F(200+j,200),F(201+j,200));A=x*x-a*a-4*s*s;B=2*x*a
    R=(A*A+B*B).sqrt();p=((R+A)/2).sqrt();q=((R-A)/2).sqrt();D=(x+p)*(x+p)+(a+q)*(a+q)
    eig=2*(a+q)/(a*D)-2/(D.sqrt()*(x*x+a*a).sqrt());assert eig.a>F(9,100);lower.append(eig.a)
assert budget.b<F(66,1000)
print('exact-rational interval bins',len(lower),'minimum lower',float(min(lower)),'budget upper',float(budget.b),'strict margin',float(min(lower)-budget.b))
# Check arbitrary real noncommuting oscillator matrices with shared poles and rank-deficient residues.
rng=np.random.default_rng(42); worst=0.;worstrank=0;cases=0
for d in (2,4,7):
  for k in (2,3,5):
    for trial in range(8):
      n=d+trial+2; y=rng.integers(-3,4,n).astype(float); B=rng.normal(size=(n,d)); Q,_=np.linalg.qr(B); w=np.linspace(-1.5,1.5,k)+1.1j
      G=np.array([Q.T@((1/(z-y))[:,None]*Q) for z in w]); K=np.block([[(G[i]-G[j].conj().T)/(w[j].conjugate()-w[i]) for j in range(k)] for i in range(k)])
      X=np.vstack([Q.T/(z-y)[None,:] for z in w]); E=np.linalg.norm(K-X@X.conj().T,2);rank=np.count_nonzero(np.linalg.svd(K,compute_uv=False)>1e-10)
      nmin=sum(np.linalg.matrix_rank(Q[y==v]) for v in set(y));assert rank<=nmin;assert E<1e-12;worst=max(worst,E);worstrank=max(worstrank,rank);cases+=1
print('mixed Gram cases',cases,'max norm discrepancy',worst,'max measured rank',worstrank)
from scipy.linalg import eigh, eigh_tridiagonal
from itertools import combinations
# One low pole retained exactly; positive two-node Gauss on each high bin.
def quad(y,p,k=2):
    if len(y)<=k:return y,p
    mass=p.sum();v=np.sqrt(p/mass);prev=np.zeros_like(v);a=[];b=[];beta=0
    for i in range(k):
        w=y*v-beta*prev;al=v@w;a.append(al);w-=al*v
        if i==k-1:break
        beta=np.linalg.norm(w)
        if beta<1e-14:break
        b.append(beta);prev,v=v,w/beta
    e,U=eigh_tridiagonal(a,b);return e,mass*U[0]**2

def check_spectrum(V,lam,p):
    y=(lam-V*V)/(2*V);low=lam<V*V/16;ys=list(y[low]);ps=list(p[low]);high=~low
    ids=np.clip(np.floor((y+5)/.1).astype(int),0,99)
    groups=[high&(abs(y)<=5)&(ids==j) for j in range(100)]+[high&(y<-5),high&(y>5)]
    for mask in groups:
        if mask.any():
            yy,pp=quad(y[mask],p[mask]);ys.extend(yy);ps.extend(pp)
    ys=np.array(ys);ps=np.array(ps);ls=V*V+2*V*ys;ls[:sum(low)]=lam[low]
    assert np.all(ps>0);assert min(ls[sum(low):])>=V*V/16-1e-9
    moment=max(abs(ps@ys**j-p@y**j)/max(1,abs(p@y**j)) for j in range(3));assert moment<1e-9
    re=np.unique(np.r_[0,np.geomspace(.01,V/5,60),np.sqrt(lam[low])]);re=re[re<=V/5]
    z=(re[:,None]+1j*np.array([1.,2.,np.sqrt(V),V,4*V])).ravel();x=z*z
    g=np.sum(p[None,:]/(x[:,None]-lam),axis=1);gc=np.sum(ps[None,:]/(x[:,None]-ls),axis=1)
    highdiff=abs(gc-g);cost=4*V*np.sqrt(p@y**2);assert np.all(highdiff<=2500*cost/(V*V+abs(z)**2)**2+1e-12)
    return max(abs(gc/g-1)),moment,len(z),sum(low),p@y**2,len(ps)
rows=[]
for V in [32.,64.,128.,256.,512.]:
    t=np.pi*(np.arange(512)+.5)/512
    for s in [1.,2.]:
        for l in [1e-10,1.,V*V/32]:
            y=2*s*np.cos(t);p=np.sin(t)**2;p/=p.sum();mass=.5/V**2
            lam=np.r_[V*V+2*V*y,l,2*V*V];p=np.r_[p*(1-mass-.1/V**2),mass,.1/V**2];rows.append(check_spectrum(V,lam,p))
print('synthetic low-pole cases',len(rows),'samples',sum(r[2] for r in rows),'max far relative error',max(r[0] for r in rows),'max moment error',max(r[1] for r in rows),'max Ey2',max(r[4] for r in rows),'max nodes',max(r[5] for r in rows))
rows=[]
for L in [6,10]:
    basis=[sum(1<<i for i in c) for c in combinations(range(L),L//2)];ix={x:i for i,x in enumerate(basis)};occ=np.array([[(x>>i)&1 for i in range(L)] for x in basis]);U=np.sum(occ*np.roll(occ,-1,axis=1),axis=1);K=np.zeros((len(basis),len(basis)))
    for j,x in enumerate(basis):
        for i in range(L):
            k=(i+1)%L
            if occ[j,i]!=occ[j,k]:K[ix[x^(1<<i)^(1<<k)],j]=1
    for V in [16.,64.,256.]:
        e,Q=eigh(V*np.diag(U)-K);g=Q[:,0];om=e-e[0];q=np.pi;v=(occ@((-1.)**np.arange(L)))*g/np.sqrt(4*L);c=g@(K@g)/L;p=2*om*abs(Q.T@v)**2/c;mask=(om>0)&(p>1e-20);assert abs(p[mask].sum()-1)<1e-8;lam=om[mask]**2;p=p[mask]/p[mask].sum();r=check_spectrum(V,lam,p);rows.append(r);print('pi ring',L,V,'far error',r[0],'low count',r[3],'Ey2',r[4])
print('physical pi cases',len(rows),'samples',sum(r[2] for r in rows),'max error',max(r[0] for r in rows),'max moment error',max(r[1] for r in rows))
