from fractions import Fraction as F
from math import sqrt

# Dimensionless J=1. Infinite-chain moments computed by finite walk support.
def moments(m, q, lead, order):
    v = [F(0)] * (order + 2)
    v[0] = F(1)
    out = [v[0]]
    for _ in range(order):
        w = [F(0)] * len(v)
        for i in range(len(v)-1):
            a = q if i % 2 == 0 and (not lead or i < 2*m) else F(1)
            w[i+1] += a*v[i]
            w[i] += a*v[i+1]
        v = w
        out.append(v[0])
    return out

# y=-Im <1|(i*eta-H)^-1|1>, evaluated by exact tail formula + continued fractions.
def broadened_mass(m,q,x):
    eta=x*q**(2*m)
    y=2/(eta+sqrt(eta*eta+4))
    for _ in range(m):
        y=(eta+y)/(q*q+eta*eta+eta*y)
    return eta*y

if __name__ == '__main__':
    checks=0
    for q in [F(1,4),F(1,2),F(3,4)]:
        for m in range(1,9):
            a=moments(m,q,True,4*m+2); b=moments(m,q,False,4*m+2)
            assert a[:-1]==b[:-1]
            assert a[-1]-b[-1]==q**(2*m)*(1-q*q)
            checks+=2
    print(f'exact rational moment assertions: {checks} passed')
    for q in [.25,.5,.75]:
        p=1-q*q
        for m in [4,8,12,16,24,40]:
            err=max(abs(broadened_mass(m,q,x)-p*x/(p+x)) for x in [.01,.1,1.,10.,100.])
            print(f'q={q:.2f} m={m:2d} max crossover error={err:.9e}')
            if m==40: assert err < 1e-7
    print('asymptotic numerical checks: 3 passed')
    print('q=0.5, m=10, x=1: ',broadened_mass(10,.5,1.))
