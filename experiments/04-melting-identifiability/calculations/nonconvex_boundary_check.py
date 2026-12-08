import itertools as it
import numpy as np
from scipy.linalg import null_space
from scipy.special import logsumexp, roots_hermitenorm
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from math import log, sqrt, pi

def frame(N,edges):
 B=np.zeros((len(edges),N))
 for e,(i,j) in enumerate(edges): B[e,i]=1; B[e,j]=-1
 S=null_space(np.ones((1,N))); H=(B@S).T@(B@S)
 A=S@np.linalg.inv(np.linalg.cholesky(H).T)
 return B@A,A

def logdet(H):
 return np.linalg.slogdet(H)[1] if H.size else 0.

# Exact finite mixture enumeration (floating point determinants).
graphs=[('triangle',3,[(0,1),(1,2),(2,0)]),('K4',4,list(it.combinations(range(4),2))),('cycle8',8,[(i,(i+1)%8) for i in range(8)])]
count=0;maxerr=0;minmargin=1e9;shiftmax=0
for name,N,edges in graphs:
 U,A=frame(N,edges); M=len(edges)
 for a,b,p in [(.5,2.,.5),(.1,10.,.5),(.25,4.,.2),(.8,1.25,.7),(.1,10.,.99),(.25,4.,.95)]:
  W=[];Hs=[]
  for x in it.product([0,1],repeat=M):
   s=np.where(x,b,a); H=U.T@(s[:,None]*U); Hs.append(H)
   W.append(sum(x)*log(p)+(M-sum(x))*log(1-p))
  W=np.array(W); G=-logsumexp(W-np.array([logdet(H) for H in Hs])/2)
  for size in range(2,N+1):
   for S in it.combinations(range(N),size):
    P=null_space(A[list(S[1:])]-A[S[0]]); r=size-1
    ld=np.array([logdet(P.T@H@P) for H in Hs]);GI=-logsumexp(W-ld/2)
    dif=G-GI; lo=r*log(a)/2;hi=r*log(b)/2
    assert lo-1e-10<=dif<=hi+1e-10
    minmargin=min(minmargin,dif-lo,hi-dif);shiftmax=max(shiftmax,abs(dif));count+=1
  print('mixture',name,a,b,p,'G',G)
print('mixture boundary cases',count,'minimum margin',minmargin,'max abs difference',shiftmax)
# Nonconvex even potential curvature at equal posterior weights: phi''=(a+b)/2 - y^2*(b-a)^2/4.
for a,b,p in [(.1,10,.99),(.25,4,.95),(.5,2,.5)]:
 if p>.5:
  y2=2*log(p/(1-p))/(b-a)
  print('nonconvex',a,b,p,'y',sqrt(y2),'curvature',(a+b)/2-y2*(b-a)**2/4)
# cubic quartic frame: phi(y)=y^2/2+gamma y^3/3+tau y^4/4
# exact 1D integrals in BL bound; gaussian trial upper optimizes r

def Aint(g,t,c):
 v=quad(lambda x: np.exp(-x*x/2-g*sqrt(c)*x**3/3-t*c*x**4/4),-np.inf,np.inf,epsabs=1e-12,epsrel=1e-12,limit=300)[0]/sqrt(2*pi)
 return -log(v)

def cubic_bounds(c,g,t):
 n=sum(c); lo=sum(ci*Aint(g,t,ci) for ci in c)
 j=3*t*sum(c*c)/4; r=2/(1+sqrt(1+16*j/n))
 hi=n*(r-1-log(r))/2+j*r*r
 return lo,hi

def gh(U,g,t,n):
 d=U.shape[1];z,w=roots_hermitenorm(n);w=w/sqrt(2*pi)
 grids=np.meshgrid(*([z]*d),indexing='ij');X=np.stack([v.ravel() for v in grids],axis=1)
 wt=np.prod(np.array(np.meshgrid(*([w]*d),indexing='ij')),axis=0).ravel();Y=X@U.T
 return -logsumexp(np.log(wt)-np.sum(g*Y**3/3+t*Y**4/4,axis=1))
count=0;maxdiff=0.;minmargin=1e9
for name,N,edges in graphs[:2]:
 U,A=frame(N,edges);c=np.sum(U*U,axis=1)
 for t in [.05,.2,1.]:
  for rho in [0.,1.,3.2,3.8]:
   g=sqrt(rho*t);lo,hi=cubic_bounds(c,g,t);v=gh(U,g,t,64);v2=gh(U,g,t,96)
   assert lo-1e-7<=v2<=hi+1e-7
   maxdiff=max(maxdiff,abs(v-v2));minmargin=min(minmargin,v2-lo,hi-v2);count+=1
   print('cubic',name,t,rho,'G',v2,'L',lo,'U',hi)
print('cubic cases',count,'max quadrature disagreement',maxdiff,'min margin',minmargin)
for t in [.05,.1,.5,1.]:
 for rho in [0.,1.,3.2,3.8]:
  lo,hi=cubic_bounds(np.full(3,1/3),sqrt(rho*t),t)
  print('bulk cubic',t,rho,lo,hi,'width meV 3 scalar',3*8.617333262145e-5*1687*1000*(hi-lo))
# Path with free total strain versus zero endpoint displacement.
from scipy.optimize import brentq
from scipy.signal import fftconvolve
for tau,rho in [(.1,1.),(.1,3.8),(.5,1.)]:
 gamma=sqrt(tau*rho)
 phi=lambda x:.5*x*x+gamma*x**3/3+tau*x**4/4
 def raw(t,j):return quad(lambda x:x**j*np.exp(-phi(x)+t*x),-np.inf,np.inf,epsabs=1e-12,epsrel=1e-12,limit=300)[0]
 tstar=brentq(lambda t:raw(t,1),0,4,xtol=1e-13)
 I=log(raw(0,0)/raw(tstar,0));sig=sqrt(raw(tstar,2)/raw(tstar,0));mean=raw(0,1)/raw(0,0)
 print('path parameters',tau,rho,'mean',mean,'tilt',tstar,'rate',I,'sigma',sig)
 for L in [8,32,128,512]:
  vals=[]
  for dx in [.02,.01]:
   # convolution on fixed wide window; use repeated squaring then crop around 0
   # width 16 sqrt(L) conservative for tilted centered distribution; zero-padding FFT
   hdx=round(16/dx);x=np.arange(-hdx,hdx+1)*dx
   f=np.exp(-phi(x)+tstar*x)/raw(tstar,0); h=f.copy();n=1
   while n<L:
    h=fftconvolve(h,h)*dx;n*=2
    # crop only at +/- 16 sqrt(n) (actual omitted mass not certified)
    mid=len(h)//2;rad=min(mid,round(16*sqrt(n)/dx));h=h[mid-rad:mid+rad+1]
   vals.append(-L*I+log(h[len(h)//2]*sqrt(2*pi*L)))
  assert abs(vals[0]-vals[1])<1e-8
  print('path',L,'G-GI',vals[1],'per edge',vals[1]/L,'CLT error',vals[1]+L*I+log(sig),'grid diff',abs(vals[0]-vals[1]))
