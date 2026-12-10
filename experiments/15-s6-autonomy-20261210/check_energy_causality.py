#!/usr/bin/env python3
"""One-excitation diagnostics for Probe03; no universal proof from finite sizes."""
import hashlib
import json
import math
from pathlib import Path

import numpy as np


def main():
    results = []
    for length in (4, 8, 16, 32, 64, 128):
        j = np.arange(1, length)
        c = np.sqrt(j * (length - j)) / (2 * length)
        # Uniform register n=L: hopping is exactly J_x. The huge scalar
        # energy offset is removed because it contributes only global phase.
        one_excitation = np.diag(length * c, 1) + np.diag(length * c, -1)
        eigenvalues, vectors = np.linalg.eigh(one_excitation)
        final = vectors @ (np.exp(-1j * math.pi * eigenvalues) * vectors[0, :].conj())
        transfer_probability = float(abs(final[-1]) ** 2)
        assert abs(transfer_probability - 1) < 2e-12
        p = 2
        high_energy = length ** (p + 1) + length * float(sum(c))
        weight = 1 / high_energy
        assert 0.8 * length ** (-p - 1) <= weight <= length ** (-p - 1)
        assert abs(weight * high_energy - 1) < 1e-14
        assert max(c) <= 0.25 + 1e-15
        results.append({
            "sites": length,
            "register_value": length,
            "onsite_power": p,
            "transfer_time": math.pi,
            "transfer_probability_in_high_sector": transfer_probability,
            "high_sector_input_energy": high_energy,
            "mean_input_energy_both_messages": weight * high_energy,
            "receiver_signal_contrast": weight * transfer_probability,
            "local_second_register_moment": weight * length**p,
        })
    print(json.dumps({
        "status": "PASS: finite-size one-excitation diagnostics only",
        "numpy": np.__version__,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "units": "hbar=1, fixed energy/time reference",
        "cases": results,
        "scope": "Engineered conserved-register XX chain, not Bose-Hubbard or relativistic matter. Analytic SU(2) rotation and energy proof carry universal quantifiers.",
    }, indent=2))


if __name__ == "__main__":
    main()
