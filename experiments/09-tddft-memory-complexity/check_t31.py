import numpy as np
from collections import defaultdict
from math import pi
from scipy.linalg import eigh, null_space
import platform, scipy
print('versions',platform.python_version(),np.__version__,scipy.__version__,flush=True)
# Independent integer recurrence; every amplitude is scaled by 6.
def exact(L):
    mask=(1<<L)-1; a=sum(1<<i for i in range(0,L,2)); b=mask^a
    def energy(x):return (x & (((x<<1)&mask)|(x>>(L-1)))).bit_count()
    def K(v):
        out=defaultdict(int)
        for x,w in v.items():
            if w:
                diff=(x ^ (((x>>1)|(x<<(L-1)))&mask))
                while diff:
                    low=diff&-diff;i=low.bit_length()-1;diff-=low
                    out[x^low^(1<<((i+1)%L))]+=w
        return {x:w for x,w in out.items() if w}
    def add(*vs):
        o=defaultdict(int)
        for v,c in vs:
            for x,w in v.items():o[x]+=c*w
        return {x:w for x,w in o.items() if w}
    def U(v):return {x:w*energy(x) for x,w in v.items() if energy(x)}
    def inner(v,w):return sum(t*w.get(x,0)*energy(x) for x,t in v.items())
    gs=[{a:6,b:6}]; es=[0]
    for n in range(1,4):
        k=K(gs[-1]); en=-(k.get(a,0)+k.get(b,0))//12;es.append(en)
        rhs=add((k,1),*((gs[n-j],es[j]) for j in range(1,n+1)))
        assert not rhs.get(a,0) and not rhs.get(b,0)
        g={}
        for x,w in rhs.items():
            e=energy(x);assert e>0 and w%e==0;g[x]=w//e
        gs.append(g)
    assert es==[0,0,-L,0]
    A=[];R=[]
    for phase in ((1,0,-1,0),(0,1,0,-1)):
        # Occupancy value obtained by popcount masks, not per-site summation.
        plus=sum(1<<i for i in range(L) if phase[i%4]==1);minus=sum(1<<i for i in range(L) if phase[i%4]==-1)
        def D(v):return {x:w*((x&plus).bit_count()-(x&minus).bit_count()) for x,w in v.items() if (x&plus).bit_count()!=(x&minus).bit_count()}
        a1,a2,a3=map(D,gs[1:]);r2=add((U(U(a2)),1),(a2,-1),(U(K(a1)),-1),(K(U(a1)),-1));assert not r2
        r3=add((U(U(a3)),1),(a3,-1),(U(K(a2)),-1),(K(U(a2)),-1),(K(K(a1)),1),(U(a1),-2*es[2]));A.append(a1);R.append(r3)
    den=sum(inner(v,v) for v in A); norm=sum(inner(v,v) for v in R);ov=sum(inner(v,w) for v,w in zip(A,R));cross=inner(A[0],R[1])-inner(A[1],R[0]);assert (den,norm,ov,cross)==(36*4*L,36*392*L,36*32*L,0)
    print('integer recurrence',L,'support',len(gs[-1]),'variance coefficient',norm/den-(ov/den)**2,flush=True)
for L in (16,32,64):exact(L)
# Scalar moment-matched passive retention: all direct moments obtained
# independently from diagonalization of the augmented oscillator.
rng=np.random.default_rng(20261208);max_m=0;max_identity=0;max_bound=0;min_eig=np.inf;checks=0;cases=0
for V in (16.,32.,64.,128.,256.):
 for _ in range(8):
    c=2/V; a=16*(pi/V)**2;ls=np.linspace(.1*a,.8*a,7);ws=rng.uniform(.1,1,7);ws*=c/ws.sum();m_s=ws@ls/c;vs=ws@((ls-m_s)**2)/c
    # Include examples with small but nonzero target variance.
    lt=V**2+ rng.uniform(-1,1,9)*rng.choice([1.,V,3*V]);wt=rng.uniform(.1,1,9);wt*=c/wt.sum();m=wt@lt/c;var=wt@((lt-m)**2)/c;assert var>=vs
    def hidden(l,w):
        v=np.sqrt(w/c);Q=null_space(v.reshape(1,-1));B=Q.T@(l*v);C=Q.T@(l[:,None]*Q);mu,U=eigh(C);return mu,U.T@B
    mu_s,b_s=hidden(ls,ws);mu_t,b_t=hidden(lt,wt);rho=vs/var;assert abs((b_t@b_t)-var)/var<1e-9
    b=np.r_[np.sqrt(1-rho)*b_t,b_s];h=np.zeros((1+len(b),1+len(b)));h[0,0]=m;h[0,1:]=h[1:,0]=b;h[1:,1:]=np.diag(np.r_[mu_t,mu_s]);en,U=eigh(h);assert en[0]>0;min_eig=min(min_eig,en[0]);ow=c*U[0,:]**2
    for j in range(3):
        exact_m=wt@lt**j;err=abs(ow@en**j-exact_m)/exact_m;max_m=max(max_m,err);assert err<1e-9
    for gamma in (.5,1.,2.):
      for z in [1j*gamma,1+1j*gamma,V/8+1j*gamma,V/2+1j*gamma,V-1+1j*gamma,V+1j*gamma,V+1+1j*gamma,2*V+1j*gamma,10*V+1j*gamma,V/2+1j*V]:
        x=z*z;X=np.sum(wt/(x-lt));T=np.sum(b_t*b_t/(c*(x-mu_t)));Ts=np.sum(b_s*b_s/(c*(x-mu_s)));rem=rho*X*T
        alt=vs/(x-m)*np.sum((wt/c)*(lt-m)**2/(var*(x-lt)));err=abs(rem-alt);max_identity=max(max_identity,err/max(abs(alt),1e-30));assert err<1e-10*max(abs(alt),1e-25)
        dist=np.min(abs(x-lt));ub=vs/(abs(x-m)*dist);max_bound=max(max_bound,abs(rem)/ub);assert abs(rem)<=ub*(1+1e-9)
        out=np.sum(ow/(x-en));expected=X/(1+rem-X*Ts);assert abs(out-expected)<1e-10;checks+=1
    cases+=1
print('positive cases',cases,'frequency checks',checks,'max moment relative error',max_m,'max covariance identity relative error',max_identity,'max removal/bound',max_bound,'minimum squared pole',min_eig)
