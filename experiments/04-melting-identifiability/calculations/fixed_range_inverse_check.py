from math import pi, log10, log, exp
from fractions import Fraction as Q
import random
# Algebra: weighted Cauchy in scalar quadrature, exact rational checks.
rng=random.Random(20261208)
for _ in range(2000):
    n=rng.randrange(1,10)
    weights=[Q(rng.randrange(1,20),rng.randrange(1,20)) for i in range(n)]
    w=[Q(rng.randrange(-20,21),rng.randrange(1,20)) for i in range(n)]
    c,d=Q(rng.randrange(-20,21),7),Q(rng.randrange(-20,21),11)
    A,B=Q(rng.randrange(1,20),7),Q(rng.randrange(1,20),11)
    S=sum(weights)
    E=c*c+A*(d-c)**2+B*sum(q*(2*d-v-c)**2 for q,v in zip(weights,w))
    assert E*(S+4*S/A+1/B)>=sum(q*v*v for q,v in zip(weights,w))
    assert E*(1+1/A)>=d*d
print('exact rational weighted inequalities: 4000 passed')
# sphere overlap polynomial, dimensionless R=1; normalized by pi.
for i in range(1001):
    r=Q(i,1000); b=Q(3,4)
    ov=(4*b+r)*(2*b-r)**2/12
    assert ov>=Q(1,12)
print('exact rational overlap: 1001 passed')
# Illustrative constants, hard sphere bound B=0, a=1, common R=1.5, activity fixed.
a=1.;R=1.5; B0=0.;vinner=4*pi/3*(.75*R)**3;vouter=4*pi/3*(1.75*R)**3
S=4*pi/3*(R**3-a**3); overlap=pi*R**3/12; spacing=5*R
print('a,R,inner,outer,shell,overlap,spacing',a,R,vinner,vouter,S,overlap,spacing)
for z in [.01,.1,1.,10.]:
    A=z*vinner; B=z*z*exp(-B0)*overlap/2
    logZ=z*vouter
    logC=-3*log(spacing)-logZ-log(S+4*S/A+1/B)
    print('z=%g log10C=%.8f log10_inverse_2C=%.8f'%(z,logC/log(10),(-log(2)-logC)/log(10)))
print('No actual equilibrium RDF, phase or numerical partition computation.')
