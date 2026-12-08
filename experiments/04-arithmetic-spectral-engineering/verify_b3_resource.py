"""Water-filling diagnostics only: no Maxwell or material model verification."""
import math
from scipy.integrate import quad

# Rearranged inverse-square gain envelope K^2/t^2, t in (0,B).
for B,K,P in [(1., .01, 1.), (1., 1., 1.), (1., 2., 100.), (.2, .03, .001)]:
    t0=(1.5*K*K*P)**(1/3)
    b=min(B,t0)
    w=(P+b**3/(3*K*K))/b
    p=quad(lambda t: max(w-t*t/(K*K),0),0,b)[0]
    c=quad(lambda t: math.log2(w*K*K/(t*t)),0,b)[0]
    expected=b*(math.log2(w*K*K/b**2)+2/math.log(2))
    cap=2*t0/math.log(2)
    assert abs(p/P-1)<1e-10 and abs(c/expected-1)<1e-10 and c<=cap*(1+1e-10)
    print(f'envelope B={B:g} K={K:g} P={P:g} power={p:.12g} C={c:.12g} bound={cap:.12g}')

# Scalar gain R^6/(x^2+gamma^2), fixed P=1 and bandwidth 1.
# This is a surrogate for the tail mechanism, not a sphere calculation.
for R in (.1,.03,.01,.003,.001):
    gamma=R**3
    L=(3*R**6/4)**(1/3)
    assert L<.5
    p=2*L**3/R**6*quad(lambda t: 1-t*t,0,1)[0]
    a=gamma/L
    c=2*L/math.log(2)*quad(lambda t: math.log1p((1-t*t)/(t*t+a*a)),0,1,epsabs=1e-11)[0]
    exact=4*(L-gamma*math.atan(L/gamma))/math.log(2)
    assert abs(p-1)<1e-10 and abs(c/exact-1)<1e-9
    print(f'fixed P R={R:g} gamma={gamma:.9g} C={c:.12g} C/R^2={c/R**2:.9f}')
print('PASS: 4 envelope and 5 fixed-power scalar cases')
