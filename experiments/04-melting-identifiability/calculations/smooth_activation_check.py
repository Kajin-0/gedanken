import math, sys
import scipy
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
import mpmath as mp

def logB(logt):
    if logt < -36: return logt
    if logt > 6: return 0.
    return math.log(-math.expm1(-math.exp(logt)))

def log_integral(beta,s,repeat=False):
    # y=x-1. Subtract beta*Delta before integrating. At y=1 both endpoint factors vanish.
    scale=(2*s/beta)**(1/(s+1))
    def f(z):
        y=scale*z
        if not 0<y<1: return -math.inf
        return -beta*(y+y*y/2)+2*logB(math.log(beta/2)-y**(-s)-1/(1-y))
    lim=1/scale
    opt=minimize_scalar(lambda z:-f(z),bounds=(1e-5,lim-1e-5),method='bounded',options={'xatol':1e-12})
    peak=opt.x; shift=f(peak)
    # integrate in z with explicit breakpoints around saddle to avoid missing narrow peak
    width=1/math.sqrt(beta*scale)
    if repeat:
        # reparameterization z=peak+width*u; direct split at 0 and +/- 12.
        lo=-peak/width; hi=(lim-peak)/width
        pts=sorted(set([lo,hi]+[x for x in [-12,-4,0,4,12] if lo<x<hi]))
        v=sum(quad(lambda u:math.exp(f(peak+width*u)-shift),a,b,epsabs=1e-12,epsrel=1e-12)[0] for a,b in zip(pts,pts[1:]))*width
    else:
        pts=sorted(set([0,lim]+[peak+i*width for i in [-12,-4,0,4,12] if 0<peak+i*width<lim]))
        v=sum(quad(lambda z:math.exp(f(z)-shift),a,b,epsabs=1e-10,epsrel=1e-10)[0] for a,b in zip(pts,pts[1:]))
    Z=math.sqrt(2*math.pi/beta)*math.erf(3*math.sqrt(beta/2))
    return shift+math.log(v*scale/Z) # log J + beta*Delta

mp.mp.dps=70
print('Python',sys.version.split()[0],'SciPy',scipy.__version__,'mpmath',mp.__version__)
worst=0.; worst_direct=mp.mpf(0)
for s in [1,2]:
    C=(s+1)/s*(2*s)**(1/(s+1))
    for beta in [100,1000,10000,100000]:
        val=log_integral(beta,s); other=log_integral(beta,s,True)
        err=abs(val-other);worst=max(worst,err)
        coeff=-val/beta**(s/(s+1))
        rel=abs(coeff/C-1)
        print('s',s,'beta',beta,'logJ_plus_betaDelta',f'{val:.12g}','coefficient',f'{coeff:.12g}','target',f'{C:.12g}','relative_error',f'{rel:.9g}','replay_diff',f'{err:.9g}')
        assert err<1e-5
        if beta==100000:assert rel<.15
    for beta in [2,5,10,20]:
        b=mp.mpf(beta)
        def w(x):
            return mp.exp(-1/(x-1)**s-1/(2-x)) if 1<x<2 else mp.mpf(0)
        Z=mp.sqrt(2*mp.pi/b)*mp.erf(3*mp.sqrt(b/2))
        def E(fun):return mp.quad(lambda x:mp.exp(-b*x*x/2)*fun(x),[1,mp.mpf('1.25'),mp.mpf('1.5'),mp.mpf('1.75'),2])/Z
        d=E(lambda x:-mp.expm1(-b*w(x)/2)); J=E(lambda x:mp.expm1(-b*w(x)/2)**2)
        M=1-2*d+J
        aff=(1-d)/mp.sqrt(M)
        h=(J-d*d)/(M*(1+aff))
        Z1=Z*(1-E(lambda x:-mp.expm1(-b*w(x))))
        Zhalf=Z*(1-E(lambda x:-mp.expm1(-b*w(x)/2)))
        direct=1-Zhalf/mp.sqrt(Z*Z1)
        rel=abs(h/direct-1); worst_direct=max(worst_direct,rel)
        print('direct',s,beta,'h',mp.nstr(h,13),'relative_error',mp.nstr(rel,7))
        assert rel<mp.mpf('1e-7')
print('max_replay_diff',worst,'max_direct_relative_error',mp.nstr(worst_direct,9))
print('all frozen gates passed')
