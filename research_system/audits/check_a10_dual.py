"""Finite diagnostics of explicit primal/dual decoder witnesses; not universal proof."""
import numpy as np

rng = np.random.default_rng(20261208)
checks = 0
worst = dict(primal_min=0., dual_min=0., gap=0., unital=0.)

def run(d, ell, rank, mode):
    global checks
    h = d*ell
    rho = np.zeros((d,d), complex)
    D = rho.copy()
    C = np.zeros((h,h), complex)
    X = np.zeros((h,d), complex)
    weights = rng.dirichlet(np.ones(5))
    for p in weights:
        z = rng.normal(size=(rank,rank))+1j*rng.normal(size=(rank,rank))
        sigma = np.zeros_like(rho)
        sigma[:rank,:rank] = z@z.conj().T/np.trace(z@z.conj().T)
        v = rng.normal(size=ell)+1j*rng.normal(size=ell)
        v *= (0 if mode==0 else (1 if mode==1 else rng.random()))/np.linalg.norm(v)
        rho += p*sigma
        D += p*(1-np.vdot(v,v).real)*sigma
        C += p*np.kron(np.outer(v,v.conj()),sigma)
        X += p*np.kron(v[:,None],sigma)
    U,s,Vh = np.linalg.svd(X,full_matrices=False)
    W = U@Vh
    absX = (Vh.conj().T*s)@Vh
    absXt = (U*s)@U.conj().T
    Z = lambda m,n: np.zeros((m,n),complex)
    A = np.block([[np.eye(d),Z(d,h)],[Z(h,d),Z(h,h)]])
    B = np.block([[Z(d,d),W.conj().T],[Z(h,d),Z(h,h)]])
    I = np.eye(d+h)
    J = np.block([[A,B],[B.conj().T,I-A]])
    H00 = np.block([[rho,Z(d,h)],[Z(h,d),Z(h,h)]])
    H11 = np.block([[D,Z(d,h)],[Z(h,d),C]])
    H10 = np.block([[Z(d,d),Z(d,h)],[X,Z(h,h)]])
    H = np.block([[H00,H10.conj().T],[H10,H11]])
    Y = np.block([[rho+absX,Z(d,h)],[Z(h,d),C+absXt]])
    S = np.kron(np.eye(2),Y)-H
    pmin = np.linalg.eigvalsh(J).min()
    dmin = np.linalg.eigvalsh(S).min()
    objective = np.trace(J@H).real
    gap = abs(np.trace(Y).real-objective)
    unital = np.linalg.norm(J[:d+h,:d+h]+J[d+h:,d+h:]-I)
    expected = 1+np.trace(C).real+2*s.sum()
    assert pmin >= -1e-10 and dmin >= -1e-10
    assert gap < 1e-10 and unital < 1e-10 and abs(objective-expected)<1e-10
    worst['primal_min']=min(worst['primal_min'],pmin)
    worst['dual_min']=min(worst['dual_min'],dmin)
    worst['gap']=max(worst['gap'],gap)
    worst['unital']=max(worst['unital'],unital)
    checks += 1

for d in range(1,5):
    for ell in range(1,5):
        for rank in range(1,d+1):
            for mode in range(3):
                for _ in range(10):
                    run(d,ell,rank,mode)
print(f'NumPy {np.__version__}; seed 20261208; cases {checks}; {worst}; PASS')
