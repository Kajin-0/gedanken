"""Finite deterministic checks, not certification of the operator-algebra theorem.
Run with the existing /home/User/numpy_venv/bin/python. No dependencies installed.
"""
import hashlib
import json
import math
import platform
from pathlib import Path

import numpy as np

rng = np.random.default_rng(9122026)
max_mixed_error = 0.0
max_rank_excess = 0
min_positive_quadratic = 1.0
count = 0
for m in (1, 2, 3, 5):
    ident = np.eye(m)
    wplus = np.concatenate((ident, 1j * ident), axis=1)
    wminus = np.concatenate((ident, -1j * ident), axis=1)
    for j in range(60):
        a = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
        c = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
        a = (a + a.T) / 2
        c = (c + c.T) / 2
        a *= 0.75 / max(1, np.linalg.norm(a, 2))
        c *= 0.7 / max(1, np.linalg.norm(c, 2))
        real_gauss = np.eye(2 * m) - (
            wminus.T @ c @ wminus + wplus.T @ a @ wplus
        ) / 2
        min_positive_quadratic = min(
            min_positive_quadratic, np.linalg.eigvalsh(real_gauss.real).min()
        )
        actual_middle = wminus @ np.linalg.solve(real_gauss, wplus.T) / 2
        expected_middle = np.linalg.inv(ident - a @ c)
        max_mixed_error = max(
            max_mixed_error, np.linalg.norm(actual_middle - expected_middle)
        )
        bk = rng.normal(size=(m, m))
        bl = rng.normal(size=(m, m))
        bk[:, j % m:] = 0
        bl[j % m + 1:, :] = 0
        bp = bk @ expected_middle @ bl
        excess = np.linalg.matrix_rank(bp, tol=1e-10) - min(
            np.linalg.matrix_rank(bk, tol=1e-10),
            np.linalg.matrix_rank(bl, tol=1e-10),
        )
        max_rank_excess = max(max_rank_excess, int(excess))
        count += 1
assert max_mixed_error < 1e-12
assert max_rank_excess == 0
assert min_positive_quadratic > 0

# An independent direct one-mode Gaussian integral by Hermite quadrature.
nodes, weights = np.polynomial.hermite.hermgauss(48)
a, c, s, t = 0.23 + 0.1j, -0.19 + 0.07j, 0.21 - 0.12j, -0.17 + 0.08j
x, y = np.meshgrid(nodes, nodes, indexing="ij")
w = x + 1j * y
numerical = np.sum(
    weights[:, None] * weights[None, :]
    * np.exp(c * w.conjugate() ** 2 / 2 + a * w ** 2 / 2
             + s * w.conjugate() + t * w)
) / np.pi
wp, wm = np.array([[1, 1j]]), np.array([[1, -1j]])
mat = np.eye(2) - (c * wm.T @ wm + a * wp.T @ wp) / 2
linear = s * wm.ravel() + t * wp.ravel()
analytic = np.exp(linear @ np.linalg.solve(mat, linear) / 4) / np.sqrt(np.linalg.det(mat))
quadrature_error = float(abs(analytic - numerical))
assert quadrature_error < 1e-12

# Exact thermal formulas, covering oscillatory and degenerate mechanisms.
thermal = []
for beta in (1, .3, .1, .03, .01, .003, .001):
    r = math.exp(-beta)
    n = 1 / math.expm1(beta)
    row = {
        "beta": beta,
        "identity": 1.0,
        "displacement_d1": math.exp(-(2*n+1)/4),
        "rotation_theta_0.7": abs((1-r)/(1-r*np.exp(.7j))),
        "squeeze_0.8": math.sqrt(2)*math.sinh(beta/2)
                        / math.sqrt(math.cosh(.8)*math.cosh(beta)-1),
        "shear_Q2_0.6": abs((1-.6j/math.tanh(beta/2)) ** -.5),
        "positive_filter_Q2_0.6": (1+.6/math.tanh(beta/2)) ** -.5,
        "vacuum_projection": -math.expm1(-beta),
    }
    thermal.append(row)
