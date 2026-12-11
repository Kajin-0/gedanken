"""M fractional divisors, finite Weyl commutant, N support orbits.

Deterministic NumPy/stdlib only. hbar=1. No dynamical Fock compression.
Finite samples/SVD do NOT prove universal centralizer or domain assertions.
"""
from fractions import Fraction
import itertools
import json
import math
import numpy as np


def roots(h):
    if h > 0:
        return [-j for j in range(1, h+1)]
    return list(range(-h))


def divisor_checks():
    count = 0
    for d in range(2, 10):
        for ell in range(-15, 16):
            if not ell:
                continue
            s = 0 if ell > 0 else 1
            h = (ell+s)//d
            lhs_roots = [Fraction(z-s, d) for z in roots(ell)]
            rhs_roots = [Fraction(z) for z in roots(h)]
            assert lhs_roots.count(Fraction(-1, d)) == 1
            assert rhs_roots.count(Fraction(-1, d)) == 0
            count += 1
    return count


def pw(state):
    r, x, n = state
    return n % 2, n//2, 2*x+r


def monomial(state, row, col, exps):
    r, x, n = state
    if r != col:
        return None
    ra, sa, rb, sb = exps
    if x < sa or n < sb:
        return None
    def amp(z, r, s):
        return math.sqrt(math.prod(range(z-s+1, z+1)) *
                         math.prod(range(z-s+1, z-s+r+1)))
    return (row, x-sa+ra, n-sb+rb), amp(x, ra, sa)*amp(n, rb, sb)


def sampled_commutant():
    exps = [q for q in itertools.product(range(4), repeat=4) if sum(q) <= 3]
    basis = [(r, c, e) for r in range(2) for c in range(2) for e in exps]
    inputs = [(r, x, n) for r in range(2) for x in range(6) for n in range(14)]
    columns = []
    all_rows = set()
    for row, col, e in basis:
        column = {}
        for i, state in enumerate(inputs):
            a = monomial(pw(state), row, col, e)
            b = monomial(state, row, col, e)
            if a is not None:
                key = (i, a[0]); column[key] = column.get(key, 0.)+a[1]
            if b is not None:
                key = (i, pw(b[0])); column[key] = column.get(key, 0.)-b[1]
        all_rows.update(column)
        columns.append(column)
    row_index = {r:i for i,r in enumerate(sorted(all_rows))}
    matrix = np.zeros((len(row_index), len(basis)))
    for j, column in enumerate(columns):
        for r, a in column.items():
            matrix[row_index[r], j] = a
    # Normalize columns to avoid a degree-dependent arbitrary singular threshold.
    scales = np.maximum(1., np.linalg.norm(matrix, axis=0))
    singular = np.linalg.svd(matrix/scales, compute_uv=False)
    nullity = int(np.count_nonzero(singular < 1e-10))
    assert nullity == 2, (nullity, singular[-5:])
    # Expected survivors through total ladder degree3: I and 2N_A+P_1+N_B.
    identity = np.zeros(len(basis)); conserved = np.zeros(len(basis))
    for i, (r, c, e) in enumerate(basis):
        if r != c:
            continue
        if e == (0, 0, 0, 0):
            identity[i] = 1.; conserved[i] = r
        if e == (1, 1, 0, 0): conserved[i] = 2.
        if e == (0, 0, 1, 1): conserved[i] = 1.
    error = max(float(np.max(np.abs(matrix@identity))),
                float(np.max(np.abs(matrix@conserved))))
    assert error < 1e-10
    return {'columns':len(basis), 'sample_inputs':len(inputs),
            'equation_rows':len(row_index), 'numerical_nullity':nullity,
            'expected_survivor_residual':error,
            'smallest_nonzero_scaled_singular_value':float(singular[-3])}


def orbit_checks():
    # Unwrapped integer supports: data sites move, auxiliary sites stay.
    checked = 0
    for radius in range(1, 8):
        for a in range(-radius, radius+1):
            for b in range(-radius, radius+1):
                if abs(a-b) > radius:
                    continue
                # A mixed tensor coefficient cannot stay in a fixed-range density.
                diameters = [abs(a+n-b) for n in range(-4*radius, 4*radius+1)]
                assert max(diameters) > radius
                checked += 1
        # The generator-image proof compares DISJOINT auxiliary intervals.
        n = 2*radius+1
        assert set(range(-radius, radius+1)).isdisjoint(
            range(n-radius, n+radius+1))
    return checked


def main():
    print(json.dumps({'status':'PASS_finite_and_exact_identity_checks_only',
        'numpy':np.__version__, 'fractional_divisor_cases':divisor_checks(),
        'sampled_degree3_commutant':sampled_commutant(),
        'mixed_support_orbits':orbit_checks(),
        'limits':'No finite test validates infinite-volume dynamics, graph cores, priority, or universal impossibility.'},indent=2))


if __name__ == '__main__':
    main()
