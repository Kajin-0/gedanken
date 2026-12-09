"""Independent implementation of discrete extension, sparse resolvent, and time-work checks; same reviewer."""
import numpy as np
from scipy.sparse import diags,kron,eye,csc_matrix,bmat
from scipy.sparse.linalg import splu,expm_multiply
from scipy.linalg import eigh,svdvals
from scipy.fft import dstn
from scipy.integrate import solve_ivp

def lap(M):
 n=M-1; l=diags([-np.ones(n-1),2*np.ones(n),-np.ones(n-1)],[-1,0,1],format='csc')
 return (kron(l,eye(n))+kron(eye(n),l)).tocsc()

def spec(M):
 j=np.arange(1,M); lam=4*np.sin(np.pi*j/(2*M))**2
 return lam[:,None]+lam[None,:]

def dst(v):return dstn(v,type=1,norm='ortho')

def cut(M,w,k,h,J=1,D=.4):
 # Low-frequency regime only where specified integer annulus exists.
 u=np.sqrt(k*k+M*M*h); r=int(M/(32*u)); R0=2*w
 if r<4*R0: return None
 c=D/2+1j*J; z=h*np.exp(-1j*(np.pi/2+np.angle(c))) # edge of sector
 s=4*np.sin(np.pi*k/(2*M))**2+z
 # numerically stable small root
 q=2/(2+s+np.sqrt(s)*np.sqrt(s+4))
 d=np.maximum(abs(np.arange(1,M)[:,None]-M//4),abs(np.arange(1,M)[None,:]-M//2))
 chi=np.zeros_like(d,dtype=float);chi[d<=R0]=1; ix=(d>R0)&(d<r);chi[ix]=np.log(r/d[ix])/np.log(r/R0)
 # evaluate V only where needed, avoiding far-away overflow
 V=np.zeros_like(chi,dtype=complex); ix=d<r; x,y=np.broadcast_arrays(np.arange(1,M)[:,None],np.arange(1,M)[None,:]); V[ix]=q**(-(x[ix]-M//4))*(1-q**(2*x[ix]))*np.sin(np.pi*k*y[ix]/M)
 v0=chi*V
 bump=np.maximum(0,1-abs(d-.75*r)/(.25*r))
 v=v0-v0.sum()/bump.sum()*bump
 assert np.max(abs(v[d<=R0]-V[d<=R0]))<1e-12
 assert abs(v.sum())<1e-11*max(1,np.abs(v).sum())
 l=spec(M); weights=abs(dst(v))**2
 en=np.sum(weights*l); mass=np.sum(weights); inv=np.sum(weights/l); dual=en+2*h*mass+h*h*inv
 # check direct dual inequality for complex sources with zero and nonzero mean
 rng=np.random.default_rng(42); mask=d<=w//2
 maxerr=0
 for zero in [False,True]:
  f=np.zeros_like(v); vals=rng.normal(size=mask.sum())+1j*rng.normal(size=mask.sum())
  if zero: vals-=vals.mean()
  f[mask]=vals; E=np.sum(abs(dst(f))**2*l/(l+h)**2)
  diff=abs(np.vdot(f,V))**2-E*dual
  maxerr=max(maxerr,diff)
  assert diff<=1e-10*max(1,E*dual)
 return M,w,k,h,r,dual*np.log(r/R0),inv/(r*r*mass) if mass else 0,maxerr

def blocks(M,w,J,D,kappa,omega):
 n=M-1; L=lap(M); c=D/2+1j*J; B=c*L+(kappa/2+1j*omega)*eye(n*n,format='csc'); lu=splu(B.tocsc())
 rad=w//2; I=np.array([(x-1)*n+y-1 for x in range(M//4-rad,M//4+rad+1) for y in range(M//2-rad,M//2+rad+1)])
 K=np.array([(M-x-1)*n+y-1 for x in range(M//4-rad,M//4+rad+1) for y in range(M//2-rad,M//2+rad+1)])
 F=np.zeros((n*n,len(I)));F[I,np.arange(len(I))]=1
 R=lu.solve(F.astype(complex)); A=(R[I]+R[I].conj().T)/2; C=R[K];
 e,V=eigh(A); assert e.min()>0; W=(V/np.sqrt(e))@V.conj().T; rho=svdvals(W@C@W)[0]
 # Compare with spectral representation built from DST, not previous explicit sine tensor implementation.
 rh=1/(c*spec(M)+kappa/2+1j*omega); R2=np.column_stack([dst(dst(f.reshape(n,n))*rh).ravel() for f in F.T]);
 rel=np.linalg.norm(R-R2)/np.linalg.norm(R); assert rel<1e-9
 return rho,rel

def work_test(seed):
 M=8;n=M-1;N=n*n; L=lap(M).toarray();D=.4;J=1;kap=.01; B=(D/2+1j*J)*L+kap/2*np.eye(N); T=15
 rng=np.random.default_rng(seed);i=(M//4-1)*n+M//2-1;j=(3*M//4-1)*n+M//2-1
 # complex, time-dependent controls and detunings; point supports suffice to test sign conventions.
 cs=rng.normal(size=8); 
 def h(t):return np.array([.4*(np.cos(cs[0]*t)+1j*np.sin(cs[1]*t)), .3*(np.cos(cs[2]*t)+1j*np.sin(cs[3]*t))])
 def fun(t,y):
  a=y[:2]; p=y[2:2+N];v=h(t);f=-1j*v*a; out=p[[i,j]]; ap=-1j*np.sin(cs[4:6]*t)*a-1j*v.conj()*out;pp=-B@p;pp[[i,j]]+=f
  power=2*np.real(f.conj()*out);loss=2*np.real(np.vdot(p,B@p))
  return np.r_[ap,pp,power,loss]
 y=np.zeros(N+5,complex);y[0]=1
 v=solve_ivp(fun,(0,T),y,rtol=1e-10,atol=1e-12).y[:,-1];a=v[:2];p=v[2:2+N];q=v[-3:].real
 err=max(abs(q[0]-(1-abs(a[0])**2)),abs(q[1]+abs(a[1])**2),abs(abs(a[0])**2+abs(a[1])**2+np.vdot(p,p).real+q[2]-1));assert err<1e-8
 return err,abs(a[1])**2

if __name__=='__main__':
 cnt=0;mx=np.zeros(2)
 for M,w in [(128,1),(256,1),(512,1),(1024,1),(1024,3),(1024,5)]:
  for k in [1,2,3]:
   for H in [0,.25,4,16]:
    if np.sqrt(k*k+H)>np.sqrt(M/w):continue
    a=cut(M,w,k,H/M**2)
    if a is not None:
     cnt+=1;mx=np.maximum(mx,a[-3:-1]);print('cut',*a,flush=True)
 print('cut summary',cnt,*mx,flush=True)
 cnt=0;mx=0
 for M,w in [(16,1),(24,3),(40,3),(64,5)]:
  for D in [.02,.4,2.]:
   for kappa in [0,3/M**2,.2]:
    for omega in [0,-20/M**2,1e3]:
     rho,err=blocks(M,w,1,D,kappa,omega);cnt+=1;mx=max(mx,err)
     print('block',M,w,D,kappa,omega,rho,err,flush=True)
 print('block summary',cnt,mx,flush=True)
 for seed in range(4):print('work',seed,*work_test(seed),flush=True)
