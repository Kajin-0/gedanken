"""Exact-kernel finite coefficient checks and a scalar Kerr-echo series.

Existing NumPy only; no truncated-Hamiltonian exponential. The analytic tail
bound applies to series truncation; floating point roundoff is NOT certified.
No numerical check proves the irrational-temperature limit or the parent.
"""
import hashlib
import json
import math
from pathlib import Path
import numpy as np


def gaussian(r, alpha, phi):
    t, s = np.tanh(r), 1 / np.cosh(r)
    return (np.sqrt(s), np.exp(1j*alpha)*t, np.exp(1j*phi)*s,
            -np.exp(1j*(2*phi-alpha))*t)


def thermal_sandwich(B, A, beta):
    cb, ab, bb, eb = B
    ca, aa, ba, ea = A
    q = np.exp(-beta)
    den = 1 - eb*q*q*aa
    return (cb*ca/np.sqrt(den), ab+bb*bb*q*q*aa/den,
            bb*q*ba/den, ea+eb*q*q*ba*ba/den)


def coefficients(K, size):
    c, a, b, e = K
    out = np.zeros((size, size), dtype=complex)
    out[0, 0] = c
    for m in range(0, size-2, 2):
        out[0, m+2] = e*np.sqrt((m+1)/(m+2))*out[0, m]
    for n in range(size-1):
        if n:
            out[n+1] += a*np.sqrt(n/(n+1))*out[n-1]
        out[n+1, 1:] += b*np.sqrt(np.arange(1, size)/(n+1))*out[n, :-1]
    return out


def legendre(n, x):
    p, q = 1+0j, complex(x)
    if n == 0:
        return p
    for k in range(1, n):
        p, q = q, ((2*k+1)*x*q-k*p)/(k+1)
    return q


def degree_values(x):
    """out[l]=P_l(x[l]); vectorized triangular recurrence, O(L^2)."""
    size = len(x)
    out = np.ones(size, dtype=complex)
    if size < 2:
        return out
    out[1] = x[1]
    p = np.ones(size, dtype=complex)
    v = x.copy()
    for k in range(1, size-1):
        nxt = ((2*k+1)*x[k+1:]*v[k+1:]-k*p[k+1:])/(k+1)
        out[k+1] = nxt[0]
        p[k+1:], v[k+1:] = v[k+1:], nxt
    return out


G = gaussian(.37, .28, -.19)
A = gaussian(.23, -.32, .17)
B = gaussian(.41, .61, -.27)
beta = .071
H = thermal_sandwich(B, A, beta)
gm, hm = coefficients(G, 72), coefficients(H, 72)
cg, a, b, e = G
ch, alpha, eta, gamma = H
d = np.sqrt((a*e-b*b)*(alpha*gamma-eta*eta))
errors = []
norm_errors = []
for ell in range(28):
    ids = np.arange(2*ell+1)
    norm_errors.append(abs(np.sum(abs(gm[ids, 2*ell-ids])**2)-abs(cg)**2))
    for phi in (.0, .37, 1.13):
        direct = np.sum(gm[ids, 2*ell-ids]*hm[2*ell-ids, ids]
                        * np.exp(1j*phi*(2*ids-2*ell)))
        x = (a*gamma*np.exp(2j*phi)+2*b*eta+e*alpha*np.exp(-2j*phi))/(2*d)
        predicted = cg*ch*d**ell*legendre(ell, x)
        errors.append(abs(direct-predicted))
assert max(errors) < 2e-10
assert max(norm_errors) < 2e-10

# Independent beta-moment quadrature checks of H_nn, nodes may be complex.
u, v = eta+np.sqrt(alpha*gamma), eta-np.sqrt(alpha*gamma)
nodes = (1+np.cos(np.pi*(np.arange(64)+.5)/64))/2
moments = ch*np.array([np.mean((nodes*u+(1-nodes)*v)**n) for n in range(48)])
moment_error = float(np.max(abs(moments-np.diag(hm)[:48])))
assert moment_error < 2e-10

gap_rows = []
for beta in (.1, .03, .01, .003, .001):
    K = thermal_sandwich(B, A, beta)
    S = np.array([[K[1], K[2]], [K[2], K[3]]])
    sigma = float(np.linalg.svd(S, compute_uv=False)[0])
    assert sigma < 1
    gap_rows.append({'beta':beta, 'largest_singular_value':sigma,
                     'gap_over_beta':(1-sigma)/beta})

echo_rows = []
for r in (.35,):
    t, s = math.tanh(r), 1/math.cosh(r)
    for beta in (.12, .05, .02, .01, .005, .002):
        q = math.exp(-beta)
        # Stable cosh(beta)-1. This explicit bound is independent of theta.
        acosh_arg_minus_one = t*t*2*math.sinh(beta/2)**2
        alpha_gap = math.acosh(1+acosh_arg_minus_one)
        decay = beta-alpha_gap
        prefactor = -math.expm1(-beta)*s/(-math.expm1(-decay))
        terms = math.ceil(math.log(prefactor/1e-8)/decay)
        ell = np.arange(terms+1, dtype=float)
        for label, theta in [('sqrt2',2*np.pi*(np.sqrt(2)-1)),
                              ('golden',np.pi*(np.sqrt(5)-1)),
                              ('irr_near_parity',np.pi+1e-7*np.sqrt(2)),
                              ('rational_parity',np.pi)]:
            # Reduce the real angle first to avoid unnecessary trig error.
            phi = np.remainder(4*theta*ell, 2*np.pi)
            x = s*s+t*t*np.cos(phi+1j*beta)
            values = degree_values(x)
            value = -math.expm1(-beta)*s*np.sum(np.exp(-beta*ell)*values)
            tail = prefactor*math.exp(-decay*(terms+1))
            if label == 'rational_parity':
                assert abs(value-1) < tail+3e-7
            echo_rows.append({'r':r,'beta':beta,'theta_label':label,
                              'terms':terms+1,'value':complex(value),
                              'analytic_series_tail_bound_float':tail,
                              'roundoff_bound_certified':False})

out={'status':'PASS stated finite coefficient identities and scalar-series diagnostics',
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'numpy':np.__version__,'no_new_dependencies':True,
     'maximum_total_degree_identity_error':float(max(errors)),
     'maximum_unitary_antidiagonal_norm_error':float(max(norm_errors)),
     'maximum_diagonal_beta_moment_error':moment_error,
     'thermal_siegal_gap_diagnostics':gap_rows,'echo':echo_rows,
     'limits':'No Fock cutoff or truncated generator in echo series. Series tail is analytically bounded; floating arithmetic is not interval-certified. No infinite theorem, all-word trace, slice closure or router is numerically certified.'}
print(json.dumps(out,indent=2,default=lambda x:{'real':x.real,'imag':x.imag}))
