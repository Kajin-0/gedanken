import numpy as np
from math import pi, log
from scipy.special import expit
import platform
print(platform.python_version(),np.__version__)
# T10 reference continuum and finite-ring comparison; uniform over selected q.
checks=0; worst=0; minJ=1e9; minK=1e9
for L in (130,258,514,1026,2050):
 k=2*pi*np.arange(L)/L;e=-2*np.cos(k);f=(e<0).astype(float)
 for qi in range(int(np.ceil(L/4)),int(np.floor(L/3))+1):
  q=2*pi*qi/L;s=np.sin(q/2);g=4*s*s;delta=np.roll(e,-qi)-e;a=delta*(f-np.roll(f,-qi))/L/g;lam=delta**2
  S=a.sum();J=np.dot(a,(lam-np.dot(a,lam)/S)**2)/S**2;Jlim=512*pi*s**8/45
  K=np.array([-1/np.sum(a/(lam+y)) for y in (1,2,3)])@np.array([1,-2,1]);
  assert J>=1 and K>=1/1365-1e-12
  worst=max(worst,abs(J/Jlim-1));minJ=min(minJ,J);minK=min(minK,K);checks+=1
print('reference',checks,'max relative J-limit discrepancy',worst,'min J',minJ,'min K',minK)
# Synthetic positive spectra with gap, compare direct curvature to bound based on mean lambda.
rng=np.random.default_rng(20261208); ratio=0;count=0
for _ in range(1000):
 D=rng.uniform(.1,20);omega=D+rng.exponential(3,size=64);a=rng.random(64);a*=rng.uniform(.01,1)/a.sum();S=a.sum();R2=np.dot(a,omega**2)/S
 vals=np.array([-1/np.sum(a/(omega**2+y)) for y in (1,2,3)]);K=vals@[1,-2,1]
 bound=2*(R2+1)/(S*(D**2+1)*(D**2+3))
 assert K>=-1e-10 and K<=bound+1e-10;ratio=max(ratio,K/bound);count+=1
print('synthetic curvature',count,'max K/bound',ratio)
for V in (16,100,1e4,1e6,1e8,1e10,1e12,1e14):
 C=8*(1+V);c=1/(4*V);A0=64/3 # T05 relative measure with G unweighted is <= this conservative A0
 z=log(A0/c);R2=4*C*C*(z*z+2*z+2);Delta=V/4
 K=2*(R2+1)/(c*(Delta**2+1)*(Delta**2+3));m=c/(R2+3);e0=min(m/2,m*m/(16*1365))
 print('V',V,'Kupper',K,'m',m,'eps0',e0)
