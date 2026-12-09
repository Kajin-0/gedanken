import numpy as np
from scipy.stats import poisson
from datetime import datetime, timezone
import scipy, math
# Verify exact Poisson tail upper bound used for source truncation. Computation is in logs.
count=0; maxgap=-np.inf
for ell in [1,2,4,8,16,32,64,128,256,512]:
    K=math.ceil(16*ell)
    for ratio in [.01,.1,.5,1.]:
        mu=ratio*ell
        log_tail=poisson.logsf(K,mu)
        bound=-(K*np.log(K/mu)-K+mu)
        assert log_tail<=bound+1e-10
        assert bound<=-16*ell
        maxgap=max(maxgap,bound+16*ell);count+=1
print('source cutoff Chernoff cases',count,'max log slack against -16 ell',maxgap)
# Independent centered recurrence for square-root Poisson moment, stable evaluation in extended precision.
maxcross=0.;maxtrans=0.;count=0
for mu_float in np.geomspace(8,1e6,80):
    mu=np.longdouble(mu_float); m=int(mu); h=int(16*np.sqrt(mu)+64)
    lo=max(0,m-h);hi=m+h
    w=np.zeros(hi-lo+1,dtype=np.longdouble);w[m-lo]=1
    for n in range(m,hi):w[n+1-lo]=w[n-lo]*mu/(n+1)
    for n in range(m,lo,-1):w[n-1-lo]=w[n-lo]*n/mu
    w/=w.sum();n=np.arange(lo,hi+1,dtype=np.longdouble);a=np.sqrt(mu);c=1+1/(8*np.maximum(n,1))
    # subtract a pointwise using cancellation-safe rationalization
    delta=(n-mu)/(np.sqrt(n)+a)+np.sqrt(n)*(c-1)
    cross=abs(np.dot(w,delta))*a**3;trans=abs(np.dot(w,c*c-1))*mu
    assert cross<.1 and trans<.4
    maxcross=max(maxcross,float(cross));maxtrans=max(maxtrans,float(trans));count+=1
print('independent radial recurrence cases',count,'max scaled cross bias',maxcross,'max scaled transverse bias',maxtrans)
# Test spectral charts with complex mark matrices, full, empty and mixed rank. Non-SOS Choi plus SOS blocks.
rng=np.random.default_rng(20261208);cnt={'empty':0,'full':0,'mixed':0};maxerr=0.;minres=0.
def F0(x):
    t=x[0];w=x[1:];A=-np.outer(w,w);A[np.diag_indices(3)]=w*w+np.roll(w*w,1);M=np.zeros((4,4));M[0,0]=t*t;M[1:,1:]=A;return M
for tau in [1e-2,1e-4,1e-6,1e-8]:
  for typ in ['empty','full','mixed']:
    for _ in range(30):
      U=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
      a=np.r_[1.,np.sqrt(tau)*rng.normal(size=3)];a/=np.linalg.norm(a)
      def F(x):
        A=F0(x)
        if typ=='empty': A=A*(tau/10)
        if typ=='full': A=A+np.dot(x,x)*np.eye(4)
        return U@A@U.conj().T
      ev,V=np.linalg.eigh(F(a));P=V[:,ev>=tau];Q=V[:,ev<tau];k=P.shape[1];key='empty' if k==0 else ('full' if k==4 else 'mixed');cnt[key]+=1
      x=a+.005*np.sqrt(tau)*rng.normal(size=4);M=F(x)
      if k==0:G=np.zeros_like(M);S=M
      else:
        A0=P.conj().T@F(a)@P;ev0,U0=np.linalg.eigh(A0);root=(U0*np.sqrt(ev0))@U0.conj().T;inv=(U0/np.sqrt(ev0))@U0.conj().T
        A=P.conj().T@M@P;B=Q.conj().T@M@P;D=Q.conj().T@M@Q;J=inv@A@inv;ev1,U1=np.linalg.eigh(J);R=(U1*np.sqrt(ev1))@U1.conj().T;Ri=(U1/np.sqrt(ev1))@U1.conj().T;Z=B@inv
        L=P@root@R+Q@Z@Ri;G=L@L.conj().T;S=Q@(D-Z@Ri@Ri@Z.conj().T)@Q.conj().T
      err=np.linalg.norm(G+S-M)/max(np.linalg.norm(M),1e-20);maxerr=max(maxerr,err);mine=np.linalg.eigvalsh((S+S.conj().T)/2).min();minres=min(minres,mine);assert err<1e-8 and mine>-1e-10
print('complex chart cases',cnt,'max relative decomposition error',maxerr,'min residual eigenvalue',minres)
print('UTC',datetime.now(timezone.utc).isoformat(),'NumPy',np.__version__,'SciPy',scipy.__version__)
