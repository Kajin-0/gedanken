from fractions import Fraction as F
import sympy as s
import numpy as np
from scipy.linalg import expm
from math import factorial

# Exact interpolation matrix for strictly positive control scalings.
# Powers 1..P, with constant coefficient known to be one.
for m in range(3,9):
    P=2*m-3
    alphas=[s.Rational(j,P) for j in range(1,P+1)]
    V=s.Matrix([[a**h for h in range(1,P+1)] for a in alphas])
    W=V.inv()
    assert W*V==s.eye(P)
    # Include terms of degree P+1 and P+2: after division by delta^h,
    # error must have order at least P+1-h.
    delta=s.symbols('delta')
    coeff=s.Matrix([(-1)**h*s.Rational(h+1, h+2) for h in range(1,P+1)])
    v=V*s.diag(*[delta**h for h in range(1,P+1)])*coeff
    v+=s.Matrix([(a*delta)**(P+1)+(a*delta)**(P+2) for a in alphas])
    err=W*v-s.diag(*[delta**h for h in range(1,P+1)])*coeff
    for item in err:
        assert s.Poly(item,delta).as_dict().keys() <= {(P+1,), (P+2,)}
    norm=max(sum(abs(x) for x in W.row(i)) for i in range(P))
    print(f'm={m}, P={P}, exact inverse/remainder PASS; inverse inf-norm={float(norm):.6g}')

# Unknown slopes: power sums through m recover the monic node polynomial.
for m in range(3,9):
    z=s.symbols('z'); d=[s.Rational(2*j,m-1)-1 for j in range(m)]
    e=[s.Integer(1)]
    for h in range(1,m+1):
        e.append(sum((-1)**(j-1)*e[h-j]*sum(x**j for x in d) for j in range(1,h+1))/h)
    assert s.expand(sum((-1)**h*e[h]*z**(m-h) for h in range(m+1))-s.prod(z-x for x in d))==0
print('Unknown-slope Newton identities: 6/6 PASS')

# Numerical illustration of the scaled-control separation, not a certificate.
m=3; P=3; d=np.array([-1.,0.,1.]); D=np.diag(d)
a=d/np.linalg.norm(d); z=np.array([1.,-2.,1.])/np.sqrt(6)
K=np.ones((m,m))-m*np.eye(m)+.125*(np.outer(a,z)+np.outer(z,a))
R=np.eye(m)+np.outer(z,z); L=np.linalg.solve(R,K@R)
assert np.allclose(K.sum(axis=0),0) and np.allclose(L.sum(axis=0),0)
alpha=np.arange(1,P+1)/P; V=np.array([[x**h for h in range(1,P+1)] for x in alpha]); W=np.linalg.inv(V)
for delta in [.125,.0625,.03125,.015625]:
    # Normalized survival conditional on initial B, with b=1, c=alpha, t=1.
    y=np.array([(expm(K-delta*x*D).sum()-expm(L-delta*x*D).sum())/m for x in alpha])
    c=W@y
    print(f'delta={delta:.6f}, scaled highest coefficient={c[-1]/delta**P:.10g}, low-degree residual/δ^P={np.max(np.abs(c[:-1]))/delta**P:.4g}')
