"""B33 diagnostics: leading harmonic first/second Wiener chaos and finite-reference optical counts.
Not a microscopic spin simulation. g=1, fixed matched damping, Euler quadrature of deterministic stochastic integrands.
"""
import numpy as np, scipy, sys, hashlib
from math import pi
T=pi/2; d=.3; kappa=2*d; h=.01
seed=33027; rng=np.random.default_rng(seed)
P=2048; n=16384; batch=64; dt=T/n
t=np.arange(n+1)*dt; tm=(t[:-1]+t[1:])/2
Svals=np.array([1e4,1e5,1e6,1e7,1e8]); ms=2**np.rint(np.log2(T*Svals**(4/17))).astype(int)
assert np.all(n%ms==0)
errors=[[] for _ in Svals]; disc=[[] for _ in Svals]; identity=[]; identities_coarse=[]; qito_all=[]
def functional(ui, m, a):
    delta=T/m; centers=np.arange(1,m)*delta
    # derivative triangle support fully above a; same lower cutoff for cell averages
    ok=centers>=a+delta
    dv=np.diff(ui,axis=1)/delta
    return dv, ok, delta, centers
for off in range(0,P,batch):
    p=min(batch,P-off)
    dw=rng.standard_normal((p,n))*np.sqrt(dt)
    A=np.c_[np.zeros(p), np.cumsum(dw*(np.sin(tm)*np.cos(tm)),axis=1)]
    B=np.c_[np.zeros(p), np.cumsum(dw*np.sin(tm)**2,axis=1)]
    U=2*(np.sin(t)*A-np.cos(t)*B)
    V=-2*(np.cos(t)*A+np.sin(t)*B)
    # Ito integral uses left adapted V. Integrand at t=0 is zero.
    Qito=-2*np.sum(np.cos(t[:-1])*V[:,:-1]*dw,axis=1)
    E=(U[:,1:]**2+V[:,1:]**2)/np.sin(t[1:])**2
    Qpath=.5*dt*np.sum(E,axis=1)-1
    # Coarse Riemann approximation of the same continuous path functional.
    k=4; Qpathcoarse=.5*(k*dt)*np.sum(E[:,k-1::k],axis=1)-1
    identity.extend(Qpath-Qito); identities_coarse.extend(Qpathcoarse-Qito); qito_all.extend(Qito)
    Umid=.5*(U[:,:-1]+U[:,1:])
    for j,(S,m) in enumerate(zip(Svals,ms)):
        delta=T/m; a=S**(-2/17); q=S/h
        ui=Umid.reshape(p,m,n//m).mean(axis=2)
        dv,ok,delta,centers=functional(ui,m,a)
        wc=np.sin(centers[ok])**-2
        mids=(np.arange(m)+.5)*delta; ok2=mids>=a+delta
        wm=np.sin(mids[ok2])**-2
        Qideal=.5*delta*(np.sum(dv[:,ok]**2*wc,axis=1)+np.sum(ui[:,ok2]**2*wm,axis=1))-1
        # optical temporal modes f_i proportional to exp(d t) on each bin.
        lo=np.arange(m)*delta; hi=lo+delta
        norm=np.sqrt((np.exp(2*d*hi)-np.exp(2*d*lo))/(2*d))
        real_int=np.sin(hi)-np.sin(lo)
        alpha=np.sqrt(kappa*q)*(real_int+1j*np.sqrt(h)*delta*ui)/norm/np.sqrt(2)
        ref=q/m
        # Two arms (same signal divided by sqrt(2)), independent coherent reference/counts.
        est=[]
        scale=np.sqrt(kappa*S)*delta/(np.sqrt(2)*norm)
        for arm in range(2):
            plus=rng.poisson(np.abs(alpha+1j*np.sqrt(ref))**2/2)
            minus=rng.poisson(np.abs(alpha-1j*np.sqrt(ref))**2/2)
            est.append((plus-minus)/(2*np.sqrt(ref)*scale))
        d0=np.diff(est[0],axis=1)/delta; d1=np.diff(est[1],axis=1)/delta
        Qhat=.5*delta*(np.sum(d0[:,ok]*d1[:,ok]*wc,axis=1)+np.sum(est[0][:,ok2]*est[1][:,ok2]*wm,axis=1))-1
        errors[j].extend(Qhat-Qpath); disc[j].extend(Qideal-Qpath)
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('seed',seed,'paths',P,'fine_steps',n,'g=1 d',d,'kappa',kappa,'h',h)
identity=np.array(identity); identities_coarse=np.array(identities_coarse); qito_all=np.array(qito_all)
print('Ito vs path energy mean error',identity.mean(),'RMS',np.sqrt(np.mean(identity**2)))
print('coarse path energy vs same Ito RMS',np.sqrt(np.mean(identities_coarse**2)))
print('Ito mean',qito_all.mean(),'variance',qito_all.var(),'exact variance',2*(3*pi*pi/32-.5))
assert np.sqrt(np.mean(identity**2))<.035
assert abs(qito_all.var()-2*(3*pi*pi/32-.5))<.2
for S,m,de,er in zip(Svals,ms,disc,errors):
    de=np.array(de); er=np.array(er)
    print('S',S,'bins',m,'a',S**(-2/17),'ideal mean abs',np.mean(abs(de)),'noisy mean abs',np.mean(abs(er)),'noisy RMS',np.sqrt(np.mean(er**2)),'scaled MAE',np.mean(abs(er))*S**(4/17))
# Loose diagnostics only; rate proof is analytical, not estimated from these five values.
assert np.mean(np.abs(errors[-1]))<np.mean(np.abs(errors[0]))
assert np.mean(np.abs(disc[-1]))<np.mean(np.abs(disc[0]))
print('PASS: path identity, second-chaos variance, finite-reference estimator diagnostics')
