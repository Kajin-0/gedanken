"""Exact invariant-shell exponentials + exhaustive finite wire identities.
Existing NumPy. No global Fock cutoff used: each M-shell is exactly invariant.
The infinite extension and physical scope are mathematical proof obligations.
"""
import hashlib
import itertools
import json
from pathlib import Path
import numpy as np


shells=[]
for radix in (2, 3, 5):
    for total in (0, 1, 2, 3, 7, 16, 31, 64, 127):
        m=np.arange(total, dtype=float)
        edge=np.sqrt((m+1)*(total-m))
        hopping=np.diag(edge,1)+np.diag(edge,-1)
        ham=2*np.pi*total*np.eye(total+1)+(np.pi/2)*(total*np.eye(total+1)-hopping)
        eig,vec=np.linalg.eigh(ham)
        unitary=(vec*np.exp(-1j*eig))@vec.conjugate().T
        reflected=np.eye(total+1)[:,::-1]
        err=float(np.linalg.norm(unitary-reflected,ord=2))
        assert err<2e-11
        assert eig[0]>=2*np.pi*total-1e-10
        assert eig[-1]<=3*np.pi*total+1e-10
        # Independently rebuild every shell edge from the physical formula.
        physical=[]
        for encoded in range(total):
            n, digit=divmod(encoded,radix)
            nb=total-encoded
            coefficient=(np.sqrt(radix*n+digit+1) if digit<radix-1
                         else np.sqrt(radix)*np.sqrt(n+1))*np.sqrt(nb)
            physical.append(coefficient)
        edge_error=float(np.max(abs(np.array(physical)-edge))) if total else 0.
        assert edge_error<1e-12
        shells.append({'radix':radix,'M':total,'dimension':total+1,
                       'exact_shell_swap_error':err,'physical_edge_error':edge_error,
                       'lowest_eigenvalue':float(eig[0]),'highest_eigenvalue':float(eig[-1])})


def encoded_swap(data,aa,bb,rsite,lsite,radix):
    # No finite number cutoff: these integer updates are exact bijections.
    digit,n=bb[lsite]%radix,bb[lsite]//radix
    encoded=radix*aa[rsite]+data[rsite]
    data[rsite],aa[rsite],bb[lsite]=digit,n,encoded


def circuit(data,aa,bb,radix):
    data,aa,bb=list(data),list(aa),list(bb)
    sites=len(data)
    for j in range(sites):encoded_swap(data,aa,bb,j,j,radix)
    for j in range(sites):encoded_swap(data,aa,bb,(j+1)%sites,j,radix)
    for j in range(sites):aa[j],bb[j]=bb[j],aa[j]
    for j in range(sites):aa[j],bb[(j+1)%sites]=bb[(j+1)%sites],aa[j]
    return tuple(data),tuple(aa),tuple(bb)


wire=[]
for radix,sites,cut in ((2,3,3),(3,3,2),(2,4,2)):
    count=0
    for data in itertools.product(range(radix),repeat=sites):
        for aa in itertools.product(range(cut),repeat=sites):
            for bb in itertools.product(range(cut),repeat=sites):
                actual=circuit(data,aa,bb,radix)
                expected=(data[-1:]+data[:-1],aa,bb)
                assert actual==expected,(data,aa,bb,actual)
                count+=1
    wire.append({'radix':radix,'periodic_test_sites':sites,'input_number_values':list(range(cut)),
                 'exhaustive_basis_inputs':count,'all_data_shift_auxiliary_identity':True,
                 'intermediate_numbers_not_truncated':True})

# Broad deterministic energy check for the actual matched swap.
energy_count=0
for radix in (2,3,5):
    for d,n1,n2 in itertools.product(range(radix),range(40),range(40)):
        dp,n1p,n2p=n2%radix,n2//radix,radix*n1+d
        assert radix*n1+d+n2==radix*n1p+dp+n2p
        assert n1p+n2p<=radix*(n1+n2)+radix-1
        energy_count+=1
out={'status':'PASS exact-shell Hamiltonian phases, physical edges, exhaustive wire return and energy identities',
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'numpy':np.__version__,'shells':shells,'wire_tests':wire,
     'energy_basis_checks':energy_count,
     'scope':'Shells are exact invariant sectors, not compressed oscillator evolutions. Basis wire tests have no intermediate cutoff and no phases after verified local swap cancellation. No numerical microscopic implementation, novelty or infinite all-state theorem is claimed.'}
print(json.dumps(out,indent=2))
