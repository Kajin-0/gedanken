import numpy as np
import itertools
from scipy.linalg import eigvalsh
from sympy import symbols, factor, expand
z,w=symbols('z w', nonzero=True)
x=(z+1/z)/2; y=(w+1/w)/2
print('QWZ slice:',factor((1+2*(1+x)*(1+y)).subs(w,1)))
print('trivial nonsquare slice:',factor(5+4*x))
u=x+y
print('square model residual:',expand(4*u**2+(1-u**2)**2-(1+u**2)**2))
# weighted CAR basis Gram and variance bound for 2,3,4 modes
rng=np.random.default_rng(7)
for m in [2,3,4]:
 N=2**m; I=np.eye(N); occ=np.array([[(i>>j)&1 for j in range(m)] for i in range(N)])
 n=np.linspace(.13,.83,m); k=min(n.min(),1-n.max()); prob=np.prod(np.where(occ,n,1-n),axis=1)
 bases=[]
 for j in range(m):
  a=np.zeros((N,N))
  for i in range(N):
   if (i>>j)&1:a[i^(1<<j),i]=(-1)**((i&((1<<j)-1)).bit_count())
  bases.append([I,a/np.sqrt(n[j]),a.T/np.sqrt(1-n[j]),(a.T@a-n[j]*I)/np.sqrt(n[j]*(1-n[j]))])
 words=[]; weights=[]
 for inds in itertools.product(range(4),repeat=m):
  A=I.copy()
  for j,t in enumerate(inds):A=A@bases[j][t]
  words.append(A);weights.append(sum((0,1,1,2)[t] for t in inds))
 words=np.array(words); weights=np.array(weights)
 W=(words*np.sqrt(prob)[None,None,:]).reshape(len(words),-1)
 err=np.max(abs(W@W.T-np.eye(len(words))))
 assert err<1e-12
 count=0; minratio=np.inf
 for d in range(1, min(4,2*m)+1):
  ws=words[weights<=d]; D=len(ws)
  for _ in range(20):
   L=np.einsum('a,aij->ij',rng.normal(size=D)+1j*rng.normal(size=D),ws);L-=np.trace(L)/N*I
   v=np.sum(prob*np.sum(abs(L)**2,axis=0))-abs(np.dot(prob,np.diag(L)))**2
   bound=k**d*np.linalg.norm(L,2)**2/(4*D)
   assert v>=bound-1e-10;minratio=min(minratio,v/bound);count+=1
 print('CAR',m,'words',len(words),'Gram max error',format(err,'.3e'),'variance tests',count,'min ratio',format(minratio,'.5g'))
# exact square branch frame and target covariance on grid
k=2*np.pi*np.arange(64)/64; X,Y=np.meshgrid(k,k,indexing='ij');u=np.cos(X)+np.cos(Y); E=1+u*u
h=np.empty((*u.shape,2,2));h[...,0,0]=1-u*u;h[...,1,1]=-(1-u*u);h[...,0,1]=h[...,1,0]=2*u
I=np.eye(2); A=(E[...,None,None]*I-h)/2;B=(E[...,None,None]*I+h)/2; F=A@A+B@B
P=A/E[...,None,None]; C=np.linalg.solve(F,A@A)
print('square branch frame min',np.linalg.eigvalsh(F).min(),'covariance error',np.max(abs(P-C)))
assert np.max(abs(P-C))<1e-12
