#!/usr/bin/env python3
"""Exact finite-word and rational heating diagnostics, not an algebra-type proof."""
import hashlib
import json
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path


def left(i, word):
    return word[1:] if word and word[0] == i else (i,) + word


def right(i, word):
    return word[:-1] if word and word[-1] == i else word + (i,)


def main():
    shells, words = [[()]], [()]
    for n in range(1, 11):
        new = [w + (i,) for w in shells[-1] for i in range(3) if not w or w[-1] != i]
        assert len(new) == 3 * 2 ** (n - 1)
        shells.append(new)
        words.extend(new)
    counts = Counter(map(len, words))
    commutation_checks, length_checks = 0, 0
    for w in words:
        for i in range(3):
            assert left(i, left(i, w)) == w
            assert right(i, right(i, w)) == w
            assert abs(len(left(i, w)) - len(w)) == 1
            assert abs(len(right(i, w)) - len(w)) == 1
            length_checks += 2
            for j in range(3):
                assert left(i, right(j, w)) == right(j, left(i, w))
                commutation_checks += 1

    # Exact rational radial channel, derived independently from word enumeration.
    distribution = [Fraction(1)]
    reports = []
    for n in range(1, 61):
        after = [Fraction(0)] * (n + 1)
        for radius, p in enumerate(distribution):
            after[radius] += p / 2
            if radius == 0:
                after[1] += p / 2
            else:
                after[radius - 1] += p / 6
                after[radius + 1] += p / 3
        assert sum(after) == 1
        distance = sum(r * p for r, p in enumerate(after))
        energy = sum(r * r * p for r, p in enumerate(after))
        assert distance >= Fraction(n, 6)
        assert energy >= Fraction(n * n, 36) and energy <= n * n
        distribution = after
        if n in (1, 2, 5, 10, 20, 40, 60):
            reports.append({"steps": n, "mean_distance": float(distance), "mean_energy": float(energy),
                            "analytic_energy_lower": n * n / 36, "analytic_energy_upper": n * n})

    # Compare the first six radial distributions with the full lazy group walk.
    full = {(): Fraction(1)}
    radial = [Fraction(1)]
    for n in range(1, 7):
        new = {}
        for w, p in full.items():
            new[w] = new.get(w, Fraction(0)) + p / 2
            for i in range(3):
                v = left(i, w)
                new[v] = new.get(v, Fraction(0)) + p / 6
        full = new
        actual = [sum(p for w, p in full.items() if len(w) == r) for r in range(n + 1)]
        expected = [Fraction(0)] * (n + 1)
        for r, p in enumerate(radial):
            expected[r] += p / 2
            if r == 0:
                expected[1] += p / 2
            else:
                expected[r - 1] += p / 6
                expected[r + 1] += p / 3
        assert actual == expected
        radial = expected

    # Partition-series diagnostics. Finiteness for all beta follows analytically.
    partition = []
    cutoff = 256
    for beta in (0.02, 0.05, 0.1, 0.5, 1.0):
        partial = 1 + math.fsum(3 * 2.0 ** (n - 1) * math.exp(-beta * n * n) for n in range(1, cutoff + 1))
        log_first_tail = math.log(3) + cutoff * math.log(2) - beta * (cutoff + 1) ** 2
        ratio = 2 * math.exp(-beta * (2 * (cutoff + 1) + 1))
        assert ratio < 1
        log_tail_bound = log_first_tail - math.log1p(-ratio)
        partition.append({"beta": beta, "partial_Z": partial, "cutoff": cutoff,
                          "log_analytic_geometric_tail_bound_float_evaluation": log_tail_bound})
    print(json.dumps({
        "status": "PASS: exact finite group operations and rational channel checks",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "units": "H=word length squared, fixed energy unit",
        "words_through_length10": len(words),
        "shell_counts": dict(sorted(counts.items())),
        "left_right_exact_commutation_checks": commutation_checks,
        "length_and_sqrt_energy_transfer_checks": length_checks,
        "rational_radial_steps_checked": 60,
        "full_group_vs_radial_steps_checked": 6,
        "heating": reports,
        "partition_diagnostics": partition,
        "limits": "Does not verify von Neumann factor classification, universal filtration theorem, MIP*=RE, or local-affiliation factor theorem. No finite table in this model claimed outside tensor-correlation closure. Floating partition evaluations are not interval certificates.",
    }, indent=2))


if __name__ == "__main__":
    main()
