"""Deterministic finite-cutoff diagnostics; no cutoff-to-infinite proof claim.
Existing NumPy only. OPENBLAS_NUM_THREADS=1 recommended for reproducibility.
"""
import json
import math
import hashlib
from pathlib import Path
import numpy as np

results=[]
for dim in (256,512,1024):
    a=np.diag(np.sqrt(np.arange(1,dim)),1)
    gen=.5j*(a@a-(a@a).T)
    vals,vec=np.linalg.eigh(gen)
    n=np.arange(dim,dtype=float)
    squeeze=(vec*np.exp(-.35j*vals))@vec.conjugate().T
    probs=abs(squeeze)**2
    shift2=np.diag(np.ones(dim-2),-2)
    diag_conjugated=np.einsum('ij,ij->i',squeeze[:,2:],squeeze[:,:-2].conjugate())
    # S T S* diagonal = sum_j S_(n,j+2) conjugate(S_(n,j)).
    phases=[('sqrt2',2*np.pi*(np.sqrt(2)-1)),
            ('golden',2*np.pi*((np.sqrt(5)-1)/2)),
            ('irrational_near_1_over_7',2*np.pi*(1/7+1e-8*np.sqrt(2)))]
    for beta in (.12,.08,.05,.03,.02):
        rho=-np.expm1(-beta)*np.exp(-beta*n)
        row={'cutoff':dim,'beta':beta,'thermal_mass_omitted':float(np.exp(-beta*dim)),
             'phase_shift_squeezed_trace':complex(rho@diag_conjugated),
             'phase_shift_trace_target':float(np.tanh(.35)),'kerr':[]}
        for label,theta in phases:
            f=np.exp(1j*theta*n*n)
            # Trace rho S F S* F*, and its one-step cyclic permutation.
            w1=np.sum((rho*f.conjugate())[:,None]*probs*f[None,:])
            w2=np.sum((rho*f)[:,None]*probs.T*f.conjugate()[None,:])
            row['kerr'].append({'theta_label':label,'pure_kerr_trace':complex(rho@f),
                                'mixed_trace':complex(w1),'cyclic_trace':complex(w2),
                                'cyclic_defect':float(abs(w1-w2))})
        results.append(row)

ns=np.arange(100001,dtype=float)
lam=np.sqrt((ns+1)*(ns+2))
delta=.25/(ns+1.5+lam)  # stable identity, not subtraction at large n
weights=np.cos(np.pi*delta)
assert weights.min()>.96
assert 1-weights[-1]<1e-10
assert abs((ns[0]+1.5-lam[0])-delta[0])<1e-15
out={'status':'PASS finite diagnostics','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'numpy':np.__version__,'scope':'finite squeeze truncations; cutoff differences are diagnostics, not rigorous error bars',
     'jc_minimum_phase_shift_weight':float(weights.min()),'jc_weight_error_at_100000':float(1-weights[-1]),
     'squeeze_r':.35,'rows':results}
def encode(x):
    if isinstance(x,complex):return {'real':x.real,'imag':x.imag}
    raise TypeError(type(x))
print(json.dumps(out,indent=2,default=encode))
