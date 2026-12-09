import numpy as np
import math, sys, hashlib
from scipy.special import gammaln
from datetime import datetime, timezone
import scipy
rng=np.random.default_rng(20261208)
# global orbit intensity invariance and strict positivity, use regularized Choi non-SOS example
# diagonal x_i^2+x_(i-1)^2, offdiag -x_i*x_j; add .05 ||x||^2 I
m=3; d=3
def F(x):
    A=-np.outer(x,x); A[np.diag_indices(3)]=x*x+np.roll(x*x,1)
    return A+.05*np.dot(x,x)*np.eye(3)
def H(z): return F(z.real)+F(z.imag)
maxerr=0.; minratio=1.
for j in range(2000):
    z=rng.normal(size=3)+1j*rng.normal(size=3); phi=rng.uniform(-np.pi,np.pi)
    A=H(z); err=np.linalg.norm(H(z*np.exp(1j*phi))-A)/np.linalg.norm(A)
    maxerr=max(maxerr,err); minratio=min(minratio,np.linalg.eigvalsh(A)[0]/np.vdot(z,z).real)
    assert err<1e-12 and minratio>=.05-1e-12
print('orbit tests 2000; max relative error',maxerr,'min lambda/|z|^2',minratio)
# global phase taper: T=sqrt(log s), B=sqrt(log s/(8d)), J=1+T*B+T*T
# use coefficient 2 in weighted exponential; illustrative smaller gate coefficient, not error guarantee
phi=np.linspace(-np.pi,np.pi,2**18,endpoint=False)
for l in [4,8,16,32,64,128]:
    T=np.sqrt(l); B=np.sqrt(l/24); J=1+T*B+T*T; L=math.ceil(l*l); K=math.ceil(J*J)
    f=np.sqrt(2/(L+2))*np.sin(np.pi*(np.arange(L+1)+1)/(L+2))
    ps=np.abs(np.fft.fftshift(np.fft.fft(f,n=len(phi))))**2; ps/=ps.sum()
    taper=np.exp(2*K*np.log(np.maximum(np.abs(np.cos(phi/2)),1e-300))); Z=np.dot(ps,taper)
    moment=np.dot(ps,phi**2*np.exp(2*K*np.log(np.maximum(np.abs(np.cos(phi/2)),1e-300))+2*J*np.abs(phi)))/Z
    bound=np.exp(4*J*J/K)*np.dot(ps,phi**2)/Z
    # Jensen gives nonvanishing normalization even if K/L^2 not small at tiny l
    assert Z>=1-K*(1-np.cos(np.pi/(L+2)))/2-1e-10 and moment<=bound+1e-10
    print('log s',l,'W',L+K,'Z',f'{Z:.8g}','scaled phase moment',f'{moment*L*L:.8g}','scaled phase error proxy',f'{l*T*T*J*J*moment:.8g}')
# exact analytic extension identity for normalized coherent monomials and arbitrary orthogonal outputs
maxerr=0.
for i in range(500):
    z=rng.uniform(-3,3)+1j*rng.uniform(-3,3); coeff=rng.uniform(0,1,60); n=np.arange(60)
    v=coeff*z**n*np.exp(-gammaln(n+1)/2-z*z/2)
    w=coeff*abs(z)**n*np.exp(-gammaln(n+1)/2-abs(z)**2/2)
    err=abs(np.linalg.norm(v)/(np.linalg.norm(w)*np.exp(z.imag*z.imag))-1)
    maxerr=max(maxerr,err); assert err<1e-12
print('orthogonal analytic-extension tests 500; max relative error',maxerr)
print('completed UTC',datetime.now(timezone.utc).isoformat(),'python',sys.version.split()[0],'numpy',np.__version__,'scipy',scipy.__version__)
