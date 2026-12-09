import numpy as np
from scipy.linalg import eigh, null_space
from scipy.linalg import eigvalsh
import platform, scipy
print('versions',platform.python_version(),np.__version__,scipy.__version__)
theta=1/32
rng=np.random.default_rng(20261208)
max_flat=0.; max_mass=0.; min_norm=1e9; max_norm=0.; max_response=0.; checks=0
for L in (6,10,14,26,50,102,202):
 m=L//2
 # odd cycle: alternating color of first m-1 edges; final edge separate
 O=np.eye(m)
 for color in range(3):
  R=np.eye(m)
  for i in range(m):
   if (i%2 if i<m-1 else 2)!=color: continue
   j=(i+1)%m
   R[np.ix_([i,j],[i,j])]=[[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]]
  O=R@O
 h=np.zeros((L,L));h[::2,1::2]=O;h[1::2,::2]=O.T
 flat=np.linalg.norm(h@h-np.eye(L),2);max_flat=max(max_flat,flat); assert flat<1e-12
 # shortest ring distance
 dist=np.abs(np.arange(L)[:,None]-np.arange(L));dist=np.minimum(dist,L-dist)
 assert np.max(np.abs(h[dist>7]),initial=0)<1e-14
 edge=np.abs(h[np.arange(L),(np.arange(L)+1)%L]); assert edge.min()>=theta/2
 E,U=eigh(h);assert np.max(abs(E-np.r_[-np.ones(m),np.ones(m)]))<1e-12
 P=U[:,:m]@U[:,:m].T;assert np.max(abs(np.diag(P)-.5))<1e-12
 W=np.column_stack([2*U[:,i]*U[:,j] for i in range(m) for j in range(m,L)])
 M=W@W.T;K=np.diag(np.sum(h*h,axis=1))-h*h
 err=np.linalg.norm(M-K,2);max_mass=max(max_mass,err);assert err<1e-11
 G=2*np.eye(L)-np.roll(np.eye(L),1,axis=0)-np.roll(np.eye(L),-1,axis=0)
 Q=null_space(np.ones((1,L))); ev=eigvalsh(Q.T@M@Q,Q.T@G@Q); assert ev.min()>=theta**2/4-1e-10; assert ev.max()<=49+1e-10
 min_norm=min(min_norm,ev.min()); max_norm=max(max_norm,ev.max())
 for z in (1j,2j,1+.2j,2+.4j,3+1j):
  # independent transitions and all-flat spectral form
  gaps=np.array([E[j]-E[i] for i in range(m) for j in range(m,L)])
  response=(W*(gaps/2/(z*z-gaps*gaps)))@W.T
  err=np.linalg.norm(response-M/(z*z-4),2);max_response=max(max_response,err);assert err<1e-11
  checks+=1
 print('L',L,'min nearest hopping',edge.min(),'min normalized mass',ev.min(),'max normalized mass',ev.max())
print('systems',7,'response checks',checks,'max flat error',max_flat,'max fsum error',max_mass,'max response error',max_response,'min normalized mass',min_norm,'max normalized mass',max_norm)
# Lindblad projector identity for random complex jumps, finite Fock sectors.
from itertools import combinations
max_id=0.
for L in (4,6,8):
 states=np.array([[int(i in a) for i in range(L)] for a in combinations(range(L),L//2)])
 n=len(states)
 for j in range(L):
  P=np.diag(states[:,j]);A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A/=np.linalg.norm(A,2)
  def D(X):return A.conj().T@X@A-(A.conj().T@A@X+X@A.conj().T@A)/2
  C=A@P-P@A
  err=np.linalg.norm(D(P)-D(P)@P-P@D(P)-C.conj().T@C,2);max_id=max(max_id,err);assert err<1e-12
print('Lindblad identities',18,'max error',max_id)
