"""Finite marginal-tail truncation diagnostics, not a time-domain simulation."""
import math, random, platform
from fractions import Fraction
import numpy as np
import scipy
from scipy.integrate import quad

q2=.25; p=.75

def free_y(eta): return 2/(eta+math.hypot(eta,2))

def tail_y(L,eta):
    y=free_y(eta)
    for k in range(L-1,-1,-1):
        a=(2*k+4)/(2*k+3); b=(2*k+2)/(2*k+3)
        y=(eta+b*y)/(a+eta*eta+eta*b*y)
    return y

def H(L): return math.fsum(.5*(1/(k+1)+1/(k+2)) for k in range(L))

def window(m,eta,y):
    B=eta/(eta+q2*y)
    for _ in range(m): B=(B+eta*eta)/(q2+B+eta*eta)
    return B

def density(m,L,E):
    # Only used in the central open band. Full infinite lead, no finite box.
    g=complex(E,-math.sqrt(4-E*E))/2
    for k in range(L-1,-1,-1):
        a=(2*k+4)/(2*k+3); b=(2*k+2)/(2*k+3)
        g=1/(E-b*g); g=1/(E-a*g)
    g=1/(E-q2*g)
    for _ in range(m): g=1/(E-g); g=1/(E-q2*g)
    return -g.imag/math.pi

if __name__=='__main__':
    print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__)
    r=Fraction(1)
    for k in range(100):
        r*=Fraction(k+1,k+2)
        assert r==Fraction(1,k+2)
    print('exact zero-energy products 100/100')
    rng=random.Random(20261208); worst=0.
    for _ in range(400):
        L=rng.randint(0,2000); eta=10**rng.uniform(-10,0)
        y=tail_y(L,eta); V=free_y(eta)/(L+1)+eta*H(L)
        D=eta*L/2+eta**2*(L+L*(L-1)/4)
        assert y<=V*(1+2e-12), (L,eta,y,V)
        assert math.log(y/V)>=-D-2e-12, (L,eta,y,V,D)
        if eta*L<.01: worst=max(worst,abs(y/V-1))
    print('finite-tail analytic envelope 400/400; max rel deficit with eta L<.01',format(worst,'.8g'))
    print('subcritical structured-length Cauchy window; L=2^m, x=1')
    for m in (2,4,6,8,10,12):
        L=2**m; delta=4.**(-m); w=delta/(L+1); x=1.; eta=x*w
        B=window(m,eta,tail_y(L,eta)); target=p*x/(x+q2*p)
        print(m,L,format(B,'.12f'),format(abs(B-target),'.5g'))
    assert abs(B-target)<1e-6
    print('joint finite-beta proxy; compare exact B with p_beta x/(x+q^2 p_beta) using beta=delta log(L+1)')
    max_err=0.
    for m,L in [(2,127),(3,511),(4,4095),(5,16383),(6,65535)]:
        delta=4.**(-m); beta=delta*math.log(L+1); P=1/(1/p+q2*beta)
        errs=[]
        for x in (.1,1.,10.):
            eta=x*delta/(L+1); B=window(m,eta,tail_y(L,eta)); tgt=P*x/(x+q2*P)
            errs.append(abs(B-tgt))
        print(m,L,format(beta,'.8g'),format(max(errs),'.8g'))
    # Real-axis central density in scaled coordinates, independently integrated.
    # Compare fixed |E| <= K*w to Cauchy mass (subcritical sequences only).
    print('real-axis central scaled mass; K=1, L=2^m')
    for m in (2,4,6,8,10):
        L=2**m; w=4.**(-m)/(L+1)
        value=2*quad(lambda x:w*density(m,L,w*x),0,1,epsabs=1e-10,epsrel=1e-10)[0]
        target=2*p/math.pi*math.atan(1/(q2*p))
        print(m,L,format(value,'.12f'),format(abs(value-target),'.5g'))
    assert abs(value-target)<1e-5
    print('PASS')
