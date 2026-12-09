import numpy as np
from scipy.optimize import root
from scipy.special import expit
from scipy.linalg import eigh, null_space
import math, hashlib, platform
print('versions',platform.python_version(),np.__version__)
checks=0; ratios=[]; massrat=[]; errors=[]; delta_rat=[]; densityerr=[]
for N in (4,6):
 for U in (0.,2.,5.):
  for beta in (.5,2.,5.):
   t=1.; v=np.linspace(-.4,.4,N)-U/2; occ=np.array([[(a>>i)&1 for i in range(N)] for a in range(2**N)])
   H=np.diag(occ@v+U*np.sum(occ[:,:-1]*occ[:,1:],axis=1))
   for a in range(2**N):
    for i in range(N-1):
     if ((a>>i)&1)!=((a>>(i+1))&1): H[a^(3<<i),a]=-t
   E,V=eigh(H); p=np.exp(-beta*(E-E[0]));p/=p.sum(); target=p@(V**2).T@occ
   def ks(vs):
    h=np.diag(vs)+np.diag(-t*np.ones(N-1),1)+np.diag(-t*np.ones(N-1),-1);e,u=eigh(h);f=expit(-beta*e);return e,u,f
   def res(vs):
    e,u,f=ks(vs);return (u*u)@f-target
   sol=root(res,v); assert sol.success or np.max(abs(res(sol.x)))<1e-9; densityerr.append(np.max(abs(res(sol.x))))
   e,u,f=ks(sol.x); G=np.zeros((N,N))
   for i in range(N-1):
    w=np.eye(N)[i]-np.eye(N)[i+1];G+=t/2*np.outer(w,w)
   Q=null_space(np.ones((1,N)));g,R=eigh(Q.T@G@Q);P=Q@R@np.diag(g**-.5)
   ii,jj=np.triu_indices(len(E),1);om=E[jj]-E[ii];w=2*om*(p[ii]-p[jj]);mask=w>1e-14
   D=np.stack([V.T@(occ[:,q,None]*V) for q in range(N)],-1); W=np.sqrt(w[mask])[:,None]*D[ii[mask],jj[mask]]@P;om=om[mask]
   i,j=np.triu_indices(N,1);os=e[j]-e[i];ws=2*os*(f[i]-f[j]);Ws=np.sqrt(ws)[:,None]*(u[:,i]*u[:,j]).T@P
   J=2*(t+abs(U))+max(abs(v));s=2;b=1;C=2*J*s
   for k in range(5):
    M=W.T@((om**(2*k))[:,None]*W);bound=4*b*b*s*C**(2*k)*math.factorial(2*k);ratios.append(np.linalg.norm(M,2)/bound);assert ratios[-1]<=1+1e-10;checks+=1
   for cutoff in (1,3,6,12):
    M=W[om>=cutoff].T@W[om>=cutoff];bound=32/3*b*b*s*np.exp(-cutoff/(2*C));ratios.append(np.linalg.norm(M,2)/bound);assert ratios[-1]<=1+1e-10;checks+=1
   kap=beta/(4*np.cosh(beta*np.max(abs(e))/2)**2);c=4*kap*t; actual=np.min(eigh(Ws.T@Ws,eigvals_only=True));massrat.append(actual/c);assert actual>=c-1e-12;checks+=1
   # exact inverse reference affine + compressed strictly proper hidden measure
   d=N-1; V0,R0=np.linalg.qr(Ws); HH=null_space(V0.T); A=os**2; A0=V0.T@(A[:,None]*V0); BB=HH.T@(A[:,None]*V0); CC=HH.T@(A[:,None]*HH); L=np.linalg.inv(R0); X=BB@L.T; ev,evv=eigh(CC); X=evv.T@X; Jmem=np.linalg.norm(X.T@X,2)
   def compress(lam,W,k):
    blocks=np.hstack([((lam/max(1.,max(lam)))**j)[:,None]*W for j in range(k)]);q,ss,_=np.linalg.svd(blocks,full_matrices=False);q=q[:,ss>ss[0]*1e-12];vals,vec=eigh(q.T@(lam[:,None]*q));return vals,vec.T@q.T@W
   def resp(z,lam,W):return W.T@((1/(z*z-lam))[:,None]*W)
   for k in (1,2):
    li,wi=compress(om**2,W,k);ls,wx=compress(ev,X,k)
    for gamma in (.4,1.):
     rho=np.exp(-np.arcsinh(gamma/max(os)));bound=4*Jmem/gamma**2*rho**(4*k)/(1-rho)
     for omega in (0.,.7,2.,4.,8.):
      z=omega+1j*gamma;exact=resp(z,om**2,W);approx=resp(z,li,wi);ref=resp(z,os**2,Ws);refinv=L@(z*z*np.eye(d)-A0)@L.T-resp(z,ls,wx);delta=np.linalg.inv(ref)-refinv; de=np.linalg.norm(delta,2); delta_rat.append(de/max(bound,1e-30));assert de<=bound+1e-8;checks+=1
      B=np.linalg.norm(W.T@W,2)/gamma**2
      if B*de<.9:
       new=np.linalg.inv(np.linalg.inv(approx)+delta);error=np.linalg.norm(new-exact,2);budget=np.linalg.norm(approx-exact,2)+B*B*de/(1-B*de);errors.append(error/max(budget,1e-30));assert error<=budget+1e-8;checks+=1
print('checks',checks,'max moment/tail ratio',max(ratios),'min reference mass/lower',min(massrat),'max density mismatch',max(densityerr),'max inverse error/bound',max(delta_rat),'conditional response checks',len(errors),'max response error/budget',max(errors))
