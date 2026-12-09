import numpy as np
from scipy.linalg import eigh,svdvals
from scipy.optimize import minimize_scalar
J=1.; D=.4; c=D/2+1j*J

def continuum(nu,K=0.):
 k=np.arange(1,100,2,dtype=float)
 s=np.sqrt((np.pi*k)**2+(K/2+1j*nu)/c)
 return np.sum(np.exp(-s/2)*(-np.expm1(-s/2))**2/(s*(-np.expm1(-2*s))))
def lead(nu,K=0.): return 2*np.pi*abs(c)/(D/2)*abs(continuum(nu,K))

def discrete(M,w,nu,K=0.):
 j=np.arange(1,M); l=4*np.sin(np.pi*j/(2*M))**2
 r=(1/(c*(l[:,None]+l[None,:])+(K/2+1j*nu)/M**2)).ravel()
 s=np.arange(-(w//2),w//2+1); x=M//4+s;y=M//2+s
 X=np.sqrt(2/M)*np.sin(np.pi*j[:,None]*x[None,:]/M);Y=np.sqrt(2/M)*np.sin(np.pi*j[:,None]*y[None,:]/M)
 U=np.einsum('ja,kb->jkab',X,Y).reshape((M-1)**2,w*w)
 V=U*np.repeat((-1.)**(j+1),M-1)[:,None]
 A=U.T@(r.real[:,None]*U); C=U.T@(r[:,None]*V)
 e,Q=eigh(A); assert e[0]>0
 W=(Q/np.sqrt(e))@Q.T; rho=svdvals(W@C@W)[0]
 f=np.ones(w*w); cap=f@np.linalg.solve(A,f)
 cross=C[w*w//2,w*w//2]*c
 ref=continuum(nu,K)
 return rho*np.log(M), cap*np.log(M)*(D/2)/(2*np.pi*abs(c)**2), abs(cross-ref)
if __name__=='__main__':
 for K in [0.,1.,10.]:
  grid=np.linspace(-150,50,2001); vals=np.array([lead(v,K) for v in grid]); i=np.argmax(vals)
  opt=minimize_scalar(lambda v:-lead(v,K),bounds=(grid[i-1],grid[i+1]),method='bounded'); nu=opt.x
  print('K',K,'sampled local max nu',nu,'lead',-opt.fun,'static',lead(0,K),'ratio',-opt.fun/lead(0,K),flush=True)
  for M,w in [(64,1),(128,1),(256,1),(512,1),(64,3),(128,3),(256,3),(512,3)]:
   for nu0 in [0.,nu]:
    v,cap,err=discrete(M,w,nu0,K)
    assert err<.003
    print('case',M,w,K,nu0,'scaled rho',v,'target',lead(nu0,K),'cap normalized',cap,'cross error',err,flush=True)
