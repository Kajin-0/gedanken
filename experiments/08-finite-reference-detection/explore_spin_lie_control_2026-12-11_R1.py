import numpy as np

def rank(K):
 z=np.diag([1.,-1.]);x=np.array([[0.,1.],[1.,0.]]);i=np.eye(2);n=K+1;N=np.diag(np.arange(n));jz=N-K/2*np.eye(n)
 jp=np.diag(np.sqrt(np.arange(1,n)*(K+1-np.arange(1,n))),-1);jm=jp.T
 sp=np.array([[0.,0.],[1.,0.]]);sm=sp.T
 I=np.eye(n)
 G=[np.kron(np.kron(z,I),i),np.kron(np.kron(i,I),x),np.kron(np.kron(i,I),z),np.kron(np.kron(sp,jm)+np.kron(sm,jp),i),np.kron(np.kron(z,jz),i),np.kron(np.kron(z,I),z)]
 G=[a/np.linalg.norm(a) for a in G]
 basis=[];queue=[]
 def add(a):
  a=(a+a.conj().T)/2
  for r in range(2):
   for b in basis:a-=np.vdot(b,a).real*b
  norm=np.linalg.norm(a)
  if norm>1e-9:basis.append(a/norm);queue.append(a/norm)
 for a in G:add(a.astype(complex))
 cursor=0
 while cursor<len(queue):
  b=queue[cursor];cursor+=1
  for a in G:add(1j*(a@b-b@a))
  assert len(basis)<=15*K+8,(K,len(basis))
 print(K,len(basis),'expected',15*K+8)
for k in [1,2,3,4,5]:rank(k)
