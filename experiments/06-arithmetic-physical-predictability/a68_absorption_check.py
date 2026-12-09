import json
import numpy as np
from scipy.integrate import quad

def run():
    lam=.5; h=.5; gamma=2*h
    def band(E,a,b,den):
        return den*(np.log(abs(b-E))-np.log(abs(a-E))+1j*np.pi*(a<E<b))
    def density(E,eps):
        return (1-lam)/2+ (lam/(2*eps) if eps and abs(E)<eps else 0.)
    def m(E,eps):
        z=band(E,-1.,1.,(1-lam)/2)
        return z+(band(E,-eps,eps,lam/(2*eps)) if eps else -lam/E)
    def S(eps):
        pts=[0.,eps,1.] if eps else [0.,1.]
        return 2*sum(quad(lambda E:density(E,eps)/abs(1-1j*h*m(E,eps))**2,a,b,epsabs=1e-11,epsrel=1e-11,limit=300)[0] for a,b in zip(pts,pts[1:]))
    s0=S(0.); rows=[]
    for k in [2,4,6,8,10,12,16,20]:
        eps=2.**(-k); sn=S(eps); bound=(1/(2*h*np.pi)+4*h*lam)*np.sqrt(eps)
        assert abs(sn-s0)<=bound+1e-10
        rows.append(dict(eps=eps,survival=sn,absorption=1-sn,abs_difference=abs(sn-s0),analytic_bound=bound))
    rng=np.random.default_rng(20261209)
    m0=rng.normal(size=10000)*10+1j*10**rng.uniform(-5,5,size=10000)
    md=m0/(1-1j*h*m0); c=1+1j*h*md; w=m0.imag/np.pi
    direct=1/(1-1j*h*m0); k=(md.imag-h*abs(md)**2)/np.pi
    err=float(np.max(abs(c-direct))); err2=float(np.max(abs(k-w*abs(direct)**2)))
    assert err<1e-12 and err2<1e-12
    assert np.max(abs(direct*w))<=1/(h*np.pi)
    assert np.max(w*abs(direct)**2)<=1/(4*h*np.pi)
    # Direct finite spectral grid, integrated loss identity and rank-one transfer formula.
    from scipy.special import roots_legendre
    from scipy.linalg import expm
    from scipy.integrate import solve_ivp,simpson
    e,wt=roots_legendre(32); energies=np.r_[e,0.]; a=np.sqrt(np.r_[(1-lam)*wt/2,lam]); J=np.diag(energies); P=np.outer(a,a); B=-1j*J-h*P
    ts=np.linspace(0,20,4001); sol=solve_ivp(lambda t,x:B@x,[0,20],a.astype(complex),t_eval=ts,rtol=1e-10,atol=1e-12).y
    p=a@sol; residual=abs(np.linalg.norm(sol[:,-1])**2+gamma*simpson(abs(p)**2,x=ts)-1)
    assert residual<1e-8
    resolvent=[]
    for z in [-.9+.1j,.2+.4j,.7+1j,1.5+.01j]:
        mu=np.sum(a*a/(energies-z)); d=np.vdot(a,np.linalg.solve(J-1j*h*P-z*np.eye(len(a)),a))
        resolvent.append(abs(d-mu/(1-1j*h*mu)))
    assert max(resolvent)<1e-12
    return dict(status='PASS',gamma=gamma,atom_mass=lam,reference_survival=s0,reference_absorption=1-s0,peak_cases=rows,scalar_cases=len(m0),transfer_identity_error=err,weighted_density_identity_error=err2,finite_loss_balance_residual=residual,finite_resolvent_error=max(resolvent),scope='Floating-point continuum quadrature for explicit atom/peak family, scalar transfer identity checks, and one finite spectral grid loss balance; not certified integration, independent proof, or full solver.')
if __name__=='__main__': print(json.dumps(run(),indent=2))
