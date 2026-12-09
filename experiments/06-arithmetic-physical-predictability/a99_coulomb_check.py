import numpy as np
from scipy.special import roots_legendre, gamma
# Coulomb mixed derivative at uncoupled isotropic oscillators (hbar=M=sigma=1).
# Density derivative via oscillator ground-state transform (OU semigroup).
# Gaussian-polynomial terms have Fourier transforms with a common phase.
def coeff(m,n):
    x,w=roots_legendre(n);a=(x+1)/2;w=w/2
    c=(np.e/m)**(m/2)
    def terms(omega):
        v=1/(2*omega);s=1+v*(1-a*a)
        A=1/(2*v)+a*a/(2*s)
        amp=c/(np.pi*v*omega)*a**(m-1)/s**(m+1)
        return A,amp*w
    A,u=terms(1.);B,v=terms(1.3);A=A[:,None];B=B[None,:]
    t=1/(4*A)+1/(4*B)
    kernel=np.pi**2*gamma(m+.5)/(4*A*B*(4*A*B)**m*t**(m+.5))
    return np.sum(u[:,None]*v[None,:]*kernel)
worst=0
for m in range(3,11):
    a,b=coeff(m,32),coeff(m,64)
    rel=abs(a/b-1);worst=max(worst,rel);assert b>0 and rel<1e-10
    print('m',m,'mixed Coulomb energy derivative',f'{b:.12g}','32/64-node relative difference',f'{rel:.6g}')
print('cases',8,'max relative difference',worst)
