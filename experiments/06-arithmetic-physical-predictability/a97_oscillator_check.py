import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
from numpy.polynomial.hermite import hermgauss
O=np.sqrt(5)/2; v=1/(2*O); T=1.3; F=.8; ep=1e-4
# Exact first perturbation in potential strength, full force dependence.
def G(t):return np.sin(O*t)/O*np.exp(-.5j*t)
def mu(t):
    a=O-.5; b=-O-.5
    return F*(np.expm1(1j*a*t)/(1j*a)-np.expm1(1j*b*t)/(1j*b))/(2j*O)
def pred(m):
    alpha=(np.e/m)**(m/2)/(1+v)**(m+1)
    def fn(s):
        z=mu(s);g=G(T-s);a=alpha*np.exp(-abs(z)**2/(2*(1+v)))
        dx=a*(m*np.imag(z**(m-1))-np.real(z)*np.imag(z**m)/(1+v))
        dy=a*(m*np.real(z**(m-1))-np.imag(z)*np.imag(z**m)/(1+v))
        return -np.real(g)*dx+np.imag(g)*dy
    return quad(fn,0,T,epsabs=1e-14)[0]
for n in [12,18]:
    a=np.diag(np.sqrt(np.arange(1,n)),1); x=(a+a.T)/np.sqrt(2*O);p=1j*np.sqrt(O/2)*(a.T-a)
    I=np.eye(n);X=np.kron(x,I);L=np.kron(x,p)-np.kron(p,x)
    H0=O*(np.kron(np.diag(np.arange(n)+.5),I)+np.kron(I,np.diag(np.arange(n)+.5)))-L/2
    z,w=hermgauss(64);h=np.zeros((64,n));h[:,0]=np.pi**(-.25);h[:,1]=np.sqrt(2)*z*h[:,0]
    for j in range(1,n-1):h[:,j+1]=np.sqrt(2/(j+1))*z*h[:,j]-np.sqrt(j/(j+1))*h[:,j-1]
    Q=np.kron(np.sqrt(w)[:,None]*h,np.sqrt(w)[:,None]*h)
    zz=(z[:,None]+1j*z[None,:])/np.sqrt(O)
    for m in [3,4,5]:
        pot=((np.e/m)**(m/2)*np.imag(zz**m)*np.exp(-abs(zz)**2/2)).ravel();V=Q.T@(pot[:,None]*Q)
        def out(e):
            H=H0+e*V
            _,gs=eigh(H,subset_by_index=[0,0]); E,U=eigh(H-F*X)
            y=U@(np.exp(-1j*E*T)*(U.conj().T@gs[:,0]));return np.vdot(y,X@y).real
        got=(out(ep)-out(-ep))/(2*ep);expected=pred(m)
        rel=abs(got-expected)/abs(expected)
        print('cutoff',n,'m',m,'derivative',got,'prediction',expected,'relative error',rel)
        assert rel<.02
