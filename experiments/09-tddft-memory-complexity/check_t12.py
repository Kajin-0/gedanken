import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
import platform, scipy
print('versions',platform.python_version(),np.__version__,scipy.__version__)
# Exact continuum inverse density and curvature from two separate representations.
S=2/np.pi
nodes,weights=leggauss(160)
u=(nodes+1)/2; w=weights/2
errJ=0.; errK=0.; minK=1e9; tests=0
for q in np.linspace(np.pi/2,2*np.pi/3,65):
 s=np.sin(q/2); A=16*s*s
 def density_u(v):
  # d sigma/dv, lambda=A*(1-s^2*v^2)
  return 4*s**4*A*A/S*v*v/(np.log1p(-v).__sub__(np.log1p(v))**2+np.pi**2)
 J=quad(density_u,0,1,epsabs=1e-11,epsrel=1e-11)[0]
 exactJ=512*np.pi*s**8/45
 assert abs(J-exactJ)<2e-9; errJ=max(errJ,abs(J-exactJ));tests+=1
 def lam(v):return A*(1-s*s*v*v)
 K=quad(lambda v: density_u(v)*2/((lam(v)+1)*(lam(v)+2)*(lam(v)+3)),0,1,epsabs=1e-12,epsrel=1e-11)[0]
 Kdirect=np.dot([1,-2,1],[-1/(S*np.dot(w,1/(y+lam(u)))) for y in (1.,2.,3.)])
 assert abs(K-Kdirect)<1e-10;errK=max(errK,abs(K-Kdirect));minK=min(minK,K);tests+=1
print('continuum identity checks',tests,'max J err',errJ,'max K err',errK,'min continuum K',minK)
# Fixed-width T11 one-pole illustration, not a minimization and not t-V.
# A=5,nu=2, width=0.5 fixed. Contrast collapsing width h=N^-4.
for N in (8,32,128,512,2048):
 for mode,h in [('fixed',.5),('shrinking',N**-4)]:
  lam=2-h*(np.arange(N)+.5)/N; gaps=h*(np.arange(N)+.5)/N
  # compute root in y=x-nu, avoiding loss of significance at small h
  D=lambda y:y-3+np.mean(gaps/(y*(y+gaps)))
  y=brentq(D,np.sqrt(h)*1e-4,.75,xtol=1e-15)
  deriv=1-np.mean(gaps*(2*y+gaps)/(y*y*(y+gaps)**2))
  beta=-1/deriv
  assert beta>0 and beta<=4/9*np.sqrt(h)
  print('illustration',N,mode,'beta',format(beta,'.12g'),'beta/sqrt(h)',format(beta/np.sqrt(h),'.12g'))
