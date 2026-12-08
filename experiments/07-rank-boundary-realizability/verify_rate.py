from fractions import Fraction as F
import numpy as np
from scipy.linalg import block_diag
from scipy.optimize import linprog
import platform, scipy
from datetime import datetime, timezone
rng=np.random.default_rng(20261208)
J=np.array([[0.,1.],[-1.,0.]])
# Congruence rescaling of joint conversion Gram, with classical coordinates.
worst=0.; min_eig=0.
for _ in range(250):
    r=float(rng.uniform(.02,12)); Z=rng.normal(size=(2,3))+1j*rng.normal(size=(2,3))
    M=rng.normal(size=(4,3)); Kr=block_diag(1.3*np.eye(2)+.5j*J,np.diag([.7,2.]))
    B=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); R=B.conj().T@B; R*=.8/np.linalg.norm(R,2)
    C=.1*(rng.normal(size=(4,2))+1j*rng.normal(size=(4,2))); X=.1*rng.normal(size=(4,4))
    Ko=3*np.eye(4)+.5j*block_diag(J,np.zeros((2,2)))
    H=np.block([[Ko,C,X@Kr],[C.conj().T,np.eye(2)-R,np.zeros((2,4))],[Kr@X.T,np.zeros((4,2)),Kr]])
    P=block_diag(np.eye(4),np.sqrt(r)*np.eye(2),np.sqrt(r)*np.eye(4))
    C1=np.sqrt(r)*C; X1=np.sqrt(r)*X
    L=np.block([[Ko,C1,X1@Kr],[C1.conj().T,r*np.eye(2)-r*R,np.zeros((2,4))],[Kr@X1.T,np.zeros((4,2)),r*Kr]])
    err=np.max(abs(L-P@H@P));worst=max(worst,err);assert err<1e-12
    assert np.max(abs(X1@M+2*(C1@Z).real-(X@(np.sqrt(r)*M)+2*(C@(np.sqrt(r)*Z)).real)))<1e-12
    assert (np.linalg.eigvalsh(H)[0]>=-1e-12)==(np.linalg.eigvalsh(L)[0]>=-1e-12)
print('250 rate congruence and mean checks; max residual',format(worst,'.9g'))
# Scalar coherent+mark rate LP: retained pure output budget, two source mark contributions.
for _ in range(200):
    a,b,c,d=rng.uniform(.05,4,4)
    # variables (r, s, t), s=coherent intensity diverted, t=incoming mark intensity kept
    out=linprog([1,0,0],A_ub=[[-a,1,0],[-b,0,1]],b_ub=[-c,0],A_eq=[[0,1,1]],b_eq=[d],bounds=[(0,None)]*3,method='highs')
    assert out.success
    expected=max(c/a,(c+d)/(a+b))
    assert abs(out.fun-expected)<1e-10
print('200 scalar sample-rate LP checks PASS')
# Microscopic formula for regular score fingerprint, including equal eigenvalues.
maxerr=0.
for _ in range(100):
    p=np.array([.4,.25,.15,.1,.1]); n=len(p); d=3
    D=rng.normal(size=(d,n,n))+1j*rng.normal(size=(d,n,n));D=(D+D.conj().transpose(0,2,1))/2
    D-=np.trace(D,axis1=1,axis2=2)[:,None,None]*np.eye(n)[None,:,:]/n
    classical=np.array([D[:,i,i].real/np.sqrt(p[i]) for i in range(n)])
    T=[classical];Js=[np.zeros((n,n))]; expected=classical.T@classical
    for i in range(n):
        for j in range(i+1,n):
            z=D[:,j,i]; t=2/np.sqrt(p[i]+p[j])*np.stack([z.real,z.imag]);omega=(p[i]-p[j])/(p[i]+p[j])
            T.append(t);Js.append(omega*J);expected+=4/(p[i]+p[j])*np.real(np.outer(z.conj(),z))
    T=np.vstack(T);K=block_diag(*Js)
    for power in range(8):
        v=T.T@np.linalg.matrix_power(K,power)@T
        direct=classical.T@classical if power==0 else np.zeros((d,d))
        for i in range(n):
            for j in range(i+1,n):
                z=D[:,j,i];omega=(p[i]-p[j])/(p[i]+p[j]); gram=np.outer(z.conj(),z)
                direct+=4/(p[i]+p[j])*omega**power*((-1)**(power//2))*(gram.real if power%2==0 else gram.imag)
        err=np.max(abs(v-direct));maxerr=max(maxerr,err);assert err<1e-11
    assert np.max(abs(T.T@T-expected))<1e-11
print('800 microscopic spectral moment comparisons; max residual',format(maxerr,'.9g'))
# Exact scalar illustrative model.
a,b,c,d=map(F,[1,1,1,3]);assert max(c/a,(c+d)/(a+b))==2
print('exact example: equal reference SLD, minimum input/output ratio 2')
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__,'UTC',datetime.now(timezone.utc).isoformat())
print('PASS')
