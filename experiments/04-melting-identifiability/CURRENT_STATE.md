# Microscopic Identifiability and Analytical Prediction of Equilibrium Melting

Date: 2026-12-07. Exploratory theory checkpoint. No publication or priority claim. No new spending. No author-identifying information in research text.

## Objective and stopping rule

Determine whether static microscopic descriptors uniquely identify equilibrium melting, quantify the irreducible error when they do not, and then seek sufficient information or controlled analytical bounds. Target a substantial, independently falsifiable result rather than a new fitted melting criterion. Do not claim an exact solution for arbitrary compounds. Stop or redirect if the result is already known or quantitatively negligible.

## Assumptions and scope

Classical identical particles in 3D, stable tempered isotropic pair potential v0, fixed pressure P, periodic reference crystal with finite basis and locally finite shell-distance set D. The reference is a T=0 enthalpy minimizer at P. Assume an isolated first-order solid/liquid coexistence at T0>0, positive entropy jump per particle ds, and differentiable phase free-energy branches for admissible small potential perturbations, persisting as equilibrium phases without intervening phases. These are hypotheses, not an existence proof for a continuum crystal or its melting transition. The reference crystal need not have the same density as the finite-temperature crystal.

Define the radial pair measure mu_a(B) = lim (1/N) E_a[sum_{i<j} 1(r_ij in B)] at coexistence for phase a. In the usual homogeneous/radially averaged notation d mu_a = 2 pi rho_a r^2 g_a(r) dr. Assume locally finite, absolutely continuous measures at T0 (no rigid distance constraints). Let nu = mu_l - mu_s. Let J be a bounded open radial set avoiding D, with closure away from D and r=0. w is a smooth compactly supported function on J, 0 <= w <= 1, and lambda >= 0 has energy units.

## Derivation: static invisibility and melting response

Set v_lambda = v0 + lambda w. All derivatives of w vanish at every distance in D. Every finite-order static displacement/strain derivative of the reference energy is unchanged; the complete harmonic dynamical matrix and all local force constants are identical, as are reference energy and pressure. The reference enthalpy remains a global minimizer: the perturbation is nonnegative for every configuration and exactly zero at the reference. Stability and tempering are preserved by a bounded, nonnegative, compactly supported addition. This is a C-infinity construction, not a real-analytic all-orders potential construction. It does not preserve finite-temperature phonon renormalization, quantum zero-point energy, defect energies, or a finite region of arbitrary homogeneous strain independent of w.

Use Gibbs free energy per particle g_a. In a differentiable phase, partial_lambda g_a = integral w d mu_a, and partial_T g_a = -s_a. Implicit differentiation of g_l-g_s=0 yields

    dT_m/dlambda at 0+ = (integral w d nu)/ds.

This is Hamiltonian Gibbs-Duhem integration, established by Sturgeon and Laird (2000), not original.

### Conditional identifiability theorem

If nu is nonzero off D, there exists a nonnegative smooth compactly supported w in some bounded interval avoiding D with integral w d nu != 0. Proof: D is locally finite, its complement is a countable union of open intervals, and finite signed Radon measures are separated by smooth compactly supported tests; decompose a signed test into a difference of nonnegative smooth tests using a nonnegative smooth dominating envelope. Normalize the successful test to <=1. The above derivative is nonzero, so for sufficiently small positive lambda the coexistence temperature differs despite exact equality of every static local derivative and preservation of the classical ground-state crystal. Thus no universal map using only these static reference data can be exact on any admissible class containing the constructed pair.

Sufficient physical condition: if rho_l != rho_s and mu_a([0,R])/(2 pi R^3/3) -> rho_a as R -> infinity (large-ball neighbor-count law), then nu is nonzero. Absolute continuity gives nu(D)=0. Hence a shell-avoiding perturbation exists. This uses a stated large-ball assumption; it does not guarantee the perturbation is within a prescribed short interaction range. Equal densities require a separate test of nu. If nu=0, first-order pair perturbations are blind; higher correlations or higher response order may matter.

### Sharp local ambiguity over bounded perturbations

