import numpy as np
from scipy.linalg import eigh
import sys, scipy
w=1.3; D=np.array([1.,2.,4.]); d=3.
H=np.diag([0.,d,*D]); n=32
b=np.diag(np.sqrt(np.arange(1,n)),1); p=1j*(b.T-b)/np.sqrt(2); ph=w*np.diag(np.arange(n)+.5)
Gs=[]
for signs in ([1,1,-1],[1,-1,1]):
 G=np.zeros((5,5)); G[0,2:]=G[2:,0]=1; G[1,2:]=G[2:,1]=signs; Gs.append(G)
 S=np.dot(signs,1/(D+w)); C=sum(signs)
 v=w**3*S**2/4-w**2*(C-w*S)**2/(4*d)-w**4*S**2/(2*(d+2*w))
 print('signs',signs,'G eigenvalues',np.linalg.eigvalsh(G),'S',S,'dependent E4',v)
 if len(Gs)==1: vA=v
 else: pred=v-vA
print('predicted B-A E4',pred)
print('lambda, E_B-E_A, quotient, relative error')
for l in [.16,.08,.04,.02,.01]:
 E=[]
 for G in Gs:
  K=np.kron(H,np.eye(n))+np.kron(np.eye(5),ph)+l*w*np.kron(G,p)+l*l*w/2*np.kron(G@G,np.eye(n))
  E.append(eigh(K,subset_by_index=[0,0],eigvals_only=True)[0])
 ratio=(E[1]-E[0])/l**4
 print(f'{l:.3f} {E[1]-E[0]:.12e} {ratio:.10e} {abs(ratio/pred-1):.6e}')
print(sys.version.split()[0],np.__version__,scipy.__version__)
