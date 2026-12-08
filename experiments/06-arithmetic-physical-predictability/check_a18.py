"""A18 adversarial finite diagnostics: exact root gaps, multiscale unwrapping, integrated capture/readout/decoder."""
from fractions import Fraction as F
import itertools, datetime, hashlib, sys, math
import numpy as np
import scipy
from scipy.linalg import eigh, eigh_tridiagonal
rng=np.random.default_rng(20261208)
counts=dict(root_gaps=0,phase_unwrap=0,instrument_joint=0,decoded_channel=0)
# Exact rational bracket bisection for f=m(Omega+g^2 f), endpoints.
for a,h,J in [(4,1,1),(5,2,1),(4,3,F(5,4))]:
 a,h,J=map(F,(a,h,J));B=abs(a)+h+2*J;D=max(J,2*J*J/h);O=B+D
 for k in range(1,8):
  g=D/F(k+1);d=h/(2*(O+B)**2)*(J*J/(O+B)**2)**(k-1)
  # Use exact stronger separation evaluated at the upper root endpoint.
  Z=O+g*g/D;dstar=h/(2*(Z+B)**2)*(J*J/(Z+B)**2)**(k-1)
  assert dstar>=d/8 # e^-2>1/8, weaker rational check
  def root(bits,terminal):
   lo,hi=F(0),1/D
   while hi-lo>dstar/64:
    mid=(lo+hi)/2;z=O+g*g*mid;m=terminal
    for b in reversed(bits):m=1/(z-a-h*b-J*J*m)
    if m>mid:lo=mid
    else:hi=mid
   return lo,hi
  old=None
  for bits in itertools.product((0,1),repeat=k):
   low=root(bits,F(0))[0];high=root(bits,1/D)[1]
   if old is not None:
    # Bisection enclosure uncertainty <=2*(dstar/64); derivative bound gives >=dstar/(1+g^2/D^2).
    assert low-old>=dstar/(1+g*g/(D*D))-dstar/32
    counts['root_gaps']+=1
   old=high
# Adversarial bounded mean errors, not stochastic estimator success claim.
for _ in range(800):
 th=float(rng.uniform(0,np.pi/2)) if _>=4 else (0.,np.pi/2,1e-12,np.pi/2-1e-12)[_]
 m=int(rng.integers(0,41));est=np.pi/4
 for j in range(m+1):
  k=2**j;d=rng.choice([-1/8,1/8],2) if _%2 else rng.uniform(-1/8,1/8,2)
  ang=np.arctan2(np.sin(k*th)+d[1],np.cos(k*th)+d[0]);est=(ang+2*np.pi*round((k*est-ang)/(2*np.pi)))/k
  assert abs(est-th)<=np.pi/(8*k)+1e-13
 counts['phase_unwrap']+=1
# Actual end-to-end instrument: explicit small finite chain, capture memory kept isolated,
# all measurement outcomes retained, posterior-dependent decoder. No full-H readout claim.
def lift(U):
 n=U.shape[0];N=2**n;sets=[tuple(j for j in range(n) if i&(1<<(n-1-j))) for i in range(N)];V=np.zeros((N,N),complex)
 for i,a in enumerate(sets):
  for j,b in enumerate(sets):
   if len(a)==len(b):V[i,j]=np.linalg.det(U[np.ix_(a,b)]) if a else 1
 return V
def prop(H,t):
 E,V=eigh(H);return (V*np.exp(-2j*np.pi*t*E))@V.conj().T
def cap(x,t,dt,N):
 H=np.diag(x)+np.diag(np.ones(len(x)-1),1)+np.diag(np.ones(len(x)-1),-1);U=prop(H,dt);v=prop(H,t)[:,0];b=np.zeros(N,complex)
 for j in range(N):v=U@v;b[j]=v[0];v[0]=0
 return b,v
