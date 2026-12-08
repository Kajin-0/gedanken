"""Finite checks of A10 exact recovery, operator bound and echo; not a proof."""
import hashlib, datetime, sys
import numpy as np
import scipy
from scipy.linalg import eigh_tridiagonal, expm
rng=np.random.default_rng(20261208)
counts=dict(polar_decoder=0,random_decoder=0,operator_bound=0,weighted_operator=0,echo=0,echo_mismatch=0)
def fidelity(R,rho0,rho1,X,d):
    return .25*(sum((K@rho0@K.conj().T)[0,0].real+(K@rho1@K.conj().T)[1,1].real+2*(K[:,d:]@X@K[:,:d].conj().T)[1,0].real for K in R))
for _ in range(100):
    M=int(rng.integers(2,6)); ell=int(rng.integers(1,M+1)); d=int(rng.integers(1,4)); n1=ell*d; N=d+n1; ny=2**M
    a=rng.uniform(4,5,M); h=rng.uniform(1,3,M); J=rng.uniform(1,1.25,M-1); p=rng.dirichlet(np.ones(ny)); t=rng.uniform(.01,4); T=rng.uniform(.2,20); s=rng.uniform(0,30)
    rho=np.zeros((d,d),complex); D=rho.copy(); C=np.zeros((n1,n1),complex); X=np.zeros((n1,d),complex); energies=[]; weights=[]; vectors=[]; sigmas=[]
    for y in range(ny):
        bits=np.array([(y>>i)&1 for i in range(M)]); E,U=eigh_tridiagonal(a+h*bits,J)
        H=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); S=H@H.conj().T; S/=np.trace(S)
        v=U[:ell]@(U[0]*np.exp(-2j*np.pi*t*E)); qy=np.vdot(v,v).real
        sigmas.append(S); rho+=p[y]*S; D+=p[y]*(1-qy)*S; C+=p[y]*np.kron(np.outer(v,v.conj()),S); X+=p[y]*np.kron(v[:,None],S)
        for j in range(M):
            energies.append(E[j]); weights.append(p[y]*U[0,j]**2); vectors.append((p[y]*np.kron((U[:ell,j]*U[0,j])[:,None],S)).ravel())
    rho0=np.zeros((N,N),complex);rho0[:d,:d]=rho
    rho1=np.zeros_like(rho0);rho1[:d,:d]=D;rho1[d:,d:]=C
    u,sv,vh=np.linalg.svd(X,full_matrices=False); W=u@vh; V0=np.vstack([np.eye(d),np.zeros((n1,d))]); V1=np.vstack([W.conj().T,np.eye(n1)-W@W.conj().T]); assert np.linalg.norm(V1.conj().T@V1-np.eye(n1))<1e-10
    R=np.zeros((N,2,N),complex);R[:,0,:d]=V0;R[:,1,d:]=V1
    target=(1+np.trace(C).real+2*sv.sum())/4
    assert abs(fidelity(R,rho0,rho1,X,d)-target)<1e-11; counts['polar_decoder']+=1
    for _ in range(10):
        H=rng.normal(size=(2*N,N))+1j*rng.normal(size=(2*N,N)); V=np.linalg.qr(H)[0]; R=V.reshape(N,2,N)
        assert fidelity(R,rho0,rho1,X,d)<=target+1e-11;counts['random_decoder']+=1
    E=np.array(energies);w=np.array(weights);F=np.array(vectors);dif=E[:,None]-E[None,:]
    kernel=np.exp(-2j*np.pi*(s+T/2)*dif)*np.sinc(T*dif)
    integral=np.sum(kernel*(F@F.conj().T)).real
    B=min(1,2*np.max(np.sinc(T*dif)**2@w))
    assert -1e-10<=integral<=ell*B+1e-10;counts['operator_bound']+=1
    er,ur=np.linalg.eigh(rho); invsqrt=(ur*(1/np.sqrt(er)))@ur.conj().T
    Q2=sum(p[y]*np.linalg.norm(sigmas[y]@invsqrt)**2 for y in range(ny)); F2=(F.reshape(-1,n1,d)@invsqrt).reshape(len(E),-1)
    weighted=np.sum(kernel*(F2@F2.conj().T)).real
    assert 1-1e-10<=Q2<=d+1e-10 and weighted<=ell*B*Q2+1e-10 and sv.sum()**2<=np.linalg.norm(X@invsqrt)**2+1e-10;counts['weighted_operator']+=1
# Full spin echo: bath fixed sector, arbitrary active input, not restricted to one excitation.
Xpa=np.array([[0,1],[1,0]],complex); Z=np.diag([1.,-1.]); P=np.diag([0.,1.]); Splus=np.array([[0,0],[1,0]],complex); I=np.eye(2)
def kron(xs):
    out=np.array([[1.]])
    for x in xs:out=np.kron(out,x)
    return out
for M in range(2,6):
    for _ in range(15):
        x=rng.uniform(4,8,M); j=rng.uniform(1,1.25,M-1); K=np.zeros((2**M,2**M),complex)
        for i in range(M):K+=x[i]*kron([P if k==i else I for k in range(M)])
        for i in range(M-1):
            H=kron([Splus if k==i else Splus.T if k==i+1 else I for k in range(M)]);K+=j[i]*(H+H.conj().T)
        W=kron([Xpa if i%2==0 else Z@Xpa for i in range(M)]); t1=rng.uniform(0,4); t2=t1+rng.uniform(-.001,.001)
        assert np.linalg.norm(W.conj().T@K@W+K-x.sum()*np.eye(2**M))<1e-10
        U1=expm(-2j*np.pi*t1*K); U2=expm(-2j*np.pi*t2*K); E0=W.conj().T@U1@W@U1
        assert np.linalg.norm(E0-np.exp(-2j*np.pi*t1*x.sum())*np.eye(2**M))<1e-9;counts['echo']+=1
        E1=W.conj().T@U2@W@U1; expected=np.exp(-2j*np.pi*t2*x.sum())*expm(-2j*np.pi*(t1-t2)*K)
        assert np.linalg.norm(E1-expected)<1e-9;counts['echo_mismatch']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat());print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__);print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest());print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
