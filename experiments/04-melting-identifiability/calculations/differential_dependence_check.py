import itertools, math, random, sys
from datetime import datetime, timezone
import mpmath as mp
mp.mp.dps = 90
print('Python', sys.version.split()[0], 'mpmath', mp.__version__)
print('start_utc', datetime.now(timezone.utc).isoformat())
B=1/(mp.mpf('8.617333262145e-5')*1687)
c,d,a,s=map(mp.mpf,['.020','.008','.10','.010'])
f=lambda x:mp.nstr(x,16)
for N in [32,64,128,256,512,1024]:
    p=mp.exp(-a*N)
    den=(1-p)+p*mp.exp(B*N*c)
    aligned=(1-p)+p*mp.exp(B*N*(c+d))
    disjoint=(1-2*p)+p*mp.exp(B*N*c)+p*mp.exp(B*N*d)
    # shared independent Rademacher factor cancels; centering D shifts gap equally
    ga=N*d*p-mp.log(aligned/den)/B
    gd=N*d*p-mp.log(disjoint/den)/B
    vc=N*s*s+(N*c)**2*p*(1-p)
    vd=(N*d)**2*p*(1-p)
    def corr(cov):return (vc+cov)/mp.sqrt(vc*(vc+vd+2*cov))
    ca=corr(N*N*c*d*p*(1-p));cd=corr(-N*N*c*d*p*p)
    print('N',N,'p',f(p),'aligned_meV',f(1000*ga/N),'disjoint_meV',f(1000*gd/N),'difference_meV',f(1000*(gd-ga)/N),'1-corr_aligned',f(1-ca),'1-corr_disjoint',f(1-cd),'VarD_per_atom',f(vd/N))
    if N==1024:
        assert abs(1000*(gd-ga)/N-8)<mp.mpf('.01')
        assert min(ca,cd)>mp.mpf('.99999')
assert B*c>a>B*d
assert 1000*d>=mp.mpf('2.75')
rng=random.Random(20261207)
worst=0.; ncheck=0
for n in range(2,8):
    for _ in range(5):
        y=[math.exp(rng.uniform(-3,3)) for i in range(n)]
        p=[rng.uniform(.1,1) for i in range(n)]; p=[v/sum(p) for v in p]
        for k in (1,2,10,100):
            def root(upper):
                lo,hi=min(y),max(y)
                for _ in range(80):
                    r=(lo+hi)/2
                    pos=sum(w*max(v-r,0) for w,v in zip(p,y)); neg=sum(w*max(r-v,0) for w,v in zip(p,y))
                    h=k*pos-neg if upper else pos-k*neg
                    if h>0: lo=r
                    else:hi=r
                return (lo+hi)/2
            vals=[sum(w*g*v for w,g,v in zip(p,gs,y))/sum(w*g for w,g in zip(p,gs)) for gs in itertools.product((1,k),repeat=n)]
            err=max(abs(root(False)-min(vals)),abs(root(True)-max(vals)))
            worst=max(worst,err); ncheck+=2
            assert err<1e-10
print('expectile endpoint comparisons',ncheck,'max_abs_error',worst)
worst=0.; count=0; totalperm=0
for n in range(2,8):
    u=sorted(math.exp(rng.uniform(-2,2)) for _ in range(n));v=sorted(math.exp(rng.uniform(-2,2)) for _ in range(n))
    vals=[sum(x*y for x,y in zip(u,perm))/sum(u) for perm in itertools.permutations(v)]
    lo=sum(x*y for x,y in zip(u,reversed(v)))/sum(u);hi=sum(x*y for x,y in zip(u,v))/sum(u)
    err=max(abs(lo-min(vals)),abs(hi-max(vals)));worst=max(worst,err); count+=2;totalperm+=len(vals)
    assert err<1e-10
print('rearrangement endpoint comparisons',count,'permutations',totalperm,'max_abs_error',worst)
print('all frozen gates passed')
print('end_utc', datetime.now(timezone.utc).isoformat())
