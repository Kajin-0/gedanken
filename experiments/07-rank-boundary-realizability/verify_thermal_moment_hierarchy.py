from fractions import Fraction as Q
import decimal as D, datetime, sys
D.getcontext().prec=100

def dec(x): return D.Decimal(x.numerator)/D.Decimal(x.denominator)
def f(x): return 1/(4*(1+(1-x).sqrt()))
for m in range(9):
    x=[Q(i+1,m+4) for i in range(m+3)]
    c=[]
    for i,xi in enumerate(x):
        p=Q(1)
        for j,xj in enumerate(x):
            if i!=j: p*=xi-xj
        c.append((1-xi)/p)
    S=sum(v for v in c if v>0)
    assert S>0 and S==-sum(v for v in c if v<0)
    for k in range(m+1): assert sum(v*xi**k for v,xi in zip(c,x))==0
    assert sum(v/(1-xi) for v,xi in zip(c,x))==0
    assert sum(v*xi**(m+1) for v,xi in zip(c,x))==-1
    A=sum(dec(v/S)*f(dec(xi)) for v,xi in zip(c,x) if v>0)
    B=sum(dec(-v/S)*f(dec(xi)) for v,xi in zip(c,x) if v<0)
    assert B>A
    # pair parameter separation 1; affinity difference positive
    gap=(-A).exp()-(-B).exp(); bound=gap**2/8
    print(f'm={m} modes={sum(v>0 for v in c)}/{sum(v<0 for v in c)} equal powers=0..{2*m+1} next even gap={1/S} affinity gap={gap:.8E} deficiency lower={bound:.8E}')
# Exact independent example (prior reversible proof): SLD=1, RLD=4/3
x=[Q(1,16),Q(9,16)]; w=[Q(25,32),Q(7,32)]
assert sum(w)==1 and sum(v/(1-y) for v,y in zip(w,x))==Q(4,3)
A=f(dec(Q(1,4))); B=sum(dec(v)*f(dec(y)) for v,y in zip(w,x)); gap=(-B).exp()-(-A).exp()
print(f'prior example: c_A={A:.12f}, c_B={B:.12f}, affinity B-A={gap:.12E}, lower B->A={gap**2/8:.12E}')
print('Python',sys.version.split()[0],'UTC',datetime.datetime.now(datetime.timezone.utc).isoformat(),'PASS')
