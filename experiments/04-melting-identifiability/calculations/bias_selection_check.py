import math
import sys
from functools import lru_cache

@lru_cache(None)
def rod(L, mu):
    # Integer center-domain length; zero-volume close-packed endpoint omitted.
    logs = [0.0] + [n * (mu + math.log(L-n+1)) - math.lgamma(n+1)
                    for n in range(1, L+1)]
    shift = max(logs)
    ws = [math.exp(x-shift) for x in logs]
    s = math.fsum(ws)
    return shift + math.log(s), math.fsum(n*w for n,w in enumerate(ws))/s

@lru_cache(None)
def bulk(mu):
    lo, hi = 0.0, math.exp(mu)
    for _ in range(200):
        m = (lo+hi)/2
        if m+math.log(m) > mu:
            hi = m
        else:
            lo = m
    return (lo+hi)/2

count = 0
worst = 0.0

def check(lhs, rhs):
    global count, worst
    count += 1
    worst = max(worst, lhs-rhs)
    assert lhs <= rhs + 1e-9, (lhs,rhs)

print('Python', sys.version.split()[0])
for mu in [0.,4.,10.,20.]:
    for L in [16,64,256,1024]:
        z,n = rod(L,mu)
        p = bulk(mu)
        h = L**(-0.5)
        check(p,z/L)
        check(z/L,p*(1+1/L))
        witnesses=[]
        for b in [-h,h]:
            zb,nb = rod(L,mu+b)
            kl = b*nb-zb+z
            check(0.,kl/L)
            check(kl/L,abs(b))
            witnesses.append((nb/L,kl/L))
        zp,np = rod(L-2,mu)
        kp=(z-zp)/L
        check(0.,kp)
        check(kp,3*p/L)
        witnesses.extend([(np/L,kp),(n/L,0.)])
        for t in [-1.,-.25,.25,1.]:
            zt,_ = rod(L,mu+t)
            pt = bulk(mu+t)
            check(pt,zt/L)
            check(zt/L,pt*(1+1/L))
            for rho,k in witnesses:
                check(z/L+t*rho-k,zt/L)
                check(p+t*rho-k-pt/L,pt)
        print(f'mu={mu:g} L={L} bias_gap={witnesses[1][0]-witnesses[0][0]:.10g} pinned_gap={n/L-np/L:.10g} max_bias_KL_density={max(x[1] for x in witnesses[:2]):.10g} pinned_KL_density={kp:.10g}')
print('comparisons',count,'max_positive_violation',f'{worst:.12g}')
p=11.5712; gap=.0984
print('Illustrative 3D conservative sufficient radius in log activity:')
for L in [16,64,256,1024,16384,131072,262144]:
    w=p*(3/L+3/L**2+1/L**3)
    k=p*(9/L-9/L**2+9/L**3)
    print(f'L={L} finite_size={w:.10g} boundary_cost={k:.10g} radius={(w+k)/gap:.10g}')
# Solve the sufficient worst-case planning radius <= .01 in the stipulated inputs.
lo,hi=3,1000000
while lo<hi:
    L=(lo+hi)//2
    r=p*(12/L-6/L**2+10/L**3)/gap
    if r<=.01:hi=L
    else:lo=L+1
print('minimum_L_for_this_bound_at_radius_.01',lo,'volume',lo**3)
