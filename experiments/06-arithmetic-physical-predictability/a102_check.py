import random
import sympy as s
from itertools import product
r=random.Random(20261209)
t=s.symbols('t', positive=True)
Q=s.Matrix([[-3,2,1],[2,-3,1],[1,1,-2]])
S=s.diag(1,s.Matrix([[(1+t)/2,(1-t)/2],[(1-t)/2,(1+t)/2]]))
B=(S.inv()*Q*S).applyfunc(s.factor)
assert (B*s.ones(3,1)).applyfunc(s.simplify)==s.zeros(3,1)
assert (s.ones(1,3)*B).applyfunc(s.simplify)==s.zeros(1,3)
assert Q.eigenvals()=={-3:1,-5:1,0:1}
assert s.simplify(B.trace())==-8
assert s.simplify(B[0,2]-(3-t)/2)==0
assert s.simplify((B[2,0]-B[0,2])/3-(t*t-1)/(6*t))==0
assert B.subs(t,3)==s.Matrix([[-3,3,0],[s.Rational(5,3),-s.Rational(10,3),s.Rational(5,3)],[s.Rational(4,3),s.Rational(1,3),-s.Rational(5,3)]])
ratio=B[0,1]*B[1,2]*B[2,0]/(B[1,0]*B[2,1]*B[0,2])
assert s.limit((3-t)*ratio,t,3)==24
v=s.Matrix([1,0,0]); assert s.Matrix.hstack(s.ones(3,1),v,Q*v).det()!=0
for k in range(8):
    target=(s.Rational(1,9) if k==0 else 0)+(-5)**k*s.Rational(1,6)+(-3)**k*s.Rational(1,18)
    assert (Q**k)[0,0]/3==target
print('Three-state exact identities: PASS; spectrum 0,-3,-5; activity 8/3; cycle ratio asymptotic 24/(3-t); entropy coefficient 4/9')
# General rational weighted rank-one projector and controlled word checks.
count=0
for n in range(3,7):
  for _ in range(6):
    w=s.Matrix([r.randint(1,9) for i in range(n)]); pi=w.T/sum(w)
    A=s.zeros(n)
    for i in range(n):
      for j in range(i+1,n):
        c=r.randint(1,10); A[i,j]=c/w[i]; A[j,i]=c/w[j]
    for i in range(n): A[i,i]=-sum(A[i,j] for j in range(n) if j!=i)
    P=s.zeros(n); p,q=w[0],w[1]
    P[0,0]=q/(p+q); P[0,1]=-P[0,0]; P[1,1]=p/(p+q); P[1,0]=-P[1,1]
    assert P*P==P and P*s.ones(n,1)==s.zeros(n,1) and pi*P==s.zeros(1,n)
    a=s.Rational(101,100)
    while True:
      U=s.eye(n)+(a-1)*P; Ui=s.eye(n)+(1/a-1)*P; C=Ui*A*U
      if all(C[i,j]>0 for i in range(n) for j in range(n) if i!=j): break
      a=1+(a-1)/2
    assert Ui*U==s.eye(n) and C*s.ones(n,1)==s.zeros(n,1) and pi*C==s.zeros(1,n) and C.trace()==A.trace()
    E=s.diag(*([1,1]+[0]*(n-2))); J=s.eye(n)-E; D1=2*E+3*J; D2=5*E+J
    assert D1*C==Ui*D1*A*U and D2*C==Ui*D2*A*U
    for L,M,N in product([E,J],repeat=3):
      assert pi*L*(D1*C)**2*M*(D2*C)**3*N*s.ones(n,1)==pi*L*(D1*A)**2*M*(D2*A)**3*N*s.ones(n,1)
      count+=1
print('General weighted exact rational controlled word checks:',count,'PASS (24 generators; finite diagnostics only)')
