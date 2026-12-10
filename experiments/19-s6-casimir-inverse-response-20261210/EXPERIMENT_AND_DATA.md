# Primary experiment and data boundary

2026-12-10. Exact primary downloads/hashes in SOURCE_MANIFEST.json; raw material retained privately under `/home/User/research/gedanken-s6-casimir-inverse-response-20261210/`. No full articles are committed.

Dhital et al., [2611.25856v2](https://arxiv.org/abs/2611.25856v2), 9Dec2026, PRA114:062805: latest abstract/version verified; unversioned HTML servedv1. Exactv1/v2 text comparison found minor corrections. SectionsII--VII inspected, not just the abstract.

| Reported input | Value/scope |
| --- | --- |
| Material/plate | Cu alloy101;30x30cm; thickness25mm |
| Temperature/conductivity |296K;5.77e7S/m; reported conductivity uncertainty0.15% |
| Frequencies |12,15,20,25,50Hz |
| Heights/lateral distances |h42--62mm; x42--62mm |
| Source/sensor |85-turn emitter;500-turn ferrite-core sensor; radii<=2.7mm |
| Moment/effective sensor area |2.98e-3Am^2;2.490e-2m^2 |
| Calibration |DC Gaussmeter and AC solenoid; phase reference without plate; RC/RL sign checks |
| Examples of uncertainty |203+/-3nT;93+/-0.6nT;67% confidence;0.02degree systematic phase |
| Background |21nV amplitude, reported random phase; scalar subtraction |
| Comparison |finite thickness included; reported11--28% amplitude difference and opposite imaginary-field sign |

Those are reported measurements/uncertainties, not independently validated observations. The [source archive](https://arxiv.org/src/2611.25856v2) was inspected without executing it: TeX,README and eight PostScript figures; no raw trial/calibration/covariance tables found. Full reported grids are graphical. No author contact or data request dispatched. The earlier [2508.10534v1](https://arxiv.org/abs/2508.10534v1) amplitude study was accessed at primary HTML/metadata scope; it is not an independent supplied dataset.

## Consequences for this inverse task

The authors include finite coil and thickness estimates. They explicitly discuss finite lateral size, so it would be false to claim it was entirely omitted. Their stated dismissal appeals to tiny vacuum k0 r. That parameter alone does not control quasistatic lateral-boundary effects, which also depend on h/L, x/L, thickness and magnetic diffusion. Our finite-disk probe tests this issue, but cannot replace the experimental square plate or calibrations. Its negative result does not support reconciliation: it keeps the imaginary-field sign and yields percent-scale corrections in the tested geometries.

A second conditional preprocessing test needs no Gaussian noise assumption. If a displayed amplitude is |S+N|, E[N]=0 and E|N|=nu, Jensen and triangle inequalities give |S|<=E|S+N|<=|S|+nu. Subtracting nu therefore has downward bias between0 andnu. For the quoted21nV and subtracted examples360nV/2152nV, that possible relative correction is at most5.83%/0.98%. It cannot change the separately measured phase sign. Whether this estimator model matches the actual lock-in averaging cannot be decided without raw settings/trials. It is not an explanation of the discrepancy.

The copper low-frequency transfer is not a direct measurement of Au, nanometer q, or imaginary-frequency reflection. A shared microscopic response requires a material-specific map; sharing the label “TE evanescent” supplies none. No experimental incompatibility certificate or actual-Au alternative pair is claimed here.

## Microscopic surface source

Jian-Sheng Wang, [2502.10656v1](https://arxiv.org/abs/2502.10656v1), PRB111:245404(2025): retained full HTML; current/contact terms, Sec.IV.1--IV.4, Eq.(31)--(34), Eq.(54) and surface/charge-response discussion inspected. It uses a simple-cubic tight-binding surface Green-function model with phenomenological broadening and Au-motivated parameters, not a complete ab-initio Au surface theory. Static gauge invariance is a **row-sum** condition, not vanishing of every layer entry. The reported residual magnetic estimate b~4.8e-6 gives static TE reflection~−1.2e-6, too small for its proposed Casimir resolution. Its surface charge/Coulomb effects cannot be substituted for the measured transverse coil transfer. No new audit of its entire numerical implementation or Ward-preserving broadening scheme was performed.

Required data for a real joint test: complex raw coil voltages and source-current phases, trial/calibration covariance and lock-in averaging; exact placement relative to plate edges; source/sensor diagonal loading or noise spectra with/without the same plate; matched-material optical/evanescent/Casimir sample information; and a justified microscopic/boundary kernel spanning those domains. Their absence blocks an experimental exclusion claim, not the conditional mathematical results below.
