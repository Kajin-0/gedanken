import sympy as s
from fractions import Fraction as R
# Reconstruct the Fourier Taylor terms directly, using Laurent angle variable z.
z,k,b,d,t,S,F=s.symbols('z k b d t S F', nonzero=True, real=True)
I=s.I
cos=lambda n:(z**n+z**(-n))/2
count=0
for m in range(3,13):
    # shifted circular polynomial, phase and Gaussian Taylor through F^2
    P=sum(s.binomial(m,j)*(d*F)**j*(-I*b*k)**(m-j)*cos(m-j) for j in range(3))
    ex=1-I*d*t*k*cos(1)*F+(-d*d*t*t*k*k*cos(1)**2/2-d*d/(2*S))*F**2
    T=s.expand(P*ex)
    P0=b**m
    L=d*m*b**(m-1); H=-d*P0*t/2
    Q=d*d*(m*b**(m-1)*t/2-P0/(2*S)); U=-d*d*P0*t*t/4
    assert s.expand(T.coeff(F,0)-(-I)**m*P0*k**m*cos(m))==0
    assert s.expand(T.coeff(F,1)-(-I)**(m-1)*((L*k**(m-1)+H*k**(m+1))*cos(m-1)+H*k**(m+1)*cos(m+1)))==0
    assert s.expand(s.expand(T.coeff(F,2)).coeff(z,m)-(-I)**m*(Q*k**m+U*k**(m+2))/2)==0
    count+=3
print('Fourier Laurent identities',count,'PASS')
m,A,b1,b2,d1,d2,t1,t2,S1,S2=s.symbols('m A b1 b2 d1 d2 t1 t2 S1 S2', positive=True)
# Normalize all degree coefficients by P_i, then use gamma moment recurrences.
l1,l2=d1*m/b1,d2*m/b2
h1,h2=-d1*t1/2,-d2*t2/2
q1,q2=d1**2*(m*t1/(2*b1)-1/(2*S1)),d2**2*(m*t2/(2*b2)-1/(2*S2))
r1,r2=-d1**2*t1**2/4,-d2**2*t2**2/4
J=l1*l2*A/(m-s.Rational(1,2))+l1*h2+h1*l2+q1+q2+(2*h1*h2+r1+r2)*(m+s.Rational(1,2))/A
D=d1*t1-d2*t2
expected=m*m*d1*d2*A/((m-s.Rational(1,2))*b1*b2)+m*D*(d1/b1-d2/b2)/2-(d1*d1/S1+d2*d2/S2)/2-(m+s.Rational(1,2))*D*D/(4*A)
assert s.cancel(J-expected)==0
print('normalized radial identity PASS')
v1,v2=R(1,2),R(5,13); d1,d2=R(1),R(100,169); S1,S2=1+v1,1+v2
amin=(v1-v1*v1/S1+v2-v2*v2/S2)/2
Dmin=d1*(1-v1/S1)-d2; Dmax=d1-d2*(1-v2/S2)
lb=d1*d2*amin-Dmax*d2*v1/2-R(7,6)*Dmax**2*v1*v2/(4*amin)-(d1*d1/S1+d2*d2/S2)*v1*v2/6
assert amin==R(11,36) and Dmin>0 and Dmax==R(67,117) and lb==R(217895,33930468)>0
print('Amin',amin,'Dmin',Dmin,'Dmax',Dmax,'positive bound',lb)
# Independent exact enumeration of allowed low-field weights for m=3..12, through
# five anisotropy insertions per particle. Check necessary transfer lower bound.
checks=0
for m in range(3,13):
 for n in range(m):
  for p in (1,3,5):
   for q in range(6):
    for a in range(-p,p+1,2):
     for c in range(-q,q+1,2):
      for n1 in range(n+1):
       for f1 in range(-n1,n1+1,2):
        for f2 in range(-(n-n1),n-n1+1,2):
         if m*(a+c)+f1+f2: continue
         assert n%2==0 and q%2==1
         transfer=abs(m*a+f1)
         assert transfer>=m-n//2
         checks+=1
print('allowed angular weight cases',checks,'PASS')
# A97 short-time integration coefficient: two contributions with opposite signs.
l=s.symbols('l', positive=True, integer=True)
raw=l/(3*(2*l+2)*(2*l+3))-1/((2*l+1)*(2*l+2)*(2*l+3))
assert s.cancel(raw-(l*(2*l+1)-3)/(3*(2*l+1)*(2*l+2)*(2*l+3)))==0
print('magnetic short-time coefficient PASS')
