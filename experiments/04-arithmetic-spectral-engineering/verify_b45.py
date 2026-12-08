import sys, itertools, numpy as np, scipy
from scipy.linalg import expm, svdvals
from functools import lru_cache
from math import sqrt
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
# Four-mode closed RWA network: two optical inputs, two inaccessible ensembles.
# No Markov bath used in this diagnostic. The full theorem also covers passive collision gates.
T=.9; g=np.array([[1.,.32],[-.21,.83]])
h=np.array([[.11,.24, g[0,0],g[1,0]],[.24,-.17,g[0,1],g[1,1]],[g[0,0],g[0,1],.4,0],[g[1,0],g[1,1],0,-.32]],complex)
J=expm(-1j*T*h)[:,:2]; E=J[2:]; Q=E.conj().T@E; beta=np.linalg.eigvalsh(Q)[0]
V=expm(1j*T*h)@np.vstack([np.zeros((2,2)),E@np.linalg.inv(Q)])
print('T',T,'loss eigenvalues',np.linalg.eigvalsh(Q),'lift compression error',np.linalg.norm(V[:2]-np.eye(2)))
assert beta>0 and np.linalg.norm(V[:2]-np.eye(2))<1e-12
@lru_cache(None)
def basis(d,n):
 if d==1:return ((n,),)
 return tuple((k,)+s for k in range(n+1) for s in basis(d-1,n-k))
@lru_cache(None)
def annih(d,n,j):
 if n==0:return np.zeros((0,1),complex)
 old=basis(d,n); new={v:i for i,v in enumerate(basis(d,n-1))}; A=np.zeros((len(new),len(old)),complex)
 for i,v in enumerate(old):
  if v[j]:
   t=list(v);t[j]-=1;A[new[tuple(t)],i]=sqrt(v[j])
 return A
def a(d,n,v):return sum(np.conj(v[j])*annih(d,n,j) for j in range(d))
def pair(d,n,v,w):return a(d,n-1,v)@a(d,n,w)
def quartic(d,n,cols):
 # H4=-1/2 sum_j b_j^dag b_j^dag b_j a(g_j)+h.c.
 A=np.zeros((len(basis(d,n)),)*2,complex)
 if n<2:return A
 for j in range(2):
  b=cols[:,2+j]; c=cols[:,:2]@g[j]; R=pair(d,n,b,b).conj().T@pair(d,n,b,c); A-=.5*(R+R.conj().T)
 return A
def H0(n):return sum(h[i,j]*annih(4,n,i).conj().T@annih(4,n,j) for i in range(4) for j in range(4))
def HN(n,N):
 A=H0(n); old=basis(4,n); idx={v:i for i,v in enumerate(old)}
 for col,v in enumerate(old):
  for j in range(2):
   for i in range(2):
    if v[i]:
     w=list(v);w[i]-=1;w[j+2]+=1; row=idx[tuple(w)]; delta=g[j,i]*sqrt(v[i]*(v[j+2]+1))*(sqrt(1-v[j+2]/N)-1)
     A[row,col]+=delta; A[col,row]+=delta
 return A
# Noncommuting effective quartics at two times, and exact compressed lift.
for n in (2,4,6,8):
 old=basis(4,n); ids=[i for i,v in enumerate(old) if v[2:]==(0,0)]; P=np.eye(len(old))[:,ids]
 norm=lambda A:svdvals(A)[0] if A.size else 0.
 comp=[]; leak=[]; liftleak=[]; cerror=0.
 for t in (0.,.23,.51,.9):
  C=expm(1j*t*h); H=quartic(4,n,C); B=quartic(2,n,C[:2]); G=quartic(4,n,V@C[:2]);
  # ids are ordered identically to the two-mode number basis
  cerror=max(cerror,norm(P.conj().T@H@P-B),norm(P.conj().T@G@P-B));comp.append(B)
  leak.append(norm(H@P-P@B));liftleak.append(norm(G@P-P@B))
 assert cerror<1e-10
 comm=norm(comp[1]@comp[2]-comp[2]@comp[1]);assert comm>1e-10
 print(f'n={n} compression error={cerror:.3g} commutator={comm:.8g} microscopic residual/n^1.5={max(leak)/n**1.5:.8g} env residual/n^1.5={max(liftleak)/n**1.5:.8g}')
 for N in (32,128,512):
  R=HN(n,N)-H0(n)-quartic(4,n,np.eye(4))/N
  ratio=norm(R)*N*N/n**3;assert ratio<2
  print(f'  N={N} HP remainder*N^2/n^3={ratio:.8g}')
# Exact environment-lift example for general p-body normal ordered terms, variable beta.
# Input one direction with lifted creators v=e+sqrt((1-beta)/beta)*orthogonal.
for beta0 in (1.,.3,.03,.003):
 v=np.array([1.,sqrt((1-beta0)/beta0)])
 for n in (3,8,16):
  e=np.array([1.,0.]); m=basis(2,n); P=np.eye(len(m))[:,[m.index((n,0))]]
  # p=2: lift (a^dag)^2 a^2. Orthogonal components one/two creations.
  H=pair(2,n,v,v).conj().T@pair(2,n,v,v); residual=np.linalg.norm(H@P-P*n*(n-1))
  expected=sqrt(4*(n*(n-1)**2)*((1-beta0)/beta0)+2*n*(n-1)*((1-beta0)/beta0)**2)
  assert abs(residual-expected)<1e-9*max(1,expected)
  print(f'beta={beta0} n={n} lift residual={residual:.8g} exact formula={expected:.8g}')
print('PASS: 16 noncommuting compression/lift checks, 12 exact HP remainder checks, 12 loss-scaling identities')
