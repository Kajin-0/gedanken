import sympy as s
for m in range(3,9):
    one=s.ones(m,1); d=s.Matrix([s.Rational(2*i,m-1)-1 for i in range(m)]); D=s.diag(*d)
    E=[]
    for j in range(m):
        x=s.Matrix([v**j for v in d])
        for y in E:x-=y*(y.dot(x)/y.dot(y))
        E.append(x)
    a,z=[x/s.sqrt(x.dot(x)) for x in E[-2:]]
    P=z*z.T; R=s.eye(m)+P; Ri=s.eye(m)-P/2; g=s.Rational(1,8); t=s.simplify(a.dot(D*z))
    K=s.ones(m)-m*s.eye(m)+g*(a*z.T+z*a.T); L=Ri*K*R; M=Ri*D*R-D
    assert (M-t*(a*z.T-z*a.T/2)).applyfunc(s.simplify)==s.zeros(m)
    assert 0<t<=1 and R*d==d and R*one==one
    delta=s.symbols('delta', real=True); v=2*one+delta*d; H=L-delta*M
    def Q(G): return s.BlockMatrix([[-2*m*s.ones(1,1),v.T],[v,G-2*s.eye(m)-delta*D]]).as_explicit()
    S=s.diag(1,R); Si=s.diag(1,Ri)
    assert (Q(H)-Si*Q(K)*S).applyfunc(s.simplify)==s.zeros(m+1)
    assert (H*one).applyfunc(s.simplify)==s.zeros(m,1) and (one.T*H).applyfunc(s.simplify)==s.zeros(1,m)
    H1=H.subs(delta,s.Rational(1,16)); assert all(s.simplify(G[i,j]-s.Rational(1,2))>=0 and s.simplify(s.Rational(3,2)-G[i,j])>=0 for G in [L,H1] for i in range(m) for j in range(m) if i!=j)
    assert (H-H.T-s.Rational(3,2)*(g-delta*t)*(a*z.T-z*a.T)).applyfunc(s.simplify)==s.zeros(m)
    assert s.simplify(sum((H1[i,j]-H1[j,i])**2 for i in range(m) for j in range(i+1,m))-s.Rational(9,4)*(g-t/16)**2)==0
    print(f'm={m}: passive similarity, positivity endpoints, gap identity PASS; T={t}')
