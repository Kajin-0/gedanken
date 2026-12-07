# Cavity regularity closure, feasibility failure, and isobaric density-marker theorem

2026-12-07/08 UTC (timestamp in chronological log). Continuum track, building on VIRIAL_NORMALIZED_CONTACT_CERTIFICATE.md and UNIFORM_CONTACT_PRESSURE_THEOREM.md. Lattice spin-off remains suspended. Original wider numerical perturbation and failed NPT gates unchanged. No new spending or particle simulation.

## 1. Exact insertion-ratio modulus

Use the preceding notation: 3D periodic cube, side >2(1+e), hard core 1, 0<=B_t<=1, B_t=1 outside 1+e, radial BV. For two tagged particles with mutual interaction omitted, at a,a+u, write external one-particle weight H_u(y)=B_t(|a-y|) B_t(|a+u-y|). The cavity insertion product expectation equals Xi[H_u]/Xi[1], with
 Xi[H]=sum_n z^n/n! integral prod_i H(y_i) prod_(i<j) B_t(r_ij) dy.
Interpolate H_s=(1-s)H_u+s H_v. Exact marking of one external factor, including zeros, gives
 d_s log Xi[H_s]= z integral (H_v-H_u)(y) E_{H_s}[prod_j B_t(|y-y_j|)]dy.
The integrand expectation lies in [0,1]. Therefore
 -z integral (H_u-H_v)_+ <= log[Xi[H_v]/Xi[H_u]] <= z integral (H_v-H_u)_+.
Both positive parts bounded above by the respective positive parts of B_t shifted from a+u to a+v, because the unchanged first-tag factor lies in [0,1]. The two translated B_t factors have identical integral on torus, so either positive-part integral equals half their L1 difference. For radial BV in 3D, directional variation along any unit vector is 2 pi integral r^2 |dB_t| (surface integral of absolute cosine is 2 pi). Translation inequality follows by integrating directional derivative or approximating radial step by smooth functions. Thus
 |log[Xi[H_v]/Xi[H_u]]| <= z pi |u-v| integral r^2 |dB_t(r)|
 <= z pi (1+e)^2 [1+TV(h)] |u-v|,
 h(s)=1-exp[-x q(s)].
Bound is uniform in tag origin, direction, interpolation and volume. Use u=r omega, v=b omega; ratio bounds remain true after angular and position averaging (integrate pointwise multiplicative inequalities) and multiplication by z^2. The anchored relative log modulus prior of VIRIAL_NORMALIZED_CONTACT_CERTIFICATE.md therefore holds unconditionally with k=z pi (1+e)^2[1+TV(h)]. For arbitrary radial BV the exact directional variation bound may be retained. This is a standard repulsive Gibbs insertion/partition-function comparison, no originality claim.

With b^3>A in previous theorem, the pressure-normalized bound is consequently unconditional at fixed z, sufficiently small e. C=O(k e^2), A=O(k e) as k e->0, so pressure error O(p_1 z e^2) for bounded x and fixed z, with constants uniform on compact z,x. This is a stronger explicit activity prefactor than previous z^2 estimate when p_1<<z, but not an activity-free dense-system bound. The admissible width condition now depends on z; do not claim improvement at arbitrary width.

## 2. Negative feasibility test at actual freezing activity

Use Pieprzyk et al. 2019 DOI 10.1039/C9CP00903E central values p0=11.5712, rho_f=.9392,rho_s=1.0376,mu0=16.0758; these are not rigorous uncertainty intervals. Same unit-height smooth bump supported on [.25,.75], x=2, chemical potential window R=.05. zmax=exp(mu0+R)=10077341.039036222, pmax=p0+sqrt(2)*R. Evaluate previous marker sign and existence gates with analytic k=zmax pi(1+e)^2[1+2(1-exp(-2))]. Source calculations/contact_closure_check.py, local Git blob a211b72296c1d3868065703884ab6a8e8155b21f, SHA256 6bd7579c759eda9488c4e4c87b2f04e03346a30cf2913ee1006c48d380555595, stdout SHA256 c2eee5f7c70b72fdadc99946a67ff1f6b38f99cfb67ce298b334ab77a4c83d62. Executed NumPy/SciPy quadrature/root solve, exploratory, no interval certification.
|e|k|A|equal-mu delta|marker error/signal|gate|
|---:|---:|---:|---:|---:|---|
|1e-3|8.6580471e7|not integrated (overflow)|--|--|FAIL denominator|
|1e-7|8.6407586e7|34.9816651|infinite|infinite|FAIL denominator|
|1e-8|8.6407571e7|.653092585|1.02095750e-7|56.534071|FAIL sign|
|1e-9|8.6407569e7|.0572207624|3.42248925e-10|1.89515470|FAIL sign|
|1e-10|8.6407569e7|.00564894936|3.21565145e-12|.17806199|conditional PASS|
|1e-11|8.6407569e7|.000564171279|3.19639521e-14|.01769961|conditional PASS|
At e=1e-3 calculation skipped exponential evaluation because k e>100; the contact-jump term A>=expm1(k(b-1)) alone makes denominator negative since b-1~.000304. At the smallest widths b-1 subtraction has floating-point cancellation; numbers illustrative, not rigorous numerical enclosures. At diameter .3 nm, e=1e-10 means 3e-20 m, far below physically meaningful length scales. Baseline numerical uncertainty ~.001 far exceeds the predicted signal there. No inference that actual cavity slope is huge, only that this independent bound is too large. No proof that moderate k is impossible.

