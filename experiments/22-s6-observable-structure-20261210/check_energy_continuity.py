#!/usr/bin/env python3
"""Finite deterministic checks for the energy-continuity mechanism.
Existing NumPy only. Infinite traces, norm gaps and LR limits are proved in text.
"""
import hashlib,json,math,pathlib,platform
import numpy as np
rng=np.random.default_rng(20261211)


def opnorm(a):return float(np.linalg.svd(a,compute_uv=False)[0])
def trace_norm(a):return float(np.linalg.svd(a,compute_uv=False).sum())
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q@np.diag(np.diag(r)/np.abs(np.diag(r)))


def thermal_commutators():
    worst=0.;cases=0;minimum=math.inf
    for n in [3,6,12]:
        for kind in ['osc','logsquare','sparse']:
            energies=np.arange(n,dtype=float)
            if kind=='logsquare':energies=np.log1p(energies)**2
            if kind=='sparse':energies=np.expm1(energies/3)
            k=np.diag(energies)
            for beta in [.01,.1,1.,4.]:
                a=haar(n);p=np.exp(-beta*energies);p/=p.sum();rho=np.diag(p)
                left=trace_norm(rho@a-a@rho);right=beta*opnorm(k@a-a@k)
                worst=max(worst,left-right);minimum=min(minimum,right-left)
                assert left<=right+1e-11;cases+=1
    return {'cases':cases,'max_violation':worst,'minimum_slack':minimum}


def polar_checks():
    rows=[]
    for n in [3,5,9]:
        for _ in range(8):
            kin=np.diag(np.arange(n,dtype=float)**2)
            q=haar(n);kout=q@np.diag(np.arange(n,dtype=float)**1.5)@q.conj().T
            t=np.eye(n)+.1*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/math.sqrt(n)
            a=t.conj().T@t;ev,vec=np.linalg.eigh(a);small=float(ev[0])
            inv=(vec*ev**-.5)@vec.conj().T;u=t@inv
            b=kout@t-t@kin
            identity=opnorm(kin@a-a@kin-(t.conj().T@b-b.conj().T@t))
            bound=opnorm(b)/math.sqrt(small)+opnorm(t)**2*opnorm(b)/small**1.5
            actual=opnorm(kout@u-u@kin)
            assert identity<1e-10 and actual<=bound+1e-10
            rows.append({'dimension':n,'intertwiner_identity_residual':identity,
                         'actual_polar_commutator':actual,'analytic_upper_bound':bound})
    return rows


def slice_checks():
    left=4;right=7
    ea=np.array([0.,1.,3.,8.]);eb=np.arange(right,dtype=float)**2
    k=np.kron(np.diag(ea),np.eye(right))+np.kron(np.eye(left),np.diag(eb))
    v=haar(left*right);comm=k@v-v@k;worst=0.
    for u in range(left):
        for w in range(left):
            t=v.reshape(left,right,left,right)[u,:,w,:]
            sliced=comm.reshape(left,right,left,right)[u,:,w,:]
            residual=opnorm(np.diag(eb)@t-t@np.diag(eb)-sliced+(ea[u]-ea[w])*t)
            worst=max(worst,residual);assert residual<1e-11
    return {'matrix_elements':left**2,'max_energy_slice_identity_residual':worst}


def orbit_witnesses():
    rows=[]
    for m in [2,4,8,16,32,64,128,256,512,1024,4096]:
        # Matched rank N=2^m, source N/2, log-square spectrum.
        delta=(2*m-1)*math.log(2)**2
        time=math.pi/delta
        difference=abs(np.exp(1j*time*delta)-1)
        assert abs(difference-2)<1e-13
        rows.append({'rank_log2':m,'transition_energy':delta,'time':time,
                     'exact_analytic_norm_witness':2,'floating_witness':float(difference)})
    return rows


if __name__=='__main__':
    print(json.dumps({'status':'PASS','code_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
                      'python':platform.python_version(),'numpy':np.__version__,
                      'thermal_commutator':thermal_commutators(),'polar':polar_checks(),
                      'slice':slice_checks(),'orbit_discontinuity':orbit_witnesses(),
                      'scope':'Finite algebra checks; not independent validation of infinite-dimensional or finite-time theorems.'},indent=2,sort_keys=True))