For fixed J, write nu=nu_plus-nu_minus as Jordan decomposition. Over w in C_c^infty(J), 0<=w<=1, the infimum and supremum of integral w d nu are -nu_minus(J) and nu_plus(J). Radon regularity and smooth approximation of positive/negative sets prove sharpness (supremum may not be attained). Consequently the diameter of attainable one-sided first-order melting slopes is |nu|(J)/ds. For a predictor depending only on the identical static data and a known perturbation amplitude lambda, any two fixed smooth near-extremizers yield a worst-case absolute error >= half their melting-temperature separation. For the resulting worst-case error E(lambda), liminf as lambda->0+ of E(lambda)/lambda >= |nu|(J)/(2 ds), provided all those perturbations remain admissible. This lower bound uses fixed near-extremizers before taking the small-amplitude limit; no uniform remainder or finite-lambda sharpness is assumed. Units: nu is pairs per particle, ds is energy per particle per kelvin, lambda is energy. This is an information bound, not an absolute melting-temperature prediction.

For radial densities the sensitivity kernel is K(r)=2 pi r^2 [rho_l g_l(r)-rho_s g_s(r)]/ds. Do not omit the distinct phase densities at fixed P. Testable slope sign and magnitude follow from independently measured or computed pair correlations and latent entropy at coexistence, without fitting perturbed melting data. Colloids with tunable pair potentials are a possible validation platform; no actual experiment or simulation has been performed.

## Claim ledger

- Standard microscopic free-energy crossing and Hamiltonian coexistence derivative: established prior art.
- Static invisibility with nonnegative shell-avoiding smooth pair bump and conditional nonidentifiability: derived here, conditional on phase regularity and nonzero radial pair contrast; novelty unverified.
- Local total-variation/minimax bound: derived here by standard measure duality; novelty and practical strength unverified.
- Arbitrary actual Coulomb compounds, quantum nuclear ground-state equivalence, all-order analytic potentials, universal closed form, finite-amplitude lower bound, and independently verified numerical predictions: NOT established.
- Diagram in discussion is schematic only; exact construction is defined by the equations above.

## Initial literature ledger and collision boundary

1. Sturgeon and Laird, Phys. Rev. B 62, 14720 (2000), https://doi.org/10.1103/PhysRevB.62.14720 ; https://arxiv.org/abs/cond-mat/0006390 . Explicit mechanical fitting vs melting mismatch and parameter-dependent coexistence response. Strong collision with broad original idea.
2. Henderson, Phys. Lett. A 49, 197 (1974), https://doi.org/10.1016/0375-9601(74)90847-0 ; rigorous modern discussion https://arxiv.org/abs/1903.03317 . Full equilibrium correlation inverse problem, not static shell data.
3. Pedersen et al., Nat. Commun. 7, 12386 (2016), https://doi.org/10.1038/ncomms12386 . Hidden scale invariance, anchored coexistence predictions.
4. Wang et al., J. Chem. Phys. 153, 124106 (2020), https://ui.adsabs.harvard.edu/abs/2020JChPh.153l4106W/abstract . Practical inverse pair-statistics ambiguity.
5. Melting Is Well-Known, but Is It Also Well-Understood? Chem. Rev. (2023), https://doi.org/10.1021/acs.chemrev.3c00489 .
6. Breadth versus depth: Interactions that stabilize particle assemblies to changes in density or temperature (2016), https://doi.org/10.1063/1.4942117 . Ground-state inverse design vs thermal stability.
7. Inverse Thermodynamics: Designing Interactions for Targeted Phase Behavior (2025), https://doi.org/10.1021/acs.jpcb.5c04056 . Targeted phase behavior via designed potentials.

Initial search only; no exhaustive priority clearance. Read full closest works before manuscript consideration.

## Next decision gates

1. Establish explicit pair-potential witness with actual coexistence data or rigorous phase existence. Do not conflate a two-state toy model with continuum melting. Choose a reproducible baseline (e.g. a classical Lennard-Jones crystal/liquid at specified P); verify reference shell geometry, stability, phase selection and independent free energy. Freeze perturbation from baseline correlations only, then test held-out positive amplitudes. Use zero-cost sources/CPU and record uncertainty.
2. Quantify short-range ambiguity, with bounded force/curvature as well as energy so near-shell arbitrarily steep bumps do not artificially inflate the result. Seek sharp constrained dual certificates and finite-amplitude error bounds. Compare against known potential fitting/inverse thermodynamics.
3. Pursue constructive side: determine which additional nonlocal data close the ambiguity, and derive certified free-energy/melting intervals without fitting experimental melting values. Explore multispecies and quantum extensions separately.
4. GO for theory only. NO-GO for manuscript until a quantitatively material result, explicit validity checks, literature collision audit, and adversarial review are complete. No CI or numeric validation claimed for this analytic note.

