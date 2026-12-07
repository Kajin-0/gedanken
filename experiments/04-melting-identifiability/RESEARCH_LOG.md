# Research log — equilibrium melting identifiability

Append-only chronological scientific record. Times below are UTC; retrospective entries use verified Git commit timestamps rather than invented discovery times. The live scientific state is in CURRENT_STATE.md. This log is internal research provenance, not manuscript material.

## Operating rules (adopted 2026-12-07)

- Every substantive research session must append a dated UTC entry before completion. Record the research question, exact assumptions, positive results, negative results or counterexamples, unresolved attempts, prior-art collisions, reproducible checks, limitations, decision and next falsifiable test. Distinguish a disproved claim from an unproved claim and a failed experiment from one not performed.
- Cite exact derivation files and verification records; retain relevant code, input parameters, units, raw outputs and provenance for load-bearing computations. No fabricated execution, novelty, or validation. Use commit timestamps for retrospective entries and correct earlier errors with dated addenda, not deletion or silent rewriting.
- Synchronize CURRENT_STATE.md after each substantive advance, and verify persistence from remote. Keep the existing branch isolated; respect repository AGENTS.md, concurrent changes and frozen tracks.
- Prioritize highly significant, analytically rigorous, experimentally falsifiable research. Explore unusual directions, but abandon or redirect weak, refuted, redundant or prior-art-colliding claims. No publication-volume objective, no unsupported priority claims, no identifying information or repository-internal identifiers in public manuscripts, no new spending. Manuscript gate requires substantial validated contribution and adversarial novelty audit.

## 2026-12-07 20:17:56 UTC — foundation and static-information obstruction

Source: CURRENT_STATE.md, commit 93b4d22b2a06a1c68d36032d4ef979f73bec6a66.

**Positive (conditional analytical):** Nonnegative smooth pair-potential perturbations supported between reference crystalline shells preserve the static lattice energy, all local derivatives and the classical reference ground-state minimizer. With persistent differentiable first-order coexistence and unequal radial pair measures, some such perturbation changes melting temperature. Derived the sharp first-order response diameter in the bounded smooth perturbation class and the associated asymptotic minimax lower bound via signed-measure total variation.

**Negative / scope restrictions:** No general closed-form melting solution derived. All-orders local equality for smooth functions does not establish the corresponding result for globally real-analytic potentials; full quantum equivalence and actual Coulomb compounds are not covered. The ordinary Hamiltonian Gibbs–Duhem derivative and broad mechanical-fitting versus melting mismatch are established prior art (Sturgeon and Laird, 2000). No continuum melting witness, phase-existence proof, or numerical material data obtained. No absolute melting-temperature prediction.

**Decision:** GO for a sharpened information obstruction and constructive sufficiency/bounds; NO-GO for a manuscript on the current evidence.

## 2026-12-07 20:23:33 UTC — weak collective tail and fluctuation hierarchy

Source: WEAK_INTERACTION_AND_CURVATURE.md, commit 988df5f910344de9435ee9fcfef04ccbfdb60f5e. Canonical state synchronized at 2026-12-07 20:23:47 UTC, commit 5c8c62a18014d71a5b7639081b57362e4dbefeab.

**Positive (conditional analytical):** FCC shell-invisible nonnegative tail with normalized integrated weight and uniform energy, force and curvature differences O(R^-3), O(R^-2), O(R^-1). Assuming finite-temperature annular decorrelation and nonzero density jump, limiting melting-response derivative equals d^3(rho_l-rho_s)/(2 ds), equivalently -(d^3 rho_l rho_s/2) dT_m/dP. Exact coexistence curvature expressed as a difference of residual enthalpy/perturbation variances under pure-phase NPT assumptions. A uniform residual-variance bound, positive entropy gap and persistent phase branches imply a quadratic finite-amplitude error certificate.

**Negative / limitations:** This is a response-derivative obstruction, NOT yet a discontinuity of the finite-amplitude melting temperature. No justified interchange of the range and perturbation-amplitude limits. Equal-density case gives zero for this limiting mechanism. Annular decorrelation unproved for actual selected crystal; ordinary Kac results cannot simply be imported to oscillatory shell-notched potentials. Third derivative convergence not established. Baseline variance alone cannot certify an interval-wide bound. No matched coexistence RDF dataset retrieved; no material witness run. Kac limits, thermodynamic inverse design, and coexistence integration are strong prior-art boundaries.

**Numerical checks:** Six dimensionless quadratures (R=2,4,8,16,32,64); sampled maxima agree with predicted scaling, not rigorous numerical suprema. Finite two-sector partition-sum derivative check at h=0.001: absolute first- and second-derivative discrepancies 2.7661e-8 and 3.1103e-8; algebraic sanity test only, not continuum melting. Replay code and complete values in source note.

**Decision:** GO for uniform finite-amplitude control or obstruction, and independently for a physically constrained fixed-range witness. NO-GO for manuscript; novelty and material significance unresolved.

## 2026-12-07 — independent numerical replay and governance checkpoint

The same six-range quadrature and two-sector partition-sum code was rerun in Python/NumPy/SciPy in the current session. All 24 recorded table quantities (six rows, four reported numerical columns) match at their displayed eight-decimal precision. Reference T=1.080768081521184, first derivative=0.3951987711005876, second derivative=-0.11382751739465197. Central differences at h=0.001: 0.39519879876170894 and -0.11382754849798005. No new continuum phase evidence. Normalization uses the same quadrature and is not an independent test. Entry creation time is the Git commit timestamp; exact discovery time was not recorded.

**Next test:** Attempt a uniform pure-phase residual-variance or free-energy bound for the shell-notched family. If unavailable, derive a precise obstruction and pivot to a bounded-range, force/curvature-constrained witness using independent coexistence correlations. Continue constructive analytical interval/sufficiency research in parallel conceptually. Retain unsuccessful branches with explicit reasons; do not convert an unproved claim into an asserted negative theorem.
