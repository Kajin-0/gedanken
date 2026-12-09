import numpy as np
from scipy.linalg import solve_sylvester
from scipy.special import gammaln
from datetime import datetime, timezone
rng=np.random.default_rng(20261208)
# Complex mark conjugation of rank-changing PSD Choi example.
def F(x):
    w=x[1:]; A=-np.outer(w,w); A[np.diag_indices(3)]=w*w+np.roll(w*w,1)
    B=np.zeros((4,4)); B[0,0]=x[0]**2; B[1:,1:]=A;return B
counts={'empty':0,'mixed':0,'full':0}; maxerr=0.; maxder=0.; maxscaled2=0.; maxscaled3=0.
for tau in [1e-2,1e-4,1e-6,1e-8,1e-10]:
 for kind in ['empty','mixed','full']:
  for _ in range(30):
   U=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
   x=np.r_[1.,np.sqrt(tau)*rng.normal(size=3)]; x/=np.linalg.norm(x)
   h=rng.normal(size=4);h/=np.linalg.norm(h)
   def f(y):
    A=F(y)
    if kind=='empty': A*=tau/10
    if kind=='full': A+=np.dot(y,y)*np.eye(4)
    return U@A@U.conj().T
   vals,V=np.linalg.eigh(f(x));P=V[:,vals>=tau];Q=V[:,vals<tau];k=P.shape[1]
   counts['empty' if k==0 else 'full' if k==4 else 'mixed']+=1
   if k==0:continue
   y=x+.005*np.sqrt(tau)*h; F0=f(y); F1=(f(y+h)-f(y-h))/2;F2=2*f(h)
   A=P.conj().T@F0@P; B=Q.conj().T@F0@P; D=Q.conj().T@F0@Q
   ev,W=np.linalg.eigh(A);H=(W*np.sqrt(ev))@W.conj().T;Hi=(W/np.sqrt(ev))@W.conj().T
   A1=P.conj().T@F1@P;A2=P.conj().T@F2@P;B1=Q.conj().T@F1@P;B2=Q.conj().T@F2@P
   H1=solve_sylvester(H,H,A1);H2=solve_sylvester(H,H,A2-2*H1@H1);H3=solve_sylvester(H,H,-3*(H1@H2+H2@H1))
   C=B@Hi; C1=(B1-C@H1)@Hi; C2=(B2-2*C1@H1-C@H2)@Hi; C3=(-3*C2@H1-3*C1@H2-C@H3)@Hi
   L=P@H+Q@C;S=Q@(D-C@C.conj().T)@Q.conj().T
   err=np.linalg.norm(L@L.conj().T+S-F0)/max(np.linalg.norm(F0),1e-30)
   maxerr=max(maxerr,err);maxder=max(maxder,np.linalg.norm(P@H1+Q@C1));maxscaled2=max(maxscaled2,np.sqrt(tau)*np.linalg.norm(P@H2+Q@C2));maxscaled3=max(maxscaled3,tau*np.linalg.norm(P@H3+Q@C3));assert err<1e-8 and np.linalg.eigvalsh((S+S.conj().T)/2).min()>-1e-10
print('spectral charts',counts,'max decomposition',maxerr,'max first derivative',maxder,'max scaled second',maxscaled2,'max scaled third',maxscaled3)
# Exact rotation via plane spanned by vacuum and normalized control direction.
maxerr=0.;maxlocal=0.;cases=0
for M in [32,100,1000,100000]:
 for s in [100,10000,1000000]:
  for _ in range(60):
   u0=rng.normal(size=4);u0/=max(1,np.linalg.norm(u0));u=u0+rng.normal(size=4)/np.sqrt(s);x0=u0/np.sqrt(M);x=u/np.sqrt(M)
   a=1/np.sqrt(1+x0@x0);c=a*x0;D=np.eye(4)-np.outer(c,c)/(1+a);O=np.block([[np.array([[a]]),-c[None,:]],[c[:,None],D]])
   p=O.T@np.r_[1,x];y=np.sqrt(M)*p[1:]/p[0];u2=(np.sqrt(M)*c+D@y)/(a-c@y/np.sqrt(M));err=np.linalg.norm(u2-u);maxerr=max(maxerr,err);maxlocal=max(maxlocal,np.linalg.norm(y)/np.linalg.norm(u-u0));assert err<1e-12 and np.linalg.norm(O.T@O-np.eye(5))<1e-12;cases+=1
print('local rotation cases',cases,'max inversion error',maxerr,'max local expansion ratio',maxlocal)
# Finite occupation embedding norm bound vs coherent. Both distributions normalized up to negligible tail.
maxratio=0.;cases=0
for n in [100,1000,10000,100000]:
 for a in [.01,.1,1.,2.,4.,8.]:
  if a*a/n>.5:continue
  K=min(n, int(np.ceil(a+20*np.sqrt(a)+60)));k=np.arange(K+1);coh=np.exp(-a/2+.5*(k*np.log(a)-gammaln(k+1)))
  logprod=np.r_[0.,np.cumsum(np.log1p(-np.arange(K)/n))];ratio=np.exp(.5*a-.5*n*np.log1p(a/n)+.5*logprod)
  err=np.linalg.norm(coh*(ratio-1));b=(1+a*a)/n;maxratio=max(maxratio,err/b);assert err<4*b;cases+=1
print('occupation embedding cases',cases,'max discrepancy/((1+a^2)/n)',maxratio)
print('UTC',datetime.now(timezone.utc).isoformat(),'numpy',np.__version__)
