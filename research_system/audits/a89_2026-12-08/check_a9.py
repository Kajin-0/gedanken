"""A9 audit: exact finite leakage inequalities and independent continuous-kernel diagnostics.
Finite cases are corroboration, not proof of the integral theorem or GK constants.
"""
import sys
from fractions import Fraction as F
import numpy as np
from scipy.special import xlogy

rng = np.random.default_rng(20261208)
counts = dict(leakage_exact=0, schur=0, phase_sensitive=0, phase_corrected=0, conditional_KL=0)
max_schur_ratio = 0.0

def binary_kl(p, q):
    if p == q:
        return 0.
    if q == 0 or q == 1:
        return np.inf
    return float((xlogy(p,p/q)+xlogy(1-p,(1-p)/(1-q)))/np.log(2))

for _ in range(1000):
    n, l = rng.integers(2,9,size=2)
    a = rng.integers(0,13,size=(n,l)).tolist()
    if any(not sum(row) for row in a) or any(not sum(row[j] for row in a) for j in range(l)):
        continue
    ne = [sum(row) for row in a]
    nr = [sum(row[j] for row in a) for j in range(l)]
    total = sum(ne)
    j2 = sum(F(a[i][j]**2,ne[i]*nr[j]) for i in range(n) for j in range(l))
    ml = sum(max(F(a[i][j],ne[i]) for i in range(n)) for j in range(l))
    assert 1 <= j2 <= ml <= l
    counts['leakage_exact'] += 1

# Each timing schedule is piecewise constant on equally spaced cells.
# Fourier means over cells are integrated analytically, including the sinc factor.
# To ensure the good-set requirement throughout each cell, use the uniform
# derivative bound of the characteristic function; exclude uncertain cells.
for _ in range(500):
    n,l = map(int,rng.integers(2,9,size=2))
    joint = rng.dirichlet(np.full(n*l,0.45)).reshape(n,l)
    pe,pr = joint.sum(1),joint.sum(0)
    post = joint/pr[None,:]
    E = rng.uniform(1,3,n)
    T = 10**rng.uniform(-1,1.4)
    s = rng.uniform(-2,2)
    m = 2048
    dt=T/m
    t=s+(np.arange(m)+.5)*dt
    delta=E[:,None]-E[None,:]
    gram=np.sqrt(pe[:,None]*pe[None,:])*np.exp(2j*np.pi*(s+T/2)*delta)*np.sinc(T*delta)
    op2=float(np.linalg.eigvalsh(gram)[-1])
    B=min(1.,2*float(np.max(np.sinc(T*delta)**2@pe)))
    assert op2<=B+1e-12
    max_schur_ratio=max(max_schur_ratio,op2/B)
    counts['schur']+=1
    ph=np.exp(-2j*np.pi*t[:,None]*E[None,:])
    z=ph@post
    phase_int=ph.conj()*np.sinc(dt*E[None,:])
    A=float(rng.uniform(1.1,4.))
    k=rng.uniform(.75,1.25,size=(m,l));k/=k.mean(0)
    A=max(A,float(k.max()))
    eta=float(rng.uniform(.08,.48));a=1-2*eta
    lip=np.pi*dt*E.max()
    I=float(np.sum(xlogy(joint,joint/(pe[:,None]*pr[None,:])))/np.log(2))
    for corrected in (False,True):
        # A stronger condition than needed: rotate by phase at cell center,
        # then enforce a lower bound on real coherence for the whole cell.
        rot=np.exp(1j*np.angle(z)) if corrected else np.ones_like(z)
        mask=(np.real(z*np.conj(rot))-lip>=a)
        H=k*mask
        sr=H.mean(0); S=float(pr@sr)
        V=(phase_int.T@(H*rot))/m
        U=np.divide(abs(V)**2,sr[None,:],out=np.zeros_like(V.real),where=sr[None,:]>0)
        u=float(np.sum(joint*U));v=float(np.sum((pe[:,None]*pr[None,:])*U));b=min(1.,A*B)
        assert np.all(U<=sr[None,:]+1e-11)
        assert u+1e-11>=a*a*S and v<=b+1e-11
        assert I+1e-10>=binary_kl(u,v) or (u==0 and v==0)
        if a*a*S>b:
            assert I+1e-10>=binary_kl(a*a*S,b)
        # Refined conditional witness, preserve an activation bit with mean S.
        if S>1e-12:
            uc=min(1.,max(0.,u/S));vc=min(1.,max(0.,v/S))
            assert I+1e-10>=S*binary_kl(uc,vc)
            counts['conditional_KL']+=1
        counts['phase_corrected' if corrected else 'phase_sensitive']+=1
print('Python',sys.version.split()[0], 'NumPy',np.__version__)
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
print('max exact rectangular Gram norm / taper Schur bound',max_schur_ratio)
