import sympy as s
for k in range(1,6):
    m=k+2; one=s.ones(m,1); d=s.Matrix([s.Rational(2*i,m-1)-1 for i in range(m)]); D=s.diag(*d)
    V=s.Matrix.hstack(*[s.Matrix([x**j for x in d]) for j in range(k)])
    P=s.eye(m)-V*(V.T*V).inv()*V.T
    u=P*s.Matrix([x**k for x in d]); z=P*s.Matrix([x**(k+1) for x in d]); v=z-u*(u.dot(z)/u.dot(u))
    assert u.dot(u)>0 and v.dot(v)>0 and u.dot(v)==0
    M=u*v.T-v*u.T; S=M/(2*(1+sum(abs(x) for x in M)))
    K0=s.ones(m)-m*s.eye(m); K1=K0+S
    assert S*V==s.zeros(m,k) and S.T==-S and S*u!=s.zeros(m,1)
    assert all(s.Rational(1,2)<K1[i,j]<s.Rational(3,2) for i in range(m) for j in range(m) if i!=j)
    # Coefficients of (K-delta D)^n 1, recursively, avoiding symbolic expansion.
    A=[one]; B=[one]; checks=0; lead=None
    for n in range(1,2*k+4):
        def advance(K,a):
            z=s.zeros(m,1)
            return [K*(a[j] if j<len(a) else z)-D*(a[j-1] if j>0 else z) for j in range(len(a)+1)]
        A=advance(K0,A); B=advance(K1,B)
        for j in range(min(n+1,2*k)):
            assert one.dot(A[j]-B[j])==0;checks+=1
        if n==2*k+2:
            lead=one.dot(A[2*k]-B[2*k])/m
            assert lead== (S*u).dot(S*u)/m and lead>0
    print(f'k={k}; hidden states={m}; exact low-order cancellations={checks}; first survival derivative coefficient={lead} > 0; predicted time exponent={4*k}')
