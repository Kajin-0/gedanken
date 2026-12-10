#!/usr/bin/env python3
"""Deterministic diagnostics, not a proof of all-time/phase-space positivity.

Run with an existing NumPy interpreter. No network, inference, or file writes.
The analytic proof is in PROBE02_POSITIVE_SNAPSHOTS.md, revision R1.
"""
import hashlib
import json
import math
import platform
from fractions import Fraction
from pathlib import Path

import numpy as np


def partial_transpose_b(rho):
    return rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)


def main():
    r, v, loops = 0.5, 0.5, 100
    amplitude = math.sqrt(math.pi / (4 * loops))
    spins = np.array([[1, 1], [1, -1], [-1, 1], [-1, -1]])
    rho1 = np.array([[0.5, r / 2], [r / 2, 0.5]])
    rho = np.kron(rho1, rho1)
    symplectic = np.array([[0, 1], [-1, 0]])
    sign = spins[:, 0] * spins[:, 1]

    # Exact rational certificate, using pi < 22/7, e^u - 1 <= u/(1-u).
    u = Fraction(11, 700)
    epsilon = u / (1 - u) + u / 2
    margin = Fraction(1, 16) - epsilon
    assert epsilon == Fraction(22979, 964600) and margin > 0

    # Phase-space-free B-matrix diagnostic on all four pulse edges.
    min_eigenvalue = 1.0
    for edge in range(4):
        for t in np.linspace(0.0, 1.0, 501):
            x, y = [(t, 0), (1, t), (1 - t, 1), (0, 1 - t)][edge]
            d = amplitude * np.column_stack((spins[:, 0] * x, spins[:, 1] * y))
            difference = d[:, None, :] - d[None, :, :]
            bmat = rho * np.exp(
                np.sum(difference**2, axis=2) / (8 * v)
                + 0.5j * (d @ symplectic @ d.T)
            )
            min_eigenvalue = min(min_eigenvalue, float(np.linalg.eigvalsh(bmat)[0]))
    assert min_eigenvalue > float(margin)

    phase = np.exp(0.25j * math.pi * sign)
    target = phase[:, None] * rho * phase.conj()[None, :]
    ppt = np.linalg.eigvalsh(partial_transpose_b(target))
    assert np.max(np.abs(ppt - np.array([-1, 5, 5, 7]) / 16)) < 1e-13

    # Independently integrate the displaced thermal coordinate kernel.
    # y = (d_q-e_q) + sqrt(2/v) t removes the Gaussian exp(-t^2).
    rng = np.random.default_rng(20261210)
    nodes, weights = np.polynomial.hermite.hermgauss(64)
    quadrature_error = 0.0
    for variance in (0.5, 1.0, 2.0):
        for _ in range(80):
            d, e = rng.uniform(-0.5, 0.5, (2, 2))
            q, p = rng.uniform(-1.5, 1.5, 2)
            y = d[0] - e[0] + math.sqrt(2 / variance) * nodes
            phase_y = (
                -p * y
                + d[1] * (q + y / 2 - d[0] / 2)
                - e[1] * (q - y / 2 - e[0] / 2)
            )
            gaussian_q = math.exp(-(q - (d[0] + e[0]) / 2) ** 2 / (2 * variance))
            integrated = (
                gaussian_q
                / math.sqrt(2 * math.pi * variance)
                * math.sqrt(2 / variance)
                / (2 * math.pi)
                * np.sum(weights * np.exp(1j * phase_y))
            )
            z = np.array([q, p])
            direct = (
                np.exp(-np.sum((z - (d + e) / 2) ** 2) / (2 * variance))
                / (2 * math.pi * variance)
                * np.exp(-1j * ((d - e) @ symplectic @ z) + 0.5j * (d @ symplectic @ e))
            )
            quadrature_error = max(quadrature_error, float(abs(integrated - direct)))
    assert quadrature_error < 2e-13

    # Check the Weyl-word phase and exact-return claim in a different representation.
    # This tests its action on the vacuum, not operator norm on a truncated CCR.
    fock_results = []
    for cutoff in (12, 20, 32):
        annihilation = np.diag(np.sqrt(np.arange(1, cutoff)), 1)
        qop = (annihilation + annihilation.T) / math.sqrt(2)
        pop = (annihilation - annihilation.T) / (1j * math.sqrt(2))

        def displacement(dq, dp):
            eigenvalues, vectors = np.linalg.eigh(dp * qop - dq * pop)
            return (vectors * np.exp(1j * eigenvalues)) @ vectors.conj().T

        vacuum = np.eye(cutoff, dtype=complex)[:, 0]
        branch_vectors = []
        max_return_error = 0.0
        for sa, sb in spins:
            word = (
                displacement(0, -amplitude * sb)
                @ displacement(-amplitude * sa, 0)
                @ displacement(0, amplitude * sb)
                @ displacement(amplitude * sa, 0)
            )
            final = np.linalg.matrix_power(word, loops) @ vacuum
            expected = np.exp(0.25j * math.pi * sa * sb) * vacuum
            max_return_error = max(max_return_error, float(np.linalg.norm(final - expected)))
            branch_vectors.append(final)
        # Trace over C, retaining all four spin blocks.
        overlaps = np.array([[np.vdot(t, s) for t in branch_vectors] for s in branch_vectors])
        reduced = rho * overlaps
        error = float(np.linalg.norm(reduced - target, ord=2))
        assert max_return_error < 2e-10 and error < 2e-10
        fock_results.append({
            "cutoff": cutoff,
            "vacuum_return_vector_error": max_return_error,
            "qubit_output_operator_error": error,
            "minimum_partial_transpose_eigenvalue": float(np.linalg.eigvalsh(partial_transpose_b(reduced))[0]),
        })

    # Local filtering/preparation exposes nonpositivity of the represented update.
    negative_eigenvalue = (math.exp(-amplitude**2 / (2 * v)) - 1) / (4 * math.pi * v)
    assert negative_eigenvalue < 0
    report = {
        "status": "PASS: deterministic diagnostics; analytic proof remains separate",
        "python": platform.python_version(),
        "numpy": np.__version__,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "units": "[q,p]=i; free oscillator energies in hbar*omega",
        "parameters": {"r": r, "thermal_variance": v, "loops": loops, "pulses": 4 * loops, "amplitude": amplitude},
        "rational_perturbation_bound": str(epsilon),
        "rational_positivity_margin": str(margin),
        "sampled_B_minimum_eigenvalue": min_eigenvalue,
        "edge_samples_per_edge": 501,
        "partial_transpose_eigenvalues": ppt.tolist(),
        "coordinate_kernel_checks": 240,
        "coordinate_kernel_quadrature_max_error": quadrature_error,
        "fock_diagnostics": fock_results,
        "post_intervention_A_Wigner_minimum_eigenvalue_at_origin": negative_eigenvalue,
        "max_oscillator_energy": v + amplitude**2,
        "random_seed": 20261210,
        "limitations": "No formal proof assistant, independent reviewer, continuum physical device, or CI for this campaign. Grids and Fock truncations do not prove universal claims.",
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
