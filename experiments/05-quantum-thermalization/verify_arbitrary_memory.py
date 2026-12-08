"""Diagnostics for finite-prefix spectral memory; not a proof of Rakhmanov or relaxation."""
import mpmath as mp
from fractions import Fraction as F
import platform
mp.mp.dps=80
q=mp.mpf(1)/2; p=1-q*q

def B(m,eta,I):
    b=1/(1+q*q*I)
    for _ in range(m):
        b=(eta*eta+b)/(q*q+eta*eta+b)
    return b

def B0(m,I):
    return 1/(q**(2*m)*(1+q*q*I)+(1-q**(2*m))/p)

count=0; worst=mp.mpf(0)
for m in (4,8,16,32):
    for x in (mp.mpf('.1'),mp.mpf(1),mp.mpf(10)):
        # normalized uniform tail on [-1,1], rho(0)=1/2
        eta=x*q*q*(mp.pi/2)*q**(2*m)
        I=mp.atan(1/eta)/eta
        b=B(m,eta,I); target=p*x/(p+x)
        assert 0<=b-B0(m,I)+mp.mpf('1e-70')
        assert b-B0(m,I)<=eta**2*q**(-2*m)/p
        if m==32: assert abs(b-target)<mp.mpf('1e-15')
        count+=1
        if m==32: worst=max(worst,abs(b-target))
print('Python',platform.python_version(),'mpmath',mp.__version__)
print('uniform-tail checks',count,'m=32 max crossover error',mp.nstr(worst,10))
count=0; worst=mp.mpf(0)
for m in (4,8,16,32):
    for x in (mp.mpf('.1'),mp.mpf(1),mp.mpf(10)):
        # normalized |E| tail on [-1,1]: I=log(1+eta^-2)
        s=x*q**(-2*m); eta=mp.exp(-s)
        I=2*s+mp.log1p(mp.exp(-2*s))
        b=B(m,eta,I); target=p/(1+2*q*q*p*x)
        if m==32: assert abs(b-target)<mp.mpf('1e-18')
        count+=1
        if m==32: worst=max(worst,abs(b-target))
print('marginal-tail checks',count,'m=32 max crossover error',mp.nstr(worst,10))
for m in (0,1,4,8,16,32):
    # normalized E^2 tail on [-1,1], I(0)=3
    eta=mp.mpf('1e-35'); I=3*(1-eta*mp.atan(1/eta))
    assert abs(B(m,eta,I)-B0(m,mp.mpf(3)))<mp.mpf('1e-30')
print('true zero atom checks 6')
# Discrete log-tail bump proxy: w(s)=e^-s plus unit mass nonnegative bumps
# at S_j>log(1/eta_j), w<=3. The inverse-square integral bound
# below follows from the unit-area bumps and inner logistic integral.
for m in (4,8,16,32):
    s=mp.mpf(10)**m; eta=mp.exp(-s)
    # Use an intentionally loose upper bound I<= 30*(m+1).
    lower=B0(m,mp.mpf(30*(m+1)))
    assert lower<=p and (m==4 or lower>mp.mpf('.74'))
    print('arbitrary-horizon proxy m=',m,'log10(log(1/eta))=',m,'B lower=',mp.nstr(lower,14))
# Exact shared moments by dynamic walks, using nonsymmetric representation
# with forward weight 1 and backward bond-squared, equivalent for closed walks.
count=0
for m in range(1,9):
    prefix=[F(1,4) if i%2==0 else F(1) for i in range(2*m+1)]
    d=prefix+[F(1),F(1,4)]*25
    a=prefix+[F(1,2),F(1,6)]*25
    def moments(bonds,kmax):
        v=[F(1)]+[F(0)]*len(bonds); out=[v[0]]
        for _ in range(kmax):
            w=[F(0)]*len(v)
            for j,b in enumerate(bonds):
                w[j+1]+=v[j]; w[j]+=b*v[j+1]
            v=w; out.append(v[0])
        return out
    k=4*m+3
    u,v=moments(d,k+1),moments(a,k+1)
    assert u[:k+1]==v[:k+1] and u[k+1]!=v[k+1]
    count+=k+2
print('exact rational shared/first-different moment assertions',count)
# Base density (15/128) E^2 (4-E^2) on [-2,2].
assert F(15,128)*(4*F(16,3)-F(64,5))==1
assert 2*F(15,128)*F(16,3)==F(5,4)
assert F(3,4)*F(2,3)+F(1,4)*F(5,4)==F(13,16)
assert F(1,4)/F(1,2)*F(13,16)==F(13,32)<1
print('exact normalization/edge Schur checks 4; uniform bond lower',mp.nstr(mp.sqrt(15*mp.pi/8192),12))
print('PASS')
