"""Finite-horizon energy identity checks; no infinite spectral simulation."""
import hashlib, platform, datetime
import numpy as np
import scipy
rng=np.random.default_rng(20261208)
counts=dict(energy_identity=0, sector_bound=0, positive_contraction=0, feedback_action=0, echo_counterexample=0)
def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def vector(n):
    v=rng.normal(size=n)+1j*rng.normal(size=n)
    return v/np.linalg.norm(v)
for trial in range(300):
    n=int(rng.integers(3,17)); p=int(rng.integers(1,n)); N=int(rng.integers(1,65))
    E=unitary(n)[:,:p]; phases=rng.uniform(-2,2,n); v=vector(n); z=v.copy()
    D=np.zeros(n,complex); Q=0.; B=0.; A=0.; K=1.; t=0.
    for j in range(N):
        t+=rng.uniform(.1,2.); U=np.exp(-1j*t*phases); x=E.conj().T@(U*z)
        f=E.conj().T@(U*v); W=unitary(p); r=rng.uniform(0,.999,p)
        if trial>=150: r=r*np.exp(1j*rng.uniform(-np.pi,np.pi,p))
        R=(W*r)@W.conj().T; y=R@x; d=x-y; z-=U.conj()*(E@d); D+=U.conj()*(E@d)
        Q+=np.linalg.norm(x)**2-np.linalg.norm(y)**2
        B+=np.linalg.norm(d)**2; A+=np.linalg.norm(f)**2
        K=max(K,float(np.max(abs(1-r)**2/(1-abs(r)**2))))
    assert abs(Q-(2*np.vdot(D,v).real-np.linalg.norm(D)**2))<2e-11
    assert abs(Q+np.linalg.norm(z)**2-1)<2e-11
    counts['energy_identity']+=1
    assert B<=K*Q+2e-11 and Q<=4*K*A+2e-11
    counts['sector_bound']+=1
    if trial<150:
        assert B<=Q+2e-11 and Q<=4*A+2e-11
        counts['positive_contraction']+=1
for trial in range(200):
    n=int(rng.integers(3,14)); p=int(rng.integers(1,n)); k=int(rng.integers(1,5)); N=int(rng.integers(1,50))
    E=unitary(n)[:,:p]; phases=rng.uniform(-2,2,n); v=vector(n); z=v.copy(); mem=np.zeros(k,complex)
    D=np.zeros(n,complex); A=B=0.; t=0.
    for j in range(N):
        t+=rng.uniform(.1,2.); U=np.exp(-1j*t*phases); x=E.conj().T@(U*z); f=E.conj().T@(U*v)
        out=unitary(p+k)@np.concatenate([x,mem]); y=out[:p]; mem=out[p:]; d=x-y
        z-=U.conj()*(E@d); D+=U.conj()*(E@d); B+=np.linalg.norm(d)**2; A+=np.linalg.norm(f)**2
    Q=np.linalg.norm(mem)**2
    assert abs(Q+np.linalg.norm(z)**2-1)<2e-11
    assert abs(Q-(2*np.vdot(D,v).real-np.linalg.norm(D)**2))<2e-11
    assert Q<=2*np.sqrt(A*B)+2e-11
    counts['feedback_action']+=1
for N in [2,3,5,10,20,50,100,200,500,1000,2000,5000]:
    theta=np.pi/(2*N); U=np.array([[np.cos(theta),np.sin(theta)],[np.sin(theta),-np.cos(theta)]])
    v=np.array([0.,1.]); z=v.copy(); A=0.; B=0.
    for j in range(1,N+1):
        z=U@z; x=z[0]; A+=(np.sin(theta)**2 if j%2 else 0.)
        if j<N: B+=4*x*x; z[0]=-x
        else: B+=x*x; Q=x*x; z[0]=0.
    assert abs(Q-1)<2e-11 and Q<=2*np.sqrt(A*B)+2e-11
    assert abs(A-((N+1)//2)*np.sin(theta)**2)<2e-12
    counts['echo_counterexample']+=1
    if N in (10,100,1000,5000): print('echo',N,'free_signal_energy',A,'capture',Q,'action',B)
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__)
print('seed',20261208,counts,'total',sum(counts.values()),'PASS')
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
