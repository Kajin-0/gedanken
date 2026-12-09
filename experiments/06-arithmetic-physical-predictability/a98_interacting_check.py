import numpy as np
from scipy.sparse.linalg import eigsh,LinearOperator
from numpy.polynomial.hermite import hermgauss
from scipy.linalg import eigh
# Dimensionless hbar=M1=M2=q1=q2=1; distinct trap frequencies.
w1,w2=1.,1.3
n=8; d=n*n; nq=40
nodes,weights=hermgauss(nq)
h=np.empty((nq,n));h[:,0]=np.pi**(-.25);h[:,1]=np.sqrt(2)*nodes*h[:,0]
for j in range(1,n-1):h[:,j+1]=np.sqrt(2/(j+1))*nodes*h[:,j]-np.sqrt(j/(j+1))*h[:,j-1]
Q=np.kron(np.sqrt(weights)[:,None]*h,np.sqrt(weights)[:,None]*h)
assert np.max(abs(Q.T@Q-np.eye(d)))<1e-12
def mat(w,F,m):
 z=(nodes[:,None]+1j*nodes[None,:])/np.sqrt(w)+F/w**2
 r=np.exp(-abs(z)**2/2)
 def project(a):return Q.T@(a.ravel()[:,None]*Q)
 def harmonic(k):return (np.e/k)**(k/2)*z**k*r
 v=project(harmonic(m).real);h2=harmonic(2*m)
 return v,project(r),project(h2.real),project(h2.imag)
E=np.arange(n)[:,None]+np.arange(n)[None,:]+1
D=w1*E.ravel()[:,None]+w2*E.ravel()[None,:]
# W=1/2 (radial product + normalized 2m angular dot product).
def run(m,F,eta,lam,eps=0.,wantvec=False):
 V1,R1,C1,S1=mat(w1,F,m);V2,R2,C2,S2=mat(w2,F,m)
 def mv(v):
  Y=v.reshape(d,d)
  out=D*Y+eps*(V1@Y)+eta*(Y@V2.T)
  out+=lam/2*(R1@Y@R2.T+C1@Y@C2.T+S1@Y@S2.T)
  return out.ravel()
 H=LinearOperator((d*d,d*d),matvec=mv,dtype=np.float64)
 start=np.zeros(d*d);start[0]=1
 ev,u=eigsh(H,k=1,which='SA',tol=2e-13,v0=start)
 Y=u[:,0].reshape(d,d); val=np.sum(Y*(V1@Y));res=np.linalg.norm(mv(u[:,0])-ev[0]*u[:,0]);
 return ev[0]-F**2/2*(1/w1**2+1/w2**2),val,res
worst=0;worstres=0
for m in [3,4,5,6]:
 for F in [.35,.55,.8]:
  exact=(np.e/m)**(m/2)*(1/(1+1/(2*w1)))**(m+1)*(F/w1**2)**m*np.exp(-(F/w1**2)**2/(2*(1+1/(2*w1))))
  _,a,r=run(m,F,0,0);worst=max(worst,abs(a-exact));assert abs(a-exact)<1e-12
  _,b,r=run(m,F,.04,.06);worstres=max(worstres,r);assert b>0
  print('m',m,'F',F,'exact uncoupled',f'{exact:.12g}','coupled derivative',f'{b:.12g}','ratio',f'{b/exact:.9g}','residual',f'{r:.3g}')
 # exact energy difference numerical finite epsilon comparison at fixed nonzero field
 F=.8;ep=.005
 e0,b,r=run(m,F,.04,.06)
 ep1,_,r1=run(m,F,.04,.06,ep);em1,_,r2=run(m,F,.04,.06,-ep)
 rel=abs((ep1-em1)/(2*ep)-b)/abs(b);assert rel<.001
 print('pair',m,'energy difference',f'{ep1-em1:.12g}','central derivative relative error',f'{rel:.6g}')
print('uncoupled analytic cases',12,'max abs error',worst,'coupled cases',12,'max residual',worstres)
