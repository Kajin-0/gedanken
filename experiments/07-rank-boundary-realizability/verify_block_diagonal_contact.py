from fractions import Fraction as Q
import numpy as np
from datetime import datetime, timezone
import platform
# Exact repeated squaring constraints and normalized rank-two secants.
exact=0
for m in range(1,9):
 for t in (Q(1,2),Q(1,3),Q(1,4),Q(1,8)):
  v=[Q(1)]+[t**(2**i) for i in range(m)]
  s=sum(x*x for x in v)
  assert s<=Q(4,3)
  for i in range(1,m):
   assert v[i]*v[i]==v[i+1];exact+=1
  assert v[m]*v[m]==t**(2**m);exact+=1
  assert v[1]/s>=3*t/4;exact+=1
print('exact dyadic contact checks',exact)
# Orthogonal K basis: D=diag(A,-A); A00 arbitrary; A0i=b_i;
# Aii=b_(i+1) for i<m, A_mm=0; free lower offdiagonals.
def basis(m):
 p=m+1;n=2*p; mats=[]
 A=np.zeros((p,p));A[0,0]=1;mats.append(A)
 for i in range(1,p):
  A=np.zeros((p,p));A[0,i]=A[i,0]=1
  if i>1:A[i-1,i-1]=1
  mats.append(A)
 for i in range(1,p):
  for j in range(i+1,p):
   A=np.zeros((p,p));A[i,j]=A[j,i]=1;mats.append(A)
 out=[]
 for A in mats:
  D=np.zeros((n,n));D[:p,:p]=A;D[p:,p:]=-A;out.append(D/np.linalg.norm(D))
 return np.array(out)
rng=np.random.default_rng(20261208);count=0;maxproj=0;min_eig=1.;maxratio=0.;maxminor=0.
for m in range(1,7):
 p=m+1;n=2*p;K=basis(m);Kf=K.reshape(len(K),-1)
 assert np.max(abs(Kf@Kf.T-np.eye(len(K))))<1e-12
 proj=lambda D:(D.ravel()-(Kf@D.ravel())@Kf).reshape(n,n)
 kap=1/(2*n); I=np.eye(n)/n
 for _ in range(100):
  v=rng.normal(size=n);v/=np.linalg.norm(v);w=rng.normal(size=n);w/=np.linalg.norm(w)
  P=np.outer(v,v);Qm=np.outer(w,w);D=P-Qm;E=proj(D);err=np.linalg.norm(E)
  B=D-E;A=B[:p,:p];sv=np.linalg.svd(A,compute_uv=False)
  assert sv[1]<=err+1e-12
  for i in range(1,p):
   minor=abs(A[0,0]*A[i,i]-A[0,i]**2)
   assert minor<=np.linalg.norm(A,2)*err+1e-12
   maxminor=max(maxminor,minor/(err+1e-30))
  for P0 in (P,Qm):
   F=I+kap*proj(P0-I);e=np.linalg.eigvalsh(F)[0];min_eig=min(min_eig,e)
   assert e>=1/(2*n)-1e-12 and abs(np.trace(F)-1)<1e-12
  # target b1 actual, not projected: recurrence with conservative bound
  # ||A||<=sqrt(2), |a|<=sqrt(2), each minor <=sqrt(2)*err.
  if err<=1:
   bound=np.sqrt(np.sqrt(2)*err)
   for i in range(m-1,0,-1):bound=np.sqrt(np.sqrt(2)*(bound+err))
   assert abs(D[0,1])<=bound+err+1e-12
  count+=1
 for t in (.25,.5,.75):
  v=np.array([1.]+[t**(2**i) for i in range(m)]);s=v@v
  A=np.outer(v,v)/s;D=np.zeros((n,n));D[:p,:p]=A;D[p:,p:]=-A
  e=proj(D);bound=np.sqrt(2)*t**(2**m)/s
  assert np.linalg.norm(e)<=bound+1e-12
  maxproj=max(maxproj,np.linalg.norm(e)-bound)
  if t<=.5:assert D[0,1]>=.75*t-1e-12
print('random rank-two secant, recurrence and positivity checks',count,'min source eigenvalue',format(min_eig,'.9g'),'max minor/error',format(maxminor,'.9g'))
print('constructed contact checks',18,'max residual excess',format(maxproj,'.9g'))
for m in range(1,7):
 k=2**m; print('depth',m,'dimension',2*(m+1),'contact',k,'lower exponent',format(1/(2*(k-1)),'.9g'),'upper exponent',format(1/(2*k),'.9g'))
print('Python',platform.python_version(),'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat())
print('PASS')
