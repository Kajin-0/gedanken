import numpy as np
from math import asinh, exp, ceil, log
from numpy.linalg import norm, eigvalsh, eigh, inv
import platform
rng=np.random.default_rng(20261208)
print('versions',platform.python_version(),np.__version__)
def T(x,l,W): return W.T@((1/(x-l))[:,None]*W)
def compress(l,W,k):
    # stable block Krylov orthogonalization; restart on numerical rank exhaustion
    Q=np.empty((len(l),0)); X=W.copy()
    for _ in range(k):
        for __ in range(2): X-=Q@(Q.T@X)
        U,s,_=np.linalg.svd(X,full_matrices=False)
        sel=s>max(s[0]*1e-11,1e-13) if len(s) else []
        if not np.any(sel):break
        V=U[:,sel];Q=np.hstack((Q,V));X=l[:,None]*V
        if Q.shape[1]>=len(l):break
    e,V=eigh(Q.T@(l[:,None]*Q)); return e,V.T@Q.T@W
checks=0; min_margin=1e10; max_error_ratio=0; max_shift_ratio=0; max_delta_ratio=0; max_mass_err=0; cases=0; compressed=0; total_ref=0; nonzero=0
for d in (1,2,4):
 for n in (48,96):
  for eta in (.25,.5,1.):
   lam=np.linspace(1.,4.,n); W=rng.normal(size=(n,d)); W*=.5/norm(W,2)
   J=norm(W.T@W,2); S=1.; a=eta**2/(2*S); rho=exp(-asinh((eta/2)/2)); k=max(1,ceil(log(4*J/((eta/2)**2*a*(1-rho)))/(-4*log(rho))))
   lc,wc=compress(lam,W,k); total_ref+=n; compressed+=len(lc)
   assert np.all(lc>0)
   # A positive finite target realization with mass I, hidden measure arbitrary PSD.
   L=np.eye(d); A0=5*np.eye(d); lt=np.linspace(2.,6.,2*d+1); V=rng.normal(size=(len(lt),d));V*=.3/norm(V,2)
   def Dt(z):return z*z*L-A0-T(z*z,lt,V)
   def delta(z):
    x=(z+1j*eta)**2
    return T(x,lc,wc)-T(x,lam,W)
   def Dnew(z): return Dt(z+1j*eta)+delta(z)
   assert eigvalsh(-Dnew(0).real).min()>=eta**2/(2*S)-1e-10
   # The analytic uniform residual bound computed from Krylov order, not fitted to samples.
   bound=4*J/(eta/2)**2*rho**(4*k)/(1-rho)
   assert bound<=a*(1+1e-12)
   for y in (0.,eta/4,eta,1.,3.):
    for omega in np.linspace(-8,8,65):
     z=omega+1j*y
     if z==0:continue
     de=norm(delta(z),2);max_delta_ratio=max(max_delta_ratio,de/a);assert de<=a+1e-10
     D=Dnew(z); H=D/z; margin=eigvalsh((H-H.conj().T)/(2j)).min();min_margin=min(min_margin,margin/(eta/S)); assert margin>=eta/S-1e-9
     if y==0 and omega>0:
      R=inv(D); loss=-(R-R.conj().T)/(2j);assert eigvalsh(loss).min()>=-1e-12
     if y>=1:
      B=S/y**2; err=norm(inv(D)-inv(Dt(z+1j*eta)),2)
      # bound using actual residual, where Neumann condition holds
      if B*de<.5:
       eb=B*B*de/(1-B*de); assert err<=eb+1e-12
       if eb>1e-11:max_error_ratio=max(max_error_ratio,err/eb)
      sh=norm(inv(Dt(z+1j*eta))-inv(Dt(z)),2); sb=2*S*eta/y**3;assert sh<=sb+1e-12;max_shift_ratio=max(max_shift_ratio,sh/sb)
     checks+=1
   z=1j*1e6; mass=norm(z*z*inv(Dnew(z))-np.eye(d),2);max_mass_err=max(max_mass_err,mass)
   # All eigenvalues of the explicit star pencil, including unobservable modes.
   # D_new=x I - A0 - T_target - T_ref + T_compressed.
   Z=np.vstack((V,W,wc)); signed=np.r_[np.ones(len(lt)+len(lam)),-np.ones(len(lc))]
   M=np.block([[A0,(Z.T*signed)],[Z,np.diag(np.r_[lt,lam,lc])]])
   ev=np.linalg.eigvals(M).astype(complex); poles=np.r_[np.sqrt(ev),-np.sqrt(ev)]-1j*eta
   assert poles.imag.max()<1e-9
   nonzero+=norm(delta(1j),2)>1e-12;cases+=1
print('cases',cases,'point checks',checks,'ref hidden states',total_ref,'compressed states',compressed,'nonzero residual cases',nonzero,'min margin / eta',min_margin,'max residual / a',max_delta_ratio,'max response error/bound',max_error_ratio,'max shift error/bound',max_shift_ratio,'max high frequency mass error',max_mass_err)
