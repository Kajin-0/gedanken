#!/usr/bin/env python3
"""Exact finite spectral/routing checks and deterministic thermal diagnostics.

Standard library only. Frequencies are rational multiples of one fixed energy
unit. Finite checks are not verification of the universal analytic theorems.
Prints a JSON receipt; writes no files and makes no network/model calls.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial, sqrt, exp, expm1, log, log1p, pi, ceil
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json


def spectrum(d, omega, cap):
    states = []
    ranges = [range(int(cap/w)+1) for w in omega]
    for n in product(*ranges):
        energy = sum((w*k for w, k in zip(omega, n)), F())
        if energy <= cap:
            for a in range(d):
                states.append((energy, n, a))
    return sorted(states)


spectral_cases = [
    (2, (F(2),), 1, (F(1),), F(160)),
    (1, (F(1), F(4)), 1, (F(2), F(2)), F(100)),
    (2, (F(1), F(8)), 1, (F(2), F(2)), F(100)),
    (3, (F(2), F(9)), 2, (F(3), F(4)), F(120)),
    (2, (F(1), F(2), F(6)), 1, (F(1), F(2), F(3)), F(45)),
    (1, (F(2, 3), F(9, 2)), 2, (F(2), F(3)), F(100)),
]
rank_count = 0
spectral_records = []
for dR, wR, dL, wL, cap in spectral_cases:
    m = len(wR)
    assert m == len(wL)
    prodR = F(1)
    prodL = F(1)
    for w in wR:
        prodR *= w
    for w in wL:
        prodL *= w
    assert F(dR)/prodR == F(dL)/prodL
    c = F(dR, factorial(m))/prodR
    sR, sL = sum(wR, F()), sum(wL, F())
    R, L = spectrum(dR, wR, cap), spectrum(dL, wL, cap)
    for states, s in [(R, sR), (L, sL)]:
        for n, (energy, _, _) in enumerate(states, 1):
            # q_n-S <= E_n <= q_n, checked without irrational roots.
            assert energy**m <= F(n)/c <= (energy+s)**m
            rank_count += 1
    count = min(len(R), len(L))
    discrepancies = [L[i][0]-R[i][0] for i in range(count)]
    assert min(discrepancies) >= -sL
    assert max(discrepancies) <= sR
    spectral_records.append({
        'dR': dR, 'omegaR': list(map(str, wR)),
        'dL': dL, 'omegaL': list(map(str, wL)),
        'leading_coefficient': str(c), 'complete_energy_cap': str(cap),
        'matched_ranks': count, 'min_delta': str(min(discrepancies)),
        'max_delta': str(max(discrepancies)),
        'proven_swap_energy_bound': str(sR+sL),
    })


def matched_swap(a, n, b, d):
    n_new, a_new = divmod(b, d)
    return a_new, n_new, d*n+a


routing_count = 0
for d in range(2, 8):
    for size in range(2, 10):
        for trial in range(80):
            original = [((trial+3*j) % d,
                         (trial*trial+7*j) % 31,
                         (11*trial+5*j*j) % 53) for j in range(size)]
            cells = list(original)
            before = sum(d*n+b for a, n, b in cells)
            for j in range(size):
                a, n, b = cells[j]
                aa, nn, bb = matched_swap(a, n, b, d)
                assert abs(d*nn+bb-(d*n+b)) <= d-1
                cells[j] = (aa, nn, bb)
            # Each cross swap uses B_j and A_(j+1). Their channel factors
            # are disjoint even on the periodic finite diagnostic ring.
            after_onsite = list(cells)
            for j in range(size):
                k = (j+1) % size
                ak, nk, _ = after_onsite[k]
                _, _, bj = after_onsite[j]
                aa, nn, bb = matched_swap(ak, nk, bj, d)
                assert abs(d*nn+bb-(d*nk+bj)) <= d-1
                olda, oldn, _ = cells[j]
                cells[j] = (olda, oldn, bb)
                _, _, oldb = cells[k]
                cells[k] = (aa, nn, oldb)
            target = [(original[(j-1) % size][0],
                       original[(j-1) % size][1],
                       original[(j+1) % size][2]) for j in range(size)]
            assert cells == target
            assert sum(d*n+b for a, n, b in cells) == before
            routing_count += 1


def weight(vertex):
    x, y = vertex
    if y == 0:
        return 0 if x % 2 == 0 else 1
    return 2*y if x % 2 == 0 else 2*y+1


trajectory_count = block_config_count = 0
for sites in range(2, 9):
    for height in range(0, 7):
        vertices = [(x, y) for x in range(2*sites) for y in range(height+1)]
        perm = {v: v for v in vertices}
        for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            pairs = []
            for x, y in vertices:
                if (x+y) % 2:
                    continue
                z = ((x+dx) % (2*sites), y+dy)
                if 0 <= z[1] <= height:
                    pairs.append(((x, y), z))
            step = {v: v for v in vertices}
            for a, b in pairs:
                step[a], step[b] = b, a
            perm = {v: step[perm[v]] for v in vertices}
            if sites == 4 and height <= 4:
                blocks = {}
                for a, b in pairs:
                    key = tuple(sorted({a[0]//2, b[0]//2}))
                    blocks.setdefault(key, []).append((a, b))
                for key, swaps in blocks.items():
                    active = sorted({v for pair in swaps for v in pair})
                    r = len(key)
                    for bits in product([0, 1], repeat=len(active)):
                        occupied = dict(zip(active, bits))
                        energy = sum(weight(v)*occupied[v] for v in active)
                        change = sum((weight(b)-weight(a))*(occupied[a]-occupied[b])
                                     for a, b in swaps)
                        excess = abs(change)-2*r
                        assert excess <= 0 or excess*excess <= 8*r*energy
                        block_config_count += 1
        for v, out in perm.items():
            x, y = v
            if y == 0 and x % 2 == 0:
                target = ((x+2) % (2*sites), y)
            elif y == height and (x+y) % 2 == 1:
                target = ((x-2) % (2*sites), y)
            else:
                target = v
            assert out == target
            trajectory_count += 1


thermal = []
for beta in [0.5, 0.2, 0.1, 0.05, 0.02, 0.01]:
    cutoff = ceil(45/beta)
    logz = sum(log1p(exp(-beta*k)) for k in range(1, cutoff+1))
    energy = sum(k/(exp(beta*k)+1) for k in range(1, cutoff+1))
    variance = sum(k*k*exp(-beta*k)/(1+exp(-beta*k))**2
                   for k in range(1, cutoff+1))
    thermal.append({'beta': beta, 'binary_mode_cutoff': cutoff,
                    'beta_logZ': beta*logz, 'beta_squared_E': beta*beta*energy,
                    'beta_E': beta*energy, 'beta_cubed_variance': beta**3*variance})
assert abs(thermal[-1]['beta_squared_E']-pi*pi/12) < 1e-4
assert abs(thermal[-1]['beta_cubed_variance']-pi*pi/6) < 1e-4
assert thermal[-1]['beta_E'] > 20*thermal[0]['beta_E']

print(json.dumps({
    'utc': datetime.now(timezone.utc).isoformat(),
    'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'arithmetic': 'Exact rational spectral/routing checks; thermal sums floating diagnostics',
    'units': 'One fixed energy unit; beta its inverse',
    'rank_inequalities_checked': rank_count, 'spectral_cases': spectral_records,
    'digit_routing_cases': routing_count,
    'folded_strip_trajectories': trajectory_count,
    'sublinear_kick_block_configurations': block_config_count,
    'spectral_growth_diagnostics': thermal,
    'status': 'PASS; finite checks do not prove universal claims'
}, indent=2))
