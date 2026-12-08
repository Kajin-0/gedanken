"""Finite-dimensional component tests for the shared-real hybrid conversion criterion.
Finite oscillator tests use their actual Gram matrix, not an assumed canonical CCR.
No optimization over channels or independent theorem proof.
"""
import numpy as np
import scipy
from scipy.linalg import block_diag
import platform
from datetime import datetime, timezone
rng=np.random.default_rng(20261208)

def qr(rows, cols):
    a=rng.normal(size=(rows,cols))+1j*rng.normal(size=(rows,cols))
    return np.linalg.qr(a,mode='reduced')[0]

def psqrt(a):
    d,u=np.linalg.eigh(a)
    return (u*np.sqrt(np.maximum(d,0)))@u.conj().T

# Arbitrary finite isometries mapping vacuum/thermal support to mark vacuum.
# Q is an arbitrary pair of bounded self-adjoint output observables.
# Check thermal modular regression and simultaneous projected Gram inequality.
worst_mod=0.; worst_psd=0.; worst_orth=0.; worst_remainder=0.; worst_score=0.
for _ in range(100):
    d=8; k=2; b=5; e=6; m=2; out=b*e*m; vac=b*e
    ratio=rng.uniform(.05,.85)
    prob=ratio**np.arange(d);prob/=prob.sum(); rt=np.sqrt(prob)
    a=np.diag(np.sqrt(np.arange(1,d)),1)
    qs=[(a+a.T)/np.sqrt(2),1j*(a.T-a)/np.sqrt(2)]
    Ht=np.array([[np.sum(prob*np.diag(q@p)) for p in qs] for q in qs])
    # Input vacuum support maps into mark vacuum; complete with arbitrary orthogonal columns.
    V0=np.zeros((out,d),complex);V0[:vac]=qr(vac,d)
    rest=rng.normal(size=(out,k*d))+1j*rng.normal(size=(out,k*d))
    rest-=V0@(V0.conj().T@rest)
    V=np.column_stack([V0,np.linalg.qr(rest,mode='reduced')[0]])
    chi=V0*rt[None,:]
    coh=np.stack([(V[:,(j+1)*d:(j+2)*d]*rt[None,:]).ravel() for j in range(k)],axis=1)
    B=coh.copy(); B[vac*d:]=0
    marks=coh.copy();marks[:vac*d]=0;R=marks.conj().T@marks
    U=np.stack([(V0@q*rt[None,:]).ravel() for q in qs],axis=1)
    W=[]
    for i in range(4):
        Q=rng.normal(size=(b,b))+1j*rng.normal(size=(b,b));Q=(Q+Q.conj().T)/2
        O=np.kron(np.eye(m),np.kron(Q,np.eye(e)))
        v=O@chi; v-=np.vdot(chi,v)*chi
        W.append(v.ravel())
    W=np.stack(W,axis=1); H=W.conj().T@W; C=W.conj().T@B; Ct=W.conj().T@U
    X=Ct.real@np.linalg.inv(Ht.real)
    err=np.max(abs(Ct-X@Ht));worst_mod=max(worst_mod,err);assert err<1e-12
    err=np.linalg.norm(B.conj().T@U);worst_orth=max(worst_orth,err);assert err<1e-12
    Gram=np.block([[H,C,X@Ht],[C.conj().T,np.eye(k)-R,np.zeros((k,2))],[Ht@X.T,np.zeros((2,k)),Ht]])
    eig=np.linalg.eigvalsh(Gram)[0];worst_psd=min(worst_psd,eig);assert eig>=-1e-11
    # Score identity for bounded compressed output observables B_eff,
    # actual finite displacement generator vs exact thermal SLD coefficient.
    Gs=[-1j*qs[1],1j*qs[0]]
    tau=np.diag(prob); nu=(1+ratio)/(2*(1-ratio))
    for Q,G in zip(qs,Gs):
        dr=G@tau-tau@G
        sld=(Q@tau+tau@Q)/(2*nu)
        diff=np.max(abs(dr-sld));worst_score=max(worst_score,diff);assert diff<1e-12
    Hres=H-C@np.linalg.pinv(np.eye(k)-R)@C.conj().T-X@Ht@X.T
    eig=np.linalg.eigvalsh(Hres)[0];worst_remainder=min(worst_remainder,eig);assert eig>=-1e-11
