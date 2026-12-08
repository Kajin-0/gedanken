import mpmath as mp
mp.mp.dps = 55
R=mp.mpf('1.5'); L=mp.mpf('1.8'); A=L-R
V=2*(R-1); VR=2*R

def law(b,z):
    Z=1+z*L+z*z*(b*((L-1)**2-(L-R)**2)/2+(L-R)**2/2)
    p0=1/Z
    pair=z*z*A*(R-1)*p0*b
    return (p0,pair,1-p0-pair)

def pressure(b,z):
    # nearest-neighbor hard rods, R<2: z * Laplace gap weight = 1
    def f(p):
        return z*(b*mp.exp(-p)+(1-b)*mp.exp(-R*p))/p-1
    lo=mp.mpf('0'); hi=z
    for _ in range(190):
        mid=(lo+hi)/2
        if f(mid)>0: lo=mid
        else: hi=mid
    return (lo+hi)/2

def fmt(x): return mp.nstr(x,12)
count=0; max_ratio=mp.mpf(0); min_lower_ratio=mp.inf
for zc in map(mp.mpf,['0.2','1','3']):
    for zt in map(mp.mpf,['0.2','1','3']):
        for q in map(mp.mpf,['0.25','0.5','1','2','4']):
            prev=None
            for k in [1,2,4,6,8]:
                t=mp.mpf(10)**(-k)
                a,b=(t,2*t) if q<1 else (mp.mpf('.25'),mp.mpf('.25')+t)
                P,Q=law(a,zc),law(b,zc)
                D=sum(abs(x-y) for x,y in zip(P,Q))/2
                kappa=zc**2*A/2
                l1=V*(b-a)
                inverse=2*D*max(1/kappa,V)/min(P[0],Q[0])
                assert l1<=inverse
                assert D<=L*zc**2*l1/2
                assert min(P[0],Q[0])>=mp.exp(-zc*L)
                change=V*(b**q-a**q)
                pdelta=pressure(b**q,zt)-pressure(a**q,zt)
                direct=zt**2*change/2
                lower=direct*mp.exp(-2*zt*VR)
                upper=zt**2/2*(V**(1-q)*inverse**q if q<1 else q*inverse)
                assert 0<lower<=pdelta<=direct<=upper
                max_ratio=max(max_ratio,pdelta/direct)
                min_lower_ratio=min(min_lower_ratio,pdelta/lower)
                if zc==1 and zt==1 and prev is not None and k==8:
                    print('q',fmt(q),'TV',fmt(D),'pressure_delta',fmt(pdelta),'loglog_slope',fmt(mp.log(pdelta/prev[1])/mp.log(D/prev[0])))
                prev=(D,pdelta)
                count+=1
print('cases',count,'max pressure/direct upper ratio',fmt(max_ratio),'min pressure/lower ratio',fmt(min_lower_ratio))
# Illustrative void-bound penalty for a 3D guarded observation region, a=0.1 R, R=1.
# p0 >= exp(-z |B|), B radius 1.6 R. No dense calibration data inferred.
for z in [mp.mpf('.01'),mp.mpf('.1'),mp.mpf('1'),mp.mpf('10')]:
    print('zR^3',fmt(z),'log10 guaranteed void floor',fmt(-z*4*mp.pi/3*mp.mpf('1.6')**3/mp.log(10)))
