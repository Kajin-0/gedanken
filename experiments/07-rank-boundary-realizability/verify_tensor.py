"""Exact algebra and finite numerical checks of full-tensor unitary obstruction.
Not an independent theorem or priority audit; no SDP solver required.
"""
import platform
import numpy as np
import sympy as sp
from scipy.optimize import brentq
x=sp.Matrix(sp.symbols('x0:3',real=True)); a,b,c=[v*v for v in x]
F=sp.diag(a+c,b+a,c+b)
for i in range(3):
    for j in range(i): F[i,j]=F[j,i]=-x[i]*x[j]
assert sp.expand(F.det()-(a*a*b+b*b*c+c*c*a-3*a*b*c))==0
for i in range(3):
    for j in range(i):
        minor=sp.Poly(sp.expand(F.extract([i,j],[i,j]).det()),*x)
        assert all(coef>=0 for coef in minor.coeffs())
D=sp.symbols('D',real=True,nonnegative=True)
dstar=2/sp.sqrt(3)-1
assert sp.simplify(3*dstar*dstar+6*dstar-1)==0
# At threshold choose cross-block entries -h, a-block entries -1+h.
d=1+dstar; h=(1-dstar)/2
assert sp.simplify(h*h-dstar*d)==0
G=sp.zeros(9); ids=lambda i,j:3*i+j
for i in range(3):
    for j in range(3): G[ids(i,j),ids(i,j)]=d if i==j or i==(j+1)%3 else dstar
for i in range(3):
    for j in range(i):
        G[ids(i,i),ids(j,j)]=G[ids(j,j),ids(i,i)]=-1+h
        G[ids(i,j),ids(j,i)]=G[ids(j,i),ids(i,j)]=-h
M=sp.Matrix(9,3,lambda k,i:x[k%3] if k//3==i else 0)
assert all(sp.simplify(v)==0 for v in M.T*G*M-F-dstar*(x.dot(x))*sp.eye(3))
# Gram eigenvalue blocks: one null a-block mode, two positive; three rank-one pairs.
assert sp.simplify(d+2*(-1+h))==0
assert d-(-1+h)>0 and d+dstar>0
print('Python',platform.python_version(),'NumPy',np.__version__,'SymPy',sp.__version__)
print('exact determinant, 3 principal minors, Gram reconstruction, PSD block eigenvalues: PASS')
print('isotropic SOS threshold',sp.N(dstar,16),'threshold Gram rank',G.rank())
# Test same scalar and contracted curvature as isotropic comparison.
axis_sum=sum((F.subs(dict(zip(x,np.eye(3,dtype=int)[k]))) for k in range(3)),sp.zeros(3))
assert axis_sum==2*sp.eye(3)
assert sp.expand(sp.trace(F)-2*x.dot(x))==0
rng=np.random.default_rng(20261208); U=rng.normal(size=(10000,3)); U/=np.linalg.norm(U,axis=1)[:,None]
vals=np.stack([U[:,0]**2+U[:,2]**2,U[:,1]**2+U[:,0]**2,U[:,2]**2+U[:,1]**2],axis=1)
A=-U[:,:,None]*U[:,None,:]; A[:,np.arange(3),np.arange(3)]=vals
mineig=np.linalg.eigvalsh(A)[:,0].min(); assert mineig>=-1e-12
assert np.linalg.eigvalsh(A+.1*np.eye(3))[:,0].min()>=.1-1e-12
Gf=np.array(G.evalf(),float); GF=np.linalg.eigvalsh(Gf); assert GF[0]>=-1e-12
print('10000 seeded directional PSD checks; minimum sampled eigenvalue',format(mineig,'.8g'))
print('threshold Gram numeric eigenvalues',np.array2string(GF,precision=9))
for delta in (0.,.0625,.1):
    fun=lambda e:delta+5*e+2*np.sqrt((delta+e)*(1+delta+e))-1
    root=brentq(fun,0,1); print('nine-direction operator-norm gap lower bound',delta,format(root,'.12g'))
# Direct Poisson trace distance for same conditional mark, distinct count only.
# Bound via n Bernoulli-Poisson couplings; values are not channel optimizations.
from scipy.stats import binom, poisson
for n in (32,128,512,2048):
    lam=1.7; ks=np.arange(n+1); tv=.5*(np.abs(binom.pmf(ks,n,lam/n)-poisson.pmf(ks,lam)).sum()+poisson.sf(n,lam))
    assert tv<=lam*lam/n+1e-14
    print('binomial-Poisson TV',n,format(tv,'.9g'),'coupling bound',format(lam*lam/n,'.9g'))
print('PASS')
