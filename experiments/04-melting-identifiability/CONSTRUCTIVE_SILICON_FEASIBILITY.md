# Constructive first-principles melting feasibility: silicon and certified free-energy corrections

2026-12-08 UTC (local evening December 7). Near-contact and lattice spin-offs consolidated and suspended. Original wider hard-sphere numerical witness and failed gates preserved. Select elemental Si at zero pressure as a calibration benchmark, not a compound prediction or blind test. No new spending, DFT calculation, particle simulation, physical validation or CI.

## 1. Primary benchmark and actual retrospective reconstruction

Dorner, Sukurma, Dellago, Kresse, Phys. Rev. Lett. 121,195701 (2018), DOI https://doi.org/10.1103/PhysRevLett.121.195701; primary preprint https://arxiv.org/pdf/1808.01826, Table I page 4, inspected page image. PBE 1449+-10 K, HSE06 1813+-12 K, SCAN 1842+-10 K, RPA 1735+-15 K, RPA with core polarization 1640+-15 K, experimental 1687 K. Reported numerical error bars are not rigorous model uncertainty. RPA is not exact many-electron theory. They report SCAN repeat at 1800 K gives 1834+-10 K; finite size and k-mesh convergence are tested empirically, not independent enclosures. RPA correction uses second-order cumulant TPT and classical nuclear ensembles on an electronic free-energy surface. Do not equate this with exact quantum nuclear trace or temperature-independent effective potential for entropy integration. At a fixed T, configuration free energy perturbation is valid for effective surfaces evaluated at that same T.

Reconstruct table from printed rounded components (eV/atom). Solid F is sum of ideal crystal, harmonic, anharmonic terms; liquid last DFT 3x3x3 row is final F (not another contribution to add to ideal-gas or PBE Gamma rows). Use local tangent T_hat=T+Delta F/(Delta S), Delta S=(TS_l-TS_s)/T. P=0 equilibrium volumes as in paper; these are paper's condensed-phase branches, not unrestricted isobaric ensemble including vapor. Source values:
|method|T K|solid components|F_l|TS_s|TS_l|
|---|---:|---|---:|---:|---:|
|HSE|1687|.0024,-.5955,-.0150|-.5724|1.067|1.542|
|SCAN|1687|-.0012,-.6117,-.0005|-.5699|1.070|1.542|
|PBE|1450|-.0018,-.4764,-.0135|-.4919|.878|1.291|

Executed results:
|method|F_s|Delta F meV/atom|Delta S/kB|T_hat K|10 K phase-gap budget meV/atom|
|---|---:|---:|---:|---:|---:|
|HSE|-.6081|35.7|3.26742507868|1813.79136842|2.81564908|
|SCAN|-.6134|43.5|3.24678870976|1842.47563559|2.79786603|
|PBE|-.4917|-.2|3.30528688566|1449.29782082|2.84827586|

All three rounded-table estimates agree with published central values within 0.8 K. These are retrospective arithmetic checks; reference T=1687 K was chosen by original authors with knowledge of experimental melting. No fit of new parameter and no new blind prediction. Sensitivity 1 meV corresponds to 3.51–3.57 K; ~2.8 meV/atom differential free-energy budget for 10 K, ~.28 for 1 K. For actual certified enclosure must use independent lower bound on entropy difference throughout the interval, not merely tangent slope at one T. Electronic-structure model uncertainty can dominate reported numerical error (e.g. core polarization shifts RPA estimate by 95 K); exact Coulomb Hamiltonian not certified.

Direct prior art: Vočadlo & Alfè PRB 65,214105 (2002), DOI 10.1103/PhysRevB.65.214105; Alfè et al. complementary melting methods https://arxiv.org/abs/cond-mat/0111510; efficient Cu ab initio melting DOI 10.1103/PhysRevB.96.224202. Phase free-energy equality, TI, TPT, energy correction and entropy-slope melting shift are established, not originality targets.

## 2. Sharp bounded-moment correction (known probability theorem, derived for application)

Classical fixed-T phase-restricted partition sums with identical temperature-independent configurational domains and same kinetic factors: W=U_target-U_ref is TOTAL supercell energy difference. Let reference mean mu=E W, X=W-mu, variance v=E X^2, support [-a,b], a,b>0, 0<v<=ab. Exact correction Delta G=mu-beta^-1 log E exp(-beta X), beta=1/(kBT). Fixed P version uses common isobaric phase domains and volume measure, same PV term, not mismatched NVT densities. No assumption of Gaussian residuals. If W constant, correction=mu.

Let p=v/(v+a^2), r=v/(v+b^2). The exact sharp moment bounds are
 M_max=p exp(beta a)+(1-p) exp(-beta v/a),
 M_min=r exp(-beta b)+(1-r) exp(beta v/b).
 Then mu-log(M_max)/beta <= Delta G <= mu-log(M_min)/beta.
