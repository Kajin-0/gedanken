# Virial-normalized near-contact pressure certificate

2026-12-07 UTC. Return to the continuum track of UNIFORM_CONTACT_PRESSURE_THEOREM.md. Lattice spin-offs retained but suspended: bounded-resource fold shows weak transition-set instability; resolution-aware tent criterion is sharp in concave function class; quenched rounding disproves resource-only uniform curvature cap in enlarged inhomogeneous 2D class. None proves 3D continuum melting. Original wider numerical bump and failed NPT gates unchanged. No new spending or particle simulation.

## 1. Motivation and benchmark

Previous unconditional pressure comparison scales as z^2 times a geometric O(e^2) term. Pieprzyk et al. 2019, DOI 10.1039/C9CP00903E, Table 3 (repository-hosted article https://hdl.handle.net/2164/13887), report p0=11.5712(10), rho_f=.9392(1), rho_s=1.0376(1), reduced chemical potential 16.0758(20). In conventional sigma^3 reduced activity units (thermal wavelength absorbed), z0=exp(16.0758)=9585863.31706. Treat these literature central values as illustrative, NOT rigorous intervals for equilibrium coexistence. Review of hard-sphere cavity and virial methods DOI 10.1063/5.0023903. AWC blip theory DOI 10.1103/PhysRevA.4.1597 and subsequent WCA corrections are direct prior art. No priority claim for virial/cavity identities or effective diameter.

Goal: remove explicit z^2 from the error prefactor conditional on independently bounded relative near-contact cavity variation. This assumption is not derived from the reference pressure or ordinary contact RDF alone; it must hold for the entire comparison interpolation, not merely its hard-sphere endpoint.

## 2. Statement

Use D-dimensional reduced length units, D=3 for physical application, p=beta P sigma^D, fixed z (dimensionless activity), finite periodic cube of side >2(1+e), hard core 1. B_e=0 inside 1 and exp(-x q((r-1)/e)) outside, q>=0 smooth compactly supported in (0,1), x>=0. B_b=1_{r>=b}, with b^D=1+D e integral (1+et)^(D-1)[1-exp(-xq(t))]dt, exact radial excluded-volume matching. B_t=(1-t)B_b+t B_e for t in [0,1]; D_B=B_e-B_b. Differentiate pressure in interpolation parameter by exact pair marking as in previous theorem. Write Q_t,V(r)=z^2 angular average of the translation-averaged two-particle cavity insertion product Y_t,V(r omega). Positive, continuous on the collar for finite V, including inside mutual hard core (inserted pair does not interact with one another).

**Additional prior**: for all sufficiently large finite boxes V, all interpolation parameters t, and the considered z (or compact z interval), independently certify

 |log Q_t,V(r)-log Q_t,V(b)| <= k |r-b|,   1<=r<=1+e.

This is an anchored relative log-modulus, weaker than a global derivative bound. k in inverse reduced diameter units. A sufficient measurable condition is absolute logarithmic radial derivative <=k on the collar. No isotropy of the crystal is required: Q is averaged over angles before taking logarithm. Positivity of finite-volume Q follows from the empty configuration's strictly positive weight (not a useful uniform lower bound). Can generalize to any relative envelope R(r) bounding |Q(r)/Q(b)-1|; we use R(r)=expm1(k|r-b|).

Define nonnegative geometric quantities

 A = integral_[1,1+e] r^D R(r) |dB_e(r)|,
 C = integral_1^(1+e) r^(D-1)|D_B(r)| R(r) dr,
 F = D C/(b^D-A).

Here |dB_e| is total variation measure including unit jump at r=1. Assume b^D>A. For B_b the weighted variation is zero because its only jump is at b and R(b)=0. The interpolation weighted variation is <=t A<=A. Hence thermodynamic pressure comparison at equal activity:

 |p_e(z)-p_b(z)| <= F p_1(z).

Here p_1 is equilibrium pressure of ordinary unit diameter hard spheres, NOT the perturbed coexistence pressure; p_e,p_b,p_1 are reduced grand pressure per volume. F=O(k e^2) at fixed bounded k,x, provided positive denominator (A=O(k e)). In D=3 this is a pressure-scale prefactor rather than an explicit z^2 prefactor. The required k can itself depend strongly on z. Do not claim unconditional removal of large-activity dependence.

## 3. Finite-box proof and passage to thermodynamic limit

Let Xi_t(V,z) be the periodic grand partition function. Denote p_t,V=log Xi_t/V and p_mech,t,V=partial_V log Xi_t (fixed z and pair law). With S_D surface area of unit D-sphere, exact pair-marking formula gives

 partial_t p_t,V = S_D/2 integral r^(D-1) D_B(r) Q_t,V(r) dr.

Excluded volume matching permits subtraction of Q_t,V(b). Therefore |partial_t p_t,V| <= S_D C Q_t,V(b)/2.

The finite-box dilation virial is

 p_mech,t,V = rho_t,V + S_D/(2D) integral r^D Q_t,V(r) dB_t(r).

Derive by scaling positions to unit torus: volume Jacobian V^n contributes rho; dilation of each pair distance contributes r/(D V) times the Boltzmann-factor derivative, with pair-marking removing that bond. Stieltjes derivative includes jumps. A justification avoiding differentiation at zeros: for nearby side lengths write difference of partition sums as marked-pair interpolation between the two radially dilated Boltzmann factors in fractional coordinates, plus explicit Jacobian change. Hard core remains bounded below in a neighborhood, hence finite particle count and polynomial partition sum. In physical coordinates the interpolated Boltzmann factors converge in L1 to B_t and the cavity functions converge uniformly: telescoping insertion products after translation averaging bounds differences by packing density times L1 change; ensemble distributions converge in total variation by dominated convergence in finite volume. The difference quotient of dilated B_t against the continuous cavity converges to r dB_t(r)/(D V), by radial BV measure convergence; difference quotient has uniformly bounded total variation after integration. This establishes the formula (or a.e. derivative suffices for volume integration). Finite V mechanical pressure must not be identified with log Xi/V without taking a limit.

Integration by parts gives integral r^D dB_t = D integral r^(D-1)(1-B_t)dr = b^D, identical for all t by exact excluded-volume match. Thus

 p_mech,t,V-rho_t,V >= S_D/(2D) Q_t,V(b)[b^D-A].

This lower bound holds even with negative smooth contributions to dB_e. Combining with marked-pair derivative:

 |partial_t p_t,V| <= F (p_mech,t,V-rho_t,V) <= F p_mech,t,V.

Integrate t to bound |p_e,V-p_b,V|. To rigorously pass to the thermodynamic limit without assuming convergence of each finite-box mechanical pressure, average this last bound over V in [V0,2V0]. The LHS converges to |p_e-p_b| by standard stable finite-range pressure existence. RHS is <= F integral_0^1 [log Xi_t(2V0)-log Xi_t(V0)]/V0 dt. For each t the quotient tends to p_t; dominated convergence holds because 0<=log Xi<=zV (all factors in [0,1]), so its absolute value divided by V0 <=3z. Therefore |p_e-p_b|<=F integral_0^1 p_t dt<=F p_1. Last inequality follows B_t<=unit hard-sphere Boltzmann factor pointwise. No phase differentiability, correlation decay, finite-volume equality p_mech=p_t,V, or interchange of derivatives at a kink assumed. Can retain density subtraction if an independent lower bound on rho throughout path/volumes is supplied. Relative log-modulus prior on sufficiently large finite boxes is strong; thermodynamic-only measurements require a separate finite-size or infinite-volume virial justification.

Optional sign: D_B>=0 below b, <=0 above b, radial integral zero. If Q_t,V is nonincreasing across collar for all t, p_e,V>=p_b,V; persists in thermodynamic limit. Not established for solid, fluid or interpolation in 3D. Do not assume generic monotonicity of RDF/cavity functions.

## 4. Connection to prior kink localization and an operational test

From UNIFORM_CONTACT_PRESSURE_THEOREM.md, assume baseline density kink, comparator mu_b=mu0-D log b and p_b(mu_b)=p0/b^D. On |mu-mu_b|<=R choose pmax=p0+rho_max R in D=3 (rho_max=sqrt2), since mu_b<=mu0 and baseline pressure Lipschitz. If the same k prior holds throughout this interval, uniform discrepancy delta=F pmax. Pick midpoint comparator density, margin m=(rho_s-rho_f)/(2 b^3). Existence of an intermediate density marker in comparison neighborhood requires 2delta<m R. Then each marker obeys |mu_star-mu_b|<=2delta/m and |p_star-p0/b^3|<=delta(1+2sqrt2/m). This remains a marker theorem (continuous crossover allowed). Only if an equilibrium solid/fluid jump spans that marker does it locate coexistence. An explicit pressure-decrease sign certificate requires marker error smaller than p0(1-b^-3).

For fixed x, this yields reduced pressure interval; mapping T ratio=p0/p_star uses fixed physical pressure with x specified at shifted point (lambda adjusted accordingly). At fixed physical lambda, need certify the bounds over the appropriate x interval along x=x0 p/p0; do not claim fixed-x interval automatically is a fixed-lambda result. Baseline uncertainty, actual structural phase persistence and other phases still need separate certification.

Cavity evidence requirements: independent relative-modulus bound (including r<b, where ordinary RDF vanishes at hard comparator), over all t in [0,1], chemical potentials in comparison neighborhood, and large volumes. One can use mutually noninteracting tagged pair with constrained separation to estimate the cavity ratio (remove mutual factor, correct radial Jacobian r^(D-1)); outside zeros RDF/B also gives cavity. Only baseline contact value/approximate liquid closure cannot certify log slope or extrapolate to crystal/path. Finite histograms with statistical error bars alone cannot guarantee all-r and all-t coverage; need regularity/finite-size bounds or validated analytical enclosure. No such 3D correlation dataset or proof acquired in this session. Thus this is a conditional improvement and a falsifiable measurement target, not a validated finite-width melting prediction.

## 5. Exact hard-rod verification

Executed source calculations/contact_virial_check.py, local Git blob e59f9c0d6d3e55c0029e3a1f2d867c1cca01f7d9, SHA256 d54d32a966fabf7ca318fae5e29f28ed80f315ee3e1befde796516bb40f11ddf; stdout SHA256 d21af5f2c972fed3859e7018c0d1e0dd6e8dccaeb89afe2f39274884025d26fd. NumPy/SciPy quadrature and root solving; exploratory grid, no interval certification.

One-dimensional rods with collar <1 have nearest-neighbor interactions only. At each interpolant B_t the exact infinite-volume renewal equation z integral_1^infty B_t(r)e^-pr dr=1 holds. Nearest-neighbor gap probability density z B_t(r)e^-pr. For 1<=r<=1+e<2, no intervening particle possible, so pair density rho z B_t(r)e^-pr, cavity continuation Q_t(r)=rho z e^-pr (also where B_t=0, via removing the direct pair interaction in renewal weight). To justify for zero portions, inserted ordered pair with separation <2 cannot have an intervening background rod since hard-core distance to each >=1, and all other interactions are nearest neighbor even if mutual bond removed: a neighbor of one tagged rod cannot interact with the other when r>=1 and all background distances >=1, because their separation >=2>1+e. Exact cavity via continuity/interpolation or marked bond renewal derivative. Thus log-slope p_t<=p0 for activity z=p0 exp(p0), giving a known thermodynamic k=p0. In this exact model the pressure derivative and virial identity also follow directly by differentiating renewal equation and integration by parts, so no finite-box modulus proof required for the validation. This is an infinite-volume 1D check of the same inequality, not 3D freezing.

36 cases p0=.5,2,10; x=.5,2,5; e=.01,.005,.0025,.00125. All positive pressure differences and within improved bound. Maximum observed ratio error/bound .9001451311760258 (p0=10,x=.5,e=.00125). Range by p0: .331599-.333162, .651966-.665264, .823600-.900145. Selected values (x=2):
|p0|e|absolute error|virial bound|ratio|
|---:|---:|---:|---:|---:|
|.5|.01|8.78659666e-7|2.64831437e-6|.331781|
|.5|.00125|1.37753868e-8|4.13502500e-8|.333139|
|2|.01|2.80205171e-5|4.28702619e-5|.653612|
|2|.00125|4.40621970e-7|6.62560256e-7|.665029|
|10|.01|.000951203155|.00114358026|.831776|
|10|.00125|1.50136291e-5|1.66927402e-5|.899411|
Full 36 outputs reproducible from committed script. No new particle simulation or phase transition established. At dense rod pressures, much sharper than former z^2 estimate.

## 6. Conditional 3D benchmark sensitivity

Use published central p0,rho,mu above, x=2, same unit-height bump supported t=.25-.75 as previous near-contact track, R=.05. Hypothetical k=5,10,20 (not measurements); pmax=p0+sqrt2 R. Old bound evaluated at zmax=exp(mu0+R)=10077341.0390. All denominator b^3-A positive. Table shows equal-mu delta, midpoint pressure error, marker radius, comparator signal p0(1-b^-3), and conditional gate (existence window and pressure sign must BOTH pass). No baseline uncertainty propagated; the literature p0 uncertainty alone is ~.001 and becomes material for narrow signals. These are illustrative calculations conditional on stated exact inputs; not physical certification.

|k|e|delta|marker error|mu radius|signal|both gates|
|---:|---:|---:|---:|---:|---:|---|
|5|.01|.00191865005|.113235631|.0787130|.105709422|FAIL|
|5|.005|.000470702008|.027654710|.0192220|.052834569|PASS|
|5|.001|.0000185515260|.001086023|.000754816|.010563416|PASS|
|5|.0001|.000000184904970|.000010815758|.00000751715|.001056259|PASS|
|10|.01|.00399827294|.235971619|.164030|.105709422|FAIL|
|10|.005|.000960294012|.056419246|.0392154|.052834569|FAIL sign|
|10|.001|.0000372469572|.002180470|.00151549|.010563416|PASS|
|10|.0001|.000000369952297|.000021639843|.0000150401|.001056259|PASS|
|20|.01|.00873342583|.515432704|.358290|.105709422|FAIL|
|20|.005|.00200112103|.117569972|.0817195|.052834569|FAIL|
|20|.001|.0000750766105|.004395051|.00305468|.010563416|PASS|
|20|.0001|.000000740474910|.000043313035|.0000301033|.001056259|PASS|

For e=.001,k=10, old equal-mu delta ~3.284788871e9, improved conditional delta ~3.724695716e-5 (ratio ~8.82e13). Marker pressure interval [11.5584561146,11.5628170544] and illustrative T ratio increase .0724992%-.110256% at fixed physical P with x=2 at shifted point. Marker localization error is ~20.64% of comparator pressure signal. At e=.01 all three proposed k values fail neighborhood existence gate; no implied marker pressure interval. For e=.0001 the signal ~.00106 is comparable to published baseline numerical uncertainty; do not report a certified absolute transition point. Old/new bound ratio is comparison between unconditional and conditional upper bounds, not actual prediction accuracy or a measured improvement.

## 7. Adversarial scope and decision

Virial identity and cavity-weighted perturbation methods are direct prior art: AWC DOI 10.1103/PhysRevA.4.1597, hard-sphere review DOI 10.1063/5.0023903, effective diameter comparison JCP 157 034502 (2022), and 2025 work on cavity contact corrections https://doi.org/10.1080/00268976.2025.2558905. The candidate distinction is the finite-volume mechanical-pressure normalization, explicit relative cavity modulus and rigorous thermodynamic-limit/error localization combination; targeted search did not establish priority, no originality claim. Cannot claim new effective diameter, new virial formula or independent equilibrium melting. The main limitation now is experimentally or analytically certifying the relative cavity modulus across solid/fluid/path. The numerical example illustrates target bounds, not evidence that k<=20 in actual system. Phase persistence remains unresolved. Stop lattice extensions; continue continuum only if a feasible independent cavity certification or sharp additional theoretical result can be obtained. Next: investigate tagged-pair/contact-correlation benchmark data and a priori relative regularity using insertion ratios; if unavailable, consolidate conditional pressure theorem with explicit assumptions and avoid further routine inequalities. No CI, material validation or manuscript readiness. No new spending.
