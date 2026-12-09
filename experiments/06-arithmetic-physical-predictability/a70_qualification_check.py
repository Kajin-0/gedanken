import json
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

def run():
    # Exact spectral densities, numerical quadrature only. Each has total mass one.
    rows=[]
    for kind, A, beta in [('uniform',1.,np.sqrt(1/3)),('mixed',.5,np.sqrt(1/6)),('quadratic',1.,np.sqrt(3/5))]:
      for h in [.1,.5,2.]:
        def values(x):
          ell=np.log1p(-x)-np.log1p(x)+1j*np.pi
          if kind=='quadratic': w=1.5*x*x; m=3*x+1.5*x*x*ell
          else: w=A/2; m=w*ell-(1-A)/x
          c=1/(1-1j*h*m); n=m*c; k=w*abs(c)**2
          f=c*w; j=-c*w/(beta*np.conj(m)) if m else 0j
          return n,c,k,f,j
        for d in [.5,.1,.01]:
          def err(x,which):
            n,c,k,f,j=values(x)
            if which==0: return abs(f-k*c/max(abs(c)**2,d*d))**2
            return abs(j+k*n/(beta*max(abs(n)**2,d*d)))**2
          cuts=[0.,1e-8,1e-6,1e-4,.01,.1,.5,.9,.99,.9999,.999999,1.]
          errs=[2*sum(quad(lambda x:err(x,i),l,u,epsabs=2e-10,limit=250)[0] for l,u in zip(cuts,cuts[1:])) for i in [0,1]]
          bounds=[d/(np.pi*h),d/np.pi]
          assert all(e<=b+1e-9 for e,b in zip(errs,bounds))
          rows.append(dict(kind=kind,h=h,delta=d,errors=errs,bounds=bounds))
    # Noncommuting piecewise-constant matrix controls with bounded reverse drift.
    rng=np.random.default_rng(20261209); ratios=[]; res=[]
    for i in range(24):
      n=4; h=.03; N=20; T=N*h
      H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(H+H.conj().T)/2;H/=np.linalg.norm(H,2)
      P=np.diag([1,0,0,0]);B=-1j*H+.2*P
      K=[]; L=[]
      for j in range(N):
        v=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));v=(v+v.conj().T)/2;v*=.4/np.linalg.norm(v,2)
        w=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));w=(w+w.conj().T)/2;w*=.1/np.linalg.norm(w,2)
        K.append(v);L.append(v+w)
      D=np.zeros((n,n),complex);xi=0.;U=np.eye(n,dtype=complex);V=U.copy()
      for k,l in zip(K,L):
        D+=-1j*(k-l)*h;xi=max(xi,np.linalg.norm(D,2));U=expm((B-1j*k)*h)@U;V=expm((B-1j*l)*h)@V
      M=max(np.linalg.norm(B-1j*k,2) for k in K+L)
      error=np.linalg.norm(U-V,2);bound=np.exp(M*T)*(1+2*M*T)*xi
      assert error<=bound+1e-12
      ratios.append(error/bound)
    return dict(status='PASS',regularization_cases=len(rows),max_f_error_to_bound=max(x['errors'][0]/x['bounds'][0] for x in rows),max_j_error_to_bound=max(x['errors'][1]/x['bounds'][1] for x in rows),primitive_cases=len(ratios),max_primitive_error_to_bound=max(ratios),rows=rows,scope='Local floating-point continuum quadrature and finite noncommuting matrix propagation checks. No certified quadrature, full finite-grid search, formal proof or independent review.')
if __name__=='__main__': print(json.dumps(run(),indent=2))
