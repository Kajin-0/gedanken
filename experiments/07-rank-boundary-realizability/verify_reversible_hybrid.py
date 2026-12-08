"""Finite checks of reversible hybrid sector rigidity and Gaussian spectral invariants.
Not an arbitrary-channel optimization, independent theorem, or novelty audit.
"""
from fractions import Fraction as F
from datetime import datetime, timezone
import platform
import numpy as np
from scipy.linalg import block_diag
rng=np.random.default_rng(20261208)
J=np.array([[0.,1.],[-1.,0.]])
# Exact equal SLD and RLD but different normalized commutator spectra.
w=[F(25,32),F(7,32)]; f=[F(1,4),F(3,4)]
assert sum(w)==1
assert sum(a/(1-b*b) for a,b in zip(w,f))==F(4,3)==1/(1-F(1,2)**2)
assert sum(a*b*b for a,b in zip(w,f))==F(11,64)!=F(1,4)
print('exact equal SLD/RLD pair: SLD 1, RLD 4/3, -second moments 1/4 and 11/64')
# Construct equivalent regular experiments with different inactive dimensions.
worst_moment=0.; worst_cp=0.; worst_map=0.
for _ in range(200):
    K0=block_diag(.2*J,.6*J,.8*J)
    T0=rng.normal(size=(6,3))
    K=block_diag(K0,.3*J); Kp=block_diag(K0,.4*J,.7*J)
    T=np.vstack([T0,np.zeros((2,3))]); Tp=np.vstack([T0,np.zeros((4,3))])
    Q=np.linalg.qr(rng.normal(size=K.shape))[0]; Qp=np.linalg.qr(rng.normal(size=Kp.shape))[0]
    K=Q@K@Q.T;Kp=Qp@Kp@Qp.T;T=Q@T;Tp=Qp@Tp
    B=Qp[:,:6]@Q[:,:6].T
    m=max(np.linalg.norm(B@T-Tp),np.linalg.norm(B.T@Tp-T))
    worst_map=max(worst_map,m);assert m<1e-12
    for A,L,R in [(B,K,Kp),(B.T,Kp,K)]:
        cp=np.eye(R.shape[0])+1j*R-A@(np.eye(L.shape[0])+1j*L)@A.T
        v=np.linalg.eigvalsh(cp)[0];worst_cp=min(worst_cp,v);assert v>=-1e-12
    U=T.copy();Up=Tp.copy()
    for n in range(20):
        d=np.max(abs(T.T@U-Tp.T@Up));worst_moment=max(worst_moment,d);assert d<1e-11
        U=K@U;Up=Kp@Up
print('equivalence constructions',200,'max moment difference',format(worst_moment,'.9g'),'max map residual',format(worst_map,'.9g'),'min CP eig',format(worst_cp,'.9g'))
# A pure output uses all of a given input coherent direction. Gram positivity
# forces every cross term from that direction to the regular output to vanish.
worst=0.
for _ in range(100):
    v=rng.normal(size=3)+1j*rng.normal(size=3);v/=np.linalg.norm(v)
    A=v.conj()[None,:];P=np.eye(3)-np.outer(v,v.conj())
    R=.2*P; C=(rng.normal(size=(2,3))+1j*rng.normal(size=(2,3)))@P*.03
    H=2*np.eye(2)+.5j*J
    G=np.block([[np.eye(1),np.zeros((1,2)),A],[np.zeros((2,1)),H,C],[A.conj().T,C.conj().T,np.eye(3)-R]])
    assert np.linalg.eigvalsh(G)[0]>=-1e-12
    null=np.r_[-1.,np.zeros(2),v];e=np.linalg.norm(G@null);worst=max(worst,e);assert e<1e-12
    Cbad=C.copy();Cbad[0]+=.01*v.conj()
    Gbad=G.copy();Gbad[1:3,3:]=Cbad;Gbad[3:,1:3]=Cbad.conj().T
    assert np.linalg.eigvalsh(Gbad)[0]<-1e-8
print('sector rigidity Gram checks',100,'max null residual',format(worst,'.9g'))
print('Python',platform.python_version(),'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat())
print('PASS')
