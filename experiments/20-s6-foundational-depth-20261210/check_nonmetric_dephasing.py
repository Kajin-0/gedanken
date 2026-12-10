"""Exact CP certificate and conditional-bath commutator for D05.
Existing NumPy only. Full physical S+B Hamiltonian is not allocated.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,math
import numpy as np


def sym(m,w,k):
    a,b=F(1),F(m-2*w,m)
    for j in range(1,k):a,b=b,((m-2*w)*b-j*a)/(m-j)
    return b


def main():
    m=8;profiles=[]
    for w in range(m+1):
        a,b=sym(m,w,2),sym(m,w,6)
        minors=[1-a*a,1-b*b,1+2*a*a*b-2*a*a-b*b]
        assert min(minors)>=0
        profiles.append({'weight':w,'multiplicity':math.comb(m,w),'a':str(a),'b':str(b),'principal_minors':[str(v) for v in minors]})
    # Build compact conditional bath code isometries, with shared initial flag0.
    blocks=[];offset=0;vectors=[[] for _ in range(3)]
    for g in range(2**m):
        w=g.bit_count();a,b=float(sym(m,w,2)),float(sym(m,w,6))
        C=np.array([[1,a,b],[a,1,a],[b,a,1.]])
        e,V=np.linalg.eigh(C)
        use=e>1e-12
        B=np.sqrt(e[use])[:,None]*V[:,use].T
        # g0 all ones has a one-dimensional common vector; fix its phase.
        if g==0:B=np.ones((1,3))
        blocks.append((offset,B));offset+=B.shape[0]
    code=[np.zeros((offset,2**m)) for _ in range(3)]
    for g,(start,B) in enumerate(blocks):
        for j in range(3):code[j][start:start+B.shape[0],g]=B[:,j]
    orth=max(float(np.linalg.norm(W.T@W-np.eye(2**m),2)) for W in code)
    assert orth<1e-11
    permutation=np.arange(2**m)^1
    def apply(j,v):
        c=code[j].T@v
        return v+code[j]@(c[permutation]-c)
    initial=code[0][:,0]
    comm=apply(0,apply(1,initial))-apply(1,apply(0,initial))
    comm_norm2=float(comm@comm)
    assert abs(comm_norm2-2.25)<1e-11
    diagnosis=[]
    for t in [.001,.1,1.,3.]:
        r=math.exp(-t/2)
        avg=lambda field:sum(float(F(p[field]))*p['multiplicity']*((1+r)/2)**(m-p['weight'])*((1-r)/2)**p['weight'] for p in profiles)
        near,far=avg('a'),avg('b')
        assert abs(near-math.exp(-t))<1e-12 and abs(far-math.exp(-3*t))<1e-12
        diagnosis.append({'t':t,'near_error':near-math.exp(-t),'outer_error':far-math.exp(-3*t)})
    print(json.dumps({'status':'PASS exact finite Schur CP certificate and conditional quantum-bath diagnostic',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'numpy_version':np.__version__,'m':m,'rate_triangle_violation':{'outer':3,'sum_adjacent':2},
        'exact_CP_profiles':profiles,'finite_bath_dimension':offset,'conditional_code_orthogonality_error':orth,
        'conditional_commutator_norm_squared_on_initial_bath':comm_norm2,'analytic_value':'9/4',
        'channel_average_diagnostics':diagnosis,
        'limits':'No full process-tensor or experiment; positive direct integral and Cauchy averaging are analytic. Static commuting-energy exclusion is not an exclusion of time-dependent classical noise.'},indent=2))


if __name__=='__main__':main()
