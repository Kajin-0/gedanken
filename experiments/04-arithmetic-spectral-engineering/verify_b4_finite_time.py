"""Finite scalar resonant channel, not a Maxwell simulation."""
import math
import numpy as np
from scipy.linalg import svdvals
from scipy.optimize import brentq
from scipy.integrate import quad

def roots(d, n):
    # theta cos(theta) + d sin(theta)=0; theta in [(j-1/2)pi,j pi).
    mid=(np.arange(1,n+1)-.5)*np.pi
    if d==0: return mid
    return np.array([brentq(lambda x:x*np.cos(x)+d*np.sin(x), t, t+np.pi/2, xtol=1e-13) for t in mid])

def water(g, E):
    inv=1/np.asarray(g)
    for n in range(1,len(inv)):
        w=(E+np.sum(inv[:n]))/n
        if w<=inv[n]:
            p=w-inv[:n]
            assert p.min()>=-1e-10 and abs(p.sum()-E)<=1e-10*max(E,1)
            return np.log2(1+g[:n]*p).sum(),n
    raise AssertionError('increase mode count')

# Orthonormal piecewise constant Galerkin projection, exact cell integrals.
for d in (0.,.1,1.,10.):
    n=512; h=1/n; i=np.arange(n); lag=i[:,None]-i[None,:]
    if d==0:
        M=h*(lag>0)+h/2*(lag==0)
    else:
        b=-np.expm1(-d*h)
        M=np.where(lag>0,b*b/(d*d*h)*np.exp(-d*h*np.maximum(lag-1,0)),0.)
        M+=np.eye(n)*(1/d-b/(d*d*h))
    s=svdvals(M)[:10]; exact=1/np.sqrt(d*d+roots(d,10)**2)
    err=np.max(np.abs(s/exact-1)); assert err<.001
    print(f'Galerkin d={d:g} N={n} max_rel_first10={err:.9g}')

for xi in (1e-4,.01,1.,10.,100.,1e4,1e6):
    g=1/roots(0,2000)**2; c,n=water(g,xi)
    upper=2/math.log(2)*(3*xi/(2*math.pi**2))**(1/3)
    assert c<=upper+1e-10
    if xi<=2*math.pi**2: assert n==1 and abs(c-math.log2(1+4*xi/math.pi**2))<1e-12
    print(f'lossless xi={xi:g} modes={n} I={c:.10g} I/xi^(1/3)={c/xi**(1/3):.9g}')

# a=0.3, residue A=1, N0=1, P=1. Full complex detuning axis.
a=.3; P=1.; k=(3*math.pi*P/2)**(1/3)
rate=2*(k-a*math.atan(k/a))/(math.pi*math.log(2))
assert abs(rate-quad(lambda w:math.log2((a*a+k*k)/(a*a+w*w)),0,k)[0]/math.pi)<1e-12
for T in (1.,4.,16.,64.,256.,512.):
    g=T*T/(roots(a*T,2000)**2+(a*T)**2); c,n=water(g,P*T)
    print(f'long T={T:g} modes={n} I/T={c/T:.10g} stationary={rate:.10g}')
assert abs(c/T/rate-1)<.002

# Fixed duration and power; R is a scalar residue-volume proxy, not Maxwell.
for V in (.1,.03,.01,.003,.001):
    g=V*V/(roots(V,100)**2+V*V); c,n=water(g,1.)
    assert n==1
    print(f'fixed T V={V:g} I/V^2={c/V**2:.10g}')
print('PASS: 4 Galerkin, 7 exact water-fills, 6 stationary-limit, 5 small-volume cases')
