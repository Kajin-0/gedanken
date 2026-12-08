# Gapless phonon spectral moments: constructive and order-optimal free-energy enclosure

2026-12-08 UTC. Distinct constructive spectral question after silicon data gate failure. Prior continuum/lattice and coarse-graining results retained. No DFT, raw material data, particle simulation or spending.

## 1. Model and independent spectral prior

Stable harmonic crystal, thermodynamic normalized measure mu of squared frequencies x=(omega/omega_max)^2 in [0,1], normalized by mode count. Known common upper frequency omega_max>0. Assume cumulative spectral tail F(x)=mu([0,x])<=C x^alpha for all 0<x<=1, alpha>0,C>=1. This excludes atoms at zero and ensures logarithmic integrability; acoustic zero at a single wavevector has zero thermodynamic measure. Finite supercell exact translations must be removed or handled separately, not assigned finite log energies. A three-dimensional regular linear acoustic dispersion with no other soft modes is consistent with alpha=3/2, but Debye asymptotic alone does not certify a numerical C on the full interval. Free energy per atom for 3 modes is 3 kBT integral log(2 sinh(y sqrt(x)/2)) dmu, y=beta hbar omega_max. Classical harmonic integrand log y + .5 log x. Identical mode counts/frequency scale necessary for comparisons. Positive T and fixed volume; no anharmonic or liquid free energy inferred.

Independent sufficient physical prior for a periodic crystal of r atoms per primitive cell: three acoustic frequencies omega_j(k)>=c |k| on a centered Brillouin zone, with c>0 (global lower dispersion bound, NOT just sound velocity at Gamma); optical branches uniformly >=omega_gap>0. For x<x_gap=(omega_gap/omega_max)^2, normalized mode fraction <=A x^(3/2), A=(4 pi/3)(omega_max/c)^3/(r |BZ|), intersecting sphere with BZ only lowers it. For x>=x_gap use <=1. Thus C=max(1,A,x_gap^(-3/2)) works when optical modes exist; omit gap term if r=1. More general multiple soft points require separate counting. No certified c, gap or C obtained for silicon.

## 2. Explicit degree-m polynomial enclosure without a gap

For integer n>=2, integer k>alpha, set m=k(n-1), theta=arcsin sqrt(x). Define r(x)=[sin(n theta)/(n sin theta)]^(2k), r(0)=1. The Chebyshev second-kind identity U_(n-1)(cos theta) shows its even power is a polynomial in cos^2 theta=1-x of degree m. By the finite exponential sum for sin(n theta)/sin theta, |ratio|<=1. Also |sin(n theta)|<=1. Hence 0<=r(x)<=min(1,(n^2 x)^(-k)).
Define p_m(x)=integral_x^1 (1-r(t))/t dt. Since r(0)=1, integrand is polynomial of degree m-1, p_m is polynomial degree m. For x>0:
 -log x = p_m(x)+integral_x^1 r(t)/t dt.
By nonnegative Tonelli and F(t)<=C t^alpha,
 0<= integral(-log x-p_m(x))dmu = integral_0^1 r(t) F(t)/t dt
 <= C n^(-2 alpha)[1/alpha+1/(k-alpha)] = E_m.
Proof of last step: split at n^-2, use r<=1 below and r<=n^(-2k)t^-k above, extend the latter integral to infinity for upper bound. Therefore exact moments M_j=integral x^j dmu, j=0..m, give one-sided interval [integral p_m,integral p_m+E_m] for negative log moment. For arbitrary degree budget choose n=floor(m/k)+1 and use available moments; bound O(m^-2alpha). Two measures with same moments and same C,alpha have log moment difference <=E_m, not 2E_m, because shared one-sided approximation. Classical harmonic free-energy full width per atom =1.5 kBT E_m; midpoint worst-case error half that width. For m<k can use trivial bound integral(-log x)<=C/alpha. This is a uniform CDF-tail class, not a fixed known DOS weight. No claim of sharp constant.

No-gap prior is necessary in some form: without a quantitative tail constraint an arbitrarily small spectral mass at an exponentially tiny frequency can change log moment appreciably; ordinary finite moment accuracy cannot control that singularity. Exact translational zero modes not a legitimate contribution to this harmonic formula.

## 3. Matching minimax lower bound

For alpha>=1 and C>1, take j=m+1, Q_j(x)=P_j^(alpha-1,0)(1-2x)/P_j^(alpha-1,0)(1), standard Jacobi polynomial. NIST DLMF 18.14.1, https://dlmf.nist.gov/18.14, gives |Q_j|<=1 since alpha-1>=0. Let eta=min(1,C-1)>0, dmu_±=alpha x^(alpha-1)(1±eta Q_j(x)) dx. These nonnegative normalized measures have F<= (1+eta)x^alpha<=C x^alpha and exact matching moments through degree m by Jacobi orthogonality. Rodrigues:
 x^(alpha-1) P_j^(alpha-1,0)(1-2x)= (1/j!) d^j/dx^j[x^(j+alpha-1)(1-x)^j].
