import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import sqrtm
rng=np.random.default_rng(20261209)
min_margin=1.; max_deriv_res=0.; max_bound_ratio=0.; max_norm=0.; cases=0
for n in [2,3,5]:
 for k in [1,2,3]:
  for w in [.1,1.,3.]:
   L=(rng.normal(size=(k,n,n))+1j*rng.normal(size=(k,n,n)))/np.sqrt(4*n*k)
   H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); H=(H+H.conj().T)/2
   W=rng.normal(size=(k,k))+1j*rng.normal(size=(k,k));W=(W+W.conj().T)/2;W*=w/np.linalg.norm(W,2)
   ev,U=np.linalg.eigh(W);M=(U*((1+1j*ev)/np.sqrt(1+ev**2)))@U.conj().T
   R=M-np.eye(k)-1j*W; c=np.hypot(1,w)-1
   max_norm=max(max_norm,abs(np.linalg.norm(R,2)-c))
   A=np.einsum('kai,kaj->ij',L.conj(),L);V=np.einsum('jai,jk,kab->ib',L.conj(),W,L)
   assert np.linalg.norm(V-V.conj().T)<1e-10
   H0=H;H1=H+V
   psi=rng.normal(size=n)+1j*rng.normal(size=n);psi/=np.linalg.norm(psi);rho=np.outer(psi,psi.conj());I=np.eye(k)
   def flow(X,Hl,Hr,B):
    return -1j*(Hl@X-X@Hr)-.5*(A@X+X@A)+np.einsum('kab,bc,jdc,jk->ad',L,X,L.conj(),B,optimize=True)
   def rhs(t,y):
    a,b,x=y[:3*n*n].reshape(3,n,n)
    return np.r_[flow(a,H0,H0,I).ravel(),flow(b,H1,H1,I).ravel(),flow(x,H1,H0,M).ravel(),np.trace(A@a),np.trace(A@b)]
   sol=solve_ivp(rhs,(0,1.3),np.r_[rho.ravel(),rho.ravel(),rho.ravel(),0j,0j],rtol=1e-10,atol=1e-12,method='DOP853');assert sol.success
   y=sol.y[:,-1];a,b,x=y[:3*n*n].reshape(3,n,n);D0,D1=y[-2:].real
   for Y in sol.y.T:
    X=Y[2*n*n:3*n*n].reshape(n,n)
    pred=np.einsum('jai,jk,kab->ib',L.conj(),R,L)
    max_deriv_res=max(max_deriv_res,abs(np.trace(flow(X,H1,H0,M))-np.trace(pred@X)))
   F=float(np.linalg.svd(np.asarray(sqrtm(a),complex)@np.asarray(sqrtm(b),complex),compute_uv=False).sum());bound=c*np.sqrt(D0*D1)
   margin=F-max(0,1-bound);min_margin=min(min_margin,margin);max_bound_ratio=max(max_bound_ratio,abs(1-np.trace(x))/bound)
   assert abs(1-np.trace(x))<=bound+1e-8 and F>=max(0,1-bound)-1e-8 and F>=abs(np.trace(x))-1e-8
   cases+=1
print(dict(cases=cases,min_fidelity_margin=min_margin,max_overlap_to_bound=max_bound_ratio,max_cross_derivative_residual=max_deriv_res,max_polar_norm_error=max_norm))
# exact steady-state single mode, optimized visible coupling; equal endpoint dose
for d in [.01,.1,1,3,10]:
 gamma=1.;k=np.hypot(gamma,d);a=(gamma+k)/2
 s0=1-k/(a-1j*d/2);s1=1-k/(a+1j*d/2);D=gamma*k/(a*a+(d/2)**2)
 q=abs(s0-s1)**2/(2*D);c=np.hypot(1,d)-1
 print(d,k,D,q,c,abs(q-c));assert np.isclose(q,c,rtol=1e-10,atol=1e-12)