Targeted literature: hard-sphere fluid cavity review DOI 10.1063/5.0023903; fluid simulations arXiv:cond-mat/0402491; structural pair correlations up to freezing DOI 10.1103/PhysRevE.95.062104; freezing DFT DOI 10.1103/PhysRevE.80.031109; cavity-based WCA corrections DOI 10.1080/00268976.2025.2558905; hard-sphere BGY triplet closures (Lipson and Taylor, JCP 96, 4302, 1992, bibliographic details not fully checked). These show established cavity and insertion methods, not a certified all-r/t/mu/V modulus at dense solid-fluid coexistence. No qualifying data found in this search, not evidence none exists. A conditional smaller bound could use the exact derivative above with inhomogeneous insertion rate instead of z, but then requires independent tagged conditional correlations. Do not convert approximate RDFs or contact values into certified log slope.

## 3. Fixed physical lambda: existence of an equilibrium density-marker temperature

Previous marker localization held at each fixed reduced x. We now prove existence along a true fixed P and fixed physical lambda path, with no perturbed phase-persistence assumption. This is a density-marker theorem, not a structural melting existence theorem.

Assume baseline thermodynamic hard-sphere pressure F_0(mu) has a kink with densities rho_-<rho_+ and p0>0 at mu0. Choose a fixed marker rho_* strictly inside that interval. For each x in a compact neighborhood of x0=lambda/(kBT0), sufficiently small e gives scaled comparator endpoints rho_±/b(x)^3 with a common margin m>0 around rho_*. Let F_e(mu,x) be thermodynamic collar pressure, comparator F_b(mu,x)=b^-3 F_0(mu+3 log b). Suppose uniform discrepancy <=delta for |mu-mu_b(x)|<=R, all x considered, where mu_b=mu0-3 log b and p_b(x)=p0/b^3. Use either unconditional earlier bound or new insertion+virial bound (delta finite, O(e^2) for fixed activity interval as e->0). Let 2delta<mR and D=delta(1+2sqrt2/m). Previous secant inequalities give that every mu supporting rho_* within the comparison interval has |mu-mu_b|<=2delta/m and |F_e-p_b|<=D. In addition the subgradients at mu_b-R are all strictly below rho_*, and at mu_b+R all strictly above: apply secants towards center with error <=2delta/R. Monotonicity of subgradients extends these strict signs to outside the comparison interval. Thus every supporting point anywhere lies inside, with pressure error <=D. More strongly if p<p_b-D then every subgradient at chemical potential solving F_e=p is below rho_* (use secant at r just greater than 2delta/m, where F_e>=p_b-delta-sqrt2 r>p, so solution lies to left); reversed for p>p_b+D. For delta=0 the same uses any sufficiently small positive r. No derivative of F_e at a kink is required.

At fixed x>=0 F_e is convex and strictly increasing in mu with range (0,infinity). Proof: F_e<=exp(mu) and >=0, tends to 0 at mu->-infinity; a positive lower bound for finite mu follows by independently allowing zero or one particle in each of periodically spaced small disjoint cells mutually farther than 1+e, yielding F_e>=c log(1+v exp(mu)) for some c,v>0. This also shows unbounded growth at +infinity. Convexity, monotonicity and strict positivity preclude a flat interval: such an interval would force zero slope to its left and contradict the limit zero. Continuity jointly in mu,x holds by convexity in mu (packing density cap) and uniform local pair count times bounded q (comparison of finite-volume Boltzmann weights gives Lipschitz in x on compact intervals). Consequently the unique inverse chemical potential mu(p,x) for p>0 is continuous jointly (bracket it at limit parameters with strict inequalities). Graph of mu-subgradient of F_e is closed under joint convergence, by passing supporting-line inequalities to the limit; subgradient interval bounded by packing density, so strict upper/lower sign sets along any continuous path are open.

