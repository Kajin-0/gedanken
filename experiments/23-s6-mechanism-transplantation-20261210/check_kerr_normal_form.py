"""Finite-matrix diagnostics for H; no infinite norm/topology certification.

Existing NumPy only. Upper-cutoff artifacts are excluded from the displayed
bulk columns, but no rigorous finite-size error bound is asserted.
"""
import hashlib
import json
from pathlib import Path
import numpy as np


def skew_exp(K):
    vals, vec = np.linalg.eigh(1j*K)
    return (vec*np.exp(-1j*vals))@vec.conjugate().T


def j1(x):
    term, ans = x/2, x/2
    for k in range(1, 40):
        term *= -(x*x/4)/(k*(k+1))
        ans += term
    return ans


g, time = .5, np.pi/4
target = j1(g/np.sqrt(2))
rows = []
for size in (256, 512):
    m = np.arange(size, dtype=float)
    shift = np.diag(np.ones(size-1), -1).astype(complex)
    C = shift+shift.conjugate().T
    W = skew_exp((g/4)*(shift-shift.conjugate().T))
    for parity in (0, 1):
        n = 2*m+parity
        diagonal = n*n+n
        weight = np.sqrt((n+1)*(n+2))
        hopping = shift@np.diag(weight)
        H = np.diag(diagonal)+g*(hopping+hopping.conjugate().T)
        delta = 8*2*m+4*2**2+(4*parity+2)*2
        shift2 = shift@shift
        Z = shift2@np.diag(1/delta)
        K = -(g*g/4)*(Z-Z.conjugate().T)
        # The exact bounded commutator, away from the artificial upper edge.
        dmat = np.diag(diagonal)
        B = -(g*g/4)*(shift2+shift2.conjugate().T)
        comm = dmat@K-K@dmat
        comm_error = float(np.max(abs(comm-B)))
        assert comm_error < 2e-12
        V = skew_exp(K)
        residual = V@W@H@W.conjugate().T@V.conjugate().T-dmat+g*g/2*np.eye(size)
        vals, vec = np.linalg.eigh(H)
        U = (vec*np.exp(-1j*time*vals))@vec.conjugate().T
        free = np.diag(np.exp(-1j*time*diagonal))
        echo = U@free.conjugate().T
        reference = np.exp(1j*time*g*g/2)*W.conjugate().T@free@W@free.conjugate().T
        zeta = 1j if parity == 0 else -1j
        aa = (g/4)*(zeta-1)
        predicted = np.exp(1j*time*g*g/2)*aa/abs(aa)*target
        bulk = []
        for lower in (8, 16, 32, 64):
            upper = min(2*lower, size//2)
            if upper <= lower:
                continue
            nf = float(np.linalg.norm(residual[:, lower:upper], ord=2))
            err = float(np.linalg.norm((echo-reference)[:, lower:upper], ord=2))
            actual = complex(echo[lower+1, lower])
            bulk.append({'parity_fock_lower':lower,'parity_fock_upper':upper,
                         'normal_form_residual_bulk_norm':nf,
                         'echo_reference_bulk_norm_error':err,
                         'phase_shift_coefficient':actual,
                         'phase_shift_coefficient_error':float(abs(actual-predicted))})
        assert bulk[-1]['phase_shift_coefficient_error'] < .004
        rows.append({'size':size,'parity':parity,'commutator_error':comm_error,
                     'predicted_first_harmonic':complex(predicted),'bulk':bulk})
out={'status':'PASS exact finite commutator and stated bulk diagnostics',
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'numpy':np.__version__,'g':g,'time_in_inverse_Kerr_units':float(time),
     'infinite_theorem_candidate_norm_gap':float(target),
     'lower_bound_series':float(g/(2*np.sqrt(2))*(1-g*g/16)),
     'rows':rows,'scope':'Finite truncated Jacobi matrices; bulk exclusions reduce artifacts but do not certify convergence, compactness, domains, remote novelty or a router.'}
print(json.dumps(out,indent=2,default=lambda x:{'real':x.real,'imag':x.imag}))
