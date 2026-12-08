from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import factorial, prod, cos, exp, pi, sqrt
from datetime import datetime, timezone
import sys
print('Python',sys.version.split()[0],'start UTC',datetime.now(timezone.utc).isoformat())
# I0(h) series: exact rational lower and geometric upper tail.
h=F(1,5); b=F(1,10); u=h*h/4
terms=[u**j/factorial(j)**2 for j in range(9)]
lo=sum(terms); first=u**9/factorial(9)**2
hi=lo+first/(1-u/F(100))
glo=h*b-(hi-1); ghi=h*b-(lo-1)
assert F(9,1000)<glo<ghi<F(1,100)
print('I0 lower/upper (rounded)',float(lo),float(hi),'exact width',float(hi-lo))
print('limiting gap interval (rounded)',float(glo),float(ghi))
# Conservative upper correction for illustrative small, stipulated parameters,
# not an evaluated physical stability coefficient or neutral packing.
eta=0.0001; betaB_over_eta=0.0001; fug=0.00001
U=exp(betaB_over_eta)/(1-eta)**1.5*(1/(1-fug)+float(hi)/(1-fug*exp(float(h))))
loss=0.001
cert=float(h*b)-(U-(2-loss))
assert cert>0.008
print('illustrative upper',format(U,'.12g'),'stipulated baseline lower',2-loss,'gap (no packing computed)',format(cert,'.12g'))
# Exact finite spectra: distinct fermion occupations, all boson occupations.
count=0
for weights in ([F(1),F(1,2),F(1,3),F(1,5)], [F(2,3)]*7,[F(j,11) for j in range(1,11)], [F(1,10),F(1,20),F(1,30),F(1,40),F(1,50),F(1,60)]):
    Q=sum(weights); Q2=sum(w*w for w in weights)
    for n in range(1,5):
        Zf=sum(prod(c) for c in combinations(weights,n))
        Zb=sum(prod(c) for c in combinations_with_replacement(weights,n))
        mb=Q**n/factorial(n)
        lb=mb*max(F(0),1-F(n*(n-1),2)*Q2/Q**2)
        lb2=mb*max(F(0),1-F(n*(n-1),2)/Q)
        assert lb2<=lb<=Zf<=mb<=Zb
        count+=1
print('finite-spectrum exact checks',count)
# One-dimensional line averages in a cube for arbitrary phases, direction component.
# Midpoint integration error <= derivative bound * L/(4m).
max_violation=0.; cases=0
for a in (.2, .7, 1.3):
    i0=sum((a*a/4)**j/factorial(j)**2 for j in range(30))
    for k in (.5, 1.7, 4.2):
        for L in (2., 17., 71.):
            for phase in (0.,1.23):
                m=8192
                avg=sum(exp(a*cos(k*(-L/2+(i+.5)*L/m)-phase)) for i in range(m))/m
                err=a*abs(k)*exp(a)*L/(4*m)
                upper=i0+2*pi*exp(a)/(abs(k)*L)
                assert avg<=upper+err+1e-12
                max_violation=max(max_violation,avg-upper-err); cases+=1
print('line-average quadrature checks',cases,'max positive violation',max_violation)
print('end UTC',datetime.now(timezone.utc).isoformat())
