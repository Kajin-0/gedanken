"""RPI-03 frequency scans, effective transfer and finite full-generator test."""
import numpy as np
from scipy.sparse import diags,eye,kron,bmat,csc_matrix
from scipy.linalg import eig,solve
def data(m,J=1,D=.4,kappa=0):
 n=4*m-1; j=np.arange(1,n+1); lam=4*np.sin(np.pi*j/(2*(n+1)))**2
 ax=np.sin(np.pi*j/4)**2; ax[j%4==0]=0
 ay=(j%2).astype(float); alt=(-1.)**(j+1)
 w=4/(n+1)**2*ax[:,None]*ay[None,:]; L=lam[:,None]+lam[None,:]; c=D/2+1j*J
 def z(omega):
  f=w/(kappa/2+c*L+1j*omega)
  return f.sum(),(alt[:,None]*f).sum()
 return n,z
def effective(a,b):
 return abs(np.exp(-a/a.real)*np.sinh(b/a.real))**2
if __name__=='__main__':
 for m in [2,4,8,16,32,64,128]:
  n,z=data(m); w=np.r_[0,np.geomspace(1e-4/n**2,100,180),-np.geomspace(1e-4/n**2,100,180)]
  ratios=[]
  for f in w:
   a,b=z(f); ratios.append(abs(b)/a.real)
  a,b=z(0); p=effective(a,b)
  print(n,a.real,abs(b),abs(b)/a.real,max(ratios),w[np.argmax(ratios)],p,p*np.log(n)**2,flush=True)
 m=2; n,z=data(m); a,b=z(0); c=.2+1j; N=n*n
 l=diags([-np.ones(n-1),2*np.ones(n),-np.ones(n-1)],[-1,0,1],format='csc'); L=kron(l,eye(n))+kron(eye(n),l)
 i=(2*m-1)*n+m-1; j=(2*m-1)*n+3*m-1; F=np.zeros((N,2)); F[i,0]=F[j,1]=1
 for scale in [.05,.02,.01]:
  g=scale/n; G=bmat([[csc_matrix((2,2)),-1j*g*csc_matrix(F.T)],[-1j*g*csc_matrix(F),-c*L]],format='csc'); T=1/(g*g*a.real)
  ev,V=eig(G.toarray()); amp=V@(np.exp(T*ev)*solve(V,np.eye(N+2)[:,0])); p=abs(amp[1])**2
  print('exact',n,g,T,p,effective(a,b),p/effective(a,b))
 for m in [4,16,64,128]:
  n=4*m-1; M=n+1
  for K in [0,1,10]:
   k=K/M**2; _,z=data(m,kappa=k); a,b=z(k/.4); p=effective(a,b)
   print('scaled absorption',n,K,a.real,abs(b),p,p*np.log(n)**2)
