import numpy as np
from itertools import combinations
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1])
def bloch(x,y): return np.sin(x)*sx+np.sin(y)*sy+(-1+np.cos(x)+np.cos(y))*sz
# Discrete Chern of charge-s pulled-back Bloch line, using periodic 1x1 twist torus.
for s in [1,3,5]:
 N=64*s; V=np.empty((N,N,2),complex)
 for x in range(N):
  for y in range(N): V[x,y]=np.linalg.eigh(bloch(2*np.pi*s*x/N,2*np.pi*s*y/N))[1][:,0]
 def ch(v):
  ux=np.sum(v.conj()*np.roll(v,-1,axis=0),axis=-1); uy=np.sum(v.conj()*np.roll(v,-1,axis=1),axis=-1)
  ux/=abs(ux);uy/=abs(uy)
  return np.angle(ux*np.roll(uy,-1,axis=0)*np.roll(ux,-1,axis=1).conj()*uy.conj()).sum()/(2*np.pi)
 print('chern',s,ch(V),ch(V.conj()))
# Actual finite-range two-cell QWZ torus with generic twists; 4 orbitals, 12 electron modes.
L=2; thx=.37; thy=.71; H=np.zeros((4,4),complex)
for n in range(L):
 k=(2*np.pi*n+thx)/L
 for x in range(L):
  for y in range(L): H[2*x:2*x+2,2*y:2*y+2]+=np.exp(2j*np.pi*n*(x-y)/L)*bloch(k,thy)/L
s=3; sites=4; nmode=s*sites; D=1<<nmode; U=2.
def op(state,j,create):
 occupied=(state>>j)&1
 if occupied==create:return None
 return state^(1<<j),(-1)**((state&((1<<j)-1)).bit_count())
def apply(state,ops):
 sign=1
 for j,create in ops:
  r=op(state,j,create)
  if r is None:return None
  state,z=r;sign*=z
 return state,sign
rows=[];cols=[];vals=[];mask=(1<<s)-1
for x in range(D):
 defects=sum(0<((x>>(s*i))&mask)<mask for i in range(sites))
 if defects: rows.append(x);cols.append(x);vals.append(U*defects)
 for i in range(sites):
  for j in range(sites):
   r=apply(x,[(s*j+a,False) for a in range(s)]+[(s*i+a,True) for a in reversed(range(s))])
   if r is not None: y,z=r;rows.append(y);cols.append(x);vals.append(z*H[i,j])
M=coo_matrix((vals,(rows,cols)),shape=(D,D)).tocsr(); assert np.max(abs((M-M.getH()).data),initial=0)<1e-12
E,V=eigsh(M,k=2,which='SA',tol=1e-12,v0=np.random.default_rng(91).normal(size=D));idx=np.argsort(E);E=E[idx];v=V[:,idx[0]]; v/=np.linalg.norm(v)
expected=np.linalg.eigvalsh(H);print('dimension',D,'ground',E[0],'expected',expected[expected<0].sum(),'gap',E[1]-E[0], 'bound',min(U,min(abs(expected))))
assert abs(E[0]-expected[expected<0].sum())<1e-10
# Addition/removal spectral moment matrices, full physical Hilbert space, no compressed surrogate.
A=M-E[0]*diags(np.ones(D)); Ac=A.conjugate();max_off=0.;max_diff=0.;num=0
for p in [1,2,3]:
 for create in [False,True]:
  sets=list(combinations(range(nmode),p));W=np.zeros((D,len(sets)),complex)
  for j,S in enumerate(sets):
   ops=[(a,create) for a in (reversed(S) if create else S)]
   for x in np.flatnonzero(abs(v)>1e-12):
    r=apply(int(x),ops)
    if r is not None:y,z=r;W[y,j]+=z*v[x]
  X=W.copy();Y=W.conj().copy();off=diff=0.
  for m in range(5):
   K=W.conj().T@X;Kc=W.T@Y
   scale=max(1.,np.max(abs(K)));off=max(off,np.max(abs(K-np.diag(np.diag(K))))/scale);diff=max(diff,np.max(abs(K-Kc))/scale)
   X=A@X;Y=Ac@Y;num+=1
  print('moments',p,'addition' if create else 'removal','matrix',len(sets),'max_rel_offdiag',off,'max_rel_difference',diff)
  if p<3: assert max(off,diff)<1e-10;max_off=max(max_off,off);max_diff=max(max_diff,diff)
print('moment_matrices',num,'low_order_max_offdiag',max_off,'low_order_max_diff',max_diff)
