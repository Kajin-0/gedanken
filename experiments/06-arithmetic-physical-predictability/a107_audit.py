import sympy as s
from random import Random
rng=Random(20261209)
words=0; shortcuts=0; gapchecks=0
for m in range(3,8):
    d=s.Matrix([s.Rational(2*i,m-1)-1 for i in range(m)])
    D=s.diag(*d); one=s.ones(m,1); E=[]
    for j in range(m):
        x=s.Matrix([t**j for t in d])
        for y in E: x-=y*(y.dot(x)/y.dot(y))
        E.append(x)
    V=s.Matrix.hstack(*E); H=V.T*V
    J=V.T*D*V
    assert all(J[i,j]==0 for i in range(m) for j in range(m) if abs(i-j)>1)
    assert all(J[i,i+1]!=0 for i in range(m-1))
    a,z=E[-2:]; gamma=s.Rational(1,8); norm2=a.dot(a)*z.dot(z)
    # Use rational coupling g; normalize its exact squared amplitude separately.
    g=1/(8*(1+sum(abs(x) for x in a*z.T+z*a.T)))
    K=s.ones(m)-m*s.eye(m)+g*(a*z.T+z*a.T)
    P=z*z.T/z.dot(z); R=s.eye(m)+P; L=(s.eye(m)-P/2)*K*R
    assert K==K.T and L!=L.T and K.trace()==L.trace()
    assert K*one==L*one==s.zeros(m,1) and one.T*K==one.T*L==s.zeros(1,m)
    assert all(s.Rational(1,2)<=M[i,j]<=s.Rational(3,2) for M in (K,L) for i in range(m) for j in range(m) if i!=j)
    asym=sum((L[i,j]-L[j,i])**2 for i in range(m) for j in range(i+1,m))
    assert asym==s.Rational(9,4)*g**2*norm2
    gapchecks+=1
    kp=[K**j for j in range(3)]; lp=[L**j for j in range(3)]
    for _ in range(24):
        h=rng.randint(1,2*m-4); powers=[rng.randrange(3) for j in range(h-1)]
        def word(ps):
            x=D*one
            for j in reversed(powers):x=D*ps[j]*x
            return one.dot(x)
        assert word(kp)==word(lp)
        words+=1
    assert a.dot((L-K)*z)==g*norm2
    # Verify the last-diagonal exceptional case via independent rational mixed words.
    for i in range(1,m-1):
        for j in range(i+1,m):
            A=E[i]; B=E[j]; G=s.ones(m)-m*s.eye(m)+g*(A*B.T-B*A.T)
            M=G+P/8; h=m-1-j
            c=(A.T*(M*D**h*M-G*D**h*G)*z)[0]
            assert c==(A.T*G*D**h*z)[0]/8 and c!=0
            shortcuts+=1
print('Exact tridiagonal/Jacobi and entropy-gap norm checks:',gapchecks,'dimensions PASS')
print('Randomized exact ordered-word cancellations:',words,'PASS')
print('Highest-diagonal mixed-word shortcuts:',shortcuts,'PASS')
