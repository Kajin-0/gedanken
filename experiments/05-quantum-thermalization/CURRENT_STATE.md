# Spectral foundations of quantum equilibration and irreversibility

## 2026-12-08 — finite structured-reservoir spatial cost
Proof [FINITE_RESERVOIR_SPATIAL_COST_2026-12-08.md](FINITE_RESERVOIR_SPATIAL_COST_2026-12-08.md), pinned 48e306c1d21b02f5ed66fa7455416e4220dc4411, numerical artifacts 84b6e071604a54505b40c43fc7da62fb422335ca. Preceding [REGULARITY_MEMORY_CROSSOVER_2026-12-08.md](REGULARITY_MEMORY_CROSSOVER_2026-12-08.md) pinned eb7beae2507d9d57818d38bea0765466de219cc9; its evidence at deb3ddc0d4270eba09cd9d93875bdd6fa1701b08. Both candidate analytic results, no novelty clearance.
Marginal reservoir (squared bonds (2k+4)/(2k+3),(2k+2)/(2k+3)) truncated after L pairs into infinite uniform lead. Exact y_R(0+)=1/(L+1). q=.5,p=.75,d=4^-m,w=d/(L+1), beta_m=d log(L+1)->beta finite, P=p/(1+p q² beta), a=q²P. Exact finite-tail estimate V exp(-D)<=y_R(eta)<=V with V=y_free/(L+1)+eta H_L, H_L=(harmonic(L)+harmonic(L+1)-1)/2, D=eta L/2+eta²[L+L(L-1)/4]. Then B_m,L(xw)->P x/(x+a). Central rescaled spectral measure converges vaguely to Cauchy mass P,width a. Remaining mass p-P spreads continuously over logarithmic energies z in (0,beta); outer spectral measure diffuse in joint limit. Thus triangular return W(v/w)->P²*2(2av-1+exp(-2av))/(2av)² for fixed v>0; W->0 if Tw->infinity. For beta=0, T->infinity and Tw->0 gives W->p². For 0<x<beta, W(exp(x/d))->[p/(1+p q² x)]²; x>beta gives zero. If beta_m->infinity, every fixed x preserves infinite marginal crossover. At equality need subleading factors. Physical time hbar/J times dimensionless. No universal length law for arbitrary reservoirs, no fixed-m exterior atom exclusion, no interacting or ETH claim.
Actual execution UTC17:45:01, Python3.13.5 NumPy2.3.5 SciPy1.17.0, exit0. Source c813bdab4a564d3eaa7d938002ab7c2b623a7989, stdout a52ad648ccf79846627501b0579acf381a632436 match remote blobs. 100 exact rational products,400 randomized envelope assertions,6 subcritical windows,15 finite-beta proxy comparisons,5 real-axis central mass quadratures; m12 L4096 window error3.9004e-8 and m10 L1024 real mass error5.3224e-7. Positive fixed beta asymptotic not directly numerically simulated; proxy beta_m decreases. No gigantic-time simulation, certified roundoff or independent proof. Prior art Webb/Olver finite-rank Jacobi formulas, Kozhan resonance, Yafaev scattering known; exact combined time law originality unresolved. Potential S3, achieved unknown, M3 N1 T3 L3 F3 medium.
Next: quantify robustness under bounded microscopic precision, distinguish coherent off-diagonal errors preserving chiral symmetry from onsite detuning; compare interacting or cross-campaign direction if novelty/physical leverage exhausted. Do not force routine extensions. No manuscript, no new spend.


## 2026-12-08 — arbitrary apparent-memory horizons with uniform nonzero hopping

Main candidate in [ARBITRARY_MEMORY_HORIZONS_2026-12-08.md](ARBITRARY_MEMORY_HORIZONS_2026-12-08.md), proof pinned 3e2eed4a1024453831bbe449ecbf05fa22c111a0; actual diagnostic script/output head 4d99e90af323d779755125d1139c2bdacfc828a3. See HANDOFF.md for recovery. One GPT-6.2 agent, zero added expenditure. S3–S4 potential, achieved unknown; no manuscript.

For arbitrary positive finite observation horizons T_m, a single fixed engineered reservoir (chosen for the whole sequence) appended after 2m+1 dimerized bonds gives exact common moments through order 4m+3 and no point spectrum in the attached chain, while the unmodified dimerized chain has boundary zero-mode weight p=3/4. All bonds uniformly in [sqrt(15 pi/8192),2] independent of horizon sequence. The triangular average of local return probability stays at least p²-o(1) for ALL 0<T<=T_m as m grows; for each fixed m the return amplitude eventually vanishes. This is an obstruction to a universal local equilibration-time estimate from finite prefix and bond bounds, not a proof of pointwise indistinguishability or general interacting thermalization. Reservoir deliberately structured, infinite, possibly very fine spectral scales; finite samples and loss not addressed.