Integrate against log x by parts j times, boundary terms vanish (x^alpha log x and powers x^alpha at lower endpoint, upper factor (1-x)^j):
 integral x^(alpha-1) P_j(1-2x) log x dx = -B(alpha,j+1)/j.
Thus absolute log moment gap
 L_m = 2 eta alpha B(alpha,j+1)/(j binom(j+alpha-1,j))
 ~ 2 eta alpha Gamma(alpha)^2 j^(-2alpha).
Every deterministic estimator based only on exact first m moments incurs worst-case error >=L_m/2 for these measures (same data). Upper midpoint estimator error <=E_m/2. Hence optimal exponent Theta(m^-2alpha) over this class, for alpha>=1,C>1 fixed. In three dimensions alpha=1.5 gives Theta(m^-3), asymptotic gap constant 3 pi eta/4. Not a claim of minimax exact constants, not proven for alpha<1 or C=1, and extremal densities not proven realizable by finite-range mechanically stable atomic crystals. May include point masses away from zero in upper class. Prior results on Jacobi-weight singular quadrature are strong collisions; see section 7.

## 4. Quantum harmonic extension

Euler product sinh z/z=prod_(l>=1)(1+z^2/(pi l)^2) gives
 log(2 sinh(y sqrt(x)/2)) = log y + .5 log x + sum_l log(1+a_l x), a_l=(y/(2 pi l))^2.
Set r_l=a_l/(1+a_l); expand log(1+a_l x)=log(1+a_l)-sum_(s>=1) r_l^s(1-x)^s/s. Truncate at degree m. The omitted nonnegative magnitude is bounded uniformly by
 R_m <= sum_l r_l^(m+1)/[(m+1)(1-r_l)] <= (y^2/24) r_1^m/(m+1).
Sum_l a_l=y^2/24. Thus same polynomial moments give quantum harmonic per-mode one-sided dimensionless error <=E_m/2+R_m, per atom <=3 kBT(E_m/2+R_m), including low acoustic frequencies. Both classical and analytic approximations overestimate the true f (replace log x by -p_m). At fixed finite y, R_m exponentially small; no uniform claim as T->0. In lower pair, Jacobi integral of each log(1+a_l x) has same sign as log x by Rodrigues and sign of j-th derivative, so no cancellation: quantum pair gap >=L_m/2 in dimensionless per-mode free energy. Summing justified by uniform convergence of smooth terms for fixed y. Order-optimal exponent also holds at fixed positive T.

## 5. Practical moment acquisition and noise

For finite-range periodic harmonic dynamical matrix D(k) with mass-weighted eigenvalues omega^2, scale by omega_max^2; entries are finite Laurent polynomials in e^(ik dot lattice vectors), integer translation coordinates each bounded by R. Normalized moment M_j=(3r |BZ|)^-1 integral trace[(D/omega_max^2)^j] dk. Product trace has Fourier support <=jR in each coordinate. Uniform L^3 grid on primitive reciprocal torus with L>mR integrates all j<=m exactly (geometric series orthogonality, exact arithmetic). This is true even including k=0 in polynomial moments, not in the log directly. Equivalently moments are sums of closed walks through finite-range force constants. No diagonalization or full dispersion required; still may be computationally expensive. Long-range Coulomb force constants, approximate D(k), phonon instabilities, and finite precision require independent error accounting.

Raw monomial coefficients can be ill-conditioned. For a polynomial in Chebyshev basis T_j(1-2x), if each moment estimate has absolute error <=delta_j, additive error <=sum |c_j| delta_j. For classical p_m, 0<=p_m<=p_m(0); Markov inequality on [0,1] gives ||r'||<=2m^2 since ||r||<=1, so p_m(0)<=integral_0^1 min(1,2m^2 t)/t dt=1+log(2m^2). Discrete cosine or exact Chebyshev expansion yields sum |c_j|<=sqrt(2(m+1)) ||p_m||_infty by cosine orthogonality/Cauchy-Schwarz. Thus explicit worst-case noise amplification upper bound. This is a sufficient bound, not sharp or tested for measured moments; no certification of electronic-structure force constants. If moment errors are correlated, do not infer cancellation absent independent information.

## 6. Executed checks

Source calculations/phonon_moment_check.py, verified exact local/remote Git blob 3a23525481933ff9cbbd65465981baf83c826554; SHA256 194db7b6b1259f99f5c32ba3218ab0dcf95347a18b2dcb81321db0bab68ec6b3, stdout SHA256 5d6416b1752a1ccfd26539c9151d3c8a6a7b779edbb024d7b554e6c5626c09e2. Python Fraction exact polynomial and moments, SciPy quadrature. Exploratory grid, no interval certification, no preregistration.

