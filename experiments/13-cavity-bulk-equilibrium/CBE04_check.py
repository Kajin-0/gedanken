import numpy as np
from scipy.linalg import eigh
from fractions import Fraction as F
import sys, scipy
print('versions',sys.version.split()[0],np.__version__,scipy.__version__)
print('d=2 exact coefficient',F(1,4)*(F(1,2)-F(1,3))+F(1,2)*(F(1,4)-F(1,5)))
for d in (2,3):
 n=24; dim=2**d
 G=np.zeros((dim,dim)); H=np.diag([j.bit_count() for j in range(dim)]).astype(float)
 for j in range(dim):
  for i in range(d): G[j,j^(1<<i)]=1
 P=np.zeros_like(H); P[-1,-1]=1
 a=np.diag(np.sqrt(np.arange(1,n)),1); p=1j*(a.T-a)/np.sqrt(2)
 for l in (.2,.1,.05):
  K=np.kron(H,np.eye(n))+np.kron(np.eye(dim),np.diag(np.arange(n)+.5))+l*np.kron(G,p)+l*l/2*np.kron(G@G,np.eye(n))
  E=eigh(K,subset_by_index=[0,0],eigvals_only=True)[0]; E1=eigh(K+np.kron(P,np.eye(n)),subset_by_index=[0,0],eigvals_only=True)[0]
  print(d,l,f'{E1-E:.12e}',f'{(E1-E)/l**(2*d):.9e}')
