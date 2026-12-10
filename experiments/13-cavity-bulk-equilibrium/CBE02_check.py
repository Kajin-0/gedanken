# Executed locally 2026-12-09, Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0.
import numpy as np
from scipy.integrate import quad
from scipy.special import zeta
D=1.; lam=1.
f=lambda a:quad(lambda k:k*np.exp(-(k/lam)**2)/(D+k)/(2*np.pi),a,np.inf,epsabs=1e-13,epsrel=1e-12)[0]
I=quad(lambda k:k*k*np.exp(-(k/lam)**2)/(D+k)/np.pi**2,0,np.inf,epsabs=1e-13,epsrel=1e-12)[0]
for L in (5,10,20,40,80):
 h=np.pi/L
 S=(f(0)+2*sum(f(n*h) for n in range(1,int(10*lam/h)+1)))/L
 d=S-I
 asym=np.pi**2/(360*D**2*L**4)
 print(f'{L:3d} {d:.12e} {asym:.12e} {d/asym:.8f}')