## Continuation checkpoint — weak collective interactions and fluctuation control (2026-12-07)

Read [WEAK_INTERACTION_AND_CURVATURE.md](WEAK_INTERACTION_AND_CURVATURE.md) next. Conditional FCC shell-invisible family with constant integrated weight, vanishing uniform C2 norm, nonzero limiting coexistence derivative under annular decorrelation and density jump. Response derivative only, no finite-shift discontinuity claim. Exact second-order fluctuation identity yields conditional finite-amplitude certificate with uniform pure-phase residual variance, positive latent entropy and branch persistence. Six range quadratures and finite-state derivative arithmetic check executed, not material validation. Highest-priority next proof: uniform control or obstruction, then explicit finite-range physically admissible witness and independent phase data. Literature/novelty unresolved; GO for theory, NO-GO for manuscript. No CI certification.

## Mandatory chronological provenance

Read [RESEARCH_LOG.md](RESEARCH_LOG.md) before resuming. Append UTC-dated positive results, negative findings, failed or abandoned routes, prior-art collisions, unresolved proof obligations, verification and next falsifiable tests after each substantive session. Correct historical errors through dated addenda. Preserve derivation files and sync this state; do not claim manuscript readiness or numerical material validation prematurely. The 2026-12-07 independent replay reproduced all six quadrature rows and finite partition-sum derivative values at recorded precision. No change to the scientific claims or next proof gate.

## Latest checkpoint — finite-amplitude obstruction (2026-12-07 20:33:33 UTC)

Read [FINITE_AMPLITUDE_KAC_LIMIT.md](FINITE_AMPLITUDE_KAC_LIMIT.md) and its timestamped RESEARCH_LOG.md entry. Shrinking shell notches enable direct comparison to positive-type Kac potentials via a grand canonical insertion bound for a narrower hard-core, finite-range baseline class. Conditional on thermodynamic limit hypotheses, finite-amplitude free-energy shift tends to lambda d^3 rho^2/2 despite exact static lattice equality and vanishing uniform C2 perturbation. Reference zero-temperature and infinite-range limits do not commute. **Negative:** baseline affine coexistence becomes strictly convex in limiting equilibrium density; no unique shifted melting temperature established. Do not conflate the limiting density equation of state with structural melting or finite-R phase morphology. Earlier fixed-width tail remains only a response result. Six numerical notch-deficit quadratures executed; not a physical material simulation. Novelty unresolved. Priority: fixed-range, physically constrained witness and two-sided free-energy certificates; targeted novelty audit of the finite-amplitude obstruction and zero-T noncommutation. GO for theory; NO-GO for manuscript. No CI certification.

## Latest checkpoint — analytic information sufficiency (2026-12-07 20:39:03 UTC)

Read [ANALYTIC_INFORMATION_CERTIFICATE.md](ANALYTIC_INFORMATION_CERTIFICATE.md) and timestamped log. Conditional complementary theorem: bounded exponentially weighted strip-analytic pair-potential differences admit a sharp Blaschke-product envelope from exact shell-specific finite jets. Finite coverage, hard-core packing and entropy-gap lower bound yield nonperturbative melting-difference certificate 2M(C Q^m+C_tail)/s_min with Q<1, subject to equilibrium phase selection. Nonnegative difference improves factor 2 to 1. Finite data remain non-identifying exactly; all-order analytic equality at one point identifies the potential. Illustrative computations reproduced by standard Python; not real-material parameters. Independently certified analytic prior, exact shell values, known baseline phase crossing, latent entropy bound and absence of phase preemption are strong requirements. No actual finite-range material witness yet; strict compact support incompatible with analyticity. Priority: noisy-data robustness, physically realistic prior and soft-core extension, actual material witness, and separate Kac noncommutation novelty audit. GO for theory; NO-GO for manuscript. No CI certification.