def trace_distance(A,B):return np.sum(abs(eigh(A-B,eigvals_only=True)))/2
for case in range(24):
 M=3;N=12;dt=1/64;t=float(rng.uniform(.1,8));a=4.;h=2.;J=1.;B=8.;D=2.;O=B+D;g=float(rng.uniform(.003,.02))*D;R=4
 prior=np.ones(8)/8;labels=list(itertools.product((0,1),repeat=M));actual=[None]*(2**R);ideal=[None]*(2**R);likelihood=np.zeros((8,2**R));bs=[]
 for iy,bits in enumerate(labels):
  x=a+h*np.array(bits);H=np.diag(x)+np.diag(np.ones(M-1),1)+np.diag(np.ones(M-1),-1);b,v=cap(x,t,dt,N);bs.append(b);mem=N+1;dim=2**M
  # Bell input after extraction: chain x memory x reference, explicit pure encoding.
  state=np.zeros((dim,mem,2),complex);state[0,0,0]=1/np.sqrt(2);state[0,1:,1]=b/np.sqrt(2)
  for k in range(M):state[1<<(M-1-k),0,1]=v[k]/np.sqrt(2)
  G=np.zeros((M+1,M+1));G[0,0]=O;G[1:,1:]=H;G[0,1]=G[1,0]=g
  E,W=eigh(G);lam=E[-1];f=g*np.linalg.solve(lam*np.eye(M)-H,np.eye(M)[0]);theta=np.arctan(np.linalg.norm(f));w=f/np.linalg.norm(f);Z=np.eye(M+1);Z[0,0]=np.cos(theta);Z[1:,0]=np.sin(theta)*w;Z[0,1:]=-np.sin(theta)*w;Z[1:,1:]+=(np.cos(theta)-1)*np.outer(w,w);K=(Z.T@G@Z)[1:,1:]
  # Different interrogation times and two complementary observables.
  actual_branches=[state];ideal_branches=[state];probs=[1.]
  for j in range(R):
   tau=(D/(8*g*g))*2**(j//2);phase=np.diag([1.,np.exp(2j*np.pi*tau*O)]);U=np.kron(phase,np.eye(dim))@lift(prop(G,tau));V=lift(prop(K,tau));probe=np.array([1.,np.exp(-2j*np.pi*tau*(lam-O))])/np.sqrt(2)
   meas=np.array([[0,1],[1,0]],complex) if j%2==0 else np.array([[0,1j],[-1j,0]],complex);_,Q=eigh(meas)
   aa=[];bb=[];pp=[]
   for st,si,pr in zip(actual_branches,ideal_branches,probs):
    inp=np.kron(np.ones((2,1))/np.sqrt(2),st.reshape(dim,-1));out=(U@inp).reshape(2,dim,-1);ip=V@si.reshape(dim,-1)
    for k in range(2):
     coef=np.vdot(Q[:,k],probe);aa.append(np.einsum('i,ijk->jk',Q[:,k].conj(),out).reshape(dim,mem,2));bb.append((coef*ip).reshape(dim,mem,2));pp.append(pr*abs(coef)**2)
   actual_branches,ideal_branches,probs=aa,bb,pp
  likelihood[iy]=probs
  for j,(st,si) in enumerate(zip(actual_branches,ideal_branches)):
   X=st.reshape(dim,-1).T;Y=si.reshape(dim,-1).T;A=X@X.conj().T;C=Y@Y.conj().T
   actual[j]=prior[iy]*A if actual[j] is None else actual[j]+prior[iy]*A
   ideal[j]=prior[iy]*C if ideal[j] is None else ideal[j]+prior[iy]*C
 # Joint classical record + quantum memory (with reference) error.
 Djoint=sum(trace_distance(A,Bb) for A,Bb in zip(actual,ideal));assert Djoint<=2*R*g/D+1e-9;counts['instrument_joint']+=1
 # Decode each record using its ML hypothesis. Retain output qubit + reference.
 def dec(rho,w):
  w=w/np.linalg.norm(w);basis=np.column_stack([w,np.eye(N,dtype=complex)]);Q,_=np.linalg.qr(basis);Q[:,0]*=np.vdot(Q[:,0],w)/abs(np.vdot(Q[:,0],w))
  V=np.zeros((2,N+1,N+1),complex);V[0,0,0]=1;V[1,0,1:]=Q[:,0].conj()
  for k in range(1,N):V[0,k,1:]=Q[:,k].conj()
  out=np.zeros((4,4),complex)
  for k in range(N+1):
   K=np.kron(V[:,k,:],np.eye(2));out+=K@rho@K.conj().T
  return out
 A=np.zeros((4,4),complex);C=A.copy()
 for j in range(2**R):
  w=bs[np.argmax(likelihood[:,j])];A+=dec(actual[j],w);C+=dec(ideal[j],w)
 assert abs(np.trace(A)-1)<1e-10 and abs(np.trace(C)-1)<1e-10
 assert trace_distance(A,C)<=Djoint+1e-9;counts['decoded_channel']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
