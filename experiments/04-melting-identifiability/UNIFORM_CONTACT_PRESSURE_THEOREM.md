# Uniform near-contact pressure comparison and transition localization

2026-12-07 UTC. Builds on NEAR_CONTACT_THEOREM.md, not on the earlier failed NPT calibration. Distinct from the frozen wider numerical bump. No new spending or particle simulations.

## 1. Statement, units and model

Reduced length unit sigma (baseline hard diameter), dimensionless chemical potential mu=log z with thermal wavelength absorbed into reduced activity z, pressure Pcal=beta P sigma^3. Use a periodic cube Lambda of side >2(1+e), hard spheres in 3D, e>0, q>=0 nonzero smooth compactly supported in (0,1), x=beta lambda>=0. Pair Boltzmann factor B_e(r)=0 for r<1, exp[-x q((r-1)/e)] for r>=1, so B_e=1 outside collar. Define h(t)=1-exp[-x q(t)], I(x)=integral_0^1 h(t) dt, and the comparator hard sphere factor B_b=1_{r>=b}, where

    b^3=1+3 e integral_0^1 (1+e t)^2 h(t)dt.

Then 1<=b<=1+e, b=1+e I(x)+O(e^2) uniformly for bounded x, and integral_R3 (B_e-B_b)=0. For e<sqrt(2)-1 the true collar perturbation vanishes in neighborhoods of every close-packed FCC shell; the original hard core and close-packed reference energy/enthalpy are unchanged, at positive physical pressure. The comparator diameter is fictitious; it does NOT share that exact ground state. Do not equate them at T=0 or claim all derivatives of the discontinuous hard core exist.

**Theorem:** At each z>0, finite box and thermodynamic limit (standard stable finite-range pressure existence), with

    L=4 pi (1+e)^2 [1+TV(h)],
    J=4 pi integral_1^(1+e) r^2 |B_e(r)-B_b(r)| |r-b| dr,
    delta=(z^2 sqrt(2)/2) L J,

the absolute reduced grand pressure difference is <=delta. In particular delta=O(e^2) uniformly over all sufficiently large boxes and compact activity and amplitude intervals. No decay of correlations, phase-restricted ensemble, low-density expansion, phase analyticity or uniqueness of Gibbs state assumed. For single-peaked unit-height q used in the earlier quadrature, TV(h)=2(1-exp(-x)); for general smooth q, TV(h)<=x integral |q'|. The constants can be enormous at dense-fluid/crystal activity; not a claim of practical finite-width precision.

## 2. Proof via exact insertion identity and bounded variation

Write B_t=(1-t) B_b+t B_e, t in [0,1], D_B=B_e-B_b. Interpolating Boltzmann factors rather than potentials allows zeros (infinite hard repulsion). All B_t in [0,1], zero at r<1, equal one outside r<=1+e. In the finite periodic cube,

    Xi_t = sum_n z^n/n! integral_{Lambda^n} product_{i<j} B_t(r_ij) d r_1 ... d r_n.

Finite hard-core packing bounds n (so polynomial differentiation is legitimate, no division by B_t at its zeros). Rearranging the derivative by marking the differentiated pair gives the exact identity

    d Pcal_t/dt = (z^2/2) integral_Lambda D_B(|u|) Y_t(u) du,
    Y_t(u)=|Lambda|^-1 integral_Lambda E_t [
        product_{y in X} B_t(|a-y|) B_t(|a+u-y|)
    ] da.

The insertion product excludes the mutual bond of the marked pair. This is an unnormalized cavity function (without z^2), with 0<=Y<=1. The expectation is in the original grand ensemble, no inserted particles in X. All distances periodic minimum image. Factor 1/2 counts unordered marked pairs.

Products of numbers in [0,1] obey |prod a_i-prod b_i|<=sum_i|a_i-b_i| by telescoping. Keeping first marked position a fixed, translating the second gives

    |Y_t(u)-Y_t(v)|
      <= |Lambda|^-1 integral da E_t sum_{y in X}
           |B_t(a+u-y)-B_t(a+v-y)|
      = rho_t ||B_t(.+u-v)-B_t||_L1
      <= sqrt(2) TV_spatial(B_t) |u-v|.

The equality uses periodic translation in the a integral, not homogeneity or correlation mixing. Periodic replication and the sphere packing bound give rho_t=E n/|Lambda|<=sqrt(2); alternatively rho_t<=z from nonnegative insertion energies, so min(z,sqrt(2)) can replace sqrt(2). The BV translation inequality follows by integrating directional gradients along the segment for smooth approximations, then taking L1 limits of B_t-1; compact support and cube geometry allow periodic extension. For the hard step TV_spatial(B_b)=4 pi b^2. For the collar, the hard contact discontinuity contributes 4 pi, and the radial smooth part contributes 4 pi integral r^2 |dB_e/dr| dr <= 4 pi (1+e)^2 TV(h). Convexity of total variation gives TV_spatial(B_t)<=L. No smoothness of equilibrium correlations is assumed: insertion products supply the Lipschitz estimate.

