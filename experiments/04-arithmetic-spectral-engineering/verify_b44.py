import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import binom
from scipy.optimize import brentq
from math import sqrt
import sys, scipy
# Deterministic conditional Bloch trajectories, not exact spin-channel simulation.
T=1.4; g=1.; kappa=.6; gamma=.25; det=.31
Nsite=5
phase=np.linspace(-.8,.9,Nsite)
def transfer(e):
    def rhs(t,Y):
        u=Y[0]; v=Y[1:1+Nsite]; P=Y[1+Nsite:1+2*Nsite].real
        a=np.exp(1j*phase*np.sin(2*t))
        du=-kappa*u/2-1j*g*np.mean(a.conj()*v)
        dv=-(gamma/2+1j*det)*v-1j*g*a*u*(1-2*e*P)
        dP=-gamma*P+2*g*np.imag(a*u*v.conj())
        return np.r_[du,dv,dP,kappa*abs(u)**2]
    Y=np.zeros(2+2*Nsite,complex); Y[0]=1
    r=solve_ivp(rhs,[0,T],Y,atol=2e-11,rtol=2e-10)
    assert r.success
    z=r.y[:,-1]; eta=abs(z[0])**2+z[-1].real
    return 1-eta
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
E=np.linspace(0,.08,81); beta=np.array([transfer(e) for e in E]); f=E*beta
slope=np.diff(f)/np.diff(E)
print('conditional beta range',format(beta.min(),'.9g'),format(beta.max(),'.9g'),'minimum loss-map secant',format(slope.min(),'.9g'),'max beta secant',format(np.max(abs(np.diff(beta)/np.diff(E))),'.9g'))
assert slope.min()>0.25
# Synthetic beta(e) interpolation of deterministic model. Count-window inverse
# tested at finite N with exact binomial PMF and exact shift-averaged mismatch.
for N in [10**4,10**6,10**8]:
    M=int(N**.74); L=8.; grid=np.linspace(0,M,2001); B=np.interp(grid/N,E,beta); loss=grid*B
    assert np.min(np.diff(loss)/np.diff(grid))>.25
    for frac in [.1,.5,1.]:
        n=max(1,int(frac*M)); b=np.interp(n/N,E,beta); mean=n*b; sd=sqrt(n*b*(1-b))
        lo=max(0,int(mean-10*sd)); hi=min(n,int(mean+10*sd)+1); l=np.arange(lo,hi+1); probs=binom.pmf(l,n,b)
        x=np.interp(l,loss,grid); mis=np.sum(probs*np.minimum(1,abs(np.sqrt(x)-sqrt(n))/L))
        old=np.sum(probs*np.minimum(1,abs(np.sqrt(l/beta[0])-sqrt(n))/L))
        assert abs(probs.sum()-1)<1e-7
        assert mis<=sqrt(b*(1-b))/(L*np.min(np.diff(loss)/np.diff(grid)))+1e-7
        print('N',N,'n',n,'inverse mismatch',format(mis,'.8g'),'harmonic mismatch',format(old,'.8g'))
# Optical transfer overlap gauge on a fixed-loss ball, exact n-fold overlap.
rng=np.random.default_rng(4401); max_ratio=0.
for _ in range(200):
    z=rng.normal(size=3)+1j*rng.normal(size=3); z*=.6/np.linalg.norm(z)
    dz=(rng.normal(size=3)+1j*rng.normal(size=3))*1e-3; w=z+dz
    bz=1-np.vdot(z,z).real; bw=1-np.vdot(w,w).real; inner=np.vdot(z,w); r=np.sqrt(bz*bw)
    theta=np.arcsin(-inner.imag/r); overlap=inner+r*np.exp(1j*theta)
    assert abs(overlap.imag)<1e-14 and overlap.real<=1+1e-14
    n=1000; err=np.sqrt(max(0,2*(1-overlap.real**n)))
    max_ratio=max(max_ratio,err/(sqrt(n)*np.linalg.norm(dz)))
assert max_ratio<3
print('200 gauge checks; max n-fold error / (sqrt(n)*||dz||)',format(max_ratio,'.9g'))
for b in [.251,.26,.28,.30,.32,.332]:
    assert 1-b<.8 and .25-1.25*b<0 and .5-2*b<0
    assert 2/3<5/6-b/2<1-b
print('PASS: loss-map monotonicity, nine count-window tests, 200 gauge checks, six exponent checks')