print('random finite Stinespring covariance diagnostics',100)
print('maximum thermal regression discrepancy',format(worst_mod,'.9g'))
print('maximum projected orthogonality discrepancy',format(worst_orth,'.9g'))
print('minimum augmented Gram eigenvalue',format(worst_psd,'.9g'))
print('minimum residual Gram eigenvalue',format(worst_remainder,'.9g'))
print('maximum thermal SLD commutator discrepancy',format(worst_score,'.9g'))
# Construct arbitrary Gaussian CP feasibility witnesses, test augmented LMI
J=np.array([[0.,1.],[-1.,0.]])
Hvac=(np.eye(2)+1j*J)/2
Hv=block_diag(Hvac,Hvac); Ht=block_diag(.8*np.eye(2)+.5j*J,1.4*np.eye(2)+.5j*J)
worst=0.; emin=0.
for _ in range(500):
    M=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));R=M.conj().T@M;R*=rng.uniform(0,.99)/np.linalg.norm(R,2)
    S=psqrt(np.eye(2)-R);Xc=rng.normal(size=(4,4)); Xt=rng.normal(size=(4,4))
    D=(Xc[:,::2]-1j*Xc[:,1::2])/np.sqrt(2); C=D@S
    diff=np.max(abs(D@D.conj().T-Xc@Hv@Xc.T));worst=max(worst,diff);assert diff<1e-12
    Omega=block_diag(J,J)
    Q=Xc@Hv@Xc.T+Xt@Ht@Xt.T
    # Real isotropic target covariance large enough to be feasible.
    nu=np.linalg.norm(Q,2)+1; Hout=nu*np.eye(4)+.5j*Omega
    L=np.block([[Hout,C,Xt@Ht],[C.conj().T,np.eye(2)-R,np.zeros((2,4))],[Ht@Xt.T,np.zeros((4,2)),Ht]])
    val=np.linalg.eigvalsh(L)[0];emin=min(emin,val);assert val>=-1e-11
    Z=rng.normal(size=(2,3))+1j*rng.normal(size=(2,3));Y=rng.normal(size=(4,3)); SZ=S@Z
    coords=np.empty((4,3));coords[::2]=np.sqrt(2)*SZ.real;coords[1::2]=np.sqrt(2)*SZ.imag
    assert np.max(abs(2*(C@Z).real+Xt@Y-Xc@coords-Xt@Y))<1e-12
print('constructed covariance/mean LMI witnesses',500,'max identity error',format(worst,'.9g'),'min eigenvalue',format(emin,'.9g'))
# Sharp real-control single-mode gain, with arbitrary nonnegative nout.
for _ in range(200):
    eta=rng.uniform(0,.99);nu=rng.uniform(.5,5);t=np.sqrt(2*nu)
    X=np.diag([t,1/t]); Hout=nu*np.eye(2)+.5j*J
    assert np.linalg.eigvalsh(Hout-X@Hvac@X.T)[0]>=-1e-12
    # first diagonal is zero at optimum, increase t alone violates variance
    Xbad=X.copy();Xbad[0,0]*=1.001
    assert (Hout-Xbad@Hvac@Xbad.T)[0,0].real<0
print('sharp real-control gain constructions',200)
# Shared thermal + coherent real parameter, eta=1/2, nin=nout=1.
nu=np.array([.5,1.5]);f=np.array([np.sqrt(.5),1.]);outnu=1.5
alpha=outnu**.5*(f/nu)/np.sqrt(np.sum(f*f/nu))
beta=(alpha/nu)/np.sum(alpha*alpha/nu)
X=np.zeros((2,4)); X[0,::2]=alpha;X[1,1::2]=beta
Vin=np.diag(np.repeat(nu,2));Om=block_diag(J,J)
cp=outnu*np.eye(2)-X@Vin@X.T+.5j*(J-X@Om@X.T)
assert np.linalg.eigvalsh(cp)[0]>=-1e-12
assert abs((alpha@f)**2-2.5)<1e-12
print('shared real coherent-thermal example gain squared',format((alpha@f)**2,'.9g'),'CP min eigenvalue',format(np.linalg.eigvalsh(cp)[0],'.9g'))
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__,'UTC',datetime.now(timezone.utc).isoformat())
print('PASS')
