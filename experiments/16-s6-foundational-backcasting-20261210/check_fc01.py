#!/usr/bin/env python3
"""Deterministic falsification checks for FC01. Not an infinite-system proof.

Uses an existing NumPy environment; no network, inference, or file writes.
"""
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
MICROS = [(0, 0), (0, 1), (0, 2), (1, 0), (2, 0), (2, 1), (2, 2), (3, 0)]


def weight(z):
    x, y = z
    return 1 if y == 0 else 2 ** (2 * y - 1 + x % 2)


def partner(z, direction, top=None, width=None):
    x, y = z
    sign = 1 if (x + y) % 2 == 0 else -1
    out = (x + sign * direction[0], y + sign * direction[1])
    if out[1] < 0 or (top is not None and out[1] > top):
        return z
    return (out[0] % width, out[1]) if width is not None else out


def micro_partner(z, step, group, top=None, width=None):
    out = partner(z, DIRECTIONS[step], top, width)
    if out == z:
        return z
    a, b = z[0] // 2, out[0] // 2
    if a == b:
        actual_group = 0
    else:
        cells = width // 2 if width is not None else None
        if cells is None:
            left = min(a, b)
        else:
            left = a if (a + 1) % cells == b else b
        actual_group = 1 + left % 2
    return out if actual_group == group else z


def endpoint(z, top=None):
    for direction in DIRECTIONS:
        z = partner(z, direction, top)
    return z


