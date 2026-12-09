import numpy as np
import scipy
from scipy.linalg import eigh, null_space
from itertools import combinations
import platform, hashlib
print('versions',platform.python_version(),np.__version__,scipy.__version__)
rng=np.random.default_rng(20261208)
def lap(L):return 2*np.eye(L)-np.roll(np.eye(L),1,axis=0)-np.roll(np.eye(L),-1,axis=0)
def reference(L,c):
 m=L//2; h=np.kron(np.eye(m),2*c*np.eye(3)-np.sqrt(2)*c*np.array([[0,1,0],[1,0,1],[0,1,0]])); site=np.array([(2*j+a)%L for j in range(m) for a in range(3)]); P=np.eye(L)[site].T
 e,U=eigh(h);occ=U[:,:m];un=U[:,m:]; density=P@np.sum(occ**2,axis=1); w=np.array([P@(occ[:,i]*un[:,j])*np.sqrt(2*(e[m+j]-e[i])) for i in range(m) for j in range(2*m)]).T;lam=np.array([(e[m+j]-e[i])**2 for i in range(m) for j in range(2*m)]); return h,e,density,w,lam
checks=0; maxmass=0; maxden=0; maxaff=0; maxanalytic=0; min_gap=1e9
for L in (6,10,14,26,50,102):
 for c in (.05,.2,.8):
  h,e,density,w,lam=reference(L,c);G=lap(L);Q=null_space(np.ones((1,L))); T=Q@np.linalg.inv(np.linalg.cholesky(Q.T@G@Q).T); W=T.T@w; M=W@W.T
  err=np.linalg.norm(M-c*np.eye(L-1),2);maxmass=max(maxmass,err);maxden=max(maxden,np.max(abs(density-.5)));assert err<1e-11 and maxden<1e-12
  min_gap=min(min_gap,(e[L//2]-e[L//2-1])/c); assert np.isclose(e[L//2]-e[L//2-1],2*c)
  R=[]
  for a in (4*c*c,16*c*c):
   B=W[:,np.isclose(lam,a,rtol=1e-9,atol=1e-13)]; R.append(B@B.T)
  ranks=[np.linalg.matrix_rank(B,tol=c*1e-9) for B in R];assert ranks==[L//2-1,L//2]
  assert np.linalg.norm(R[0]@R[1],2)<1e-11
  H=(4*c*c*R[0]+16*c*c*R[1])/(c*c)
  for x in (-1.,-2.,-3.,1+1j,8+2j,100j):
   X=(W/(x-lam))@W.T;D=np.linalg.inv(X); expected=x/c*np.eye(L-1)-H
   err=np.linalg.norm(D-expected,2)/max(1,np.linalg.norm(expected,2));maxaff=max(maxaff,err);assert err<1e-10
   expectedX=R[0]/(x-4*c*c)+R[1]/(x-16*c*c);err=np.linalg.norm(X-expectedX,2);maxanalytic=max(maxanalytic,err);assert err<1e-11;checks+=1
print('reference configurations',18,'response checks',checks,'max mass error',maxmass,'max density error',maxden,'max relative affine inverse error',maxaff,'max direct response error',maxanalytic,'min gap/c',min_gap)
def target(L,V):
 p=L//2;states=[sum(1<<i for i in co) for co in combinations(range(L),p)]; idx={a:i for i,a in enumerate(states)};occ=np.array([[(a>>i)&1 for i in range(L)] for a in states]); H=np.diag(V*np.sum(occ*np.roll(occ,1,axis=1),axis=1).astype(float))
 for j,a in enumerate(states):
  for i in range(L):
   k=(i+1)%L
   if ((a>>i)&1)!=((a>>k)&1):H[idx[a^(1<<i)^(1<<k)],j]=-1
 E,U=eigh(H);g=U[:,0];Omega=E[1:]-E[0];Q=null_space(np.ones((1,L)));T=Q@np.linalg.inv(np.linalg.cholesky(Q.T@lap(L)@Q).T); W=np.sqrt(2*Omega)[:,None]*(U[:,1:].T@(g[:,None]*occ))@T;return Omega**2,W
max_dyson=0; max_slope=0; max_mass_target=0; max_compress=0; cases=0; targetchecks=0
for L in (6,10):
 for V in (4.,8.,16.):
  l,W=target(L,V); M=W.T@W;c=np.trace(M)/(L-1); assert c>0;assert np.linalg.norm(M-c*np.eye(L-1),2)<1e-10
  _,_,_,w,lam=reference(L,c);Q=null_space(np.ones((1,L))); T=Q@np.linalg.inv(np.linalg.cholesky(Q.T@lap(L)@Q).T);Wf=(T.T@w).T
  max_mass_target=max(max_mass_target,np.linalg.norm(Wf.T@Wf-M,2));
  U,s,_=np.linalg.svd(np.column_stack((W,l[:,None]*W)),full_matrices=False);U=U[:,s>max(s[0]*1e-12,1e-14)]; lc,rot=eigh(U.T@(l[:,None]*U));Wc=rot.T@U.T@W;assert np.min(lc)>0;assert np.linalg.norm(Wc.T@Wc-M,2)<1e-10
  A_f=Wf.T@(lam[:,None]*Wf);A_c=Wc.T@(lc[:,None]*Wc);F_inf=np.linalg.solve(M,A_c-A_f)@np.linalg.inv(M)
  for z in (1j,2j,1+1j,3+1j,6+1j,12+1j,100+1j):
   x=z*z;Xf=Wf.T@(Wf/(x-lam)[:,None]);Xc=Wc.T@(Wc/(x-lc)[:,None]);Xt=W.T@(W/(x-l)[:,None]);F=np.linalg.inv(Xf)-np.linalg.inv(Xc);out=np.linalg.inv(np.linalg.inv(Xf)-F);err=np.linalg.norm(out-Xc,2);max_dyson=max(max_dyson,err);assert err<1e-9;max_compress=max(max_compress,np.linalg.norm(Xc-Xt,2));targetchecks+=1
  x=-1e8;F=np.linalg.inv(Wf.T@(Wf/(x-lam)[:,None]))-np.linalg.inv(Wc.T@(Wc/(x-lc)[:,None]));max_slope=max(max_slope,np.linalg.norm(F-F_inf,2)/max(1,np.linalg.norm(F_inf,2)));assert np.linalg.norm(F-F_inf,2)/max(1,np.linalg.norm(F_inf,2))<1e-4
  print('target',L,V,'c',c,'compressed n',len(lc),'hidden max',len(lc)-(L-1),'max sample approximation error so far',max_compress);cases+=1
print('target cases',cases,'Dyson checks',targetchecks,'max mass mismatch',max_mass_target,'max Dyson error',max_dyson,'max relative high-freq limit discrepancy',max_slope,'max sampled compression error',max_compress)
minmon=1e9;graderr=0;monchecks=0
for L in (6,10,26,50):
 def energygrad(s):
  t=np.exp(s);h=np.zeros((L,L));i=np.arange(L);h[i,(i+1)%L]=-t;h[(i+1)%L,i]=-t; e,U=eigh(h);P=U[:,:L//2]@U[:,:L//2].T;return -e[:L//2].sum(),2*t*P[i,(i+1)%L]
 for j in range(20):
  s=rng.normal(size=L)*.4;sp=rng.normal(size=L)*.4;E,g=energygrad(s);Ep,gp=energygrad(sp);mon=np.dot(g-gp,s-sp);assert mon>0;minmon=min(minmon,mon);a=rng.normal(size=L);a/=np.linalg.norm(a);h=1e-5;fd=(energygrad(s+h*a)[0]-energygrad(s-h*a)[0])/(2*h);graderr=max(graderr,abs(fd-g@a));assert abs(fd-g@a)<1e-7;monchecks+=1
print('rigidity diagnostics',monchecks,'min monotonicity',minmon,'max finite difference gradient error',graderr)
