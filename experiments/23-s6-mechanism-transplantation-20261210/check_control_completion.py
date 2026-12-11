"""Finite checks for E's all-flag control identity and energy-closure warning.
Does not test K-theory, infinite-dimensional quotient, or an optical device.
"""
import hashlib
import json
from pathlib import Path
import numpy as np

rng=np.random.default_rng(23112026)
i2=np.eye(2,dtype=complex)
pauli=[i2,np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1,-1]).astype(complex)]
basis=[np.kron(a,b) for a in pauli for b in pauli]
q,_=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
p=q@np.diag([1,1,-1,-1])@q.conjugate().T
coeff=np.array([np.trace(b.conjugate().T@p)/4 for b in basis])
assert abs(coeff.imag).max()<1e-14
coeff=coeff.real
a=sum(c*b for c,b in zip(coeff,basis))
sx=np.kron(pauli[1],np.eye(4))
def xmat(a):return np.block([[np.zeros_like(a),a],[a.conjugate().T,np.zeros_like(a)]])
def exp_sa(a,t):
    e,v=np.linalg.eigh(a)
    return (v*np.exp(-1j*t*e))@v.conjugate().T
t=np.pi/2
exact=1j*sx@exp_sa(xmat(p),t)
target=np.kron(np.eye(2),p)
all_flag_identity_error=np.linalg.norm(exact-target,2)
assert all_flag_identity_error<1e-13
conjugation_error=0.
for c,b in zip(coeff,basis):
    if abs(c)<1e-15:continue
    d=np.block([[np.sign(c)*b,np.zeros((4,4))],[np.zeros((4,4)),np.eye(4)]])
    conjugation_error=max(conjugation_error,np.linalg.norm(d@sx@d.conjugate().T-xmat(c*b)/abs(c),2))
assert conjugation_error<1e-13
rows=[]
for steps in [4,16,64,256]:
    small=np.eye(8,dtype=complex)
    for c,b in zip(coeff,basis):small=exp_sa(xmat(c*b),t/steps)@small
    approx=1j*sx@np.linalg.matrix_power(small,steps)
    error=float(np.linalg.norm(approx-target,2))
    bound=float(2*t*t*np.sum(abs(coeff))**2/steps)
    assert error<bound
    rows.append({'steps':steps,'all_flag_operator_norm_error':error,'conservative_bound':bound})
assert rows[-1]['all_flag_operator_norm_error']<rows[0]['all_flag_operator_norm_error']/20

# Exact squeezed-vacuum overlap and N form, finite partial Neumann sums.
r,c=.5,.8
energy=[]
for cutoff in [5,10,20,40,80]:
    j=np.arange(cutoff+1,dtype=float)
    jj,ll=np.meshgrid(j,j,indexing='ij')
    cross=c**(jj+ll)
    norm2=np.sum(cross/np.sqrt(np.cosh((jj-ll)*r)))
    nform=np.sum(cross*np.sinh(jj*r)*np.sinh(ll*r)/np.cosh((jj-ll)*r)**1.5)
    lower=np.sum(c**(2*j)*np.sinh(j*r)**2)
    assert norm2<=1/(1-c)**2+1e-12
    assert nform>=lower-1e-10
    energy.append({'partial_cutoff':cutoff,'hilbert_norm_squared':float(norm2),
                   'number_energy_form':float(nform),'diagonal_lower_bound':float(lower)})
assert energy[-1]['diagonal_lower_bound']>1e12

# Flag arithmetic under a hypothetical finite basis threshold: no estimate of
# the genuine K-theoretic threshold is inferred from this integer check.
flag_checks=0
for threshold in [1,2,3,7,32,100]:
    for d in range(2,10):
        for sub in [r for r in range(2,d+1) if d%r==0]:
            k=1
            while d**k<threshold:k+=1
            g=d**k
            assert g>=threshold and g*sub>=threshold and g*(sub-1)%2==0
            flag_checks+=1
print(json.dumps({'status':'PASS','scope':'finite bounded-control and exact analytic overlap checks only',
    'seed':23112026,'numpy':np.__version__,
    'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'all_flag_identity_error':float(all_flag_identity_error),'conditional_conjugation_error':float(conjugation_error),
    'bounded_trotter_rows':rows,'squeezed_resolvent_rows':energy,
    'resolvent_parameters':{'r':r,'c':c,'c_exp_r':float(c*np.exp(r))},
    'conditional_flag_arithmetic_checks':flag_checks},indent=2))
