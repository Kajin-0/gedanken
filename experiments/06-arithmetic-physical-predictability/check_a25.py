"""Finite diagnostics for A25: no infinite spectral uniqueness proof or physical controller synthesis."""
from fractions import Fraction as F
import datetime, hashlib, platform, math
import numpy as np
import scipy
from scipy.integrate import trapezoid
rng=np.random.default_rng(20261208)
counts={'source_support':0,'atomic_endpoint':0,'cantor_mass':0,'entropy_lower':0,'smooth_ac_tail':0}
# Exact discrete analogue of support function of bounded complex sources.
for _ in range(180):
    d=int(rng.integers(2,17)); N=int(rng.integers(1,80))
    e=rng.normal(size=d)+1j*rng.normal(size=d); e/=np.linalg.norm(e)
    g=rng.normal(size=d)+1j*rng.normal(size=d); g/=np.linalg.norm(g)
    energies=rng.uniform(-1,1,d); t=rng.uniform(0,100); times=t+np.sort(rng.uniform(0,10,N)); weights=rng.uniform(.001,.5,N)
    X=e[:,None]*np.exp(2j*np.pi*energies[:,None]*times)
    f=X.conj().T@g; a=np.divide(f,abs(f),out=np.zeros_like(f),where=abs(f)>0)
    D=X@(weights*a); target=np.dot(weights,abs(f))
    assert abs(np.vdot(g,D).real-target)<1e-11
    for _ in range(4):
        a2=rng.uniform(0,1,N)*np.exp(2j*np.pi*rng.random(N))
        assert abs(np.vdot(g,X@(weights*a2)))<=target+1e-11
    counts['source_support']+=1
# Finite point-spectrum endpoint reachability: exact orthogonality on integer-length windows.
# Numerical integration checks analytic source formula; not a physical unitary.
for _ in range(80):
    d=int(rng.integers(2,9)); E=np.sort(rng.choice(np.arange(-10,11),d,replace=False))
    e=rng.uniform(.2,1,d); e/=np.linalg.norm(e)
    target=rng.normal(size=d)+1j*rng.normal(size=d); target/=np.linalg.norm(target)
    cap=float(rng.uniform(.05,1)); R=int(np.ceil(np.sum(abs(target/e))/cap))+1
    t=float(rng.uniform(0,100)); # use one period, analytic repetition R times
    u=t+np.linspace(0,1,1001)
    source=((target/e)[:,None]*np.exp(-2j*np.pi*E[:,None]*u)).sum(axis=0)/R
    assert np.max(abs(source))<=cap+1e-12
    D=R*trapezoid(e[:,None]*np.exp(2j*np.pi*E[:,None]*u)*source, x=u, axis=1)
    assert np.linalg.norm(D-target)<1e-10
    counts['atomic_endpoint']+=1
# Rational Cantor deletion totals and uniform interval-length identity.
# Delete total a_n=1/[4 n(n+1)] at stage n, from equal parents.
# Remaining mass m_n=3/4+1/[4(n+1)]; limit 3/4, harmonic entropy divergence.
m=F(1); entropy_lb=F(0)
for n in range(1,301):
    a=F(1,4*n*(n+1)); parent=m/(2**(n-1)); gap=a/(2**(n-1)); child=(parent-gap)/2
    m-=a
    assert m==F(3,4)+F(1,4*(n+1)) and 2**n*child==m and 0<gap<parent
    counts['cantor_mass']+=1
    entropy_lb+=(n-1)*a
    # closed form: (1/4)(H_n+2/(n+1)-2)
    H=sum((F(1,k) for k in range(1,n+1)),F(0))
    assert entropy_lb==(H+F(2,n+1)-2)/4
    counts['entropy_lower']+=1
# Uniform density on [-1,1], choose triangular spectral amplitude f(E)=(1-|E|)_+.
# Boundary amplitude sinc(t)^2; integrable tail <=1/(pi^2 t) for t>0.
for t in np.geomspace(.5,100,60):
    # integral over a finite portion of future time; positive integrand
    u=np.linspace(t,t+100,20001)
    val=trapezoid(np.sinc(u)**2,x=u)
    assert val<=1/(np.pi**2*t)+1e-6
    counts['smooth_ac_tail']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__)
print('seed',20261208,counts,'total',sum(counts.values()),'PASS')
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