Key mechanism: zero-window mass iterates B -> (B+eta²)/(q²+B+eta²), starting from 1/(1+q² I(eta)), I=int dnu/(E²+eta²). Explicit eta=0 map yields lower b_m with absolute error <=eta²(q^-2m-1)/p. Power-law tail gives ordinary crossover, marginal linear pseudogap double-exponential scale, engineered slowly divergent I gives arbitrary horizons. Fixed polynomial reference density enforces uniform bond lower bound via monic Chebyshev norms, and edge Schur bound excludes hidden outside atoms. Spectral concentration and nonnegative sinc² averaging prove actual memory plateau.

Executed 2026-12-08T17:21:51Z, Python3.13.5 mpmath1.3.0, 80 digits, Fraction. 12+12 crossover cases, 6 atom, 4 conservative horizon-bound proxies, 184 exact moment assertions, 4 exact normalization/edge checks. Source/output hashes 521790ff31863d00dcf5bb931a392f03a51c6b1c / 2ede506a38c7512042fe679dba84d9964b7dae08 verified against remote. First illustrative horizon bound 10(m+1) replaced by proved conservative 30(m+1); both runs passed. No simulation of engineered infinite reservoir; analytic proof load-bearing. Prior art slow equilibration, spectral measures, pseudogap impurity, Jacobi theory known. Closest equation-level combination audit outstanding.

Next: audit proof and closest prior art, particularly any existing arbitrary plateau result with fixed uniform bond lower bound and shared moments. If known, retain as baseline. Test whether finite-complexity/regular bath assumptions imply a sharp horizon law, or genuinely interacting extension; compare A6/A7 and melting identifiability, no imported theorem dependency. Preserve seed and unrelated branches. 

## Historical seed (unchanged)


2026-12-07 ET. Seed checkpoint. GO for hostile novelty reconnaissance and a single nontrivial extension; NO-GO for manuscript. The owner allows ambitious detours, backtracking, spin-offs and synthesis. No extra expenditure.

## Scientific question
What spectral/dynamical information is necessary to establish local equilibration and eventually genuine thermodynamic thermalization? Can a physically local Hamiltonian hide an O(1) persistent memory from arbitrarily many exact local spectral moments, and what measurement resolution would distinguish it? Start with a solvable counterexample, not an ETH claim.

## Seed result: bounded local couplings, finite-moment ambiguity, exponential linewidth scale
Let H be a half-line nearest-neighbor hopping operator on sites n>=1, zero diagonal, hopping a_n between n and n+1. Fix J>0 and 0<q<1. Compare:
- D: a_(2k-1)=qJ, a_(2k)=J for every k (semi-infinite dimerized chain).
- L_m: same first 2m bonds, all remaining bonds J (uniform lead).
Both are connected and self-adjoint, norm <=2J, all couplings in [qJ,J], with no vanishing local bond as m grows. Boundary state e1. Define mu_H(B)=<e1|1_B(H)|e1>, A_H(t)=<e1|exp(-iHt/hbar)|e1>.

### 1. Exact moment equality
A closed length-k nearest-neighbor walk starting at site 1 cannot traverse the first differing bond (2m+1) and return in fewer than 4m+2 steps. Thus <H^k>_L=<H^k>_D for every 0<=k<=4m+1. At 4m+2 the only distinguishing walk is the straight out-and-back path:
<M_(4m+2)>_L - <M_(4m+2)>_D = J^(4m+2) q^(2m)(1-q^2).
This also implies equality of derivatives of A and |A|^2 at t=0 through order 4m+1. Exact arithmetic verification: 48 assertions for q=1/4,1/2,3/4 and m=1..8.

### 2. Opposite asymptotic memory
D has normalized zero mode phi_(2k+1)=sqrt(1-q^2)(-q)^k (k>=0), phi_even=0. Its boundary spectral atom weight p=1-q^2 is independent of m. The long-time Cesaro mean of |A_D|^2 equals the sum of squared atom weights (Wiener identity), hence >=p^2.
L_m has no eigenvalues: outside [-2J,2J] excluded by the norm bound; inside the uniform-tail band all solutions oscillate and at endpoints are constant/linear times alternating factors, so none is square summable except the zero solution, which propagates to the entire chain by nonzero bonds. Its boundary spectral measure is absolutely continuous: finite continued fraction of the uniform-tail square-root resolvent is analytic with finite boundary values and strictly nonzero imaginary part on the open band; singular measure can only remain at endpoints, where absence of atoms excludes it. Riemann-Lebesgue then gives A_L(t)->0. This is thermodynamic-limit local relaxation; finite chains recur. No assumption of many-body chaos.

Physical embedding: nearest-neighbor number-conserving free fermion or open XX spin chain, infinite-temperature normalized boundary density correlation C(t)=4< (n1(t)-1/2)(n1-1/2)>_infty=|A(t)|^2 by Wick contraction. Equivalently prepare site 1 occupied with all other sites maximally mixed; excess occupation is C(t)/2. This supplies a genuine local observable and many-body Hilbert space but is integrable, and does NOT establish Gibbs thermalization of general initial states. Classical coupled-mode photonic waveguide amplitudes supply another direct test (loss and finite-size reflection controlled).

