import numpy as np
from scipy.stats import binom
from scipy.integrate import quad
import platform
print(platform.python_version(),np.__version__)
def B(m,n,t):
 l=np.arange(min(m,n)+1);return np.exp((binom.logpmf(l,m,1-t)+binom.logpmf(l,n,1-t))/2).sum()
for tau in [.4,.8,1.]:
 print('B19 corrected',tau,B(12,9,tau)*B(5,8,tau)*abs(np.sin(.047*3*(12-5-3))))
for sigma in [.02,.2,1.,3.]:
 v=1/(4*sigma*sigma)
 for n in [0,3,8]:
  f=lambda x: x*(x-1)
  g=lambda z: f(n+np.sqrt(v)*z)-v-f(n)
  val=quad(lambda z:g(z)**2*np.exp(-z*z/2)/np.sqrt(2*np.pi),-12,12)[0]
  pred=(2*n-1)**2*v+2*v*v
  assert np.isclose(val,pred,rtol=1e-10)
print('12 estimator variance checks passed')
for alpha in [.1,.25,.5,.75]:
 for N in [10**4,10**6]:
  sigma=N**(-alpha);r=.2;R=max(N**.5,(r*N*N)**(1/3),N*sigma)
  m=int(2*R);n=int(R);d=max(1,int(.4*min(R,np.sqrt(R/r),1/sigma)))
  D=B(m,m-d,1-r)*B(n+d,n,1-r)*np.exp(-sigma*sigma*d*d/2)*abs(np.sin(.4/N*d*(m-n-d)))
  print('critical',alpha,N,m+n+1,d,D)
