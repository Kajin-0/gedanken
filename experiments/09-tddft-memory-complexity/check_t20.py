import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from itertools import combinations
import platform, scipy
print('versions',platform.python_version(),np.__version__,scipy.__version__,flush=True)
rng=np.random.default_rng(20261208)
maxratio=0.; checks=0
for d in (2,4,8,16):
 for eps in (.1,.25,.5):
  for _ in range(30):
   a=rng.normal(size=d); l=np.exp(rng.uniform(-7,2,d));X=np.diag(a-1j*l);D=np.linalg.inv(X); S=np.diag(np.sqrt(l)); E=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); E=eps*E/np.linalg.norm(E,2); Xh=X+S@E@S;Dh=np.linalg.inv(Xh);P=np.eye(d)[:,rng.choice(d,max(1,d//2),replace=False)];rhs=eps/(1-eps)*np.trace(P.T@np.diag(D.imag.diagonal())@P).real; err=abs(np.trace(P.T@(Dh-D)@P));assert err<=rhs*(1+1e-12);maxratio=max(maxratio,err/rhs);checks+=1
print('loss norm matrix checks',checks,'max ratio',maxratio,flush=True)
for L in (10,14):
 p=L//2; states=[sum(1<<i for i in co) for co in combinations(range(L),p)]; ix={a:i for i,a in enumerate(states)}; occ=np.array([[(a>>i)&1 for i in range(L)] for a in states]); kin=np.zeros((len(states),len(states)))
 for j,a in enumerate(states):
  for i in range(L):
   k=(i+1)%L
   if ((a>>i)&1)!=((a>>k)&1):kin[ix[a^(1<<i)^(1<<k)],j]=-1
 qs=list(range(int(np.ceil(L/4)),int(np.floor(L/3))+1)); k=2*np.pi*np.arange(L)/L; es=-2*np.cos(k); fs=(es<0).astype(float)
 for V in (4.,8.,16.):
  H=kin+np.diag(V*np.sum(occ*np.roll(occ,1,axis=1),axis=1));E,U=eigh(H,overwrite_a=True,check_finite=False);g=U[:,0];Omega=E[1:]-E[0];c=-g@kin@g/L;t=c/(2/(L*np.sin(np.pi/L)));b=17*t*t
  channels=[]
  for qi in qs:
   q=2*np.pi*qi/L;G=4*np.sin(q/2)**2;v=np.exp(1j*q*np.arange(L))/np.sqrt(L*G);a=2*Omega*abs(U[:,1:].T@(g*(occ@v)))**2;lam=Omega**2;mask=a>1e-12;a=a[mask];lam=lam[mask];assert abs(a.sum()-c)<1e-9
   gap=np.sqrt(lam.min());D=np.roll(es,-qi)-es;ar=t*D*(fs-np.roll(fs,-qi))/L/G;lr=t*t*D*D;_,inv=np.unique(np.round(lr,11),return_inverse=True);w=np.bincount(inv,weights=ar);ll=np.bincount(inv,weights=lr)/np.bincount(inv);sel=w>1e-14;w=w[sel];ll=ll[sel];mu=[];R=[]
   for lo,hi in zip(ll[:-1],ll[1:]):
    u=brentq(lambda x:np.sum(w/(x-ll)),lo+1e-13,hi-1e-13,xtol=1e-14);mu.append(u);R.append(1/np.sum(w/(u-ll)**2))
   mu=np.array(mu);R=np.array(R);channels.append((gap,a,lam,mu,R))
  if min(x[0]**2 for x in channels)<=b:
   print('L,V',L,V,'tprime',t,'min bright gap',min(x[0] for x in channels),'band upper',np.sqrt(b),'GAP FAIL',flush=True);continue
  slopes=[np.sum(a/(lam-b)**2)/np.sum(a/(lam-b))**2 for gap,a,lam,mu,R in channels]
  for h0 in (.002,.01,.05,.1,.25):
   h=h0*t*t; rt=[];maxatom=0.
   for gap,a,lam,mu,R in channels:
    I=np.arctan((b-mu)/h)+np.arctan(mu/h);rt.append(np.sum(R*I));maxatom=max(maxatom,np.max(R*I,initial=0))
   bound=2*(sum(rt)-2*h*b*sum(slopes)+h*b*len(qs)/c)/maxatom if maxatom else 0
   for (gap,a,lam,mu,R),slope in zip(channels,slopes):
    x=np.linspace(0,b,101)+1j*h;D=1/np.sum(a[None,:]/(x[:,None]-lam[None,:]),axis=1);assert max(D.imag)<=h*slope*(1+1e-10)
   print('L,V,h0',L,V,h0,'c',c,'tprime',t,'min bright gap',min(x[0] for x in channels),'rank lower diagnostic',max(0,bound),'max slope*c',max(slopes)*c,flush=True)
