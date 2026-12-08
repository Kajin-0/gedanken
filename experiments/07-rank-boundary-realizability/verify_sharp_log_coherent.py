import numpy as np, sympy as sp, math, platform
from scipy.special import gammaln
from scipy.fft import fft, fftshift, ifftshift, fftfreq
from datetime import datetime, timezone
x=sp.symbols('x',real=True); w=(1-x*x)**3
I=[sp.integrate(sp.diff(w,x,j)**2,(x,-1,1)) for j in range(3)]
print('filter exact integrals',I,'variance constant',I[1]/(2*I[0]),'fourth moment constant',I[2]/(4*I[0]))
assert I[1]/(2*I[0])==sp.Rational(39,20) # check exact
assert I[2]/(4*I[0])==sp.Rational(429,40)
# Fourier-space moment checks for compact momentum window, scaled coordinate q/sqrt(2).
for B in (1.,2.,4.,8.):
    n=2**16; dp=16*B/n; p=(np.arange(n)-n//2)*dp
    f=np.maximum(1-(p/B)**2,0)**3/np.sqrt(B*float(I[0]))
    q=2*np.pi*fftshift(fftfreq(n,dp)); dq=q[1]-q[0]
    phi=fftshift(fft(ifftshift(f)))*dp/np.sqrt(2*np.pi); prob=abs(phi)**2*dq
    assert abs(prob.sum()-1)<1e-9
    assert abs(np.dot(prob,q*q/2)*B**2-float(I[1]/(2*I[0])))<1e-8
    assert abs(np.dot(prob,q**4/4)*B**4-float(I[2]/(4*I[0])))<2e-5
    h=np.exp(np.minimum((p*p-B*B)/2,0))*np.maximum(1-(p/B)**2,0)**3
    assert np.max(h)<=1
    succ=np.dot(h*h,np.exp(-p*p))*dp/np.sqrt(np.pi)
    assert abs(succ/(B*float(I[0])*np.exp(-B*B)/np.sqrt(np.pi))-1)<1e-10
print('Fourier/filter checks',4*5)
# Holomorphic normalized source bounds on Bernstein ellipse rho=2, interval sqrt(log r).
angles=np.linspace(0,2*np.pi,401); count=0; worst=0
for r in (100.,1e4,1e8,1e16,1e64,1e256):
    T=np.sqrt(np.log(r)); z=T*(2*np.exp(1j*angles)+.5*np.exp(-1j*angles))/2
    coh=.5*np.log(r)+z.imag**2
    assert np.max(coh)<=5*np.log(r)
    L=math.ceil(10*math.log(r)/math.log(2)); tau=2*np.exp(5*np.log(r)-L*np.log(2))
    assert tau<=2*r**(-5)*(1+1e-10)
    for N in (math.ceil(r),math.ceil(r)*7):
        N=float(N); a=abs(z)**2/N; assert max(a)<.5
        # exact log norm upper, cancellation-free via log1p for small arguments
        fin=.5*np.log(r)+N/2*(np.log1p(a)-.5*np.log1p(2*np.real(z*z)/N+abs(z*z/N)**2))
        assert np.max(fin)<=5*np.log(r)
        worst=max(worst,np.max(fin)/np.log(r)); count+=len(z)
    print('ellipse ratio',format(r,'.1g'),'T',format(T,'.5g'),'L',L,'T/L',format(T/L,'.5g'))
print('finite normalized ellipse checks',count,'max exponent',worst)
# Choi quadratic F and exact tensor block Laplacian, compare finite differences.
delta=.1; lam=2+3*delta; d=3

def F(v):
    a,b,c=v; return np.array([[a*a+c*c,-a*b,-a*c],[-a*b,b*b+a*a,-b*c],[-a*c,-b*c,c*c+b*b]])+delta*np.dot(v,v)*np.eye(3)
def kronall(xs):
    out=np.ones((1,1))
    for X in xs: out=np.kron(out,X)
    return out

def block(v,k): return np.exp(-lam*np.dot(v,v))*kronall([F(v)]*k)/math.factorial(k)

def lap(v,k):
    X=F(v); l=lam*np.dot(v,v); base=kronall([X]*k)
    out=(4*lam**2*np.dot(v,v)-2*d*lam)*base
    for j in range(d):
        e=np.eye(d)[j]; DX=(F(v+e)-F(v-e))/2; DDX=2*F(e)
        for a in range(k):
            xs=[X]*k; xs[a]=DDX-4*lam*v[j]*DX; out=out+kronall(xs)
            for b in range(a):
                xs=[X]*k; xs[a]=xs[b]=DX; out=out+2*kronall(xs)
    return np.exp(-l)*out/math.factorial(k)
rng=np.random.default_rng(20261208); count=0; relmax=0.; fdmax=0.
for _ in range(40):
    v=rng.normal(size=3);v*=10**rng.uniform(-2,.2)/np.linalg.norm(v)
    for k in range(4):
        A=block(v,k); D=lap(v,k); vals,U=np.linalg.eigh(A); assert min(vals)>0
        inv=(U/np.sqrt(vals))@U.T; rel=np.linalg.norm(inv@D@inv,2)*np.dot(v,v)/(1+k)**2
        relmax=max(relmax,rel)
        h=1e-4*max(.1,np.linalg.norm(v)); fd=sum((block(v+h*e,k)+block(v-h*e,k)-2*A)/h**2 for e in np.eye(d))
        err=np.linalg.norm(fd-D)/(1+np.linalg.norm(D)); assert err<2e-5; fdmax=max(fdmax,err)
        count+=1
print('tensor Laplacian checks',count,'max relative scaled norm',relmax,'max FD residual',fdmax)
# Asymptotic ingredients, not numerical channel error or optimized constants.
for logs in (10,100,1000,10000,100000,1000000):
    B=np.sqrt(logs/(2*d)); T=logs**.25; logp=d*np.log(B*float(I[0])/np.sqrt(np.pi))-logs/2
    logclip=4*np.log(T)-logs-logp+np.log(logs) # clipping error / (1/(s log s))
    print('log(s)',logs,'B',format(B,'.5g'),'T',format(T,'.5g'),'log normalized clipping envelope',format(logclip,'.5g'))
print('Python',platform.python_version(),'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