### 3. Exact resolution crossover
Set dimensionless eta>0 (physical imaginary energy J eta), y=-J Im <e1|(i J eta-H)^(-1)|e1>, B=eta y=integral (J eta)^2/(E^2+(J eta)^2) dmu(E). B is a Lorentzian-window spectral mass, not a raw spectral density. Equivalently B=(J eta/hbar) integral_0^infty exp(-J eta t/hbar) Re A(t) dt.
Uniform-tail y0=2/(eta+sqrt(eta^2+4)). One dimer transforms y via f_eta(y)=(eta+y)/(q^2+eta^2+eta y). L_m has y=f_eta^m(y0).
At fixed m, B_L->0 as eta->0; B_D->p. At fixed eta>0 and m->infty both boundary resolvents converge by strong convergence of the bounded operators. The limits do not commute.

Set eta=x q^(2m) with fixed x>0, p=1-q^2. Then
lim_(m->infty) B_L = p x/(p+x), while lim B_D=p.
Proof: f represented by real symmetric matrix M=[[1,eta],[eta,q^2+eta^2]], determinant q^2. Eigenvalues lambda_+=1+O(eta^2), lambda_-=q^2/lambda_+. The dominant orthogonal projector has entries P11=1+O(eta^2), P21=eta/p+O(eta^3), P22=O(eta^2). Thus M^m=lambda_+^m P+lambda_-^m(I-P); lambda_+^m->1, lambda_-^m/q^(2m)->1. Acting on (y0,1), y0->1, numerator tends to 1, denominator/q^(2m)->1+x/p. This proves the limit for each fixed x. At x=p the open-lead broadened mass tends to p/2; physical crossover energy J p q^(2m), angular frequency J p q^(2m)/hbar. A linewidth-scale result, not a direct proof of pointwise exponential decay. q=1/2, m=10: 41 exact matching moment orders including order zero? Counting explicitly orders 0..41 = 42 moments; eta=q^20=9.536743e-7, B_L=0.4285718081 at x=1 vs limiting p=0.75 for D. Numerical recurrence checks in verify_seed.py. No independent experiment.

### 4. Finite-data minimax consequence and counterweight
For any estimator of long-time return mean using only the shared moments through 4m+1, even with common bounds [qJ,J] and nearest-neighbor structure, worst-case absolute error >=p^2/2, since the two admissible values are 0 and >=p^2. This is a restricted worst-case obstruction, not impossibility when the full Hamiltonian is known.
For q=1/2 the lower bound is 0.28125, independent of m. The standard Christoffel bound on the maximum possible atom at zero for truncated moments is also relevant; do not claim that bound as novel. Known finite moment theory, SSH boundary modes, localization and scattering make standalone novelty doubtful.

## Preliminary literature (2026-12-07)
- Short & Farrelly, Quantum equilibration in finite time, NJP 14 013063 (2012), https://doi.org/10.1088/1367-2630/14/1/013063 — finite-time gap-based equilibration.
- Gogolin & Eisert, Equilibration, thermalisation, and the emergence of statistical mechanics in closed quantum systems (2016), https://doi.org/10.1088/0034-4885/79/5/056001 — established framework and distinctions.
- Equilibration Time Scales of Physically Relevant Observables, PRX 7 031027 (2017), https://doi.org/10.1103/PhysRevX.7.031027 — observable-dependent equilibration.
- Kozhan, finite-range perturbations of finite-gap Jacobi/CMV operators, https://arxiv.org/abs/1410.7272 — relevant established spectral theory.
- Webb & Olver, Spectra of Jacobi operators via connection coefficient matrices, https://doi.org/10.1007/s00220-021-03939-w — moment/recurrence and spectral-measure machinery.
- Topologically protected bound states in the continuum in the SSH chain, https://doi.org/10.1103/xmp6-v4zq (2026) — related SSH/lead geometry; inspect differences before any priority claim.
Only abstracts/metadata and search excerpts reviewed at this checkpoint, not exhaustive full-text novelty review. Standard methods and SSH edge states are prior art. No scientific priority claim.

## Next frontier / stop criteria
1. Hostile search for exact finite-moment/crossover formulation in SSH, resonance, moment-problem and local equilibration literature. If collision, preserve as baseline and pivot.
2. Prefer an interacting finite-density extension with strictly bounded local couplings, matched local commutator moments, and a robust persistent-memory contrast not explained merely by a free one-particle edge state or exact conserved boundary operator. Compare strong zero modes, prethermalization, operator Krylov chains, locality and ETH. Require explicit observable and finite-size/thermodynamic order of limits.
3. Alternative spin-off: quantitative stability of a finite-resolution bound-state/continuum distinction with experimentally admissible errors and controlled loss. Reject if standard spectral-resolution theory already supplies it or practical effect is negligible.
4. Synthesis opportunity: compare with static melting information obstruction and rare-fast-state hidden timescale, without pretending a general theorem exists. No manuscript until a significant independently falsifiable contribution is isolated.

Verification scope: local standard-library Python run, not CI or independent experimental replication. Root and previous branches must remain unchanged.
