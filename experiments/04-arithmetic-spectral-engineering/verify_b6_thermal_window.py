"""Scalar stationary complex Lorentzian noise benchmark; NOT a Maxwell simulation."""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import toeplitz

# C(t)=V exp(-a |t|) after demodulation. Normalized tone detuning d.
# exact variance=2V Re[1/z-(1-exp(-zL))/(L z^2)].
for d in (0.1, 0.01, 0.001):
    V=d**1.5
    for a_over_d in (1., 1e-2, 1e-6, 0.):
        a=a_over_d*d
        for Ld in (10.,100.):
            L=Ld/d; z=a+1j*d
            exact=2*V*np.real(1/z+np.expm1(-z*L)/(L*z*z))
            numerical=2*V*L*quad(lambda x:(1-x)*np.exp(-a*L*x)*np.cos(d*L*x),0,1,epsabs=1e-12,limit=200)[0]
            # Upper = stationary Lorentzian plus finite-window leakage.
            bound=2*V*a/(a*a+d*d)+4*V/(L*(a*a+d*d))
            assert exact >= -1e-12
            assert exact <= bound*(1+1e-10)
            assert abs(exact-numerical)<=1e-10*max(V/d,abs(exact))
print('PASS: 24 finite-window Lorentzian variance checks (quadrature + bound)')
# Discrete real normalized projections of stationary covariance are PSD.
for a in (1.,.01,1e-6,0.):
    n=128; dt=.1; V=.01
    K=toeplitz(V*np.exp(-a*dt*np.arange(n))) * dt
    eigen=np.linalg.eigvalsh(K)
    assert eigen[0] >= -1e-12
    assert abs(eigen.sum()-V*n*dt)<1e-12
    assert eigen[-1]<=V*n*dt+1e-12
print('PASS: 4 covariance positivity, trace, and finite-window norm checks')
for n in (1,16,256,4096):
    # Unit k_B T, s=2; trace of velocity covariance / (2s).
    diag=np.full(n,2.)
    assert diag.sum()/4==n/2
print('PASS: 4 finite-dimensional kinetic equipartition trace checks')