Physical harmonic lattice test (not real material): simple cubic nearest-neighbor harmonic Hamiltonian with three independent identical scalar displacement components, springs on each nearest-neighbor displacement difference. Positive stable except global translations, not a model of realistic rotationally invariant interatomic central forces. Normalize x=(sin^2(k1/2)+sin^2(k2/2)+sin^2(k3/2))/3, k uniform [-pi,pi]^3. sin(|k_i|/2)>=|k_i|/pi gives C=pi sqrt(3)/2=2.72069904635, alpha=1.5. Each sin^2 component has exact moments binom(2j,j)/4^j; combine multinomially using exponential generating functions (rational). Independently integrate negative log moment via integral_0^infinity ([exp(-t/6) I0(t/6)]^3-exp(-t))/t dt using scaled Bessel i0e; identity follows Frullani and nonnegative integrand for x<=1. Result .8115173468177985, quadrature estimated error 2.1483e-13 (not rigorous). Five degrees:
|m|polynomial estimate|observed error|analytical E_m|error/E_m|classical bound at 1687 K meV/atom|
|---:|---:|---:|---:|---:|---:|
|4|.7688614540466392|.0426558927712|.268711016924|.158743|58.5955592|
|8|.8025206349206350|.00899671189716|.0580415796555|.155005|12.6566408|
|16|.8099865091536634|.00153083766414|.00995225988606|.153818|2.1702059|
|32|.8112911956188965|.000226151198902|.00147673467473|.153143|.322019153|
|64|.8114865454084266|.00003080140937195|.000201886564180|.152568|.0440237109|
At degree 32 the harmonic classical enclosure width is smaller than the earlier .50 meV planning allocation, but not evidence the Si reference phase or entire vibrational error meets this target. Temperature chosen only for comparison with previous benchmark. Exact polynomial evaluation by rational arithmetic, not measured moment noise. No actual material DOS.

18 Jacobi checks alpha=1,1.5,2.5, n=3,5,9,17,33,65, k=floor(alpha)+1, C=2. Maximum numerical matching moment residual 2.83230731624e-16 (Gauss-Jacobi quadrature exact for tested polynomial products in exact arithmetic), max absolute log-gap quadrature discrepancy 1.55935377458e-16. Tested beta formula <=E_m in all cases. For alpha=1.5, degrees 4,8,16,32,64,128: L_m respectively .0125965424667,.00255641983887,.000422035587792,.0000613186254329,.00000829043345555,.00000107870512337; m^3 L_m tends toward 3pi/4, last value 2.26220861. General asymptotic follows gamma ratio. Additional smooth beta-CDF residual integral checks pass; numerical ratio max .34655879344. At alpha=1.5,C=2, m32 E=.0010855553294 and classical interval width .236717952 meV at 1687 K; minimax lower bound .006685619 meV absolute error, not exact minimax value.

12 quantum omitted-series checks y=.1,.55,2,10 and m=4,16,32, all below analytical R_m. Largest observed partial remainder/bound .608506523. IMPORTANT: source declares 2001-point x array but actual test evaluates maximum remainder at x=0 only, and truncates sum at 20000 product terms and 1000 omitted powers. This is a partial sum sanity check, not independent validation of full remainder or 2001-point test; rigorous bound is from analytic proof. No excluded failed tests.

## 7. Prior art, limitations, next gate

Direct harmonic thermodynamics from DOS standard, https://docs.materialsproject.org/methodology/materials-methodology/phonon-dispersion ; logarithmic phonon moment for liquids already studied, DOI 10.1103/PhysRevE.69.031204. Strong mathematical antecedent: "Rates of convergence of Gaussian quadrature for singular integrands" (1984, https://weizmann.elsevierpure.com/en/publications/rates-of-convergence-of-gaussian-quadrature-for-singular-integran/), and Jacobi projection endpoint rates DOI 10.1137/20M134407X. These establish singular-integral rate results; no novelty claim for endpoint polynomial approximation, Jacobi orthogonality, harmonic log moments or trace methods. Local vibrational entropy approximation prior art DOI 10.1137/24M165168X and arXiv:2605.26588. Candidate distinction is exact-moment information minimax exponent under only CDF envelope, explicit positive residual polynomial and quantum/finite-range acquisition certificate; exhaustive prior-art audit incomplete. Do not claim new exponent in all approximation theory.

GO for harmonic spectral certificate and targeted originality audit. NO-GO for a melting prediction: liquid has diffusion, configurational entropy, anharmonicity and potentially negative instantaneous Hessian eigenvalues; positive harmonic DOS cannot be substituted for its partition function. Even solid near melting requires independently controlled anharmonic free energy. No real material C or force constants certified, no exact electron Hamiltonian error, no CI. Next decisive question: can the harmonic moment prior be made physically verifiable for a real crystal with accessible force constants, and can a nonharmonic free-energy correction be independently bounded? If not, this is a separate mathematical harmonic thermodynamics result, not a melting breakthrough. No spending. Keep Si data gate and previous negative results intact.
