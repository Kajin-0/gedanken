# Near-contact shell-invisible perturbations: exact width derivative

2026-12-07 UTC. Distinct analytical track, not a modification of the frozen 1.45–1.70 diameter numerical bump. No new spending. No actual continuum phase-existence proof, priority claim or manuscript.

## 1. Motivation and literature boundary

Independent hard-sphere phase normalization remains unresolved; established phase-switch (Wilding and Bruce, https://doi.org/10.1103/PhysRevLett.85.5138), tethered (Fernandez et al., https://doi.org/10.1103/PhysRevLett.108.165701), and Einstein crystal (Frenkel and Ladd, https://doi.org/10.1063/1.448024) techniques are appropriate but no independent implementation or baseline reproduction completed here. Do not keep optimizing volume sampling. Instead seek an exact local analytical response with no unknown phase normalization in the derivative. Strong prior art: Barker–Henderson effective hard-sphere diameter and Rowlinson repulsive perturbation expansion (review https://doi.org/10.1021/je9009464; comparative mapping https://doi.org/10.1039/C2SM26245B). The effective-diameter integral below is NOT novel. Candidate distinction is exact all-order reference-static preservation together with a finite-amplitude width derivative for arbitrary fixed fractional-coordinate basins. No exhaustive priority clearance.

## 2. Exact finite-system theorem

Use D spatial dimensions (D=3 for FCC), N>=2 monatomic classical hard spheres, diameter unit 1, cubic periodic cell of volume V=L^D. p=beta P in diameter units, x=beta lambda>=0. Phase domains B_alpha in fractional positions s in [0,1)^(DN) are fixed measurable sets of positive Lebesgue measure, independent of V,p,x,epsilon and diameter. Use identical kinetic, indistinguishability and any fixed basin-weight conventions across perturbations; phase labels are not inferred from a V-dependent order cutoff. Ignore common prefactors. Minimum fractional pair distance m(s)>0 a.e. under periodic minimum image; set d(s)=m(s)^(-D) with self-image lower cutoff if needed. For the derivation assume d(s) is pair-controlled a.e. (in a cubic box in D=3 minimum pair fractional distance <=sqrt(3)/2<1 for N>=2, so self-image constraint is redundant). If collar range is small enough that periodic image convention is well-defined, take minimum-image pair interaction explicitly; no additional fixed absolute box-size cutoff that would spoil dilation.

At fixed s the allowed baseline V>=d(s). Assume the closest unordered pair is unique almost everywhere; equality of distances between distinct pairs occurs on a finite union of measure-zero piecewise polynomial sets in the continuous fractional space. Define q in C_c^infty((0,1)), q>=0, nonzero, W_e(s,V)=sum_{i<j}q((r_ij-1)/e), e>0. For FCC and e<sqrt(2)-1 all shell values and every derivative of added interaction vanish, and nonnegative x preserves classical close-packed enthalpy minimum at P>0. Hard core itself is discontinuous; do not claim smooth total force constants.

Define Z_alpha(p,x,e)=integral_B ds integral_d^infty V^N exp(-pV-x W_e) dV, g_alpha=-log Z_alpha/N (dimensionless). At e=0, Z0 independent of x. The integrand change is nonzero only V in [d,d(1+e)^D]. Substitute V=d(1+e t)^D with 0<=t<=1. At fixed s with unique closest pair, for sufficiently small e all other pairs lie beyond 1+e throughout this interval. Thus W_e -> q(t) there. Dominated convergence is rigorous at finite N for p>0: after division by e the integrand is bounded by D d^(N+1)(1+e0)^(D(N+1)-1) exp(-p_min d) on a bounded fractional measure and t interval, for p in compact positive range and x>=0. Hence

    lim_{e->0+} (Z0-Z_e)/e
       = D I(x) integral_B d^(N+1) exp(-p d) ds,
    I(x)=integral_0^1 [1-exp(-x q(t))] dt.

An integration by parts in V yields p integral_d^infty V^(N+1)e^-pV dV = (N+1) integral_d^infty V^N e^-pV dV + d^(N+1)e^-pd. Therefore

    partial_e g_alpha(p,x,0+) = D I(x)[p v_alpha(p,0)-(1+1/N)]
    v_alpha=<V>/N.

Equivalently, increasing the actual hard diameter to b gives exact scaling Z_alpha(p;b)=b^[D(N+1)] Z_alpha(p b^D;1) for these scale-independent domains, and the collar width derivative equals I(x) times the hard-diameter derivative at b=1. Finite x arbitrary nonnegative; this is NOT an expansion in x. Remainder o(e) at fixed N; no asserted O(e^2), uniform-in-N control, or finite-e hard-diameter equivalence. The dominated convergence argument also gives uniform expansion on compact p>0 and bounded x (pointwise eventual single pair, uniform continuous weights; same envelope).

Let a baseline crossing p0 exist between two such branches with Delta v=v_l-v_s>0. Then Delta g(p0,0)=0; crossing near p0 persists by continuity and derivative p Delta g=Delta v>0 near p0 for small e (dominated convergence of V moments). Expansion yields

    p_m(x,e)=p0[1-D e I(x)]+o(e).

The baseline normalization must exist in the SAME basin convention, but the fractional width derivative is independent of its value and Delta v; no separate free-energy absolute calculation enters the coefficient. This is a conditional statement about basin equality; actual equilibrium phase selection not automatically proved. In physical fixed P and fixed lambda, x/p is constant, x0=lambda/(kBT0), x=x0 p/p0. Uniformity near x0 gives

    T_m(e)/T0 = 1+D e I(x0)+o(e).

Repulsive collar raises the temperature (decreases reduced coexistence pressure), opposite the preliminary original farther-shell response. No numerical sign proof for the original bump implied. The linear coefficient for any x0>0 is strictly positive even though every perturbation jet at FCC shells is zero. In 3D epsilon<sqrt(2)-1 guarantees support below second shell; actual hard diameter unchanged. Higher-order terms may change sign at wider collars; no claimed finite-e accuracy.

## 3. Thermodynamic-limit order and exact contact derivative

At baseline thermodynamic solid/liquid coexistence assume radial pair measures with one-sided continuous contact g_alpha(1+), hard-sphere virial equation p=rho+(2 pi/3)rho^2 g_alpha(1+), including orientation-averaged crystalline contact, and differentiable persistent equilibrium branches under each fixed e. Then per particle W expectation for q collar is 2 pi rho integral r^2 g(r) q((r-1)/e) dr. Thus

    lim_e->0 (Delta w_e/e) = 3 p Delta v integral q(t)dt,
    lim_e->0 (1/e) partial_x p_m(x,e)|x=0 = -3 p integral q,
    lim_e->0 (kB/e) partial_lambda T_m|lambda=0 = 3 integral q.

The density-independent cancellation uses hard-sphere Delta s/kB=p Delta v. In D dimensions replace 3 by D using the D-dimensional contact virial. This takes thermodynamic limit first at fixed e, then response derivative x=0, then e->0, unlike finite-N arbitrary x width derivative. It gives a conditional explicit thermodynamic-limit finite-range melting nonidentifiability witness: for sufficiently narrow fixed e the slope is nonzero and sufficiently small positive lambda changes coexistence T under persistence. No uniform finite-x thermodynamic width expansion is proved. Uniform cavity response or a suitable uniform contact-cluster bound would be required to commute N and e. Contact identity alone and finite-N dilation are not such a proof. Existing BH effective-diameter theory is a strong collision; do not describe result as a new effective-diameter formula.

## 4. Frozen numerical sanity test (before computation)

Use N=2 in D=3, fractional minimum-image relative coordinate radial basin A: 0.40<r_frac<0.45, B: 0.15<r_frac<0.38, both inside cube half-width. Relative-coordinate measure 4 pi r_frac^2 dr_frac; one common translation factor cancels. These are artificial geometric basins, NOT solid/liquid phases. Vmin=r_frac^-3. Choose q(t)=exp(1-1/[1-u^2]) for |u|<1, u=(t-.5)/.25 (support .25,.75), else zero. x=0.5,2,5; e=.01,.005,.0025,.00125. Compute Z directly by quadrature: baseline inner volume integral via exact integer-shape gamma survival, perturbed subtract collar integral in t. Baseline crossing from Z_A=Z_B with fixed p bracket [1e-5,2]; if no bracket, report failure rather than alter basins. Check numerical crossing shift divided by e against -3 p0 I(x); report all widths and amplitudes, residual and convergence. Also verify hard-diameter scaling using exact baseline p shift (1+e I)^-3. No simulation or thermodynamic limit inference. Numerical quadrature is only a check of proof algebra and normalization; finite-size physical melting validation remains open.

## 5. Next gate

Compute frozen quadrature test, independently inspect derivation and prior-art collision. If validated, retain as a conditional explicit analytical witness in addition to (not instead of) original physical-model attempts. Prioritize a uniform thermodynamic-limit finite-amplitude width bound, or a stronger theorem on minimal physical input, before further costly numerical coexistence. No CI certification.
