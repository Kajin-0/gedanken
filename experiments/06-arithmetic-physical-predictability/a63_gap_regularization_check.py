import json, numpy as np
from scipy.integrate import quad
from fractions import Fraction as F

def run():
    beta2=2*(F(1)-F(1,2)**3)/3
    slope=2*(2-1)
    atom=1/(beta2*slope)
    assert beta2==F(7,12) and atom==F(6,7)
    beta=np.sqrt(float(beta2))
    bands=[(-1.,-.5),(.5,1.)]
    def m(z):
        return sum(np.log(b-z)-np.log(a-z) for a,b in bands)
    def mp(x):
        return sum(np.log(abs(b-x))-np.log(abs(a-x)) for a,b in bands)+1j*np.pi
    def integ(fn):
        return sum(quad(fn,a,b,epsabs=1e-10,epsrel=1e-10,limit=250)[0] for a,b in bands)
    v=lambda x:1/(beta**2*abs(mp(x))**2)
    ac=integ(v)
    assert abs(ac+float(atom)-1)<1e-8
    abel=[]
    for eta in [1.,.1,.01,.001]:
        port=abs(-1j*eta*m(1j*eta))**2
        atom_term=float(atom)*beta**2*abs(m(1j*eta))**2
        tail=integ(lambda x:beta**2*abs(m(x+1j*eta))**2*v(x))
        diff=integ(lambda x:beta**2*abs(m(x+1j*eta)-mp(x))**2*v(x)) + port + atom_term
        assert port+tail+atom_term<=1+1e-8
        abel.append(dict(eta=eta,norm_squared=port+tail+atom_term,error_norm=float(np.sqrt(diff)),atom_squared=atom_term))
    b2=3/5;b=np.sqrt(b2)
    def mquad(x):return 3*x+1.5*x*x*(np.log1p(-x)-np.log1p(x)+1j*np.pi)
    def err(x,d):
        if x==0:return 0.
        m=mquad(x);w=1.5*x*x
        r=-w/(b*np.conj(m));rd=-w*m/(b*max(abs(m)**2,d*d))
        return abs(r-rd)**2
    from scipy.optimize import brentq
    regularization=[]
    for d in [0.5,0.1,0.01,0.001]:
        cut=brentq(lambda x:abs(mquad(x))-d,0.0,0.5)
        e2=2*quad(lambda x:err(x,d),0,cut,epsabs=1e-16,epsrel=1e-9)[0]
        bound=d/np.pi
        assert e2<=bound
        regularization.append(dict(delta=d,error_squared=e2,bound=bound,ratio=e2/bound))
    rng=np.random.default_rng(20261208)
    x=rng.normal(size=20000)+1j*rng.uniform(0,3,20000)
    y=rng.normal(size=20000)+1j*rng.uniform(0,3,20000)
    d=10**rng.uniform(-3,2,20000)
    def fn(z):
        u=z/np.maximum(d,np.abs(z));return u.imag*u
    ratios=np.abs(fn(x)-fn(y))*d/(2*np.abs(x-y))
    assert ratios.max()<=1+1e-12
    return dict(status='PASS',gap_density=dict(beta_squared=str(beta2),stripped_atom=str(atom),ac_mass=ac,normalization_residual=abs(ac+float(atom)-1),abel=abel),regularization=regularization,lipschitz_random_pairs=len(x),maximum_ratio=float(ratios.max()),scope='Exact rational gap atom formula, floating-point continuum quadrature for explicit examples, random scalar Lipschitz checks. Not independent or formal proof; not hard-density execution.')
if __name__=='__main__':print(json.dumps(run(),indent=2))
