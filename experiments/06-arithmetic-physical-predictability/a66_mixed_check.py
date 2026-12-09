import json
import numpy as np
from scipy.integrate import quad
from fractions import Fraction as F

def run():
    rows=[]
    for atom in [F(1,10), F(1,2), F(9,10)]:
        mass=1-atom; b2=mass/3; beta=np.sqrt(float(b2)); w=float(mass)/2; A=float(atom)
        def mp(x):
            return w*(np.log1p(-x)-np.log1p(x)+1j*np.pi)-A/x
        def m(z):return w*(np.log(1-z)-np.log(-1-z))-A/z
        def v(x):return w/(float(b2)*abs(mp(x))**2)
        def integ(fn):return 2*quad(fn,0,1,epsabs=1e-11,epsrel=1e-11,limit=250)[0]
        ac=integ(v); hmass=integ(lambda x:float(b2)*abs(mp(x))**2*v(x))
        assert abs(ac-1)<1e-8 and abs(hmass-float(mass))<1e-10
        abel=[]
        for eta in [1.,.1,.01,.001]:
            err=integ(lambda x:float(b2)*abs(m(x+1j*eta)-mp(x))**2*v(x))
            norm=integ(lambda x:float(b2)*abs(m(x+1j*eta))**2*v(x))+abs(-1j*eta*m(1j*eta))**2
            assert norm<=1+1e-8
            abel.append(dict(eta=eta,projected_abel_error=float(np.sqrt(err)),full_abel_norm_squared=norm))
        projection=[]
        for n in [1,2,4,8,16,32,64,128]:
            # Q_n=1-(1-E^2)^n vanishes at atom. Exact integral of (1-E^2)^(2n).
            t=F(1)
            for k in range(1,2*n+1):t*=F(2*k,2*k+1)
            exact=mass*t
            q=lambda x: -np.expm1(n*np.log1p(-x*x))
            norm=2*w*quad(lambda x:q(x)**2,0,1,epsabs=1e-11)[0]
            cross=2*w*quad(q,0,1,epsabs=1e-11)[0]
            residual=abs(norm-2*cross+float(mass)-float(exact))
            assert residual<1e-10
            projection.append(dict(degree=2*n,error_squared=float(exact),identity_residual=residual))
        rows.append(dict(atom=str(atom),beta_squared=str(b2),stripped_ac_mass=ac,outgoing_ac_norm_squared=hmass,abel=abel,projection=projection))
    covers=[]
    for n in [4,8,12,16,20,24]:
        count=2**n; length=F(2,3**n); support_length=count*length
        # Inflate each cylinder by length/8 at both endpoints, then again by length/8.
        outer_length=count*length*F(3,2); gap=length/8
        assert outer_length==3*F(2,3)**n
        covers.append(dict(depth=n,cylinders=count,outer_length=float(outer_length),separation=float(gap)))
    return dict(status='PASS',mixtures=rows,cantor_cover_bounds=covers,scope='Actual local floating-point quadrature of uniform plus atom examples and exact rational polynomial projection errors and Cantor cover geometry. No full infinite-horizon solver or independent proof.')
if __name__=='__main__': print(json.dumps(run(),indent=2))
