import numpy as np
rng=np.random.default_rng(20261208)
worst=0.; n=0; max_projector=0.; max_mass=0.; min_gap=1e9
for d in (4,8,16,32):
 for k in (1,2,3):
  for _ in range(40):
   r=np.exp(rng.uniform(-5,5,d)); R=np.diag(r); C=.25; S=np.diag(np.where(r<=C,r,0))
   U=np.linalg.qr(rng.normal(size=(d,k)))[0]; H=np.diag(np.sqrt(r)); Rhat=H@(np.eye(d)-U@U.T)@H
   diff=Rhat-R; rank=np.linalg.matrix_rank(diff,tol=1e-9)
   assert rank==k
   deficit=np.trace(S)-np.trace(Rhat)
   assert deficit<=rank*C+1e-9 and np.linalg.eigvalsh(Rhat).min()>=-1e-9
   worst=max(worst,deficit/(rank*C));n+=1
# Trimer: independent edge-incidence construction and normalized residue ranks.
for L in (6,10,14,26,50,102):
 for c in (.05,.2,.8):
  m=L//2; A=np.zeros((L,m)); B=A.copy(); G=np.zeros((L,L))
  for j in range(m):
   i=2*j; z=(i+2)%L
   A[i,j]=np.sqrt(c/2); A[z,j]=-np.sqrt(c/2)
   B[i,j]=B[z,j]=np.sqrt(c/2); B[i+1,j]=-2*np.sqrt(c/2)
  for i in range(L):
   e=np.eye(L)[i]-np.eye(L)[(i+1)%L]; G+=np.outer(e,e)
  val,V=np.linalg.eigh(G); T=V[:,1:]/np.sqrt(val[1:]); P=T.T@A@A.T@T/c; Q=T.T@B@B.T@T/c
  mass=np.linalg.norm(A@A.T+B@B.T-c*G,2); err=max(np.linalg.norm(P@P-P,2),np.linalg.norm(Q@Q-Q,2),np.linalg.norm(P@Q,2),np.linalg.norm(P+Q-np.eye(L-1),2))
  assert mass<1e-10 and err<1e-10
  assert np.linalg.matrix_rank(P,tol=1e-9)==m-1 and np.linalg.matrix_rank(Q,tol=1e-9)==m
  max_projector=max(max_projector,err);max_mass=max(max_mass,mass)
print(dict(rank_cases=n, trimer_cases=18, max_positive_deficit_ratio=worst,max_projector_error=max_projector,max_mass_error=max_mass,status='PASS'))
