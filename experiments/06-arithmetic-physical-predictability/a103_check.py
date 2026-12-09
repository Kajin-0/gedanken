import sympy as s
from itertools import combinations, product
from random import Random

a,d=s.symbols('a d', positive=True)
Q=s.Matrix([[-4,1,1,2],[1,-3,1,1],[1,1,-4,2],[2,1,2,-5]])
U=s.diag(1,s.Matrix([[(1+a)/2,(1-a)/2],[(1-a)/2,(1+a)/2]]),1)
B=(U.inv()*Q*U).applyfunc(s.factor)
def mask(A,labels,x,y):
    n=A.rows; H=s.zeros(n)
    for i,j in product(range(n),repeat=2):
        if i!=j and sorted((labels[i],labels[j]))==sorted((x,y)):
            H[i,j]=A[i,j]; H[i,i]-=A[i,j]
    return H
for x,y in [(0,0),(0,1),(1,1)]:
    assert (mask(B,[0,1,1,1],x,y)-U.inv()*mask(Q,[0,1,1,1],x,y)*U).applyfunc(s.simplify)==s.zeros(4)
v=s.eye(4)[:,0]; K=s.Matrix.hstack(*[Q**k*v for k in range(4)])
assert K.det()==-35
assert B.subs(a,3)==s.Matrix([[-4,1,1,2],[1,-s.Rational(8,3),s.Rational(1,3),s.Rational(4,3)],[1,s.Rational(5,3),-s.Rational(13,3),s.Rational(5,3)],[2,0,3,-5]])
R=B[2,1]*B[1,3]*B[3,2]/(B[1,2]*B[3,1]*B[2,3])
J=(B[2,1]-B[1,2])/4
assert s.simplify(J-(a*a-1)/(8*a))==0
assert s.limit((3-a)*R,a,3)==24
assert R.subs(a,2)==s.Rational(55,7) and J.subs(a,2)==s.Rational(3,16)
assert all(s.Rational(2,5)<=B[i,j].subs(a,2)/B[j,i].subs(a,2)<=s.Rational(5,2) for i,j in combinations(range(4),2))
H=s.zeros(4); H[0,1]=H[1,0]=1; H[0,0]=H[1,1]=-1
for M in [Q+d*H,B.subs(a,2)+d*H]:
    assert M*s.ones(4,1)==s.zeros(4,1) and s.ones(1,4)*M==s.zeros(1,4)
    assert tuple(-mask(M,[0,1,1,1],0,1)[i,i] for i in [1,2,3])==(1+d,1,2)
print('Four-state exact barrier covariance, minimality, boundary, current and affinity: PASS')
print('Finite-affinity witness: activity 4, entropy gap (3/16)*log(55/7), maximum affinity log(5/2)')
print('Distinct-profile perturbation: stationary law and escape profiles (1+d,1,2) verified')
# Reconstruct using scalar escape-profile moments and Lagrange projectors.
rng=Random(20261209); cases=0; rates=0
for n in range(3,9):
  for rep in range(5):
    labels=[i%2 for i in range(n)]
    while True:
      M=s.zeros(n)
      for i,j in product(range(n),repeat=2):
        if i!=j: M[i,j]=rng.randint(1,100)
      for i in range(n):M[i,i]=-sum(M[i,j] for j in range(n) if i!=j)
      escape=[sum(M[i,j] for j in range(n) if labels[j]!=labels[i]) for i in range(n)]
      if all(len(set(escape[i] for i in range(n) if labels[i]==x))==labels.count(x) for x in [0,1]):break
    pi=M.T.nullspace()[0].T; pi/=sum(pi); one=s.ones(n,1); ps={}
    for x in [0,1]:
      I=[i for i in range(n) if labels[i]==x]; m=len(I); E=s.diag(*[int(y==x) for y in labels]); T=-E*mask(M,labels,0,1)*E
      moments=[(pi*E*T**k*one)[0] for k in range(2*m)]
      H=s.Matrix(m,m,lambda i,j:moments[i+j]); b=s.Matrix([-moments[m+i] for i in range(m)]); c=H.inv()*b
      z=s.symbols('z'); poly=z**m+sum(c[k]*z**k for k in range(m)); assert s.expand(poly-s.prod(z-escape[i] for i in I))==0
      for i in I:
        P=E
        for j in I:
          if i!=j:P=P*(T-escape[j]*E)/(escape[i]-escape[j])
        ps[i]=P
        assert (pi*P*one)[0]==pi[i]
    for i,j in product(range(n),repeat=2):
      assert (pi*ps[i]*M*ps[j]*one)[0]/(pi*ps[i]*one)[0]==M[i,j]
      rates+=1
    cases+=1
print('Exact moment-polynomial reconstruction:',cases,'generators;',rates,'matrix entries PASS')