Both are attained in the class of probability distributions: X in {-a,v/a} or {-v/b,b}, respectively. Proof: interpolate f(x)=exp(-beta x) by quadratic at x=-a and repeated x=v/a (value and derivative); Hermite remainder is f'''(xi)(x+a)(x-v/a)^2/6<=0. Thus majorant expectation depends only on known first two moments and equals its expectation under the two-point extremizer. For minorant use x=b and repeated x=-v/b, product <=0, f'''<0. This proves both. Edge case v=ab: both extremizers identical. Strict positivity of a,b follows if v>0. For one-sided support lower cutoff -a, upper exponential moment bound still valid; lower free-energy bound plus Jensen upper mu is useful. Mean/variance with NO lower-tail bound cannot provide finite lower free-energy bound: fixed v>0 let a->infinity and p=v/(v+a^2), X=-a or v/a, log(M_max) diverges. A finite sample min is not a bound on support. Support bounds must come independently (or replace them by certified exponential-moment/tail bounds).

Strong DIRECT prior art: "Attainable bounds for expectations", https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F2D9D5BB90840A4C10A044C66D48877F/S144678870001884Xa.pdf/div-class-title-attainable-bounds-for-expectations-div.pdf ; Bennett 1962 bounded-variable MGF and classical moment theory. The exact extremal moment formulas are not novel. No claim of original probability inequality.

## 3. Quantum and phase-gap intervals

For finite quantum matrices H0 and W, reference Gibbs state rho0, define moments/support via spectral measure of W under rho0. Golden–Thompson gives Tr exp[-beta(H0+W)] <= Tr exp(-beta H0)exp(-beta W), hence lower free-energy bound mu-log(M_max)/beta. Gibbs variational gives upper mu, NOT the classical mu-log(M_min)/beta in general. With noncommuting W, exponential perturbation is not exact and the two bounds need not be sharp for fixed quantum H0. Infinite-dimensional extension requires common domains, trace class and valid trace inequality; no general exact Coulomb result. Prior art two-sided quantum Bogoliubov and Golden–Thompson bounds DOI 10.1007/s11005-022-01586-3. For a common restricted Hilbert space or classical phase domain, not arbitrary projected trace.

Divide total supercell interval by atom count N. If independent per-atom corrections in phases alpha=s,l lie in [L_alpha,U_alpha], and reference phase difference Delta g0 in [d0-,d0+], target phase difference lies in
 [d0-+L_l-U_s, d0++U_l-L_s].
Add independent bounded numerical/systematic errors explicitly; common constant energy offset cancels exactly (use same convention in both phases). No automatic cancellation of XC/model errors from small per-phase RMSE. If both phase branches continuous and actual Delta g monotone with -d Delta g/dT>=s_min>0 throughout, and interval signs strictly positive at lower T and negative at upper T, at least one branch crossing and uniqueness follow; actual equilibrium melting needs no preempting competing phase. A single T at which true gap known within E of zero yields |T-Tm|<=E/s_min only if crossing exists in certified interval. To bracket without entropy lower bound, use interval sign tests at multiple temperatures and continuity (not necessarily uniqueness). No absolute first-principles claim from this certificate unless underlying target Hamiltonian error also independently bounded relative to physical Hamiltonian.

Constructive fallback to cumulant truncation when support/tail information fails: along common finite-volume affine path H_lam=H0+lam W, phase free energy is concave in lam (Gibbs variational), slope m(lam)=E_lam W nonincreasing, including noncommuting W. For partition 0=lam_0<...<lam_n=1, integrated correction bracket by sum Delta lam_i m(lam_(i+1)) <= Delta G <= sum Delta lam_i m(lam_i). If only certified node intervals [m_i^-,m_i^+], replace right endpoints by lower and left by upper. Exact-node width <= max step*(m(0)-m(1)); no assumption of smooth integrand or high-order cumulants. Use finite-variance/nonsingular endpoints (ideal-gas singular repulsive endpoint not covered without separate treatment), common phase domain and finite Gibbs traces. In thermodynamic limit can use one-sided subgradients and suitable convergence; no automatic uniform phase sampling or certified node expectations. At each refinement retain prior intersection to obtain nested certificates; stop only when phase-gap budget achieved. This is standard concavity/Darboux or telescoping two-sided Bogoliubov, NOT a novel TI algorithm. See DOI 10.1002/jcc.21712, DOI 10.1063/1.3023062, DOI 10.1007/s11005-022-01586-3; recent "Fullqubit alchemist" paper includes left Riemann discretization bound DOI 10.1038/s41534-026-01275-2. Computational benefit must be tested; may be much looser than empirical quadrature.

## 4. Numerical sanity checks and quantitative feasibility

Executed calculations/constructive_moment_check.py. Local and remote Git blob 1a402e22f551b3c25e56fee9eb68cc7fc91bfc95; SHA256 84a323388dd263321cf48a20f80b033d9f1fe9088f1e5a4dac0913b801bcc985; stdout SHA256 082da553963fb6562401bcf54dcc6c9803765f6e58a37701a02a2032273a09e4. NumPy/SciPy HiGHS and Hermitian eigensolver. Exploratory parameter grid, not preregistered or interval-certified.

