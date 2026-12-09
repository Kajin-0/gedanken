import numpy as np
from scipy.linalg import eigh, null_space
from itertools import combinations
import platform, scipy
print('versions',platform.python_version(),np.__version__,scipy.__version__)
rng=np.random.default_rng(20261208)
# Small physical rings: verify bond kinetic bound and local projection inequality.
max_cV=0.;max_p_ratio=0.;count=0
for L in (6,10):
 states=[sum(1<<i for i in co) for co in combinations(range(L),L//2)]; ix={a:i for i,a in enumerate(states)}; occ=np.array([[(a>>i)&1 for i in range(L)] for a in states]); K=np.zeros((len(states),len(states)))
 for j,a in enumerate(states):
  for i in range(L):
   k=(i+1)%L
   if ((a>>i)&1)!=((a>>k)&1): K[ix[a^(1<<i)^(1<<k)],j]=-1
 for V in (1.,4.,16.,64.,256.):
  H=K+np.diag(V*np.sum(occ*np.roll(occ,-1,axis=1),axis=1));E,U=eigh(H,subset_by_index=[0,0]);g=U[:,0];c=-g@K@g/L;bad=np.any(occ[:,[L-1,0,1]]==occ[:,[0,1,2]],axis=1);p=np.sum(g[bad]**2)
  assert c>0 and c*V<=24+1e-9 and c<=2*np.sqrt(p)+1e-10 and p<=6*c/V+1e-10
  max_cV=max(max_cV,c*V);max_p_ratio=max(max_p_ratio,p/(6*c/V));count+=1
print('physical',count,'max cV',max_cV,'max defect bound ratio',max_p_ratio)
# Noncommuting positive matrix responses, exactly retain reference hidden atoms.
checks=0;max_relative_bound=0.;max_mass_err=0.;min_schur=np.inf;max_identity=0.;max_q=0.
for d in (1,3,6):
 for c in (.01,.03,.1):
  for _ in range(4):
   t=c/(2/np.pi); a=16*t*t; n=3*d; nr=4*d
   lam=np.linspace(a/10,a/2,nr); Z=rng.normal(size=(nr,d)); Z*=np.sqrt(a/20)/np.linalg.norm(Z,2); B=np.sqrt(lam)[:,None]*Z; As=(a/3)*np.eye(d)
   Ar=np.block([[As,B.T],[B,np.diag(lam)]]); assert np.linalg.eigvalsh(Ar)[0]>0 and np.linalg.norm(Ar,2)<=a
   R,_=np.linalg.qr(rng.normal(size=(n,n))); At=R@np.diag(np.geomspace(.005,200,n))@R.T; A0=At[:d,:d]; Bt=At[d:,:d]; Ct=At[d:,d:]; H0=As-B.T@(B/lam[:,None]); assert np.linalg.eigvalsh(H0)[0]>0
   new=np.block([[A0+B.T@(B/lam[:,None]),Bt.T,B.T],[Bt,Ct,np.zeros((n-d,nr))],[B,np.zeros((nr,n-d)),np.diag(lam)]])
   en,Un=eigh(new);assert en[0]>0;min_schur=min(min_schur,en[0]);Wt=np.sqrt(c)*R[:d,:];Wn=np.sqrt(c)*Un[:d,:];lt=np.geomspace(.005,200,n);max_mass_err=max(max_mass_err,np.linalg.norm(Wn@Wn.T-c*np.eye(d),2))
   es,Us=eigh(Ar);Ws=np.sqrt(c)*Us[:d,:]
   for gamma in (.5,1.,2.):
    q=a/gamma**2+a*a/gamma**4;max_q=max(max_q,q)
    for v in (gamma,2*gamma,10*gamma):
     for u in (-100.,-20.,-3.,0.,1.,4.,14.,50.,1e4):
      z=u+1j*v;x=z*z;Xs=(Ws/(x-es))@Ws.T;Xc=(Wt/(x-lt))@Wt.T;Xn=(Wn/(x-en))@Wn.T;Ds0=np.linalg.inv((Ws/(-es))@Ws.T);F=x/c*np.eye(d)+Ds0-np.linalg.inv(Xc);dy=np.linalg.inv(np.linalg.inv(Xs)-F);err=np.linalg.norm(dy-Xn,2)/max(1,np.linalg.norm(Xn,2));max_identity=max(max_identity,err);assert err<1e-9
      rel=np.linalg.norm((Xn-Xc)@np.linalg.inv(Xc),2)
      if q<1:assert rel<=q/(1-q)+1e-9;max_relative_bound=max(max_relative_bound,rel/(q/(1-q)))
      checks+=1
print('synthetic matrix cases',36,'frequency checks',checks,'min output pole',min_schur,'max mass error',max_mass_err,'max Dyson discrepancy',max_identity,'max relative/bound where q<1',max_relative_bound,'max q',max_q)
# Relative compression at high frequencies: first-moment asymptotic estimate, arbitrary PSD weights.
ncheck=0;maxratio=0
for d in (1,3,6):
 for _ in range(10):
  n=30;W,_=np.linalg.qr(rng.normal(size=(n,d)));c=.1;W*=np.sqrt(c);l=np.exp(rng.uniform(-5,8,n));K=np.linalg.norm(W.T@(l[:,None]*W),2)
  for gamma in (.5,1.,2.):
   for z in (1j*gamma,100+1j*gamma,10000+1j*gamma,1e6+1j*gamma):
    X=W.T@(W/(z*z-l)[:,None]);err=np.linalg.norm(z*z*X-c*np.eye(d),2);bound=K/(gamma*abs(z));assert err<=bound+1e-10;maxratio=max(maxratio,err/bound);ncheck+=1
print('high frequency checks',ncheck,'max ratio',maxratio)
