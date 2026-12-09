import numpy as np
from scipy.linalg import eigh,eig,solve
from scipy.spatial.distance import cdist

def run(n):
 s=np.pi/2; x=np.indices((n,n)).reshape(2,-1).T; r=cdist(x,x)*s; np.fill_diagonal(r,1)
 C=-.75*np.exp(1j*r)*(1/r+1j/r**2-1/r**3);np.fill_diagonal(C,-.5j)
 H=C.real;K=-2*C.imag
 e,V=eigh(H); p=(n//4)*n+n//2; q=(n-1-n//4)*n+n//2
 decay=np.einsum('ij,ij->j',V,K@V); b=abs(V[p]); match=abs(abs(V[p])-abs(V[q])); gap=np.minimum(np.r_[np.inf,np.diff(e)],np.r_[np.diff(e),np.inf]); score=gap*b/np.maximum(decay,1e-30)
 valid=(match<1e-8)&(b>1e-3)&(gap>1e-10); i=np.argmax(np.where(valid,score,0))
 assert valid[i]
 # half-space parity isometry: plus/minus combinations of x-reflected sites
 left=np.arange(n*n//2); right=(n-1-x[left,0])*n+x[left,1]
 mats=[C[np.ix_(left,left)]+sign*C[np.ix_(left,right)] for sign in [1,-1]]
 sign=1 if V[p,i]*V[q,i]>0 else -1; block=mats[(1-sign)//2]
 vals,U=eig(block); ov=abs(U.conj().T@(np.sqrt(2)*V[left,i]));j=np.argmax(ov); E=vals[j].real; k=-2*vals[j].imag
 print('mode',n,i,'E',E,'k',k,'gapH',gap[i],'b',b[i],'overlap',ov[j], 'Kmin',eigh(K,eigvals_only=True)[0],flush=True)
 best=None
 for g in gap[i]*np.array([.01,.03,.1,.3,1.,3.]):
  T=np.pi/(np.sqrt(2)*g*b[i]); amps=[]; err=0.; conds=[]
  for B in mats:
   N=len(B); A=np.zeros((N+1,N+1),complex);A[0,0]=E;A[1:,1:]=B;A[0,p+1]=A[p+1,0]=g
   G=-1j*A; ev,W=eig(G); rhs=np.zeros(N+1,complex);rhs[0]=1;co=solve(W,rhs)
   amps.append((W[0]*np.exp(ev*T))@co)
   # Bound via column residual Frobenius norm, l2 coeff norm; computed floating-point diagnostic.
   rr=np.linalg.norm(G@W-W*ev, 'fro'); er=np.linalg.norm(W@co-rhs)+T*rr*np.linalg.norm(co)*np.exp(max(0,ev.real.max())*T);err+=er/2
  P=abs((amps[0]-amps[1])/2)**2
  if best is None or P>best[0]:best=(P,g,T,err)
  print('trial',n,g,T,P,err,flush=True)
 print('best',n,*best,flush=True)
if __name__=='__main__':
 for n in [8,12,16,20,24,32]: run(n)
