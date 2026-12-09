import json
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.linalg import expm

def run():
    rng=np.random.default_rng(20261209)
    rows=[]
    for n in [3,8,16]:
      for gamma in [.15,1.,4.]:
       for kappa,B in [(.01,None),(.8,.015),(.8,.5)]:
        E=np.sort(rng.uniform(-1.,1.,n)); a=rng.uniform(.2,1.,n); a/=np.linalg.norm(a)
        drift=-1j*np.diag(E)-gamma/2*np.outer(a,a)
        x=rng.normal(size=n)+1j*rng.normal(size=n);x/=np.linalg.norm(x)
        x=expm(drift*2.3)@x
        eps=min(kappa,gamma/4, np.sqrt(gamma*B) if B is not None else np.inf)
        T=14.;ts=np.linspace(0,T,2801)
        # The autonomous first block computes the prescribed free response only.
        # The driven block does not affect the first block.
        def rhs(t,y):
          u=y[:n];v=y[n:2*n];m=y[-1];q=np.vdot(a,u);p=np.vdot(a,v);b=-eps*q
          return np.r_[drift@u,drift@v+a*b*m,-np.conj(b)*p]
        sol=solve_ivp(rhs,[0,T],np.r_[x,x,0j],t_eval=ts,rtol=2e-10,atol=2e-12).y
        q=a@sol[:n];p=a@sol[n:2*n];m=sol[-1]
        Q=simpson(abs(q)**2,x=ts);diff=np.sqrt(simpson(abs(p-q)**2,x=ts));normloss=np.linalg.norm(sol[n:2*n,-1])**2+abs(m[-1])**2+gamma*simpson(abs(p)**2,x=ts)
        exact_loss=(np.linalg.norm(x)**2-np.linalg.norm(sol[:n,-1])**2)/gamma
        bound=eps*(1-2*eps/gamma)*Q
        assert abs(Q-exact_loss)<1e-8
        assert abs(normloss-np.linalg.norm(x)**2)<1e-8
        assert diff <= (2*eps/gamma)*np.sqrt(Q)+1e-9
        assert m[-1].real>=bound-1e-9
        assert np.max(abs(eps*q))<=kappa+1e-10
        if B is not None:
          assert eps**2*Q<=B+1e-10
          assert abs(m[-1])<=np.sqrt(B*Q)+1e-9
        rows.append(dict(n=n,gamma=gamma,kappa=kappa,budget=B,eps=eps,passive_Q=float(Q),capture=float(abs(m[-1])),capture_lower=float(bound),capture_over_lower=float(abs(m[-1])/bound),disturbance_over_bound=float(diff/((2*eps/gamma)*np.sqrt(Q))),loss_balance_residual=float(abs(normloss-np.linalg.norm(x)**2)),passive_integral_residual=float(abs(Q-exact_loss))))
    return dict(status='PASS',cases=len(rows),max_loss_balance_residual=max(x['loss_balance_residual'] for x in rows),max_passive_integral_residual=max(x['passive_integral_residual'] for x in rows),minimum_capture_over_lower=min(x['capture_over_lower'] for x in rows),maximum_disturbance_over_bound=max(x['disturbance_over_bound'] for x in rows),rows=rows,scope='Finite spectral systems and finite-time open-loop matched pulse; numerical ODE and quadrature only. No infinite spectral escape, optimization oracle, independent proof or complete solver executed.')
if __name__=='__main__':print(json.dumps(run(),indent=2))
