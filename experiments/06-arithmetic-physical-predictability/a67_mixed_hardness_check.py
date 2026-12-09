import numpy as np
from scipy.special import eval_legendre
from scipy.special import roots_legendre, spherical_jn
from scipy.linalg import expm
from fractions import Fraction as F
import json

def run():
    # Exact rational sufficient constants, using 5/3<sqrt(3)<7/4 and pi<22/7.
    assert F(5,3)**2<3<F(7,4)**2
    assert F(1,12)-F(1,8*128**2)-F(1,128)-F(1,128)>F(1,16)
    assert F(13,16)*2*F(22,7)/4096/4 < F(1,48)**2
    assert (1+F(1,8192))*F(22,7)/256<F(1,64)
    assert F(5,48)-F(1,48)-F(1,64)>F(1,16)
    assert F(568,32768)<F(1,32)
    # Explicit moment-projected revival densities, finite spectral quadrature only.
    rows=[]; maxmoment=0.; minrev=1.; maxerrratio=0.
    for M in [2,4,8,12]:
        js=np.arange(M+1)
        for n in range(41,100001):
            t=n*np.pi
            h=-(2*js+1)*np.real(1j**js)*spherical_jn(js,t,derivative=True)
            if np.sum(abs(h))<1/32:break
        else: raise RuntimeError('no candidate')
        E,W=roots_legendre(max(512,int(2*t)+128))
        P=np.array([eval_legendre(j,E) for j in js])
        f=E*np.sin(t*E)
        v=.5+.25*(f-h@P)
        mm=np.max(abs(P@(W*(v-.5))))
        assert mm<1e-11 and np.min(v)>=3/16 and np.max(v)<=13/16
        maxmoment=max(maxmoment,float(mm))
        for A in [.01,.25,.5,.9]:
            beta=np.sqrt(A/3)
            val=abs(np.sum(W*A*v*E*np.exp(-1j*t*E))/beta)/np.sqrt(A)
            assert val>np.sqrt(3)/16
            minrev=min(minrev,float(val))
            rows.append(dict(M=M,n=n,projection_coeff_l1=float(np.sum(abs(h))),A=A,normalized_revival=float(val),moment_residual=float(mm)))
    # Test idle perturbation estimate in discrete mixed spectral systems; compare against finite-system free observation integral, not continuum bound.
    from scipy.integrate import solve_ivp, simpson
    for A in [.01,.25,.5,.9]:
        e,w=roots_legendre(40); es=np.r_[e,0.]; a=np.sqrt(np.r_[A*w/2,1-A]); g=es*a/np.sqrt(A/3)
        gamma=1/4096; t0=7.; L=12.; x=np.exp(-1j*es*t0)*g
        B=-1j*np.diag(es)-gamma/2*np.outer(a,a)
        ts=np.linspace(0,L,2001); free=np.exp(-1j*es[:,None]*ts)*x[:,None]
        q=a@free; y=expm(B*L)@x; err=np.linalg.norm(y-free[:,-1]); bd=np.sqrt(gamma*simpson(abs(q)**2,x=ts)/4)
        assert err<bd+1e-10
        maxerrratio=max(maxerrratio,float(err/bd))
    return dict(status='PASS',exact_constant_checks=6,revival_cases=len(rows),min_normalized_revival=minrev,max_moment_residual=maxmoment,finite_idle_cases=4,max_idle_error_to_energy_bound=maxerrratio,rows=rows,scope='Exact rational sufficient bounds; Gauss-Legendre floating-point revival and moment checks; finite-grid idle dynamics using numerical integral. No enormous fixed delay, infinite optimization, or independent proof executed.')
if __name__=='__main__':print(json.dumps(run(),indent=2))
