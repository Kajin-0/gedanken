import math
from scipy.integrate import quad
from scipy.optimize import minimize_scalar

def logB(t):
    if t<-36:return t
    if t>6:return 0.
    return math.log(-math.expm1(-math.exp(t)))

def log_integral(beta,s,k):
    scale=(max(1,k)*s/beta)**(1/(s+1)) if k else 1/beta
    def f(z):
        y=scale*z
        if not 0<y<1:return -math.inf
        return -beta*(y+y*y/2)+(k*logB(math.log(beta/(2 if k==2 else 1))-y**(-s)-1/(1-y)) if k else 0.)
    lim=1/scale
    if k:
        peak=minimize_scalar(lambda z:-f(z),bounds=(1e-8,lim-1e-8),method='bounded').x
        width=1/math.sqrt(beta*scale)
    else:peak=0.;width=1.
    shift=f(peak) if k else 0.
    pts=sorted(set([0.,lim]+[peak+i*width for i in [-16,-4,0,4,16,40] if 0<peak+i*width<lim]))
    v=sum(quad(lambda z:math.exp(f(z)-shift),a,b,epsabs=1e-11,epsrel=1e-11)[0] for a,b in zip(pts,pts[1:]))
    Z=math.sqrt(2*math.pi/beta)*math.erf(3*math.sqrt(beta/2))
    return shift+math.log(v*scale/Z)

for s in (1,2):
    C1=(s+1)/s*s**(1/(s+1));C2=C1*2**(1/(s+1));target=2*C1-C2
    for beta in (100,1000,10000,100000):
        lP,lD,lJ=[log_integral(beta,s,k) for k in (0,1,2)]
        # leading rare-event approximations: h_indicator~d^2/(8p), h_full~J/2.
        # J uses beta/2; d uses beta.
        gap=(lJ-2*lD+lP+math.log(4))/beta**(s/(s+1))
        print('s',s,'beta',beta,'normalized_log_information_ratio',format(gap,'.12g'),'target',format(target,'.12g'),'relative_error',format(abs(gap/target-1),'.9g'))
