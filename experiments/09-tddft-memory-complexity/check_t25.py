import numpy as np
from fractions import Fraction as F
from scipy.linalg import eigh
from scipy.optimize import brentq
from itertools import combinations
import platform, scipy, math
rng=np.random.default_rng(20261208)
print('versions',platform.python_version(),np.__version__,scipy.__version__)
y=[F(2**i) for i in range(5)]
cfs=[math.prod(y)/math.prod(y[j]-y[i] for j in range(5) if i!=j) for i in range(5)]
assert sum(abs(a) for a in cfs)==F(96,7)
for k in range(4): assert sum(a*b**k for a,b in zip(cfs,y))==0
for l in [F(0),F(1,8),F(1),F(13,7),F(100)]:
 assert sum(a/(l+b) for a,b in zip(cfs,y))==math.prod(b/(l+b) for b in y)
assert math.prod(b/(F(1,8)+b) for b in y)>F(1,2)
print('exact coefficients',cfs,'A',sum(abs(a) for a in cfs))
# Independent direct finite-chain check of improved kinetic-energy bounds.
max_cV=0.;min_cV=1e99; nphys=0
for L in (6,10):
 states=[sum(1<<i for i in co) for co in combinations(range(L),L//2)];idx={s:i for i,s in enumerate(states)};occ=np.array([[(s>>i)&1 for i in range(L)] for s in states]);K=np.zeros((len(states),len(states)))
 for j,s in enumerate(states):
  for i in range(L):
   k=(i+1)%L
   if ((s>>i)&1)!=((s>>k)&1):K[idx[s^(1<<i)^(1<<k)],j]=-1
 for V in (2.,4.,16.,64.,256.):
  H=K+np.diag(V*np.sum(occ*np.roll(occ,-1,axis=1),axis=1));E,U=eigh(H,subset_by_index=[0,0]);g=U[:,0];c=-g@K@g/L;u=np.dot(g*g,occ[:,0]*occ[:,1]);Q=(occ[:,L-1]==occ[:,0])|(occ[:,1]==occ[:,2]);p=np.sum(g[Q]**2);assert c*V>=.5-1e-10 and c*V<=16+1e-10;assert p<=4*u+1e-10 and c<=2*np.sqrt(p)+1e-10;max_cV=max(max_cV,c*V);min_cV=min(min_cV,c*V);nphys+=1
print('physical cases',nphys,'min/max cV',min_cV,max_cV)
# normalized filter bound, test with synthetic scalar positive gapped spectra.
max_filter_ratio=0.;nfilter=0
for gamma in (.5,1.,2.):
 yy=gamma**2*np.array([1,2,4,8,16]); cc=gamma**2*np.array([float(t) for t in cfs]);
 for V in (16.,64.,256.,1024.):
  D=(V/4)**2
  for _ in range(10):
   c=2/V; lam=np.sort(D*(1+rng.uniform(0,4,16)));a=rng.uniform(.1,1,16);a*=c/a.sum();R2=np.dot(a,lam)/c
   mu=np.array([brentq(lambda x:np.sum(a/(x-lam)),np.nextafter(lo,np.inf),np.nextafter(hi,-np.inf)) for lo,hi in zip(lam[:-1],lam[1:])]);res=1/np.sum(a[None,:]/(mu[:,None]-lam[None,:])**2,axis=1)
   w=np.prod(yy/(mu[:,None]+yy),axis=1);act=res@w;ub=np.prod(yy)*(R2+gamma**2)/(c*(D+gamma**2)**4);assert act<=ub*(1+1e-10);max_filter_ratio=max(max_filter_ratio,act/ub);nfilter+=1
print('filter checks',nfilter,'max actual/bound',max_filter_ratio)
# separated support bound for arbitrary Hermitian oscillator matrices.
nfreq=0; max_p=0.;max_rel=0.;min_eig=1e99
for d in (1,3,6):
 for V in (16.,64.,256.):
  c=2/V;t=c/(2/np.pi);a=16*t*t;D=(V/4)**2
  for rep in range(3):
   ns=3*d;nt=4*d;O,_=np.linalg.qr(rng.normal(size=(ns,ns)));S=O@np.diag(np.linspace(a/10,a,ns))@O.T;Bs=S[d:,:d];Cs=S[d:,d:];O,_=np.linalg.qr(rng.normal(size=(nt,nt)));T=O@np.diag(np.linspace(D,4*D,nt))@O.T;Ac=T[:d,:d];Bc=T[d:,:d];Cc=T[d:,d:];H=np.block([[Ac,Bc.T,Bs.T],[Bc,Cc,np.zeros((nt-d,ns-d))],[Bs,np.zeros((ns-d,nt-d)),Cs]]);mine=np.linalg.eigvalsh(H)[0];assert mine>0;min_eig=min(min_eig,mine)
   J=np.linalg.norm(Bs.T@Bs,2)/c;assert J<=a*a/(4*c)*(1+1e-10)
   for gamma in (.5,1.,2.):
    q=a*a/(2*gamma*gamma*(D-a));
    for im in (gamma,2*gamma):
     for re in (0.,gamma,math.sqrt(D)/2,math.sqrt(D),2*math.sqrt(D),100*math.sqrt(D)):
      z=re+1j*im;x=z*z;Ts=Bs.T@np.linalg.solve(x*np.eye(ns-d)-Cs,Bs)/c;X=c*np.linalg.solve(x*np.eye(nt)-T,np.eye(nt))[:d,:d];E=-X@Ts;pe=np.linalg.norm(E,2);assert pe<=q*(1+1e-10);max_p=max(max_p,pe/q)
      if q<1:
       rel=np.linalg.norm(np.linalg.solve(np.eye(d)+E,E),2);assert rel<=q/(1-q)*(1+1e-10);max_rel=max(max_rel,rel/(q/(1-q)))
      nfreq+=1
print('frequency checks',nfreq,'max perturbation ratio',max_p,'max relative ratio',max_rel,'min augmented eigenvalue',min_eig)
A=96/7;ratio=4096*A*math.pi/2*(192*16*(1+1/16)+256/16**2)/(1-1/128)
# uniform constants for gamma=1, V>=16, with c in [1/(2V),16/V].
Cminus=(.5**4)/(16*A*(96*(1+1/16)+16/16**2)); Cplus=16*(1024*math.pi**2)**2/(1-1/128)
print('adaptive threshold ratio bound',ratio,'uniform Cminus',Cminus,'uniform Cplus',Cplus,'uniform ratio',Cplus/Cminus)