for key in thermal[0]:
    if key not in ("beta", "identity"):
        assert thermal[-1][key] < thermal[0][key]

# SWAP coherent slice is a rank-one Gaussian operator, NOT a unitary.
dim = 18
def coherent(alpha):
    return np.array([np.exp(-abs(alpha)**2/2) * alpha**n / math.sqrt(math.factorial(n))
                     for n in range(dim)])
u, v = coherent(.31+.17j), coherent(-.24+.13j)
swap_slice = np.outer(v, u.conjugate())
sv = np.linalg.svd(swap_slice, compute_uv=False)
assert sv[1] < 1e-14
assert np.linalg.norm(swap_slice.conjugate().T @ swap_slice - np.eye(dim)) > 1

# Hilbert hotel countermodel: strong finite-window control does not imply
# the norm closure in the theorem. S_0|n>=|2n>, S_1|n>=|2n+1>.
window = 24
s0, s1 = np.zeros((2*window, window)), np.zeros((2*window, window))
for n in range(window):
    s0[2*n, n] = 1
    s1[2*n+1, n] = 1
router = np.concatenate((s0, s1), axis=1)
assert np.array_equal(router.T @ router, np.eye(2*window))
assert np.array_equal(router @ router.T, np.eye(2*window))
countermodel = []
for beta in (.1, .01, .001):
    r = math.exp(-beta)
    # Infinite-system exact formulas. Unlike finite truncated matrices,
    # the source identity has thermal expectation 1 for EVERY beta.
    even = 1/(1+r)
    countermodel.append({"beta":beta,"tau_beta_S0starS0":1,
                         "tau_beta_S0S0star":even,"trace_defect":1-even})
assert countermodel[-1]["trace_defect"] > .499

# Exact finite Fourier formula for rational number-polynomial pulses.
fractional_count = 0
fractional_error = 0.0
for modes in (1, 2):
    for q in range(1, 13):
        residues = np.indices((q,) * modes).reshape(modes, -1).T
        def polynomial(v):
            if modes == 1:
                return 3*v[:, 0]**2 - 2*v[:, 0] + 1
            return 2*v[:, 0]**2 + 3*v[:, 0]*v[:, 1] - v[:, 1]**3 + 2*v[:, 1] + 1
        pr = polynomial(residues)
        coeff = np.array([np.mean(np.exp(2j*np.pi*((pr-residues@k) % q)/q))
                          for k in residues])
        for _ in range(80):
            n = rng.integers(0, 100*q+1, size=(1, modes))
            expected = np.exp(2j*np.pi*(int(polynomial(n)[0]) % q)/q)
            actual = np.sum(coeff*np.exp(2j*np.pi*((residues@n[0]) % q)/q))
            fractional_error = max(fractional_error, abs(actual-expected))
            fractional_count += 1
assert fractional_error < 1e-12

result = {
    "status":"PASS",
    "scope":"finite algebra/analytic checks; not infinite-dimensional proof or priority validation",
    "python":platform.python_version(),"numpy":np.__version__,
    "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "seed":9122026,"mixed_matrix_trials":count,
    "max_mixed_formula_error":float(max_mixed_error),
    "minimum_real_gaussian_eigenvalue":float(min_positive_quadratic),
    "rank_bound_max_excess":max_rank_excess,
    "independent_quadrature_error":quadrature_error,
    "thermal_formulas":thermal,
    "swap_slice_second_singular_value":float(sv[1]),
    "window_router_unitary_dimension":2*window,
    "hilbert_hotel_infinite_trace_countermodel":countermodel,
    "fractional_revival_checks":fractional_count,
    "max_fractional_revival_error":float(fractional_error),
}
print(json.dumps(result, indent=2))
