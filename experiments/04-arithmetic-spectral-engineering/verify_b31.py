import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh
import scipy
T=np.pi/2
# g=1, damping factor omitted: cancels in R
f=lambda t: 2*np.cos(t)*np.sin(t)
k=lambda s,t: 2*np.cos(max(s,t))*np.cos(t-s)*np.sin(min(s,t))
F=quad(lambda t:f(t)**2,0,T,epsabs=1e-12)[0]
K2=2*quad(lambda t:quad(lambda s:k(s,t)**2,0,t,epsabs=1e-12)[0],0,T,epsabs=1e-12)[0]
KF=2*quad(lambda t:quad(lambda s:k(s,t)*f(s)*f(t),0,t,epsabs=1e-12)[0],0,T,epsabs=1e-12)[0]
R=KF**2/(K2*F**2)
print('numpy',np.__version__,'scipy',scipy.__version__)
print('F',F,'K2',K2,'KF',KF,'R',R,'residual',1-R,'coefficient',KF/F**2)
for n in (64,128,256):
 t=(np.arange(n)+.5)*T/n
 s=t[:,None]; z=t[None,:]; A=2*np.cos(np.maximum(s,z))*np.cos(s-z)*np.sin(np.minimum(s,z))*T/n
 ev=eigvalsh(A); print(n,'largest eigenvalues',ev[-4:],'HS squared',np.sum(ev**2))
assert 0<R<1
print('PASS')
