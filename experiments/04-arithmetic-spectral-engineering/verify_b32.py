import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import zeta
L=np.pi/2
for N in (128,256,512):
 x=(np.arange(N)+.5)*L/N
 K=2*np.sin(np.minimum(x[:,None],x))*np.cos(np.maximum(x[:,None],x))*np.cos(x[:,None]-x)*L/N
 E=np.sqrt(4/np.pi)*np.sin(2*x[:,None]*np.arange(1,9))*np.sqrt(L/N)
 C=E.T@K@E
 exact=1/(2*(np.arange(2,9)**2-1))
 err=np.max(abs(C[1:,1:]-np.diag(exact)))
 print('grid',N,'compressed matrix max error',err,'first 4 compressed diagonal',np.diag(C)[1:5])
 assert err<2/N**2
for r in (4,16,64,256):
 n=np.arange(r+1,1000000,dtype=float)
 tail=2*np.sum((1/(2*(n*n-1)))**2)
 print('r',r,'tail',tail,'r^3 tail',r**3*tail)
assert abs(r**3*tail-1/6)<.002
print('PASS')
