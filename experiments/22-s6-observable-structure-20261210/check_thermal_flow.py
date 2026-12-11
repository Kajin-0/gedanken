#!/usr/bin/env python3
"""Deterministic finite-matrix challenges to thermal-flow identities.

Uses the already installed NumPy environment. No downloads, installs, inference,
simulation of data, or experimental claims. Cutoff tests are labeled as such.
"""
import numpy as np
from math import log, expm1, sqrt
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json


def entropy(rho):
    w = np.linalg.eigvalsh((rho+rho.conj().T)/2)
    assert w.min() > -1e-12
    w = np.maximum(w, 0)
    return float(-sum(x*log(x) for x in w if x > 1e-15))


def osc_entropy(u):
    return u/expm1(u)-log(-expm1(-u))


rng = np.random.default_rng(20261211)
identity_residual = 0.0
choi_residual = 0.0
minimum_slack = float('inf')
matrix_cases = 0
for cutoffL, cutoffR, dL, dR in [(3, 4, 1, 1), (4, 3, 2, 1), (3, 3, 2, 2)]:
    eL = np.repeat(np.arange(cutoffL), dL)*0.7
    eR = np.repeat(np.arange(cutoffR), dR)*1.3
    dimL, dimR = len(eL), len(eR)
    energies = (eL[:, None]+eR[None, :]).reshape(-1)
    dim = len(energies)
    for beta in [0.01, 0.08, 0.5, 2.0]:
        probs = np.exp(-beta*energies)
        probs /= probs.sum()
        rhoL = np.diag(probs.reshape(dimL, dimR).sum(axis=1))
        rhoR = np.diag(probs.reshape(dimL, dimR).sum(axis=0))
        for trial in range(12):
            z = rng.normal(size=(dim, dim))+1j*rng.normal(size=(dim, dim))
            U, _ = np.linalg.qr(z)
            sigma = (U*probs)@U.conj().T
            sigma4 = sigma.reshape(dimL, dimR, dimL, dimR)
            sigL = np.trace(sigma4, axis1=1, axis2=3)
            sigR = np.trace(sigma4, axis1=0, axis2=2)
            D = -entropy(sigma)-float(np.dot(sigma.diagonal().real, np.log(probs)))
            work_beta = beta*float(np.dot(sigma.diagonal().real-probs, energies))
            identity_residual = max(identity_residual, abs(D-work_beta))
            assert D > -1e-12
            D = max(0, D)
            delSL, delSR = entropy(sigL)-entropy(rhoL), entropy(sigR)-entropy(rhoR)
            for marginal, ref, es, deltaS in [(sigL, rhoL, eL, delSL),
                                               (sigR, rhoR, eR, delSR)]:
                Dj = -entropy(marginal)-float(np.dot(marginal.diagonal().real,
                                                    np.log(ref.diagonal().real)))
                deltaE = float(np.dot(marginal.diagonal().real-ref.diagonal().real, es))
                identity_residual = max(identity_residual, abs(deltaS-(beta*deltaE-Dj)))
                assert Dj <= D+1e-11
                assert abs(deltaS) <= 2*sqrt(2*D)+3*D+1e-10
            chi = (delSR-delSL)/2
            bound = 2*sqrt(2*D)+3*D
            minimum_slack = min(minimum_slack, bound-abs(chi))
            assert abs(chi) <= bound+1e-10
            # Full weighted Choi calculation, distinct from marginal identity.
            psi = (np.sqrt(probs)[:, None]*U.T).reshape(dimL, dimR, dimL, dimR)
            A = psi.transpose(0, 3, 1, 2).reshape(dimL*dimR, dimR*dimL)
            B = psi.transpose(1, 2, 0, 3).reshape(dimR*dimL, dimL*dimR)
            wA, wB = np.linalg.svd(A, compute_uv=False)**2, np.linalg.svd(B, compute_uv=False)**2
            sA = -sum(x*log(x) for x in wA if x > 1e-15)
            sB = -sum(x*log(x) for x in wB if x > 1e-15)
            measured = (entropy(rhoL)+entropy(sigR)-sA
                        -entropy(rhoR)-entropy(sigL)+sB)/2
            choi_residual = max(choi_residual, abs(measured-chi))
            assert abs(measured-chi) < 2e-11
            matrix_cases += 1

swap_cases = []
for ratio in [1.2, 2, 5]:
    for beta in [0.2, 0.02, 0.002]:
        n1, n2 = 1/expm1(beta), 1/expm1(beta*ratio)
        D = beta*(ratio-1)*(n1-n2)
        chi = osc_entropy(beta)-osc_entropy(beta*ratio)
        assert abs(chi) <= 2*sqrt(2*D)+3*D
        swap_cases.append({'frequency_ratio': ratio, 'beta': beta,
                           'chi': chi, 'beta_work': D,
                           'high_T_chi_limit': log(ratio),
                           'high_T_beta_work_limit': (ratio-1)**2/ratio})

digit_cases = []
for d in [2, 3, 5, 11]:
    for beta in [0.2, 0.02, 0.002]:
        p = np.exp(-beta*np.arange(d))
        p /= p.sum()
        D = beta*((d-1)/2-float(np.dot(p, np.arange(d))))
        chi = log(d)+osc_entropy(beta*d)-osc_entropy(beta)
        assert D >= -1e-14 and abs(chi) <= 2*sqrt(2*D)+3*D+1e-12
        digit_cases.append({'d': d, 'beta': beta, 'chi': chi, 'beta_work': D})

assert identity_residual < 1e-10
assert choi_residual < 1e-10
print(json.dumps({
    'utc': datetime.now(timezone.utc).isoformat(), 'numpy': np.__version__,
    'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'units': 'Fixed reference energy; beta in its inverse',
    'finite_cutoff_cases': matrix_cases,
    'max_Gibbs_identity_residual': identity_residual,
    'max_purified_chiral_MI_residual': choi_residual,
    'minimum_information_bound_slack': minimum_slack,
    'excluded_unequal_frequency_swaps': swap_cases,
    'allowed_digit_matched_swaps': digit_cases,
    'status': 'PASS; finite and analytic diagnostics, no universal formal verification'
}, indent=2))
