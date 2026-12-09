import mpmath as mp
mp.mp.dps=60
# Units M=hbar=omega0=omega_c=sigma=1.
O=mp.sqrt(mp.mpf(5))/2
v=1/(2*O)
def G(t):
    return mp.sin(O*t)/O*mp.exp(-1j*t/2)
def mean(t):
    # exact integrated impulse kernel
    a=O-mp.mpf('.5'); b=-O-mp.mpf('.5')
    return ((mp.exp(1j*a*t)-1)/(1j*a)-(mp.exp(1j*b*t)-1)/(1j*b))/(2j*O)
for t in [mp.mpf('.01'),mp.mpf('.4'),mp.mpf('1.3')]:
    assert abs(mean(t)-mp.quad(G,[0,t]))<mp.mpf('1e-55')
for m in range(3,13):
    l=m-1
    c=(mp.e/m)**(mp.mpf(m)/2)
    alpha=c*(1/(1+v))**(m+1)
    lead=alpha*m/2**l*(mp.mpf(l)*(2*l+1)-3)/(3*(2*l+1)*(2*l+2)*(2*l+3))
    ratios=[]
    for T in map(mp.mpf,['.1','.03','.01']):
        def integrand(s):
            z=mean(s)**l; g=G(T-s)
            # -Gxx*dx -Gxy*dy ; Gxy=-Im G
            return -alpha*m*(mp.re(g)*mp.im(z)-mp.im(g)*mp.re(z))
        coeff=mp.quad(integrand,[0,T]);ratios.append(coeff/(lead*T**(2*l+3)))
    assert lead>0 and abs(ratios[-1]-1)<mp.mpf('.001')
    print('m',m,'alpha',mp.nstr(alpha,10),'leading coefficient',mp.nstr(lead,10),'T powers',2*l+3,'ratios',*[mp.nstr(r,12) for r in ratios])
# Independent Gaussian quadrature of the full mean potential, not its analytic Taylor coefficient.
import numpy as np
from numpy.polynomial.hermite import hermgauss
x,w=hermgauss(64); w=w[:,None]*w[None,:]/np.pi
z0=np.sqrt(2*float(v))*(x[:,None]+1j*x[None,:]); worst=0
for m in range(3,13):
    c=float((mp.e/m)**(mp.mpf(m)/2));alpha=c*(1/(1+float(v)))**(m+1)
    for mu in [.4+.3j,.8-.4j,1.1+.7j]:
        z=z0+mu
        val=c*np.sum(w*np.imag(z**m)*np.exp(-abs(z)**2/2))
        exact=alpha*np.imag(mu**m)*np.exp(-abs(mu)**2/(2*(1+float(v))))
        worst=max(worst,abs(val-exact));assert abs(val-exact)<1e-12
print('gaussian quadrature cases',30,'max absolute discrepancy',worst)
