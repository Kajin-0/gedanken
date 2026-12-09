import numpy as np
from scipy.integrate import quad
def run():
    rows=[]
    for label,beta2,atom in [('uniform',1/3,0.),('quadratic',3/5,5/9)]:
        beta=np.sqrt(beta2)
        def m(z):
            log=np.log(1-z)-np.log(-1-z)
            return .5*log if label=='uniform' else 3*z+1.5*z*z*log
        def mp(x):
            log=np.log1p(-x)-np.log1p(x)+1j*np.pi
            return .5*log if label=='uniform' else 3*x+1.5*x*x*log
        def w(x):return .5 if label=='uniform' else 1.5*x*x
        def rho(x):
            if x==0 and label=='quadratic':return 1/(6*beta2)
            return w(x)/(beta2*abs(mp(x))**2)
        def integral(f):return sum(quad(f,a,b,epsabs=2e-10,epsrel=2e-10,limit=300)[0] for a,b in [(-1,0),(0,1)])
        mass=integral(rho)+atom
        for eta in [1.,.3,.1,.03,.01,.003]:
            port=-1j*eta*m(1j*eta)
            tailnorm=integral(lambda x: beta2*abs(m(x+1j*eta))**2*rho(x))+atom*beta2*abs(m(1j*eta))**2
            ov=integral(lambda x: (beta2*np.conj(mp(x))*m(x+1j*eta)).real*rho(x))
            norm=abs(port)**2+tailnorm
            diff=integral(lambda x: beta2*abs(m(x+1j*eta)-mp(x))**2*rho(x))+atom*beta2*abs(m(1j*eta))**2+abs(port)**2
            res=abs(diff-(1+norm-2*ov))
            assert norm<=1+1e-8 and abs(mass-1)<1e-8 and res<1e-8
            rows.append(dict(density=label,eta=eta,total_stripped_mass=mass,abel_norm_squared=norm,overlap_real=ov,abel_error_norm=np.sqrt(diff),identity_residual=res,stripped_atom_contribution=atom*beta2*abs(m(1j*eta))**2))
    return dict(status='PASS',cases=len(rows),rows=rows,scope='Adaptive floating point continuum quadrature for two analytic densities; not certified integration, hard density execution or independent proof.')
if __name__=='__main__':
    import json
    print(json.dumps(run(),indent=2))
