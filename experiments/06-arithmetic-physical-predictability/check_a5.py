"""A5 regression: exact finite-dimensional matrices, floating-point diagnostics only."""
import itertools, hashlib, sys, datetime
import numpy as np
from scipy.linalg import eigh, expm
rng=np.random.default_rng(20261208)
counts=dict(endpoint=0, hf=0, path_asymptotic=0, row_bound=0, truncation=0, local_witness=0)
for m in range(2,8):
    for _ in range(8):
        a=rng.uniform(4,5,m); h=rng.uniform(1,3,m); J=rng.uniform(1,1.25)
        for y in itertools.product((0,1),repeat=m):
            x=a+h*np.array(y); T=np.diag(x)+J*(np.eye(m,k=1)+np.eye(m,k=-1))
            w,v=eigh(T); assert min(abs(v[0,:]))>0
            counts['endpoint']+=1
            t=rng.uniform(.01,3); U=(v*np.exp(-2j*np.pi*t*w))@v.T
            rho=np.linalg.norm(U[0]-np.eye(m)[0]); phase=np.max(abs(np.sin(np.pi*t*w)))
            assert rho<=2*phase+1e-12
            assert rho>=2*max(abs(v[0,:]*np.sin(np.pi*t*w)))-1e-12
            counts['row_bound']+=1
            l=int(rng.integers(1,m)); R=expm(-2j*np.pi*t*T[:l,:l])[0]
            padded=np.pad(R,(0,m-l)); norm=np.linalg.norm(U[0]-padded)
            # Dyson tail bound, including same onsite diagonal on disconnected tail
            z=4*np.pi*J*t
            import math
            tail_bound=2*np.exp(z)*z**l/math.factorial(l)
            assert norm<=min(2,tail_bound)+1e-11
            counts['truncation']+=1
        # largest eigenvector remote-end perturbation, well-separated diagonal; normalized amplitude
        x=np.r_[8.,rng.uniform(1,3,m-1)]; j=.002
        w,v=eigh(np.diag(x)+j*(np.eye(m,k=1)+np.eye(m,k=-1)))
        pred=j**(m-1)/np.prod(x[0]-x[1:]); actual=abs(v[-1,-1])
        # scipy eigh may lose tiny remote amplitudes: compute by backward recurrence using top eigenvalue
        r=1.; nxt=0.
        for i in range(m-1,0,-1):
            prev=(w[-1]-x[i])*r/j-nxt; nxt,r=r,prev
        amp=1./r
        assert abs(amp/pred-1)<1e-5
        counts['path_asymptotic']+=1
        # Hellmann-Feynman check at ordinary non-small coupling
        J=1.1; T=np.diag(x)+J*(np.eye(m,k=1)+np.eye(m,k=-1)); w,v=eigh(T)
        e=np.zeros(m); e[-1]=1e-3
        fd=(eigh(T+np.diag(e),eigvals_only=True)[-1]-eigh(T-np.diag(e),eigvals_only=True)[-1])/.002
        assert abs(fd-v[-1,-1]**2)<2e-8
        counts['hf']+=1
# Explicit vacuum+one-excitation superposition trace-distance lower witness
for m in range(2,7):
    x=rng.uniform(4,8,m); J=1.1; T=np.diag(x)+J*(np.eye(m,k=1)+np.eye(m,k=-1)); w,v=eigh(T)
    t=.37
    for j in range(m):
        u=v[:,j]; z=np.exp(-2j*np.pi*t*w[j]); c=u[0]
        r0=np.array([[1-c*c/2,c/2],[c/2,c*c/2]],complex)
        rt=np.array([[1-c*c/2,c*np.conj(z)/2],[c*z/2,c*c/2]],complex)
        d=np.sum(abs(np.linalg.eigvalsh(rt-r0)))/2
        assert abs(d-abs(c*np.sin(np.pi*t*w[j])))<1e-12
        counts['local_witness']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0], 'NumPy',np.__version__, 'SciPy',__import__('scipy').__version__)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
