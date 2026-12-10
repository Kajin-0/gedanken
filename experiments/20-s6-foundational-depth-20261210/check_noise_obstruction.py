"""Deterministic matrix checks for the local stable-dilation obstruction.
Universal Fourier/Choi theorem remains analytic, not established by this script.
Only existing NumPy. Synthetic generators, no experimental data.
"""
from pathlib import Path
import hashlib,json,math
import numpy as np


def choi(apply,d):
    J=np.zeros((d,d,d,d),complex)
    for j in range(d):
        for l in range(d):
            E=np.zeros((d,d),complex);E[j,l]=1
            J[:,j,:,l]=apply(E)
    return J.reshape(d*d,d*d)


def hermitian_basis(d):
    ans=[]
    for i in range(d):
        X=np.zeros((d,d),complex);X[i,i]=1;ans.append(X)
    for i in range(d):
        for j in range(i+1,d):
            X=np.zeros((d,d),complex);X[i,j]=X[j,i]=1/math.sqrt(2);ans.append(X)
            X=np.zeros((d,d),complex);X[i,j]=1j/math.sqrt(2);X[j,i]=-1j/math.sqrt(2);ans.append(X)
    return ans


def assess(name,jumps):
    d=jumps[0].shape[0];I=np.eye(d)
    jumps=[L-np.trace(L)*I/d for L in jumps]
    Q=sum(L.conj().T@L for L in jumps)
    basis=hermitian_basis(d)
    coords=lambda X:np.array([np.trace(B@X).real for B in basis])
    columns=[I]+[L+L.conj().T for L in jumps]+[1j*(L-L.conj().T) for L in jumps]
    M=np.column_stack([coords(X) for X in columns])
    fitted=M@np.linalg.lstsq(M,coords(Q),rcond=1e-12)[0]
    residue=coords(Q)-fitted
    X=sum(v*B for v,B in zip(residue,basis))
    norm=float(np.linalg.norm(X))
    G=-Q/2
    apply=lambda rho:sum(L@rho@L.conj().T for L in jumps)-.5*(Q@rho+rho@Q)
    J=choi(apply,d);v=I.ravel();g=G.ravel()
    derived=sum(np.outer(L.ravel(),L.ravel().conj()) for L in jumps)+np.outer(g,v.conj())+np.outer(v,g.conj())
    identity_error=float(np.linalg.norm(J-derived))
    null_error=max([abs(np.trace(X))]+[abs(np.trace(X@L)) for L in jumps])
    curvature_linear=float(np.vdot(X.ravel(),J@X.ravel()).real)
    assert identity_error<1e-11 and null_error<1e-10 and abs(curvature_linear)<1e-9
    return {'name':name,'Q_noise_span_residual_HS':norm,'witness':X.real.tolist(),
        'witness_Tr_XQ':float(np.trace(X@Q).real),'Tr_XG_real':float(np.trace(X@G).real),
        'choi_formula_error':identity_error,'noise_null_error':float(null_error),
        'witness_first_order_Choi_quadratic':curvature_linear}


def main():
    sm=np.array([[0,1],[0,0]],complex);sp=sm.T
    Z=np.diag([1.,-1.]);X=np.array([[0.,1.],[1.,0.]]);Y=np.array([[0.,-1j],[1j,0.]])
    cases=[assess('qutrit_single_Hermitian_3_eigenvalues',[np.diag([-1.,0.,1.])]),
        assess('biased_GAD_a3_b1',[math.sqrt(3)*sm,sp]),
        assess('balanced_GAD',[sm,sp]),
        assess('biased_GAD_plus_weak_Z_noise',[math.sqrt(3)*sm,sp,.001*Z]),
        assess('qubit_dephasing',[Z]),
        assess('unital_Pauli_three_rates',[math.sqrt(.1)*X,math.sqrt(.3)*Y,math.sqrt(.7)*Z])]
    sigma=np.diag([.25,.75]);jumps=[]
    for i in range(2):
        for j in range(2):
            L=np.zeros((2,2));L[i,j]=math.sqrt(sigma[i,i]);jumps.append(L)
    cases.append(assess('nonunital_faithful_reset',jumps))
    assert cases[0]['Q_noise_span_residual_HS']>.1 and cases[1]['Q_noise_span_residual_HS']>.1
    assert all(c['Q_noise_span_residual_HS']<1e-10 for c in cases[2:])
    small=[]
    for t in [.01,.001,.0001,.00001]:
        qutrit_quad=-8*math.expm1(-t/2)+2*math.expm1(-2*t)
        p=.75;q=.25;lam=math.exp(-t)
        A=p+q*lam;D=q+p*lam;off=math.sqrt(lam)
        Jblock=np.array([[A,off],[off,D]])
        idmass=1/float(np.ones(2)@np.linalg.solve(Jblock,np.ones(2)))
        formula=p*q*(1+math.sqrt(lam))**2
        assert abs(idmass-formula)<1e-5
        small.append({'t':t,'qutrit_X_J_X_over_t2':qutrit_quad/t**2,
            'GAD_X_J_X_over_t2':(-math.expm1(-t/2)/t)**2,
            'GAD_identity_CP_weight':idmass,'closed_identity_weight':formula})
    print(json.dumps({'status':'PASS scoped algebra and limiting diagnostics; not universal proof or independent audit',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'numpy_version':np.__version__,'cases':cases,'small_time_diagnostics':small,
        'exact_witnesses':{'qutrit_X':[1,-2,1],'qutrit_Tr_XQ':2,
            'biased_GAD_X':[1,-1],'biased_GAD_Tr_XQ_for_a3_b1':-2},
        'limits':'Finite matrix checks cannot establish the half-line Fourier lemma or rule out every microscopic model. Exact-law boundary obstruction, not a finite-noise certificate.'},indent=2))


if __name__=='__main__':main()
