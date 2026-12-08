"""Independent algebraic cross-checks of pinned rank-boundary claims.
Not a formal verification of the full analytic theorems.
"""
import sympy as s
from itertools import combinations
from fractions import Fraction

x,y,z=s.symbols('x y z', real=True)
u=s.Matrix([x,y,z]); vs=list(u); r2=u.dot(u)
a,b,c=s.symbols('a b c', nonnegative=True)
F=s.Matrix([[x*x+z*z,-x*y,-x*z],[-x*y,y*y+x*x,-y*z],[-x*z,-y*z,z*z+y*y]])
checks=0
def eq(a,b,label):
    global checks
    assert s.simplify(a-b)==0,label
    checks+=1

def mat_eq(A,B,label):
    assert A.shape==B.shape,label
    for i in range(A.rows):
        for j in range(A.cols): eq(A[i,j],B[i,j],label)

for i in range(3):
    poly=s.Poly(F[i,i],x,y,z)
    assert all(v>=0 for v in poly.coeffs()); checks+=1
for ij in combinations(range(3),2):
    poly=s.Poly(s.expand(F.extract(ij,ij).det()),x,y,z)
    assert all(v>=0 for v in poly.coeffs()); checks+=1
eq(F.det(),x**4*y**2+y**4*z**2+z**4*x**2-3*x**2*y**2*z**2,'determinant AM-GM')
delta=2/s.sqrt(3)-1; d=1+delta; h=(1-delta)/2
# Gram indexing is row-major (output i,input j), independent of source script.
idx=lambda i,j:3*i+j
G=s.zeros(9)
for i in range(3):
    for j in range(3):
        G[idx(i,j),idx(i,j)]=d if i==j or i==(j+1)%3 else delta
for i,j in combinations(range(3),2):
    G[idx(i,i),idx(j,j)]=G[idx(j,j),idx(i,i)]=-1+h
    G[idx(i,j),idx(j,i)]=G[idx(j,i),idx(i,j)]=-h
R=s.zeros(3,9)
for i in range(3):
    for j in range(3): R[i,idx(i,j)]=vs[j]
mat_eq(R*G*R.T,F+delta*r2*s.eye(3),'threshold reconstruction')
eq(delta*d,h*h,'2x2 determinant zero')
eq(d+2*(-1+h),0,'a-block zero eigenvalue')
eq(d-(-1+h),s.sqrt(3),'a-block positive eigenvalue')
eq(d+delta,4/s.sqrt(3)-1,'pair positive eigenvalue')
assert all(v.is_positive for v in [s.sqrt(3),d+delta]); checks+=1
assert G.rank()==5; checks+=1
D=s.symbols('D',nonnegative=True)
eq(s.expand(4*D*(1+D)-(1-D)**2),3*D**2+6*D-1,'necessary polynomial')
eq(3*delta**2+6*delta-1,0,'threshold root')
mat_eq(R*(G+D*s.eye(9))*R.T,F+(delta+D)*r2*s.eye(3),'above threshold')
# The robust certificate at delta=.1: prove the stated conservative gap > .028 exactly.
q=s.Rational(1,10); e=s.Rational(28,1000)
assert 1-q-5*e>0; checks+=1
assert (1-q-5*e)**2>4*(q+e)*(1+q+e); checks+=1
e0=(7-2*s.sqrt(7))/21
eq((1-5*e0)**2,4*e0*(1+e0),'zero-delta robust root')
assert (1-5*e0).is_positive; checks+=1
# Contraction agrees with isotropic comparison for all delta.
M=F+D*r2*s.eye(3); iso=(2+3*D)*r2*s.eye(3)/3
eq(s.trace(M),s.trace(iso),'trace')
mat_eq(sum((M.subs(dict(zip(vs,s.eye(3)[:,j]))) for j in range(3)),s.zeros(3)),(2+3*D)*s.eye(3),'contracted jet')
# Check rational bounds used by robust proof, without relying on rounded source gap.
g=s.Rational(28,1000); lam=s.Rational(23,10); Z=g/(16*(s.sqrt(lam)+2)); MM=s.sqrt(lam)+1
assert s.simplify(Z**2+(2*MM+2*Z)*2*Z+g/4-g).is_negative; checks+=1
print('SymPy',s.__version__)
print('PASS',checks,'exact symbolic/rational assertions')
print('threshold =',s.N(delta,18),'rank =',G.rank())
print('delta=.1 nine-direction lower bound > 0.028 (exact rational certificate)')
print('This is an algebraic check, not a proof assistant or independent scientific replication.')