12 cases of bounded-moment LP extrema (24 LPs), support pairs (.5,1),(1,.5),(1,1), variance .1,.25, beta .5,3. 1001 uniformly spaced support points augmented with exact extremizers. Max absolute error in free-energy extremum 1.89885375e-8 in dimensionless test energy units; all solver statuses success. Some small-beta solutions affected by LP feasibility/optimality tolerances, not exact interval certification. 512 seeded independent 8x8 complex Hermitian matrix pairs, beta uniform .1–4. All satisfy GT lower <= actual correction <= Gibbs upper and exponential moment envelope; minimum observed actual margin .0059542762, largest observed actual-minus-GT lower gap 1.9555019131 in test energy units. These are numerical algebra checks, not physical simulations.

Illustrative N=64, T=1687 K, exact stipulated sigma_W=.1 eV total supercell, mean zero, symmetric support [-a,a] eV. NOT measured silicon residuals. Bounds in meV/atom:
|a eV|lower correction|upper correction|temperature interval full width for one phase only, K (HSE tangent slope)|
|---:|---:|---:|---:|
|.1|-.49970528|-.49970528|0|
|.2|-.69642632|-.37389015|1.145513|
|.5|-1.61579601|-.22595015|4.936147|
|1|-5.35028699|-.13366990|18.527227|
|2|-17.63579537|-.07245340|62.377596|
|4|-45.74018446|-.03764327|162.316183|

Same mean/variance, drastically different certified correction width. At a=1 eV both phases independently having same uncertainty widths would yield full temperature width ~37 K, even with exact reference free-energy gap and slope and no further errors. Neither the chosen variance nor support is a certified value for Si. Mean-zero illustration does not constrain actual phase-dependent residual offsets.

## 5. Extensive rare-tail obstruction to variance-only inference

At each N, abstract two-point residual W_N=-Nr with probability p_N=exp(-cN), and W_N=Nr p_N/(1-p_N) otherwise, r,c>0. Exact E W_N=0, Var W_N/N=N r^2 p_N/(1-p_N)->0, and |W_N|/N<=r for p_N<=1/2. Yet
 lim_N -log E exp(-beta W_N)/(beta N) = -max(r-c/beta,0).
This is direct log-sum-exp asymptotics, not a physical finite-range model construction. Any polynomial number of iid reference samples sees no rare event with probability tending to 1 (union bound m p_N). Thus per-atom residual variance tending to zero does NOT by itself certify free-energy correction in thermodynamic limit, even with bounded residual per atom. The relevant missing information is the exponentially tilted lower tail or large-deviation rate. Do not infer this behavior occurs in actual silicon. Rare-event sampling/overlap literature is established, no novelty claim.

At T=1687 K, r=.02 eV/atom,c=.08, limit -8.370047029 meV/atom, about 29.7 K on HSE slope if present in just one phase. Executed results:
|N|p_N|Var(W_N)/N in eV^2|correction meV/atom|
|---:|---:|---:|---:|
|32|.07730474044|.001072402472|-8.80754458|
|64|.005976022895|.0001539059315|-8.42317420|
|128|3.571284964e-5|1.828563205e-6|-8.37076191|
|256|1.275407630e-9|1.306017414e-10|-8.37004725|
|512|1.626664621e-18|3.331409145e-19|-8.37004703|
|1024|2.646037791e-36|1.083817079e-36|-8.37004703|

No claim of actual material residual distribution, no finite-sample confidence intervals. This is a negative test of a possible variance-only sufficiency claim. Constructive remedy: certify tails or sample tilted ensembles with independently controlled integration errors; neither is presently available for selected Si Hamiltonians.

## 6. Data access feasibility and next gate

Potential public benchmark resources: Cambridge GAP Si original DFT training data and model https://doi.org/10.17863/CAM.65004 (ColabFit Si_PRX_GAP 2231 configurations, https://materials.colabfit.org/id/DS_u9wd92plbetq_0); Si_JCP_2017 PBE data 1110 configurations across diamond, beta-tin, R8, liquid, https://materials.colabfit.org/id/DS_paehju6qhaym_0, publication DOI 10.1063/1.4990503. These could support a reference-potential residual and phase-specific holdout audit. Training datasets or arbitrary configurations are not independent canonical samples, cannot alone certify exponential tails or phase free energies; no such files downloaded or assessed in this session. Si RPA article supplement text retrieved, attempted page images failed via publisher endpoint; main Table I image successfully inspected. No raw paired equilibrium configurations or exact support bounds obtained. Do not treat table-reported statistical errors as certified intervals, or assume that zero-pressure unrestricted equilibrium is the condensed-phase coexistence calculation.

Decision: GO for data-based feasibility audit of paired residuals, ideally independent canonical samples of a public reference potential with consistent DFT labels, phase-balanced holdout, benchmark model gap and independent finite-size/entropy estimates. Freeze data eligibility, phase definitions, energy offset convention, target tolerance (10 K, <=2.8 meV/atom total gap budget), and no fitting Tm before analysis. If no credible data or compute to bound target Hamiltonian residual and phase gap, stop the numerical material claim. All mathematical ingredients found direct prior art; no manuscript from routine moment or TI inequalities. Only proceed if physically meaningful predictive result or genuinely distinct information certificate can be supported. NO-GO for actual first-principles melting prediction, publication, CI or physical validation. No new spending.
