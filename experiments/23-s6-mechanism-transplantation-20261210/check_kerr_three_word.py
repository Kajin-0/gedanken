"""Hostile three-occurrence diagnostic outside G/I's proved word classes.

Finite squeeze-generator cutoffs, not exact invariant sectors. Agreement as the
cutoff grows is diagnostic, never a certified trace-limit or cutoff error bound.
Existing NumPy only; no physical or inference service.
"""
import hashlib
import json
from pathlib import Path
import numpy as np

rows=[]
for size in (512,1024,1536):
    n=np.arange(size,dtype=float)
    ladder=np.diag(np.sqrt(np.arange(1,size)),1)
    gen=.5j*(ladder@ladder-(ladder@ladder).T)
    vals,vec=np.linalg.eigh(gen)
    def squeeze(r):
        return (vec*np.exp(-1j*r*vals))@vec.conjugate().T
    g1=(np.exp(.19j*n)[:,None]*squeeze(.22))*np.exp(-.10j*n)[None,:]
    g2=np.exp(-.13j*n)[:,None]*squeeze(-.17)
    g3=squeeze(.28)*np.exp(.23j*n)[None,:]
    for label,theta in [('sqrt2',2*np.pi*(np.sqrt(2)-1)),
                         ('golden',np.pi*(np.sqrt(5)-1)),
                         ('irr_near_1_over_7',2*np.pi*(1/7+1e-8*np.sqrt(2)))]:
        f=np.exp(1j*theta*n*n)
        # K=F G1 F G2 F^-2. W=K G3 and cyclic counterpart=G3 K.
        intermediate=((f[:,None]*g1)*f[None,:])@(g2*f.conjugate()[None,:]**2)
        diagonal=np.einsum('ij,ji->i',intermediate,g3)
        cyclic_diagonal=np.einsum('ij,ji->i',g3,intermediate)
        for beta in (.16,.08,.04,.02):
            rho=-np.expm1(-beta)*np.exp(-beta*n)
            value=complex(rho@diagonal)
            cyclic=complex(rho@cyclic_diagonal)
            rows.append({'size':size,'beta':beta,'theta_label':label,
                         'pure_thermal_mass_omitted':float(np.exp(-beta*size)),
                         'three_word_trace':value,'gaussian_cyclic_trace':cyclic,
                         'cyclic_defect':float(abs(value-cyclic))})
out={'status':'completed exploratory diagnostics; no theorem pass inferred',
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'numpy':np.__version__,'word':'F G1 F G2 F^-2 G3',
     'gaussians':'G1=R_.19 S_.22 R_-.10; G2=R_-.13 S_-.17; G3=S_.28 R_.23',
     'rows':rows,'scope':'Finite cutoffs of the unbounded squeeze generator, with possible boundary errors. Small defects do not establish a full trace or positivity on a closed all-word/slice algebra. No universality in irrational theta.'}
print(json.dumps(out,indent=2,default=lambda x:{'real':x.real,'imag':x.imag}))
