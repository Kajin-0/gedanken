"""Finite algebra/recurrence diagnostics for the marginal-memory and l1 bounds.
Not an infinite-chain time-domain simulation or a proof of the limiting theorem.
"""
from fractions import Fraction as F
import math, random, platform
import mpmath as mp
mp.mp.dps=60
q=mp.mpf('0.5'); p=1-q*q; a=q*q*p

def r2(n):
    k=(n-1)//2
    return 1+F(1 if n%2 else -1,2*k+3)

def moments(bonds,order):
    v=[F(1)]+[F(0)]*len(bonds); out=[v[0]]
    for _ in range(order):
        w=[F(0)]*len(v)
        for j,b in enumerate(bonds):
            w[j+1]+=v[j]; w[j]+=b*v[j+1]
        v=w; out.append(v[0])
    return out
# Even moments of rho=|E|(4-E^2)/8: 2*4^k/((k+1)(k+2)).
mu=moments([r2(n) for n in range(1,25)],40)
for k in range(21):
    assert mu[2*k]==F(2*4**k,(k+1)*(k+2))
for k in range(20): assert mu[2*k+1]==0
print('Python',platform.python_version(),'mpmath',mp.__version__,'dps',mp.mp.dps)
print('exact reservoir moments 41/41')

def B(m,eta,I):
    b=1/(1+q*q*I)
    for _ in range(m): b=(b+eta**2)/(q*q+b+eta**2)
    return b

def marginal_I(eta):
    t=eta**2/4
    return ((1+t)*mp.log1p(1/t)-1)/2

def rho_log(m,s):
    # Change variable E=exp(-s/delta) in the full boundary density.
    # Exact reservoir Cauchy transform at real E>0 inside its band.
    delta=q**(2*m); E=mp.exp(-s/delta); t=E**2/4
    g=E/2*(1+(1-t)*(mp.log(t)-mp.log1p(-t)-mp.j*mp.pi))
    g=1/(E-q*q*g)
    for _ in range(m):
        g=1/(E-g)
        g=1/(E-q*q*g)
    return -2*E*mp.im(g)/(mp.pi*delta)

worst=mp.mpf(0); count=0
for m in (2,4,8,16,32):
    delta=q**(2*m)
    for s in (mp.mpf('.1'),mp.mpf(1),mp.mpf(10)):
        eta=mp.exp(-s/delta); f=p/(1+a*s)
        err=abs(B(m,eta,marginal_I(eta))-f)
        if m==32:
            assert err<mp.mpf('1e-18'); worst=max(worst,err)
        count+=1
print('imaginary resolvent cases',count,'m32 max error',mp.nstr(worst,12))
worst=mp.mpf(0); count=0
for m in (2,4,8,16):
    for s in (mp.mpf('.5'),mp.mpf(2),mp.mpf(8)):
        # integrate log-density to infinity; does not simulate huge times
        value=mp.quad(lambda v: rho_log(m,v),[s, s+1, s+10, mp.inf])
        target=p/(1+a*s)
        err=abs(value-target)
        if m==16:
            assert err<mp.mpf('1e-8'); worst=max(worst,err)
        count+=1
print('real-axis log-survival quadratures',count,'m16 max error',mp.nstr(worst,12))
# Independent finite-perturbed free-tail tests of log Lipschitz resolvent
# and uniform central spectral-density majorant. No asymptotic simulation.
rng=random.Random(20261208); min_ratio=math.inf; max_ratio=0.; max_density_ratio=0.; count=0
for _ in range(500):
    logs=[rng.uniform(-.35,.35) for _ in range(rng.randrange(1,21))]
    S=sum(abs(v) for v in logs); bonds=[math.exp(v) for v in logs]
    eta=10**rng.uniform(-8,1); free=2/(eta+math.hypot(eta,2)); y=free
    for b in reversed(bonds): y=1/(eta+b*b*y)
    ratio=y/free
    assert math.exp(-2*S)*(1-1e-12)<=ratio<=math.exp(2*S)*(1+1e-12)
    min_ratio=min(min_ratio,ratio); max_ratio=max(max_ratio,ratio)
    E=rng.uniform(-.25,.25); m=rng.randrange(0,25)
    g=complex(E,-math.sqrt(4-E*E))/2
    for b in reversed([.5,1.]*m+[.5]+bonds): g=1/(E-b*b*g)
    density=-g.imag/math.pi
    bound=1024*math.exp(4*S)*4**m
    assert 0<density<=bound*(1+1e-12)
    max_density_ratio=max(max_density_ratio,density/bound); count+=1
print('finite-tail resolvent/density pairs',count,'range y/yfree',min_ratio,max_ratio,'max density/bound',max_density_ratio)
print('half-plateau scaled log horizon',mp.nstr((mp.sqrt(2)-1)/a,15))
print('PASS')
