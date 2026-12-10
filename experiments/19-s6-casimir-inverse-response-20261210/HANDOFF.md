# Fifth autonomous campaign checkpoint

2026-12-10 17:28 UTC. Branch `research/s6-casimir-inverse-response-20261210`, isolated worktree `/home/User/worktrees/gedanken/s6-casimir-inverse-response-20261210`, live-main base `d1c5df6b0e459de9986e262daff93ed250a04170`. No governance, frozen science or previous campaign evidence changed. Remote commit verification is recorded separately in the retained final receipt under `/home/User/artifacts/gedanken/s6-casimir-inverse-response-20261210/` after pushing.

**Disposition: conditional inverse test archived; actual-material joint inverse problem remains blocked. No S6, S5, experimental reconciliation or actual-data incompatibility achieved.**

## Scientific result and boundary

The experiment is a Cu centimeter-scale, 12--50 Hz coil-transfer measurement. Latest exact v2, source archive, calibrations and full geometry were inspected. It does not measure Au thermal Casimir response. Raw complex trials and covariance were not present in the inspected archive; this is not a claim that the authors have no data. See [source/data audit](EXPERIMENT_AND_DATA.md) and [exact access manifest](SOURCE_MANIFEST.json).

The completed mathematical core in [standalone proof R1](IR01_BOUNDARY_SPECTRAL_INVERSE.md) replaces scalar response fitting by a boundary-derived **matrix** relaxation measure for a specified Ohmic magnetoquasistatic null class. Cross-port spectral weights are signed. Arbitrary finite-frequency cross data have reciprocal passive circuit completions if both diagonal resources are uncontrolled. This is not a model of the particular Cu square, much less microscopic Au. Two measured self budgets give an exact convex dual exclusion test, including measurement errors; all dual inequalities characterize a relaxed matrix-measure class. An exact two-frequency bound at the experimental 12/50 Hz ratio has a rational sum-of-squares certificate, so it does not rely on sampling a relaxation-time grid. A uniform-body volume bound gives a conservative 0.2396 s relaxation ceiling within the specified local Ohmic model.

The planar coil kernel exponentially suppresses high spatial wave numbers. Under an explicit bound on the difference of two reflection functions, a perturbation confined to q>=1000/m changes the h=42 mm field by <=about 1.2e-39 M tesla. Passivity alone does not supply that bound M. This locates a severe observable-domain gap; it neither constructs two microscopic Au theories nor prohibits a valid material-specific inference.

## Executed falsifier / failed explanation

[finite_disk_probe.py](finite_disk_probe.py) retains depth-dependent azimuthal currents, full 25 mm thickness, magnetic diffusion, finite radial boundary, the downward source orientation and positive magnetostatic/R forms. Radii 0.15/0.212/0.30 m, two mesh resolutions and an independent infinite-slab integral were computed. The small-disk sampled amplitude changes are about 0.2--1.9%; every sampled imaginary field keeps the Drude sign. This **fails** as an explanation of the paper's reported 11--28%/phase discrepancy. It is not the experimental square, and disks do not bound square mutual transfer by monotonicity. The paper already includes thickness and coil-size corrections; those are not our discoveries. Numerical mesh stability is not a rigorous continuum error certificate.

The conditional random-phase amplitude-subtraction bias is bounded by the subtracted background amplitude; it cannot explain the independently measured phase sign. Without the lock-in estimator settings it remains a diagnostic, not a correction to experimental data.

## Backcast and significance preservation

- Parent target: a boundary-consistent microscopic metal theory linking optical, evanescent and thermal force observables, or a robust experimentally discriminating incompatibility. A genuine solution could change metal-response inference; this campaign has not provided it.
- Decisive positive implication would require one material-specific Ward/FDT/sum-rule-preserving kernel, quantified uncertainty, common domain and actual supplied data. Independent material labels and exponentially separated q domains cannot be identified by the TE label alone.
- Decisive negative implication would require a dual inequality violated on actual common-domain observations under explicit physical assumptions. Cross-phase disagreement with one planar Drude calculation is not that theorem.
- Our reduction succeeds at a necessary prerequisite: identify the full measured port operator and the missing diagonal budgets before attempting a passivity-based inverse certificate. It loses the parent significance if advertised as an Au theory or universal metal no-go. Established Stieltjes, passive-network and convex-separation mathematics is not claimed new.
- Reopening the original target requires matched-material data or a controlled microscopic map, not more arbitrary passive fits. The source work of Wang is a useful surface-kernel model, not a complete Au theory; its charge/Coulomb response cannot be imported into a transverse coil experiment.

## Timestamped evidence sequence (UTC)

- 17:14: recovery recorded; live indexed/unindexed heads and preserved C01 packet pinned in [RECOVERY.md](RECOVERY.md).
- Before 17:24: exact Dhital v1/v2 and Wang primary texts inspected; source archive inspected; full finite-disk probe executed and saved. These entries are bounded by actual checkpoint time, not invented exact execution timestamps.
- 17:24--17:27: standalone inverse proof read and strengthened; exact interpolation/completion, rational dual and spatial-tail checks executed. Synthetic interpolation residual 3.79e-15; its diagonal mass cost about 407.5 illustrates the unconstrained-resource limitation.
- 17:28: this checkpoint prepared, before inference exhaustion. Review packet is prepared only. No external request sent and no independent review obtained.

## Reproduce and resume

No package installation or model inference is needed for these deterministic checks. Existing interpreter: `/home/User/numpy_venv/bin/python`, NumPy 2.4.2.

```bash
/home/User/numpy_venv/bin/python experiments/19-s6-casimir-inverse-response-20261210/inverse_checks.py
/home/User/numpy_venv/bin/python experiments/19-s6-casimir-inverse-response-20261210/finite_disk_probe.py
```

Scripts write JSON to stdout. Compare reported code hashes with [inverse checks](inverse_checks_receipt.json) and [boundary receipt](finite_disk_receipt.json). Inputs are in SI; interpolation/falsifier numbers are explicitly synthetic, not measurements. No additional CI covers this directory; inherited experiment 01--03 workflows do not validate it. Neither local PASS nor remote persistence is independent scientific validation.

First scientific resumption: obtain same-body complex mutual and both diagonal loading spectra, raw trials/calibration covariance and lock-in settings; derive certified budgets, then evaluate a continuous dual with an exact supremum. Separately, compute the actual square with receiver ferrite/calibration effects if reassessing its classical baseline. Do not repeat finite disks as a claimed explanation without materially new evidence. More finite-boundary numerics alone will not close the Au/Cu or q-domain gap. The closest full-proof priority comparison for the conditional certificate is unfinished; check network synthesis, matrix Stieltjes moment interpolation and coil-impedance inverse literature before any novelty claim.

For an independent challenge, provide [proof R1](IR01_BOUNDARY_SPECTRAL_INVERSE.md) and [copy-ready bounded prompt](REVIEW_PROMPT_IR01_R1.txt), optionally the two scripts/receipts. Exact SHA256 binding is in [review manifest](REVIEW_MANIFEST_IR01_R1.json). Prepared for manual owner relay only; Gemini has no session allowance. Return the actual report with reviewer identity/exposure and exact packet hashes. Do not interpret packet preparation as validation or publication readiness.
