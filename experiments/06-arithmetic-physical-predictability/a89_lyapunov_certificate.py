"""Exact rational sufficient bounds for the four-mode passive plant."""
import sympy as s
I=s.I; a=s.Matrix([s.Rational(1,2)]*4); C=s.Matrix([[s.Rational(1,4),s.Rational(1,4),-1,-1]]); H=s.diag(-1,1,-2,2)
for i in (0,1):
    L=-I*(H+i*a*a.T)-C.T*C/2
    variables=s.symbols('p:16'); P=s.Matrix(4,4,variables)
    solution=s.solve(list(L.conjugate().T*P+P*L+s.eye(4)),variables)
    P=P.subs(solution)
    assert P==P.conjugate().T
    assert s.simplify(L.conjugate().T*P+P*L+s.eye(4))==s.zeros(4)
    minors=[s.factor(P[:j,:j].det()) for j in range(1,5)]
    assert all(x>0 for x in minors)
    tr=s.trace(P); invtr=s.factor(s.trace(P.inv()))
    assert tr<106 and invtr<3
    print('hypothesis',i,'leading minors',minors,'trace(P)',tr,'trace(P^-1)',invtr)
# Perturbed damping eta*Q, Q=aa* or I; eta <= 1/256 ensures L_eta^*P+P L_eta <= -I/2.
assert s.Rational(106,256)<s.Rational(1,2)
M=s.Integer(18); alpha=s.Rational(1,424); k=s.Rational(1,10000)
assert M*M>106*3
J=M/alpha**2
radius=alpha/2
resolvent_bound=M/radius; derivative_bound=M/radius**2
assert k*k*J<s.Rational(1,2)
assert k*k*resolvent_bound<radius
assert k*k*derivative_bound<s.Rational(1,2)
print('M',M,'alpha',alpha,'eta_ceiling',s.Rational(1,256),'k_ceiling',k)
print('kernel_absorption',k*k*J,'fixed_point_shift',k*k*resolvent_bound,'disk_radius',radius,'fixed_point_lipschitz',k*k*derivative_bound)
