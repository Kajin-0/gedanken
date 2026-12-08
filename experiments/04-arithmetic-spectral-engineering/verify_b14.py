"""B14 diagnostics: compact 1D derivative-field kernel and conditional Weyl qubits.
Not full Maxwell or continuum error certification; no claim of independent proof.
"""
import sys, math
import numpy as np
import scipy
from scipy.linalg import expm
from scipy.special import logsumexp
from numpy.polynomial.legendre import leggauss

print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
v,w=leggauss(40); v=(v+1)/2; w=w/2

# Chiral massless derivative-field commutator proportional to C'(z), where
# C(z)=int f(x)f(x+z)dx; z=-2+a near first contact of unit-radius supports.
# Finite-regularity polynomial smearing, exact compact support.
def kernel(a,p):
    if a<=0 or a>=2: raise ValueError('use 0<a<2 near contact')
    x=1-a+a*v; y=x-2+a
    fx=(1-x*x)**p; dfy=-2*p*y*(1-y*y)**(p-1)
    return a*np.dot(w,fx*dfy)

def integrated(delta,p):
    # Four ordered times after subtracting two delays; two slack variables
    # integrate to (delta-a-c)^2/2. Remaining triangular quadrature.
    total=0.
    for a,wa in zip(delta*v,delta*w):
        c=(delta-a)*v
        total+=wa*kernel(a,p)*np.dot((delta-a)*w,np.array([kernel(t,p) for t in c])*(delta-a-c)**2/2)
    return total

for p in (2,4,8):
    ds=np.array([.01,.005,.0025,.00125]); vals=np.array([integrated(d,p) for d in ds])
    slope=np.polyfit(np.log(ds),np.log(vals),1)[0]
    expected=4*p+4
    assert abs(slope-expected)<.15
    print(f'compact polynomial p={p}: two-hop integral exponent={slope:.8f}, limiting={expected}')

# C-infinity bump. Log-domain derivative correlation avoids underflow.
def log_bump_kernel(a):
    x=1-a+a*v; y=x-2+a
    X=1-x*x; Y=1-y*y
    logf=-1/X-1/Y+np.log(-2*y)-2*np.log(Y)
    return np.log(a)+logsumexp(np.log(w)+logf)

ds=np.array([.2,.1,.05,.025,.0125]); lv=np.array([log_bump_kernel(d) for d in ds]); slopes=np.diff(lv)/np.diff(np.log(ds))
assert np.all(np.diff(slopes)>0) and slopes[-1]>100
print('smooth bump: successive one-hop effective exponents='+','.join(f'{s:.6g}' for s in slopes))

# Finite oscillator diagnostic of sequential Weyl operations. One-mode field
# algebra checks exact Bloch formulas; this is NOT a spatial field simulation.
n=24; a=np.diag(np.sqrt(np.arange(1,n)),1); ad=a.T
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.]); I=np.eye(2); vac=np.eye(n)[:,0]; g=np.array([1.,0.]); plus=np.array([1.,1.])/math.sqrt(2)
phi=lambda f:f*ad+f.conjugate()*a

def evolve(Fs,F1,F2,Fr,sign):
    source=expm(-1j*phi(sign*Fs))@vac
    mfield=expm(-1j*np.kron(X,phi(F1)))@np.kron(g,source)
    mfield=mfield.reshape(2,n); rm=mfield@mfield.conj().T
    # Second field initially vacuum, receiver plus. M and R ordering.
    rho=np.kron(np.kron(rm,np.outer(plus,plus)),np.outer(vac,vac))
    U=expm(-1j*np.kron(np.kron(Y,I),phi(F2))); V=expm(-1j*np.kron(np.kron(I,Z),phi(Fr)))
    rho=V@U@rho@U.conj().T@V.conj().T
    rr=np.einsum('ijkilk->jl',rho.reshape(2,2,n,2,2,n))
    return rm,rr

for scale in (.05,.2,.7):
    Fs=1j*scale;F1=.6;F2=1j*.5*scale;Fr=.8
    theta=2*np.imag(np.conj(F1)*Fs); delta=2*np.imag(np.conj(Fr)*F2)
    e1=np.exp(-2*abs(F1)**2);er=np.exp(-2*abs(Fr)**2)
    vpred=er*e1*np.sin(2*theta)*np.sin(2*delta)
    rm,rp=evolve(Fs,F1,F2,Fr,1); _,r0=evolve(Fs,F1,F2,Fr,0);_,rn=evolve(Fs,F1,F2,Fr,-1)
    yp=np.trace(Y@rp).real; yn=np.trace(Y@rn).real
    assert abs(abs(yp)-abs(vpred))<1e-9 and abs(yp+yn)<1e-9
    assert abs(np.trace(X@r0).real-er*np.cos(2*delta))<1e-9
    dist=np.linalg.norm(rp-r0,ord='nuc')/2
    assert abs(dist-abs(vpred)/2)<1e-9 and dist<=2*abs(theta*delta)+1e-10
    print(f'Weyl qubits scale={scale:g} theta={theta:.6g} Delta={delta:.6g} receiver_D={dist:.9g} bound={2*abs(theta*delta):.9g}')
print('PASS 3 compact-polynomial, 1 smooth-front, 3 Weyl-qubit diagnostics')
