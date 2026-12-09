import sympy as s
from itertools import product

def setup(m):
    d=s.Matrix([s.Rational(2*i,m-1)-1 for i in range(m)])
    E=[]
    for j in range(m):
        v=s.Matrix([x**j for x in d])
        for u in E: v-=u*(u.dot(v)/u.dot(u))
        assert v.dot(v)>0
        E.append(v)
    return d,s.diag(*d),E

def check(K,L,D,E,p):
    m=K.rows; one=s.ones(m,1)
    assert K*one==L*one==s.zeros(m,1)
    assert one.T*K==one.T*L==s.zeros(1,m)
    assert K.trace()==L.trace() or p==2*m-2
    assert all(s.Rational(1,2)<=M[i,j]<=s.Rational(3,2) for M in [K,L] for i,j in product(range(m),repeat=2) if i!=j)
    A=[one]; B=[one]; count=0
    for n in range(1,p+3):
        def step(G,X):
            z=s.zeros(m,1)
            return [G*(X[j] if j<len(X) else z)-D*(X[j-1] if j else z) for j in range(len(X)+1)]
        A=step(K,A); B=step(L,B)
        for j in range(min(n+1,p)):
            assert one.dot(A[j]-B[j])==0; count+=1
        if n==p+1:
            lead=one.dot(A[p]-B[p])/m
            assert lead!=0
    return count,lead

for m in range(3,9):
    d,D,E=setup(m); u,v=E[-2:]; U=u*v.T+v*u.T
    g=1/(8*(1+sum(abs(x) for x in U)))
    K=s.ones(m)-m*s.eye(m)+g*U
    P=v*v.T/v.dot(v); R=s.eye(m)+P; Ri=s.eye(m)-P/2
    L=Ri*K*R
    assert R*Ri==s.eye(m) and K==K.T and L!=L.T
    p=2*m-3
    count,lead=check(K,L,D,E,p)
    diff=(u.T*(L-K)*v)[0]
    assert diff==g*u.dot(u)*v.dot(v)
    assert lead==g*u.dot(u)*v.dot(v)/(2*m) # p odd; K-L sum of asym cross, minus D signs
    print(f'reversible m={m}, p={p}, cancellations={count}, leading derivative={lead}, time exponent={2*p}')
# A highest-mode diagonal perturbation may appear to evade the bound.
# An off-diagonal hidden circulation opens a shortcut through the polynomial filtration.
for m in range(4,9):
    d,D,E=setup(m); u,v,w=E[-3:]; S=u*v.T-v*u.T
    g=1/(8*(1+sum(abs(x) for x in S))); K=s.ones(m)-m*s.eye(m)+g*S
    P=w*w.T/w.dot(w); L=K+P/8
    assert K-K.T==L-L.T and K!=K.T
    p=2*m-3
    contrast=(u.T*(L*D*L-K*D*K)*w)[0]
    expected=(u.T*K*D*P*w)[0]/8
    assert contrast==expected and contrast!=0
    print(f'highest-diagonal shortcut m={m}, total polynomial degree={p}, mixed word contrast={contrast} != 0')
