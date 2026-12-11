#!/usr/bin/env python3
"""Deterministic diagnostics/counterchecks, not proofs of infinite limits.
Requires only existing NumPy. Natural units; qubit gap=1 in phase checks.
Writes a hash-bound JSON receipt to stdout and changes no repository file.
"""
import hashlib, json, math, pathlib, platform
import numpy as np


def herm_norm(a):
    return float(np.max(np.abs(np.linalg.eigvalsh((a+a.conj().T)/2))))


def max_cap(a, b, energy):
    """Exact max a+b.r on |r|<=1,r_z>=1-2 energy (ground sigma_z=+1)."""
    z = max(-1., 1.-2.*energy)
    length = float(np.linalg.norm(b))
    if length < 1e-14:
        return float(a)
    if b[2]/length >= z:
        return float(a+length)
    return float(a+b[2]*z+np.linalg.norm(b[:2])*math.sqrt(max(0.,1-z*z)))


def phase_checks():
    sig = [np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
    rows=[]; cases=0; worst=0.; high_worst=0.
    for theta in [.03,.2,.6,1.1,1.55]:
        for nz in [-1.,-.8,-.2,0.,.2,.8,1.]:
            n=np.array([math.sqrt(max(0.,1-nz*nz)),0.,nz])
            w=math.cos(theta)*np.eye(2)+1j*math.sin(theta)*sum(n[i]*sig[i] for i in range(3))
            for energy in [.001,.02,.1,.3,.6,1.]:
                z=max(-1.,1-2*energy)
                k=0. if z<=0 else max(0.,abs(nz)*z-math.sqrt(1-nz*nz)*math.sqrt(1-z*z))
                eps=2*abs(math.sin(theta))*math.sqrt(max(0.,1-k*k))
                if eps>math.sqrt(2)+1e-12:
                    continue
                phase=np.angle(w[0,0])
                aop=(w-np.exp(1j*phase)*np.eye(2)).conj().T@(w-np.exp(1j*phase)*np.eye(2))
                a=float(np.trace(aop).real/2)
                b=np.array([float(np.trace(aop@s).real/2) for s in sig])
                violation=max_cap(a,b,energy)-eps*eps
                worst=max(worst,violation); assert violation<2e-12
                for factor in [1.,2.,10.,100.]:
                    v=max_cap(a,b,factor*energy)-eps*eps*factor
                    high_worst=max(high_worst,v); assert v<2e-11
                cases+=1
    # A high-level pi phase produces coherent sqrt(E/Lambda) error, not E/Lambda.
    for p in [1e-6,1e-4,.01,.1]:
        rows.append({'p':p,'exact_full_EC_error':4*math.sqrt(p*(1-p)),
                     'phase_aligned_operator_norm':2*math.sqrt(p)})
    return {'cases':cases,'max_phase_lemma_violation':worst,
            'max_high_energy_violation':high_worst,'coherent_counterexamples':rows}


def zeta_em(s,n=10000):
    # Euler--Maclaurin floating diagnostic, not an interval certificate.
    value=math.fsum(k**(-s) for k in range(1,n))
    value+=n**(1-s)/(s-1)+.5*n**(-s)+s/12*n**(-s-1)
    value-=s*(s+1)*(s+2)/720*n**(-s-3)
    return value


def tower_checks():
    rows=[]; upper_checks=0
    for r in [1,2]:
        for d in [2,3]:
            cutoff=3000
            dp=[0]*(cutoff+1); dp[0]=1
            weights=[k**r for k in range(1,cutoff+1) if k**r<=cutoff]
            for weight in weights:
                # Exact bounded-digit generating polynomial multiplication.
                old=dp; dp=[0]*(cutoff+1)
                for offset in range(0,d*weight,weight):
                    for e in range(offset,cutoff+1):
                        dp[e]+=old[e-offset]
            cumulative=[]; n=0
            for count in dp:
                n+=count; cumulative.append(n)
            a=math.gamma(1+1/r)*zeta_em(1+1/r)*(1-d**(-1/r))
            b=(r+1)*(a/r)**(r/(r+1))
            for energy in [100,500,1000,3000]:
                beta=(a/(r*energy))**(r/(r+1))
                logz=math.fsum(math.log(math.fsum(math.exp(-beta*digit*w) for digit in range(d))) for w in weights)
                logn=math.log(cumulative[energy])
                assert logn<=beta*energy+logz+1e-10
                upper_checks+=1
                rows.append({'r':r,'d':d,'energy':energy,'exact_count':str(cumulative[energy]),
                             'logN_over_Edelta':logn/energy**(1/(r+1)),
                             'asymptotic_constant_diagnostic':b,
                             'Chernoff_slack':beta*energy+logz-logn})
    return {'exact_generating_polynomial_cases':4,'Chernoff_inequalities':upper_checks,'rows':rows}


def rank_checks():
    rows=[]
    for n in [10,100,1000,1000000,10**12]:
        row={'rank':n}
        for name,fn in [('oscillator',lambda k:k-1),('Weyl_p2',lambda k:math.sqrt(k-1)),
                        ('stretched_delta_half',lambda k:math.log(k)**2),
                        ('intermediate_slow_rank',lambda k:math.expm1(math.sqrt(math.log(k))))]:
            e=fn(n); f=fn(2*n)
            row[name]={'doubling_ratio':f/e,'absorption_gap':f-e}
        rows.append(row)
    return rows


def kron_all(items):
    a=np.array([[1.]],complex)
    for item in items: a=np.kron(a,item)
    return a


def current_checks():
    x=np.array([[0.,1.],[1.,0.]],complex); z=np.diag([1.,-1.]); num=(np.eye(2)-z)/2
    rows=[]
    for radius in [1,2,3,4]:
        length=2*radius; size=2**length
        def at(op,j): return kron_all([op if k==j else np.eye(2) for k in range(length)])
        xx=[at(x,j) for j in range(length)]; zz=[at(z,j) for j in range(length)]
        kk=sum(at(num,j) for j in range(length))
        hc=.37*(xx[radius-1]@xx[radius])
        h0=.21*sum(xx)+.13*sum(zz)
        for j in range(length-1):
            if j!=radius-1: h0=h0+.19*(zz[j]@zz[j+1])
        energies,vectors=np.linalg.eigh(h0)
        time=.7
        u=(vectors*np.exp(-1j*time*energies))@vectors.conj().T
        g=u.conj().T@hc@u
        current=1j*(h0@kk-kk@h0)
        ce=vectors.conj().T@current@vectors
        delta=energies[:,None]-energies[None,:]
        integral=np.empty_like(delta,dtype=complex)
        mask=np.abs(delta)>1e-12
        integral[mask]=-np.expm1(-1j*time*delta[mask])/(1j*delta[mask])
        integral[~mask]=time
        rhs=-(vectors@(ce*integral)@vectors.conj().T)
        residual=herm_norm(u@kk@u.conj().T-kk-rhs)
        assert residual<1e-11
        rows.append({'sites':length,'matrix_dimension':size,'current_identity_residual':residual,
                     'cut_generator_energy_commutator_norm':herm_norm(1j*(kk@g-g@kk))})
    return rows


if __name__=='__main__':
    result={'scope':'Finite deterministic algebra/diagnostics; not infinite-dimensional or independent validation.',
            'python':platform.python_version(),'numpy':np.__version__,
            'code_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
            'phase_alignment':phase_checks(),'tower_counting':tower_checks(),
            'rank_spectrum_diagnostics':rank_checks(),'bounded_current_identity':current_checks(),'status':'PASS'}
    print(json.dumps(result,indent=2,sort_keys=True))
