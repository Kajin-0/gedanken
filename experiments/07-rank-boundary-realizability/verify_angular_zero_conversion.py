import numpy as np, sympy as sp, math, platform
from datetime import datetime, timezone
x,y,z=sp.symbols('x y z',real=True)
F=sp.Matrix([[x*x+z*z,-x*y,-x*z],[-x*y,y*y+x*x,-y*z],[-x*z,-y*z,z*z+y*y]])
det=sp.expand(F.det()); expected=x**4*y**2+y**4*z**2+z**4*x**2-3*x*x*y*y*z*z
assert det==expected
axis=det.subs(x,1); assert sp.expand(axis-y*y*(1-3*z*z+y*y*z*z)-z**4)==0
H=sp.hessian(axis,(y,z)).subs({y:1,z:1});print('exact determinant and axis factorization PASS; equal-ray Hessian', H)
assert H==sp.Matrix([[8,-4],[-4,8]])
# The singular directions and first-order off-diagonal obstruction.
for a in [(1,0,0),(0,1,0),(0,0,1)]+[(1,j,k) for j in (-1,1) for k in (-1,1)]:
    f=F.subs(dict(zip((x,y,z),a))); assert f.rank()==2
assert F.diff(z).subs({x:1,y:0,z:0})[0,2]==-1
assert F.subs({x:1,y:0,z:0})[2,2]==0
print('exact rank-drop and cross-derivative checks',9)
# Local exact factorization via Schur complement, axes and equal-ray charts.
rng=np.random.default_rng(120826)
def f(u):
    x,y,z=u; return np.array([[x*x+z*z,-x*y,-x*z],[-x*y,y*y+x*x,-y*z],[-x*z,-y*z,z*z+y*y]])
# Hessian of determinant in affine chart x=1, integrate Taylor Hessian exactly (polynomial).
a,b,t=sp.symbols('a b t',real=True)
Hv=sp.hessian(axis,(y,z)); J=sp.Matrix(2,2,lambda i,j: sp.integrate((1-t)*Hv[i,j].subs({y:1+t*a,z:1+t*b},simultaneous=True),(t,0,1)))
assert sp.expand((sp.Matrix([[a,b]])*J*sp.Matrix([a,b]))[0]-axis.subs({y:1+a,z:1+b},simultaneous=True))==0
jf=sp.lambdify((a,b),J,'numpy'); count=0; worst=0.; min_eig=1e9
for region in ('axis','equal'):
    for _ in range(500):
        h=rng.uniform(-.08,.08,2); yy,zz=h if region=='axis' else 1+h
        u=np.array([1.,yy,zz]); X=f(u); A=X[:2,:2]; C=X[2:,:2]; P=np.linalg.cholesky(A); den=np.linalg.det(A)
        if region=='axis':
            coef=1-3*zz**2+yy**2*zz**2; assert coef>0
            q=np.array([yy*np.sqrt(coef),zz**2])/np.sqrt(den)
        else:
            Jn=jf(*h); eig=np.linalg.eigvalsh(Jn); min_eig=min(min_eig,eig[0]);assert eig[0]>0
            q=(np.linalg.cholesky(Jn).T@h)/np.sqrt(den)
        L=np.zeros((3,4)); L[:2,:2]=P; L[2:,:2]=np.linalg.solve(P,C.T).ravel(); L[2:,2:]=q
        err=np.linalg.norm(L@L.T-X);assert err<1e-12;worst=max(worst,err);count+=1
print('local smooth Gram reconstruction checks',count,'max residual',worst,'minimum sampled Taylor Hessian eigenvalue',min_eig)
# Bias correction for L(u)=||u|| as a homogeneous nonlinear amplitude.
# Gauss-Hermite integrates Gaussian perturbations; use exact moments on full tensor grid.
from numpy.polynomial.hermite import hermgauss
p,w=hermgauss(22); X,Y=np.meshgrid(p,p,indexing='ij'); W=np.outer(w,w)/np.pi
count=0; maxmean=0.; maxvar=0.
for s in (1e2,1e4,1e6,1e8):
    for rad in (.1,.3,.7,1.):
        if rad*np.sqrt(s)<3: continue
        for th in (0.,.3,.9):
            u=rad*np.array([np.cos(th),np.sin(th)]); e=np.stack([X,Y],axis=-1)/np.sqrt(2*s); v=u+e; n=np.linalg.norm(v,axis=-1)
            # L(v)+DL(v)(u-v)=v.u/||v|| by Euler, Δ||v||=1/||v|| in 2D.
            err=np.einsum('ijk,k->ij',v,u)/n+1/(8*s*n)-rad
            mean=abs(np.sum(W*err)); ms=np.sum(W*err**2)
            maxmean=max(maxmean,mean*s**1.5*rad**2);maxvar=max(maxvar,ms*s**2*rad**2)
            assert mean*s**1.5*rad**2<2 and ms*s**2*rad**2<2;count+=1
print('bias-corrected homogeneous amplitude quadratures',count,'max scaled mean',maxmean,'max scaled mean-square',maxvar)
# Finite two-law inequality for support-kernel derivative lower.
count=0; min_slack=1e9
for _ in range(1000):
    n=7;p0=rng.dirichlet(np.ones(n));p1=rng.dirichlet(np.ones(n));nu=np.minimum(p0,p1);D=np.sum(p1-nu)
    v=rng.normal(size=(n,2))+1j*rng.normal(size=(n,2)); v=v/np.linalg.norm(v,axis=1)[:,None]; v*=np.sqrt(rng.random(n))[:,None]
    X=v[:,:,None]*v[:,None,:].conj();a0=np.dot(p0,X[:,1,1].real);a1=np.dot(p1,X[:,1,1].real);cross=abs(np.dot(p1,X[:,0,1])); bound=np.sqrt(a0)+np.sqrt(D*a1)
    assert cross<=bound+1e-12;min_slack=min(min_slack,bound-cross);count+=1
print('two-law cross-amplitude inequality checks',count,'min slack',min_slack)
print('Python',platform.python_version(),'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
