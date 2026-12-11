import numpy as np,math,json

def setup(K,alpha=2,flat=False):
 L=K+2.; n=np.arange(1,K+2,dtype=float); f=(n/L*(1-n/L))**alpha if not flat else np.ones(K+1); pi=f*f;pi/=sum(pi)
 p=np.r_[1.,pi[1:]/(pi[1:]+pi[:-1]),0.];q=1-p;u=np.sqrt(p);v=np.sqrt(q)
 w=np.sqrt(pi[:-1]*pi[1:]); up=.5*u[1:K+1]*u[2:K+2];dn=.5*v[1:K+1]*v[:K]
 st0=.5*u[1:K+1]*u[:K];st1=.5*v[2:K+2]*v[1:K+1]
 T0=np.diag(st0)+np.diag(up[:-1],-1);T1=np.diag(st1)+np.diag(dn[1:],1)
 H=.5*(np.diff(u)**2+np.diff(v)**2);loss=.5*(H[:-1]+H[1:])
 S=np.diag(st0+st1)+np.diag(np.sqrt(up[:-1]*dn[1:]),1)+np.diag(np.sqrt(up[:-1]*dn[1:]),-1)
 gap,U=np.linalg.eigh(np.eye(K)-S); c=(U.T@np.sqrt(w))**2
 def C(n):return float(sum(c*(1-gap)**n))
 lo=0;hi=1
 while C(hi)>=.5:hi*=2
 while hi-lo>1:
  m=(lo+hi)//2
  if C(m)>=.5:lo=m
  else:hi=m
 return locals()
for K in [8,16,32,64,128,256,512]:
 z=setup(K);L=K+2
 print('base',K, 'C0',sum(z['w']),'D',sum(z['w']*z['loss']),'scaledD',L**4*sum(z['w']*z['loss']),'scaledgap',L**4*z['gap'][0], 'overlap',z['c'][0]/sum(z['w']),'nullNmax',z['lo'],'useful',z['lo']+1,'flat',setup(K,flat=True)['lo']+1)
for K in [8,16,32,64]:
 z=setup(K)
 for phi in [.0,.1,.3]:
  T=z['T0']+np.exp(1j*phi)*z['T1'];n=int(z['lo']//2);x=z['w'].astype(complex)
  for k in range(n):x=T@x
  # echo alternates +phi/-phi
  xe=z['w'].astype(complex)
  for k in range(n):xe=(z['T0']+np.exp(1j*((-1)**k)*phi)*z['T1'])@xe
  print('noise',K,phi,n,abs(sum(x)),abs(sum(xe)),z['C'](n))
for K in [16,32,64,128]:
 z=setup(K);L=K+2
 for kappa in [1,4,8]:
  phi=kappa/L**2;T=z['T0']+np.exp(1j*phi)*z['T1'];val=np.linalg.eigvals(T);r=max(abs(val));print('scalednoise',K,kappa,-math.log(r)*L**4)