For every direction omega, the integral_1^(1+e) r^2 D_B(r) dr=0, allowing exact subtraction of Y_t(b omega). Thus

    |d Pcal_t/dt|
      <= z^2/2 integral |D_B(r)| |Y_t(r omega)-Y_t(b omega)| d^3r
      <= z^2 sqrt(2) L J/2.

Integrate t. J<=4 pi (1+e)^2 e^2; L bounded at fixed x. All inequalities independent of box size. Taking standard thermodynamic limits gives the same bound at every chemical potential including coexistence. The cancellation is exact in the radial volume element, not only dr. A generic L1 pressure bound without cancellation is only O(e). This comparison is an equilibrium grand-pressure statement, not a separate metastable branch expansion. It applies equally to repulsive radial weights with matched excluded volume and small support discrepancy, within the same hard-core/BV assumptions.

## 3. Transition localization without assuming a smooth perturbed branch

Let F_0(mu) be the dimensionless infinite-volume baseline grand pressure (notation F here denotes convex pressure, not Helmholtz energy). Suppose it has a first-order density jump at mu0, with subgradient interval [rho_-,rho_+], 0<rho_-<rho_+; physical interpretation as solid/liquid requires independent structural identification. This baseline kink remains an assumption: 3D continuum hard-sphere crystallization is not proved here.

Hard-diameter scaling is exact:

    F_b(mu)=b^-3 F_0(mu+3 log b).
    mu_b=mu0-3 log b, p_b=b^-3 p0, rho_±^b=b^-3 rho_±.

Let F_e be true collar pressure and choose a compact mu-neighborhood containing mu_b and its fixed-radius neighborhood for small e. Let delta be the uniform bound of Section 1 with z_max=exp(max mu). Then |F_e-F_b|<=delta. Take any marker density rho_star in [rho_-^b+m,rho_+^b-m] with m>0 (uniform positive margin). For sufficiently small e, at least one chemical potential mu_star exists in that neighborhood with rho_star in subgradient F_e(mu_star). Proof: minimize convex F_e(mu)-rho_star mu on the closed interval of radius R about mu_b. By supporting line inequalities at mu_b, each endpoint's reference objective exceeds the central objective by >=m R; the true objective excess is >=m R-2delta>0. Therefore a minimizer is interior and its subgradient contains rho_star.

If mu_star<mu_b, convexity implies

    rho_star <= [F_e(mu_b)-F_e(mu_star)]/(mu_b-mu_star)
             <= rho_-^b+2delta/(mu_b-mu_star).

If mu_star>mu_b, the reverse secant yields rho_star>=rho_+^b-2delta/(mu_star-mu_b). Consequently every such supporting point in the comparison neighborhood satisfies

    |mu_star-mu_b| <= 2delta/m,
    |F_e(mu_star)-p_b| <= delta + sqrt(2)*2delta/m.

The last step uses close-packing Lipschitz bound on pressure. In particular all intermediate densities away from the original gap endpoints occur within an O(e^2) chemical-potential window of the shifted reference kink; this statement permits a jump, multiple jumps, or a continuous steep crossover. The pressure at every such marker is

    p_star=p0[1-3 e I(x)]+O(e^2).

This is stronger than fixed-N first derivative or thermodynamic-first infinitesimal amplitude: it holds at arbitrary fixed finite x>=0, conditional only on baseline kink for the marker theorem. Uniformity in bounded x holds for a fixed positive margin and compact chemical potential window. If the perturbed system has an equilibrium solid/liquid density jump spanning one such marker, the actual coexistence pressure is one of these marker pressures, and the thermodynamic-first finite-amplitude width derivative is established conditionally on that persistence. At fixed physical P and lambda, x=x0 p/p0 and any such coexistence branch near baseline obeys p/p0=1-3e I(x)+O(e^2). As I is Lipschitz on bounded x intervals and p/p0=1+O(e), T/T0=1+3 e I(x0)+O(e^2). This is not a proof of existence or uniqueness of a temperature-crossing branch or preservation of the structural phases. The proof establishes its location if it exists and spans the marker. No unknown additive branch calibration enters the coefficient.

Negative theorem-level limitation: uniform convergence of convex pressures does not preserve kinks. For example F= max(l_-,l_+) of two intersecting affine functions can be approximated by s log[exp(l_-/s)+exp(l_+/s)] with uniform error <=s log 2; the approximation is smooth. Taking s=O(e^2) illustrates why the comparison cannot establish a first-order transition in the collar model. It is a mathematical counterexample to the inference, not a constructed physical hard-sphere crossover. Actual phase persistence and a uniform physical melting-temperature bound remain open. Also the proof does not interchange derivatives of pressure at a kink; it directly controls its convex graph and intermediate densities.

## 4. Executed analytical-model verification

