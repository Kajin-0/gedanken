import numpy as np, scipy, sys
from itertools import product
from scipy.sparse import coo_matrix, eye, kron, diags
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
from scipy.integrate import quad
GAM=.2; PHI=.1; KAP=.6; g=1.; T=np.pi/2
A=np.array([[-KAP/2,-1j*g],[-1j*g,-GAM/2-2*PHI]],complex)
c=lambda t:abs(expm(A*t)[0,1])
I1=quad(c,0,T)[0]
def run(G,M,spin):
 N=len(G); basis=[(a,*b) for b in product(range(2 if spin else M+1),repeat=N) if sum(b)<=M for a in range(M-sum(b)+1)]
 ix={x:i for i,x in enumerate(basis)}; d=len(basis); ops=[]
 for j in range(N+1):
  row=[]; col=[]; val=[]
  for i,x in enumerate(basis):
   if x[j]:
    y=list(x); y[j]-=1;row.append(ix[tuple(y)]);col.append(i);val.append(np.sqrt(x[j]))
  ops.append(coo_matrix((val,(row,col)),shape=(d,d)).tocsr())
 a=ops[0]; B=sum(ops[1:])/np.sqrt(N); H=g*(B.T@a+a.T@B); I=eye(d,format='csr')
 L=-1j*(kron(I,H)-kron(H.T,I))
 for op,rate in [(a,KAP)]+[(b,GAM) for b in ops[1:]]:
  z=op.T@op; L+=rate*(kron(op,op)-.5*kron(I,z)-.5*kron(z.T,I))
 occ=np.array(basis)[:,1:]; delta=occ[:,None,:]-occ[None,:,:]
 deph=-2*np.einsum('abi,ij,abj->ab',delta,G,delta)
 L+=diags(deph.ravel(order='F'))
 X=np.zeros((d*d,M+1),complex)
 for n in range(M+1):X[ix[(n,)+(0,)*N]*(d+1),n]=1
 Y=expm_multiply(L*T,X,traceA=L.diagonal().sum()*T)
 p=Y[np.arange(d)*(d+1)].real; assert np.max(abs(p.sum(0)-1))<1e-10 and p.min()>-1e-10
 means=np.array(basis)[:,0]@p
 lam=np.linalg.eigvalsh(G)[-1]; ell=np.abs(G).sum()/N
 # Integral local occupation bound uses elapsed time (T-t), not propagation time.
 noise=quad(lambda t:4*c(T-t)**2*min(lam,g*g*t*t*ell)/N,0,T,epsabs=1e-11)[0]
 for n in range(M+1):
  sat=2*g/N*max(j*np.sqrt(n-j) for j in range(min(n,N)+1))*I1 if spin else 0
  assert means[n] <= (sat+np.sqrt(n*noise))**2+1e-10,(N,spin,n,means[n],noise)
 factorials=(np.array(basis)[:,0]*(np.array(basis)[:,0]-1))@p
 return means,factorials
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
for N in [2,4,6]:
 signs=np.r_[np.ones(N//2),-np.ones(N//2)]; block=np.eye(N);block[:N//2,:N//2]=1
 for name,G in [('independent',PHI*np.eye(N)),('localized',PHI*block),('common',PHI*np.ones((N,N))),('balanced',PHI*np.outer(signs,signs))]:
  s,_=run(G,2,True); b,bf=run(G,2,False); assert abs(s[1]-b[1])<1e-10
  assert abs(b[2]-2*b[1])<1e-10
  e2=bf[2]/2; assert b[1]**2-1e-10<=e2<=b[1]+1e-10
  print(N,name,'lambda',np.linalg.eigvalsh(G)[-1],'ell',np.abs(G).sum()/N,'spin',s.tolist(),'boson',b.tolist(),'eta second moment',e2,'second/mean squared',e2/b[1]**2)
  if name=='common':common=b[1]
  if name=='balanced':assert abs(common-b[1])>1e-5
print('PASS: 72 mean bounds, 12 single-excitation matches, 12 conditional-loss moment checks, 3 isospectral contrast checks')
for N in [10**3,10**6,10**9]:
 k=round(N**.6); lam=PHI*k; ell=PHI*(k*k+N-k)/N
 print('localized asymptotic',N,k,'spectral scaled',lam/N**(1/3),'local scaled',ell/N**(1/3))
