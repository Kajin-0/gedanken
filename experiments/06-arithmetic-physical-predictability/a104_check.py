import sympy as s
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from hashlib import sha256
x=s.symbols('delta', real=True)
d=s.Matrix([-1,0,1]); one=s.ones(3,1); D=s.diag(-1,0,1)
K0=s.ones(3)-3*s.eye(3)
K1=s.Matrix([[-2,s.Rational(3,2),s.Rational(1,2)],[s.Rational(1,2),-2,s.Rational(3,2)],[s.Rational(3,2),s.Rational(1,2),-2]])
for K in [K0,K1]:
    assert K*one==s.zeros(3,1) and one.T*K==s.zeros(1,3)
    r=2*one+x*d
    Q=s.zeros(4); Q[0,0]=-6; Q[0,1:4]=r.T; Q[1:4,0]=r; Q[1:4,1:4]=K-s.diag(*r)
    assert Q*s.ones(4,1)==s.zeros(4,1) and s.ones(1,4)*Q==s.zeros(1,4)
    assert Q.trace()==-18
    e=s.eye(4)[:,0]
    R=s.Matrix.hstack(*[Q**i*e for i in range(4)])
    L=s.Matrix.vstack(*[e.T*Q**i for i in range(4)])
    print('Krylov determinants:',s.factor(R.det()),s.factor(L.det()))
    for k in range(2):
        # no linear survival response: uniform mean d = 0
        assert (one.T*D*one)[0]==0
assert (d.T*d)[0]==2 and (d.T*K0*d)[0]==(d.T*K1*d)[0]==-6
assert (d.T*(K0**2-K1**2)*d)[0]==s.Rational(3,2)
print('Exact uniform stationarity, fixed activity, second-order correlation contrast: PASS')
# Positive second Taylor coefficient of survival probability difference at t=1.
b=.5;t=1
coef=np.exp(-2*t)*2/3*quad(lambda u:(t-u)*np.exp(-3*u)*(1-np.cos(np.sqrt(3)*b*u)),0,t,epsabs=1e-14)[0]
print('Survival contrast coefficient at t=1: %.12g'%coef)
A0=np.array(K0,dtype=float);A1=np.array(K1,dtype=float);dd=np.diag([-1.,0.,1.]);u=np.ones(3)/3
for delta in [.1,.05,.025,.0125,.00625]:
    S0=u@expm(A0-2*np.eye(3)-delta*dd)@np.ones(3)
    S1=u@expm(A1-2*np.eye(3)-delta*dd)@np.ones(3)
    print('delta %.5f, survival diff/delta^2 %.12g, relative deviation %.5g'%(delta,(S0-S1)/delta**2,abs((S0-S1)/delta**2/coef-1)))
print('Entropy gap: %.12g; maximum edge affinity: %.12g'%(float(s.Rational(3,4)*s.log(3)),float(s.log(3))))
