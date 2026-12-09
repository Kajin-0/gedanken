import numpy as np
from scipy.special import roots_legendre, gammaln
# coefficient of F^2 of mixed anisotropy Coulomb energy, Fourier convention exp(-ik.r)
# use unnormalized V=Re(z^m) exp(-r²/(2 sigma²)); multiply by c_m² for normalized.
def coeff(m,w1,w2,sigma,n):
    x,W=roots_legendre(n); a=(x+1)/2; W=W/2
    def params(w):
        v=1/(2*w); S=sigma*sigma+v; b=a*v; t=1-b/S; d=1/w**2
        amp=2/w*(sigma*sigma/S)**(m+1)*W/a
        # factor (-i)^m for F0, F2; (-i)^(m-1) for F1
        A=(v-b*b/S)/2
        P=b**m
        L=d*m*b**(m-1); H=-d*P*t/2
        Q=d*d*(m*b**(m-1)*t/2-P/(2*S)); R=-d*d*P*t*t/4
        return A,amp,P,L,H,Q,R
    A,u,P,L,H,Q,R=[z[:,None] for z in params(w1)]
    B,v,p,l,h,q,r=[z[None,:] for z in params(w2)]
    def moment(k): return np.exp(gammaln((k+1)/2)-((k+1)/2)*np.log(A+B))/2
    pref=u*v/2 # angular cos² integral pi, Coulomb factor 1/(2pi)
    e0=np.sum(pref*P*p*moment(2*m))
    terms=[L*l*moment(2*m-2),(L*h+H*l+Q*p+P*q)*moment(2*m),(2*H*h+R*p+P*r)*moment(2*m+2)]
    e2=np.sum(pref*sum(terms));abs_terms=np.sum(pref*sum(abs(z) for z in terms))
    return e0,e2,abs_terms/max(abs(e2),1e-300)

def polynomial_limit(m,w=1.):
    v=1/(2*w);d=1/w**2;k=m-1
    # Fourier transform rho Re(z^k) = (-i)^k v^k k_rad^k cos(k theta) exp(-v k_rad²/2)
    # shifted density derivative coeff F is -2*m*d/(k*w) times that transform
    amp=2*m*d/(k*w)*v**k
    return amp**2/4*np.exp(gammaln(k+.5)-(k+.5)*np.log(v))
for m in range(3,13):
    z=coeff(m,1,1.3,1,32);y=coeff(m,1,1.3,1,64); c=(np.e/m)**m
    assert abs(z[1]/y[1]-1)<1e-8
    print('A99',m,'energy',format(c*y[0],'.12g'),'F2',format(c*y[1],'.12g'),'relative grid',format(abs(z[1]/y[1]-1),'.3g'),'cancellation',format(y[2],'.3g'))
for m in range(3,13):
    exact=polynomial_limit(m);ratios=[coeff(m,1,1,s,64)[1]/exact for s in [2.,8.,32.,128.]]
    assert abs(ratios[-1]-1)<.01
    print('wide',m,'limit',format(exact,'.12g'),'ratios',*[format(r,'.10g') for r in ratios])
# Exact rational sufficient sign bound, valid for all m>=3.
from fractions import Fraction as Q
v1,v2=Q(1,2),Q(5,13); d1,d2=Q(1),Q(100,169); S1,S2=1+v1,1+v2
Amin=(v1-v1*v1/S1+v2-v2*v2/S2)/2
T=d1-d2*(1-v2/S2)
assert d1*(1-v1/S1)-d2>0
lb=d1*d2*Amin-T*d2*v1/2-Q(7,6)*T*T*v1*v2/(4*Amin)-(d1*d1/S1+d2*d2/S2)*v1*v2/6
assert lb==Q(217895,33930468)>0
print('exact sign margin',lb,float(lb))
# Independent full-force Fourier integral: no analytic Taylor multiplication.
def finite_field(m,F,n=48):
    a,wa=roots_legendre(n);a=(a+1)/2;wa=wa/2
    k,wk=roots_legendre(144); k=(k+1)*10;wk=wk*10
    theta=np.arange(96)*2*np.pi/96
    kx=k[:,None]*np.cos(theta);ky=k[:,None]*np.sin(theta)
    def delta(w):
        v=1/(2*w);u=F/w**2;S=1+v;b=a[:,None,None]*v
        mu=u-1j*b*kx;nu=-1j*b*ky
        P=((mu+1j*nu)**m+(mu-1j*nu)**m)/2
        shift=P*np.exp(-(mu**2+nu**2)/(2*S))-u**m*np.exp(-u*u/(2*S))
        return -2/w/S**(m+1)*np.exp(-v*k[:,None]**2/2-1j*kx*u)*np.sum((wa/a)[:,None,None]*shift,axis=0)
    p,q=delta(1),delta(1.3)
    return np.sum(wk*np.mean((p*q.conj()).real,axis=1))
for m in [3,6,10]:
    target=coeff(m,1,1.3,1,64)[1]; base=finite_field(m,0)
    rel0=abs(base/coeff(m,1,1.3,1,64)[0]-1)
    ratios=[((finite_field(m,F)+finite_field(m,-F))/2-base)/F**2/target for F in [.02,.01,.005]]
    assert rel0<1e-10 and abs(ratios[-1]-1)<.001
    print('full-force',m,'zero field relative',format(rel0,'.3g'),'F2 ratios',*[format(r,'.10g') for r in ratios])