Physical P fixes reduced p=P sigma^3/(kBT), so x=x0 p/p0. The comparator crossing p_c solves
 p_c b(x0 p_c/p0)^3=p0.
Because b nondecreasing in x for q>=0, the LHS is continuous, strictly increasing from zero to infinity; unique positive root, p0/(1+e)^3<=p_c<=p0. For x0>0 and nonzero q the inequalities are strict. Also p-p_b(x0 p/p0) strictly increasing with slope in secant sense >=1. Choose any small bracket p_c+-D' with D'>D, both positive and x path inside the compact certified interval. At left endpoint p<p_b-D, all subgradients are below rho_*; at right above. If no point along continuous path has rho_* in subgradient, the two open disjoint sign sets cover connected bracket with both nonempty, contradiction. Hence there exists at least one p_* on this path with
 rho_* in partial_mu F_e(mu(p_*,x0 p_*/p0), x0 p_*/p0).
Every such marker inside the compact path interval satisfies |p_*-p_b(x)|<=D, hence |p_*-p_c|<=D by monotonic secant slope >=1. Existence holds for small enough e since D=O(e^2) and p_c->p0. No uniqueness, no claim of actual homogeneous state at marker density (subgradient can represent mixed phases), no guarantee of a discontinuity or structural phase change. At an equilibrium coexistence density jump spanning marker, this result can localize that jump if it lies on the certified path, but persistence remains separate.

From b^3=1+3e I(x)+O(e^2) uniformly in compact x, p_c/p0=1-3e I(x0)+O(e^2); therefore all these isobaric markers have
 T_*/T0=1+3 e I(x0)+O(e^2).
This is now an existence statement for a fixed-physical-lambda thermodynamic density marker assuming baseline kink, even if the perturbation rounds the transition. It is not an unconditional melting theorem. Explicit fixed-strength interval [p_c-D,p_c+D] maps to T0 p0/(p_c+D) <= T_* <= T0 p0/(p_c-D) when D<p_c. No extra empirical assumptions beyond baseline kink and uniform comparison. Finite-e numerical certificate still limited by huge unconditional prefactor or unverified moderate k.

## 4. Executed comparator-path numerical sanity

Same published central inputs, x0=2. Direct scalar comparator root vs erroneously freezing x at baseline:
|e|fixed physical lambda p_c|fixed reduced x=2 p_b|difference|comparator T rise percent|
|---:|---:|---:|---:|---:|
|.01|11.465906115633471|11.465490578374526|.00041553725894516447|.9183215291023838|
|.005|11.518469586191985|11.518365430874757|.00010415531722784976|.4577901032201792|
|.001|11.560640759177444|11.560636584499932|.000004174677512125413|.09133785092467761|
|.0001|11.570143782320942|11.570143740555379|.000000041765563452145216|.009128820686488126|
Difference approximately O(e^2), as expected. These are fictitious hard-diameter comparator values only, not measured collar marker or coexistence pressures. No simulation. No preregistration, interval numerical certificate or propagated reference uncertainty.

## 5. Consolidation and stop decision

The all-path cavity assumption is analytically dischargeable but the resulting coefficient is unusably conservative at physically relevant dense-system widths. Marker existence at fixed physical strength is now proven conditional on reference density kink, not on persistence of perturbed kink. The distinction is consequential: pressure comparisons can certify a narrow density rearrangement without certifying melting. Earlier lattice results demonstrate why that distinction cannot in general be erased. Known Widom insertion, BGY, BV and convex subgradient arguments are established tools; AWC/BH effective-diameter theory is direct prior art. No priority claim for specific inequalities or combination, no exhaustive novelty clearance. No new physical data, independently normalized coexistence calculation, continuum freezing proof, CI or manuscript readiness. Decision: consolidate near-contact and lattice tracks; suspend additional routine bounds unless a sharp independently justified correlation certificate or substantial distinct physical prediction emerges. Next best direction is to reassess original first-principles question with physically accessible inputs (e.g. controlled Hamiltonian error and phase free-energy/entropy data) and explicit falsifiable material validation, rather than continuing auxiliary examples. Preserve all previous negative results and the original wider bump.