## Latest checkpoint — quantum and soft-core transfer (2026-12-07 20:45:12 UTC)

Read [QUANTUM_SOFT_CORE_CERTIFICATE.md](QUANTUM_SOFT_CORE_CERTIFICATE.md) and timestamped log. Superstability and summable cell-envelope row bounds replace geometric hard core by energy-relative bound eta<1; common-domain quantum form sandwich and Gibbs monotonicity give exact finite-amplitude reference-temperature scaling bounds, then melting-difference certificate conditional on reference enthalpy/entropy bounds and valid phase selection. Explicit LJ constants illustrative, extremely conservative at low derivative orders. Quantum curvature requires Kubo-Mori covariance; ordinary variance substitution disproved in a two-level model but remains conservative as a sum upper bound. Nonnegative analytic perturbation positive a.e. strictly raises finite-N quantum ground-state energy despite matched finite-order static data. Numerical checks executed, not physical validation. No general Coulomb/electronic many-body result; no certified material analytic prior or actual coexistence witness. **Priority change:** stop merely extending certificates with inaccessible exact data; seek actual finite-range model perturbation and independent phase correlations/free energies with held-out validation, or a scoped exactly solvable model witness. Preserve Kac track separately. GO for theory; NO-GO for manuscript. No CI certification.

## Latest checkpoint — physical finite-range witness pilot (2026-12-07 20:59:42 UTC)

Read [HARD_SPHERE_PILOT_PROTOCOL.md](HARD_SPHERE_PILOT_PROTOCOL.md), [HARD_SPHERE_PILOT_RESULT.md](HARD_SPHERE_PILOT_RESULT.md), [HARD_SPHERE_BASELINE_REPAIR.md](HARD_SPHERE_BASELINE_REPAIR.md), and the timestamped log. Executed 24 independent C++ NPT chains (18 pilot, six baseline repair), 324,000 production sweeps, 32,400 sampled frames. Shell-invisible finite-range nonnegative bump preserves close-packed FCC classical ground enthalpy. Independent N=108 benchmark v_s=.97580, v_f=1.07611 (the extra dot in the log is a typographical error), p*=10.9216(18). Pilot fluid +9.68% volume bias, compression drift; reject equilibrium free-energy and melting estimates. Repair mean volumes agree within 1%, but 2/6 chains fail frozen per-chain drift threshold; no endpoint repair simulations. Sampled perturbation contrast remains negative, descriptive only. No validated melting shift. Source, chain-level results and raw SHA256 checksums in repo; all raw CSVs plus analysis delivered in conversation archive, not stored as repo bytes. Priority: benchmark-density NVT convergence, autocorrelation and rotation-invariant order, independently calibrated free-energy crossing with established enhanced sampling and finite-size scaling. Do not relax gates, overclaim sign, or extend certificates with inaccessible priors. GO for theory and improved physical test; NO-GO for manuscript. No CI certification.

## Latest checkpoint — benchmark-density NVT response (2026-12-07 21:17:57 UTC)

Read [NVT_RESPONSE_PROTOCOL.md](NVT_RESPONSE_PROTOCOL.md), [NVT_RESPONSE_RESULT.md](NVT_RESPONSE_RESULT.md), and the timestamped log. Twelve independent NVT chains, 480,000 production sweeps, 24,000 recorded frames at N=108 published reference phase volumes, original bump and x=0,.06. All four groups passed frozen split Rhat/ESS and rotationally invariant Q6 separation screen. Baseline contrast -.198484 (descriptive chain SE .00330945); BAR fixed-volume differential response -.01219787 kBT/particle (descriptive jackknife SE .00016640), baseline linear prediction within 2.37%. This is a supported phase-initialized Helmholtz response, not validated Gibbs coexistence shift. Fluid endpoint minimum ESS 107.28 and few chains limit certainty; prior NPT gates remain failed. Source/analysis blob identity verified, raw data and full diagnostics in conversation archive, checksums and complete summaries in repo. Derived local volume-relaxation identity. Next: compatible phase-calibrated NPT joint W,V reweighting and held-out crossing, then N>=256 and competing phases. Do not claim equilibrium melting, absolute T_m, priority, or manuscript readiness until gates pass. No CI certification.
