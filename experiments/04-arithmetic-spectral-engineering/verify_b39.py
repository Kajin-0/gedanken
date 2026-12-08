import numpy as np
import scipy
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from math import pi
import sys
T=pi/2; d=.3; kap=.6
# Piecewise Gauss-Legendre quadrature resolves shrinking layer independently of width.
z,w=leggauss(384)
def rule(l,r):return (l+r)/2+(r-l)*z/2,w*(r-l)/2
def chi(x):
 x=np.clip(x,0,1);return x**3*(10-15*x+6*x*x)
x,wx=rule(0,1); c=chi(x)
H=2*(np.minimum(c[:,None],c[None,:])-c[:,None]*c[None,:])
C=np.sqrt(np.sum(H**2*wx[:,None]*wx[None,:]))
# Independent nested triangular integration for limiting HS norm.
C_exact=np.sqrt(8*quad(lambda y:(1-chi(y))**2*quad(lambda x:chi(x)**2,0,y,epsabs=1e-14)[0],0,1,epsabs=1e-14)[0])
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print(f'limiting HS constant {C_exact:.12f}; grid {C:.12f}; RMS constant {np.sqrt(2)*C_exact:.12f}')
assert abs(C-C_exact)<1e-5
for a in [.25,.125,.0625,.03125,.015625,.0078125]:
 t0,w0=rule(0,T-a); t1,w1=rule(T-a,T); t=np.r_[t0,t1]; wt=np.r_[w0,w1]; sw=np.sqrt(wt)
 c=chi((T-t)/a); f1=np.sin(2*t); fa=2*np.sin(t)**2*c
 K=2*np.sin(t[:,None])*np.sin(t[None,:])*np.cos(t[:,None]-t[None,:])*np.minimum(c[:,None],c[None,:])
 Ks=.5*(np.outer(f1,f1)+np.outer(fa,fa))
 R=(K-Ks)*sw[:,None]*sw[None,:]; Kmat=K*sw[:,None]*sw[None,:]
 U,_=np.linalg.qr(np.stack([f1*sw,fa*sw],axis=1)); cond=Kmat-U@(U.T@Kmat@U)@U.T
 print(f'a={a:.7f} raw_HS/a={np.linalg.norm(R)/a:.9f} optimal_HS/a={np.linalg.norm(cond)/a:.9f} projection_change/a={np.linalg.norm(R-cond)/a:.9f}')
 assert np.linalg.norm(cond)<=np.linalg.norm(R)+1e-12
 assert np.linalg.norm(R)/a<2
assert abs(np.linalg.norm(cond)/a-C_exact)<.015
# Exponent algebra: q=R_N and a=a0 at critical scaling; powers of N match.
for b in [.251,.26,.28,.30,.32,.332]:
 p=5/6-b/2; alpha=1/6-b/2; old=8/9-2*b/3
 signal=1.5*p-1-1.5*alpha; residual=1-b-p-alpha
 assert abs(signal)<1e-12 and abs(residual)<1e-12 and 2/3<p<old<1-b
print('PASS: six boundary widths, limiting conditional residual constant, six exponent checks')