def main():
    # Independent direct four-step trajectories on an unbounded-coordinate domain.
    halfplane_checks = 0
    maxima = [Fraction(0) for _ in range(4)]
    for x in range(-100, 101):
        for y in range(41):
            original = (x, y)
            z = original
            for k, d in enumerate(DIRECTIONS):
                z = partner(z, d)
                maxima[k] = max(maxima[k], Fraction(weight(z), weight(original)))
            expected = (x + 2, y) if y == 0 and x % 2 == 0 else original
            assert z == expected, (original, z, expected)
            halfplane_checks += 1
    assert maxima == [2, 8, 4, 1]

    # Finite cylinders: a deliberately retained second edge must counterflow.
    strip_reports = []
    total_vertices = 0
    for top in range(1, 13):
        cells, width = 6, 12
        vertices = [(x, y) for x in range(width) for y in range(top + 1)]
        maps = {z: z for z in vertices}
        prefix_max = Fraction(1)
        for step, group in MICROS:
            maps = {z: micro_partner(w, step, group, top, width) for z, w in maps.items()}
            assert len(set(maps.values())) == len(vertices)
            prefix_max = max(prefix_max, *(Fraction(weight(w), weight(z)) for z, w in maps.items()))
        for z, out in maps.items():
            x, y = z
            if y == 0 and x % 2 == 0:
                expected = ((x + 2) % width, y)
            elif y == top and x % 2 == (1 if top % 2 == 0 else 0):
                expected = ((x - 2) % width, y)
            else:
                expected = z
            assert out == expected, (top, z, out, expected)
        assert prefix_max <= 8
        # Flow at a single infinite-line cut; no finite-ring trace subtraction.
        flow = 0
        for x in range(-4, 5):
            for y in range(top + 1):
                out = endpoint((x, y), top)
                flow += int(out[0] // 2 >= 0) - int(x // 2 >= 0)
        assert flow == 0
        gap = 2 ** (2 * top - top % 2)
        strip_reports.append({"height": top, "local_dimension": 2 ** (2 * top + 2),
                              "top_bit_gap": gap, "microprefix_max_weight_ratio": str(prefix_max),
                              "qubit_flow_bottom_plus_top": flow})
        total_vertices += len(vertices)

    # Enumerate local basis cycles in small physical block gates, rather than
    # diagonalizing the entire strip. Their continuous interpolation has 2x2 cycles.
    local_cycles, max_gate_ratio, max_partial_gain = 0, Fraction(1), 1.0
    max_unitarity_residual = 0.0
    top = 2
    for step, group in MICROS:
        block_cells = [0] if DIRECTIONS[step][0] == 0 or group == 0 else [0, 1]
        vertices = [(x, y) for cell in block_cells for x in (2 * cell, 2 * cell + 1)
                    for y in range(top + 1)]
        where = {z: i for i, z in enumerate(vertices)}
        # For a horizontal bond choose the representative bond (0,1), regardless
        # of its actual even/odd coloring in the full microlayer.
        permutation = []
        for z in vertices:
            out = partner(z, DIRECTIONS[step], top)
            if DIRECTIONS[step][0] == 0:
                take = out in where
            elif group == 0:
                take = out in where and z[0] // 2 == out[0] // 2
            else:
                take = out in where and {z[0] // 2, out[0] // 2} == {0, 1}
            permutation.append(where[out] if take else where[z])
        assert all(permutation[permutation[i]] == i for i in range(len(vertices)))
        energies = [weight(z) for z in vertices]
        for bits in range(2 ** len(vertices)):
            other = sum(((bits >> i) & 1) << j for i, j in enumerate(permutation))
            if other <= bits:
                continue
            a = sum(e for i, e in enumerate(energies) if bits >> i & 1)
            b = sum(e for i, e in enumerate(energies) if other >> i & 1)
            assert a > 0 and b > 0
            max_gate_ratio = max(max_gate_ratio, Fraction(a, b), Fraction(b, a))
            # Only the extremal ratio needs continuous 2x2 diagnostics below.
            local_cycles += 1
    assert max_gate_ratio <= 4
    for ratio in (2.0, 4.0):
        k = np.diag([1.0, ratio])
        inv = np.diag([1.0, 1 / math.sqrt(ratio)])
        swap = np.array([[0.0, 1.0], [1.0, 0.0]])
        for theta in np.linspace(0, math.pi / 2, 1001):
            u = math.cos(theta) * np.eye(2) + 1j * math.sin(theta) * swap
            gain = np.linalg.eigvalsh(inv @ u.conj().T @ k @ u @ inv)[-1]
            max_partial_gain = max(max_partial_gain, float(gain))
            max_unitarity_residual = max(max_unitarity_residual, float(np.linalg.norm(u.conj().T @ u - np.eye(2))))
            assert gain <= 5 + 1e-12

    # Exact small-state falsifier and the square-root energy-constrained error law.
    error_formula_residual = 0.0
    for probability in (1e-8, 1e-6, 0.001, 0.05, 0.25, 0.8, 1.0):
        initial = np.array([math.sqrt(1 - probability), math.sqrt(probability), 0])
        final = np.array([math.sqrt(1 - probability), 0, math.sqrt(probability)])
        difference = np.outer(initial, initial) - np.outer(final, final)
        measured = float(np.sum(abs(np.linalg.eigvalsh(difference))))
        expected = 2 * math.sqrt(2 * probability - probability**2)
        error_formula_residual = max(error_formula_residual, abs(measured - expected))
        assert abs(measured - expected) < 1e-12
        assert measured <= min(2, 4 * math.sqrt(probability)) + 1e-12

    # Random coherent one-top-excitation plus vacuum inputs on a ring. This also
    # attempts to exceed the bound with destructive interference in the UV track.
    rng = np.random.default_rng(20261210)
    random_error_checks, max_error_ratio = 0, 0.0
    for _ in range(1000):
        probability = float(rng.uniform(1e-9, 1))
        packet = rng.normal(size=6) + 1j * rng.normal(size=6)
        packet /= np.linalg.norm(packet)
        overlap = 1 - probability + probability * np.vdot(packet, np.roll(packet, -1))
        distance = 2 * math.sqrt(max(0.0, 1 - abs(overlap) ** 2))
        upper = min(2.0, 4 * math.sqrt(probability))
        assert distance <= upper + 2e-12
        max_error_ratio = max(max_error_ratio, distance / upper)
        random_error_checks += 1

    print(json.dumps({
        "status": "PASS: finite deterministic checks; universal claims are analytic",
        "numpy": np.__version__,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "units": "hbar=1; oscillator and data gaps=1",
        "halfplane_vertices": halfplane_checks,
        "four_step_max_weight_ratios": [str(m) for m in maxima],
        "finite_cylinder_vertices": total_vertices,
        "finite_strip_reports": strip_reports,
        "enumerated_local_two_cycles": local_cycles,
        "maximum_local_gate_energy_ratio": str(max_gate_ratio),
        "continuous_two_cycle_grid_max_gain": max_partial_gain,
        "two_cycle_unitarity_residual": max_unitarity_residual,
        "pure_error_formula_max_residual": error_formula_residual,
        "random_coherent_error_checks": random_error_checks,
        "maximum_random_distance_over_bound": max_error_ratio,
        "seed": 20261210,
        "limits": "No proof assistant, independent review, implementation bandwidth, physical experiment, or universal inference from finite strips. The remote top counterflow is explicitly retained.",
    }, indent=2))


if __name__ == "__main__":
    main()
