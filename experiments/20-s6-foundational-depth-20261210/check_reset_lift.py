"""First deterministic falsifier of a finite replacement-by-pinching lift.
Only existing NumPy; synthetic exact rational targets, not experimental data.
"""
from pathlib import Path
import hashlib,json,math
import numpy as np


def lift(counts):
    d,K=len(counts),sum(counts)
    D=1+d*(K-1)
    next_bath=1
    columns=[]
    for j in range(d):
        labels=[j]+[l for l,n in enumerate(counts) for _ in range(n-(l==j))]
        assert len(labels)==K
        slots=[j*D]
        for l in labels[1:]:
            slots.append(l*D+next_bath);next_bath+=1
        for k in range(K):
            vec=np.zeros(d*D,dtype=complex)
            vec[slots]=np.exp(2j*math.pi*k*np.arange(K)/K)/math.sqrt(K)
            columns.append(vec)
    E=np.array(columns).T
    assert next_bath==D
    return E,D


def reduce(X,d,D):
    return np.trace(X.reshape(d,D,d,D),axis1=1,axis2=3)


def main():
    reports=[]
    for counts in [[1,3],[1,2],[2,3],[1,1,2],[1,2,3]]:
        d,K=len(counts),sum(counts);E,D=lift(counts)
        sigma=np.diag(np.array(counts)/K)
        orth=np.linalg.norm(E.conj().T@E-np.eye(d*K),2)
        margin=max(np.linalg.norm(reduce(np.outer(v,v.conj()),d,D)-sigma,2) for v in E.T)
        error=0.;channel_error=0.
        for a in range(d):
            for b in range(d):
                X=np.zeros((d*D,d*D),complex);X[a*D,b*D]=1
                coeff=np.diag(E.conj().T@X@E)
                pinched=(E*coeff[None,:])@E.conj().T
                target=sigma*(a==b)
                error=max(error,float(np.linalg.norm(reduce(pinched,d,D)-target,2)))
                for t in [0.,.1,1.,10.]:
                    actual=reduce(math.exp(-t)*X+(1-math.exp(-t))*pinched,d,D)
                    ideal=np.zeros((d,d),complex);ideal[a,b]=math.exp(-t)
                    ideal+=(1-math.exp(-t))*target
                    channel_error=max(channel_error,float(np.linalg.norm(actual-ideal,2)))
        assert max(orth,margin,error,channel_error)<1e-12
        reports.append({'counts':counts,'system_dimension':d,'finite_bath_dimension':D,
            'active_dimension':d*K,'orthogonality_error':float(orth),
            'same_marginal_error':float(margin),'replacement_on_all_matrix_units_error':error,
            'semigroup_on_all_matrix_units_error':channel_error})
    print(json.dumps({'status':'PASS finite lift algebra only, not full classification or independent validation',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'numpy_version':np.__version__,'reports':reports,
        'limits':'Cauchy Fourier identity, positive direct-integral self-adjointness and infinite mean energy require analytic proof. No stochastic sampling or experiment.'},indent=2))


if __name__=='__main__':main()