Source: calculations/contact_pressure_bound_check.py. Executed Python NumPy/SciPy, 36 combinations of reference hard-rod pressure p0=.5,2,10, x=.5,2,5, e=.01,.005,.0025,.00125. One-dimensional hard rods with e<1 have nearest-neighbor interactions only. Exact thermodynamic renewal equation z Omega(p)=1, Omega=integral_1^infty exp(-p r) B_e(r) dr; choose z=p0 exp(p0). For comparator diameter b=1+e I, solve z exp(-bp)/p=1. This is an actual thermodynamic-limit equation of state in 1D, not a melting system. The corresponding 1D proof uses rho_max=1, BV norm 2[1+TV(h)], J=2 integral |D_B| |r-b|dr. Numerical quadrature and root-solving not interval-certified. This test grid was selected during this session, not independently preregistered. No parameter exclusions.

All 36 numerical pressure differences positive and within analytical absolute bound. Max |difference|/bound=.034301795541495324. For all nine (p0,x) pairs, absolute difference decreases on halving e, and normalized difference/e^2 approaches a nonzero constant. Selected normalized errors:
|p0|x|e=.01|e=.005|e=.0025|e=.00125|
|---:|---:|---:|---:|---:|---:|
|.5|.5|.00451934106|.00452465412|.00452731521|.00452864686|
|.5|2|.00878659666|.00880351702|.00881200020|.00881624757|
|.5|5|.00989674509|.00991941171|.00993078071|.00993647415|
|2|.5|.144078982|.144518006|.144738382|.144848788|
|2|2|.280205171|.281227030|.281740606|.281998061|
|2|5|.315665567|.316902910|.317525064|.317837017|
|10|.5|4.84267997|4.89203339|4.91686372|4.92931702|
|10|2|9.51203155|9.56754001|9.59503873|9.60872262|
|10|5|10.7709189|10.8091082|10.8277204|10.8369048|

The bound is highly conservative at z=p0 exp(p0) for p0=10. In 3D, for illustrative x=2, profile of NEAR_CONTACT_THEOREM, reference p0=11.5727 from published hard-sphere coexistence benchmark, compute the pressure-scale shift p0(1-b^-3) and explicit delta at illustrative z (NOT the actual coexistence activity):

|e|b|scale shift|delta at z=1|delta at z=10|delta at z=100|
|---:|---:|---:|---:|---:|---:|
|.01|1.00306386665|.105723125|.00331428608|.331428608|33.1428608|
|.001|1.00030448726|.0105647849|.0000323456251|.00323456251|.323456251|
|.0001|1.00003042968|.00105639637|.000000322665978|.0000322665978|.00322665978|

The pressure difference bound is at equal mu; marker bound carries additional 1+2sqrt(2)/m factor. It is asymptotically stronger than the O(e) displacement, not useful as a quantitative experimental prediction at generic finite widths. Do not compare arbitrary z with actual coexistence p as a certified physical error bar. Replay: python calculations/contact_pressure_bound_check.py. Source SHA256 3bededa15541e71a3ca52034a3166b5df6698aed0d1ec3eb12577c217d7a0660, Git blob f145878824294edc201b7b832ea64971a8153276; stdout SHA256 386ccb9e5712236c99a155c766da16266fdbe7053a7f696b31b5ed336b5d72e2. No numerical particle simulation, no physical coexistence data generated.

## 5. Prior art and decision

Andersen, Weeks, Chandler, Phys. Rev. A 4,1597 (1971), https://doi.org/10.1103/PhysRevA.4.1597 explicitly develop a blip-function free-energy approximation and higher-order errors; Barker-Henderson/Rowlinson prior art https://doi.org/10.1021/je9009464. WCA melting-line comparisons https://doi.org/10.1063/5.0093703 (DOI not verified here; use published PDF https://glass.ruc.dk/pdf/articles/2022_JChemPhys_157_034502.pdf instead) show effective-diameter predictions are established. Do not claim a new diameter prescription or that no rigorous bound exists elsewhere; targeted originality audit incomplete. Candidate narrower contribution: elementary volume-uniform pressure inequality without a correlation-decay assumption, conditional kink/marker localization, and exact all-order reference perturbation invisibility. Convex secant bounds and insertion identities are standard mathematical tools. Hard-sphere freezing proof is an open problem as documented in https://doi.org/10.1063/1.5036657 and recent hard-core lattice crystallization work https://pmc.ncbi.nlm.nih.gov/articles/PMC11493814/; no continuum existence theorem asserted.

GO for conditional thermodynamic-limit finite-amplitude width coefficient and unconditional pressure bound. NO-GO for claiming phase persistence, unconditional melting theorem, actual material prediction or manuscript submission. Next priorities: targeted rigorous blip-function/pressure-stability prior-art search; seek substantially sharper finite-width bound via conditional insertion ratios, or a rigorously tractable transition model with phase stability to close the remaining implication. Do not spend another cycle optimizing the original NPT sampler. Preserve original numerical failures and distinct perturbation track. No CI certification.
