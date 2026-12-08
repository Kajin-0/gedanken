"""Finite-dimensional code loss and decoder diagnostics; not optimal-control proof."""
import datetime, hashlib, sys
import numpy as np
import scipy
from scipy.linalg import eigh
rng=np.random.default_rng(20261208)
counts=dict(loss_channel=0,decoder_comparison=0,code_projection=0)
def sqrtpsd(A):
    e,V=eigh(A);return (V*np.sqrt(np.maximum(e,0)))@V.conj().T
def fidelity(K):
    m=K[0].shape[1];return sum(abs(np.trace(k))**2 for k in K)/(m*m)
for d in range(1,7):
    m=d+1
    for _ in range(20):
        V=np.linalg.qr(rng.normal(size=(2*d+3,d))+1j*rng.normal(size=(2*d+3,d)))[0]
        B=V[:d+1,:];C=V[d+1:,:];Q=B.conj().T@B;S=sqrtpsd(Q);L=sqrtpsd(np.eye(d)-Q)
        assert np.linalg.norm(Q+C.conj().T@C-np.eye(d))<1e-12;counts['code_projection']+=1
        # Matrix loss channel, output vacuum or transmitted excitation.
        K0=np.zeros((m,m),complex);K0[0,0]=1;K0[1:,1:]=S;K=[K0]
        for row in L:
            x=np.zeros((m,m),complex);x[0,1:]=row;K.append(x)
        assert np.linalg.norm(sum(x.conj().T@x for x in K)-np.eye(m))<1e-11
        target=(1+np.trace(S).real)**2/m**2
        assert abs(fidelity(K)-target)<1e-12
        # Compare full isometry then polar decoding with loss formula on random reference input.
        P=B@np.linalg.inv(S);psi=rng.normal(size=(m,2))+1j*rng.normal(size=(m,2));psi/=np.linalg.norm(psi)
        out=np.vstack([psi[:1],P.conj().T@B@psi[1:]])
        residual=C@psi[1:];rho=np.outer(out.ravel(),out.ravel().conj())+np.kron(np.diag([1]+[0]*d),residual.T@residual.conj())
        via=sum(np.outer((k@psi).ravel(),(k@psi).ravel().conj()) for k in K)
        assert np.linalg.norm(rho-via)<1e-10;counts['loss_channel']+=1
        for _ in range(10):
            Z=np.linalg.qr(rng.normal(size=(m*3,m))+1j*rng.normal(size=(m*3,m)))[0]
            D=Z.reshape(3,m,m)
            assert fidelity([a@b for a in D for b in K])<=target+1e-12;counts['decoder_comparison']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
