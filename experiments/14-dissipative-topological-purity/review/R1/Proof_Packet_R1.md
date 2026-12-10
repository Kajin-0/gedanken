# Finite-range dissipative preparation of gapped two-band fermionic states: algebraic classification and accuracy bounds

Standalone adversarial proof packet — Revision R1 — 9 December 2026. Provisional theorem, not a manuscript or submission. All mathematical claims below are review targets; no prior favorable verdict is assumed.

## 1. Model, resource constraints and proposed theorem

Fix spatial dimension n and a translation-invariant, finite-range, number-conserving fermion Hamiltonian with two orbitals per cell. On periodic tori of V cells its Bloch matrix is

$$h(k)=d_0(k)I+H(k),\quad H(k)=\sum_{a=1}^3 d_a(k)\sigma_a,\quad D(z)=\sum_a d_a(z)^2,\quad z_j=e^{ik_j}.$$

All coefficients are Laurent polynomials, real on the real Brillouin torus; the Pauli matrices have their usual normalization. There is one negative and one positive eigenvalue at each real k, with absolute value at least g>0. Let E=sqrt(D)>0 there, P=(I-H/E)/2 the occupied projector, Q=I-P. Write A=C[z_1^{±1},...,z_n^{±1}] and Frac(A) for its field of fractions. The target is the unique filled negative-band Fock ground state Psi of H0=dGamma(h), with energy E0. Define the excitation count N_ex=dGamma(Q)+Tr P-dGamma(P), including particles and holes, and density nu=Tr(rho N_ex)/V. Then H0-E0>=g N_ex.

Use a finite-dimensional GKSL generator
$$\mathcal L(\rho)=-i[K,\rho]+\sum_{x,j}(L_{xj}\rho L_{xj}^\dagger-\{L_{xj}^\dagger L_{xj},\rho\}/2).$$
All jumps anchored at x have CAR support in S_R+x, S_R=[-R,R]^n intersected with the lattice. They are polynomials of total degree at most a fixed integer d>=1 in physical creation and annihilation operators (scalar terms allowed). Choose local unweighted trace-zero representatives; the corresponding Hamiltonian shift is included in K. Write K=sum_x K_x, even, with support in S_R+x and ||K_x||<=k. No locality or translation invariance of coefficients beyond these support constraints. Rates are included in the jumps. Put w_x=sum_j||L_xj||², wmax=max_x w_x, wbar=V^(-1)sum_x w_x. Require wbar>0 and wbar/(k+wmax)>=alpha for fixed 0<alpha<=1 independent of R,V. All norms here are operator norms unless indicated. No ancillas, feedback, switching or non-Markovian dynamics. No assumption of Gaussianity or uniqueness of the stationary density for the lower bound. This activity ratio refers to a specified local representation, not an intrinsic mixing rate.

**Proposed theorem.** If D is a square in Frac(A), an exact finite-range linear gain/loss reservoir with K=0 prepares Psi as the unique attracting stationary state. If D is not a square in Frac(A), both local band compressions on S_R have smallest eigenvalue >=a exp(-bR) in infinite volume for some target-dependent positive a,b. For any fixed R and sufficiently large torus, exact pure stationarity is impossible with any nonscalar strictly local jump on the permitted supports (no degree cap or relative activity constraint needed for this exact statement, arbitrary coherent K). Furthermore for fixed d,alpha the infimum of stationary excitation densities over the above resource class satisfies

$$A_d e^{-B_dR}\le\inf_{\mathcal L,\rho:\,\mathcal L(\rho)=0}\nu\le C e^{-cR}$$

with positive constants independent of R,V, for all R and sufficiently large V depending on R. The upper construction uses degree-one jumps, uniformly bounded local rates and covariance relaxation rate at least 1/2 in its chosen baseline units. Take the thermodynamic limit at fixed R first (bounds on liminf and limsup), then grow R. Thus the minimum support radius to attain thermodynamic excitation density <=epsilon is Theta(log(1/epsilon)) in the nonsquare case at fixed d,alpha. This is matching logarithmic order, not a sharp exponential constant or global mixing-time theorem. The target Hamiltonian is fixed as R grows.

## 2. Degree-dependent variance lemma

On a local region with m fermionic orbitals, the target's gauge-invariant Gaussian reduction has covariance eigenvalues n_j in [kappa,1-kappa]. Diagonalize the covariance by a local unitary rotation of the modes, which preserves the CAR degree. The reduction becomes the product of one-mode diagonal states. In the weighted inner product Tr(rho_local A^dagger B), the one-mode basis

$$I,\quad c_j/\sqrt{n_j},\quad c_j^\dagger/\sqrt{1-n_j},\quad
(c_j^\dagger c_j-n_j I)/\sqrt{n_j(1-n_j)}$$

has weights 0,1,1,2 and is orthonormal. Ordered products form an orthonormal basis on the full local algebra: collect factors by mode using the CAR, or work in the occupation basis. Different off-diagonal patterns have zero trace, equal off-diagonal patterns cancel their fermionic signs in the product, and distinct diagonal choices I versus centered occupation have zero mean. Equal patterns have norm one by factorization. Normal ordering and the affine substitution for occupation operators show that the words of total weight <=d span exactly the degree-<=d polynomial space. Their number is D_d=sum_{j=0}^d binom(2m,j) (zero binomial coefficients beyond 2m), from (1+2z+z²)^m. Each weight-j word has operator norm <=kappa^(-j/2), using submultiplicativity and the one-mode norms.

For B=L-Tr(rho_local L)I, the identity coefficient vanishes and the squared weighted norm is Var_Psi(L). By Cauchy-Schwarz, ||B||²<=D_d kappa^(-d) Var_Psi(L). If L has unweighted local trace zero, then |Tr(rho_local L)|=|Tr B|/2^m<=||B||. Hence

$$\mathrm{Var}_\Psi(L)\ge \frac{\kappa^d}{4D_d}\|L\|^2. \tag{1}$$

This is a bound on target variance, not on variance in the unknown stationary state. Fixed d makes D_d polynomial in m. For arbitrary local nonscalar L, full-rank target reduction implies strictly positive variance without a degree cap.

## 3. Local continuity from excitation density

Use the particle-hole Fock representation with vacuum Psi and one-particle quasiparticle space ran Q direct-sum conjugate(ran P). Let B be a finite full-cell set containing S_R and every support of an even target interaction term h_Y touching S_R in a decomposition H0=sum_Y h_Y. Write b=|B|, J>=sup_x sum_{Y touching S_R+x}||h_Y||. Let chi_x project onto physical one-particle orbitals of B+x, and let kappa_B be the smaller of the minimum eigenvalues of the P and Q compressions there. Target translation invariance makes the value independent of x. Assume kappa_B>0.

Each physical local annihilator c(f), f supported on B+x, is the sum of a particle annihilator and hole creator. Its local CAR algebra is therefore contained in the CAR algebra of W_x=ran(Q chi_x) direct-sum conjugate(ran(P chi_x)). Let R_x be the orthogonal projector onto W_x. The nonzero spectrum of Q chi_x Q equals that of chi_x Q chi_x on its range by singular values, and similarly for P. Thus

$$R_x\le \kappa_B^{-1}(Q\chi_x Q\oplus\overline{P\chi_x P}),\qquad \sum_xR_x\le (b/\kappa_B)I.$$

The second inequality uses sum_x chi_x=b I. For arbitrary density rho define n_x=Tr rho dGamma_ex(R_x). The local quasiparticle nonvacuum projector is bounded above by its local number operator, so the probability of nonvacuum on W_x is <=n_x. By the pure-state trace-distance bound and contractivity of restricting a state to the physical local CAR algebra,

$$\|\rho_{B+x}-\Psi_{B+x}\|_1\le 2\sqrt{n_x},\qquad
V^{-1}\sum_x\|\rho_{B+x}-\Psi_{B+x}\|_1\le2\sqrt{b\nu/\kappa_B}. \tag{2}$$

This uses no Gaussian assumption on rho or translation invariance of rho; the tensor factorization is in the quasiparticle representation and the restriction is an algebraic one.

## 4. Stationary energy balance

Let A_x=i[K_x,H0]+sum_j D^*_{L_xj}(H0) be the adjoint-generator contribution to H0. Disjoint even target terms commute with local jumps (also odd jumps). Consequently A_x is supported on B+x and ||A_x||<=2J(k+wmax). Target expectation of the coherent term vanishes, and

$$\langle \mathcal D_L^*(H_0)\rangle_\Psi
=\langle L\Psi,(H_0-E_0)L\Psi\rangle
\ge g\,\mathrm{Var}_\Psi(L).$$

The gap is in the full Fock space, not just a fixed-number sector. Using (1), the total target heating is >=g kappa_S^d V wbar/(4D_d), with kappa_S defined for S_R as kappa_B was for B. In a stationary state sum_x Tr rho A_x=0. Compare target and stationary local expectations via (2) to obtain

$$\nu\ge \frac{\kappa_B}{4b}
\left(\frac{g\alpha\kappa_S^d}{8JD_d}\right)^2. \tag{3}$$

All locality and strength bounds refer to the trace-zero representation. The ratio constraint matters: depolarizing just one orbital with equal gain/loss and K=0 leaves a stationary state equal to maximally mixed on that orbital times the target complement reduction. Only finitely many target terms change in expectation, hence nu=O(1/V); this state is not globally attracting and wbar tends to zero. No claim that extensive activity implies rapid mixing.

## 5. Algebraic alternative and quantitative spectral concentration

### 5.1 Square case

A is a unique factorization domain and integrally closed. If E_alg in Frac(A) squares to D, integrality implies E_alg in A. On the real torus it is real nonzero with constant sign; choose the positive sign E. The matrices A_gain=(EI-H)/2=EP and A_loss=(EI+H)/2=EQ are finite Laurent matrices Hermitian on the real torus. Use jumps c^dagger(A_gain e_xj), c(A_loss e_xj) for every cell/orbital, K=0, with common unit baseline strength. In the particle-hole representation these are all annihilators, with total frame E²Q direct-sum conjugate(E²P) >=min E² I. The adjoint Lindblad identity for an annihilator a(f) is D^*_{a(f)}(N_ex)=-a^dagger(f)a(f). Thus <N_ex(t)> <=exp(-min E² t)<N_ex(0)> and ||rho(t)-|Psi><Psi|||_1<=2 sqrt(<N_ex(t)>). Unique pure attracting stationary target at each finite volume, fixed finite support, uniform activity ratio one. The global trace bound has a volume-dependent initial prefactor.

### 5.2 Nonsquare factor and uniform odd monodromy

Factor D=c z^a prod_l p_l^(m_l) in A with nonunit irreducible p_l. If all m_l even, D=c z^a F² with F nonvanishing on the real torus. Positivity of D implies zero winding on each coordinate loop with other real coordinates fixed, so a_j+2 wind_j(F)=0 and each a_j even. Since c has a complex square root, D would be square. A nonsquare D therefore has some odd-multiplicity nonunit irreducible p.

Choose a variable z_j in which its exponents differ. Multiply by a monomial unit so p is polynomial of positive degree in z_j with nonzero constant coefficient in the transverse Laurent ring. It is primitive and irreducible over the transverse rational function field by Gauss's lemma; otherwise a nonunit content or polynomial factor would contradict Laurent irreducibility. It is separable in characteristic zero. Distinct z_j-dependent Laurent irreducibles are coprime over this field (after removing monomial factors and transverse units). Avoid zeros of the finite set of nonzero leading and constant coefficients, discriminants, pairwise resultants, and transverse-only factors by choosing a transverse real-torus point. Such a point exists since a nonzero Laurent polynomial cannot vanish on the whole real torus (Fourier uniqueness), and the product of the finitely many polynomials is nonzero. For n=1 no transverse specialization is needed.

The specialized p has a simple nonzero root not shared by any other factor; D has odd order there. The root is off the real unit circle by D>0 on the torus. By the implicit function theorem and compact separation from the other roots, choose a small closed transverse rectangular box of positive side lengths and a fixed loop in the z_j plane enclosing just that root, avoiding all zeros and the origin for every transverse parameter. Connect z_j=1 to this loop by a fixed path avoiding zeros and origin and retrace the connection. Shrink the transverse box as needed; the path has a uniform zero-free neighborhood. This closed path has winding zero about the origin and lifts to a bounded closed complex momentum path based at k_j=0. Along it, the argument principle gives odd winding of D. Continuing E=sqrt(D) exchanges E with -E. The path has finitely many overlapping analytic disks, uniformly in the transverse box, with bounded H,E and E nonzero along it.

### 5.3 Propagation of smallness and leakage

We detail why the leakage floor is exponential rather than merely nonzero. For a scalar or Hilbert-valued trigonometric polynomial v(t) of degree R and normalized torus L2 norm N, coefficient Cauchy-Schwarz gives ||v(t)||<=sqrt(2R+1) exp(HR) N on |Im t|<=H. Cauchy's estimate gives a derivative bound on any smaller fixed strip of form C exp(C(R+1))N.

A fixed real arc I of positive length obeys a polynomial concentration inequality ||v||_L2(T)<=C exp(CR)||v||_L2(I). For completeness multiply v(t) by exp(iRt), obtaining an ordinary polynomial of degree ell=2R in z=exp(it). Interpolate at ell+1 equally spaced angular nodes of a fixed smaller arc I' of length a<=pi. For the jth Lagrange denominator, chord distances give product >=(c a/ell)^ell j!(ell-j)!; numerator product <=2^ell on the circle. Summing inverse factorials gives 2^ell/ell!, and Stirling's elementary bound ell!>=(ell/e)^ell shows sup_T||v||<=exp(C_a R) sup_I'||v||. Degree zero is immediate. If N=1, let delta=||v||_L2(I), and use derivative bound M>=1. The interval around an interior point on which norm remains >=half its value has length at least min(fixed endpoint margin, value/(2M)). Integrating squared norm shows sup_I'||v||<=C(M^(1/3)delta^(2/3)+delta). Combine with the interpolation bound, N<=sup_T, and M<=C exp(C(R+1)), to get the asserted L2 concentration. The argument also holds for Hilbert-valued polynomials.

For a fixed transverse parameter in the box of 5.2, normalize a two-component slice Laurent polynomial v(t) to N=1. Let delta=||Pv||_L2(T), f=(H-E)v=-2EPv on the initial real sheet. For Q start instead with (H+E)v. On the real torus ||f||_L2<=2 Emax delta. Along the fixed continuation path, including its enlarged analytic disks, ||f||<=M=C exp(C(R+1)), from the polynomial bound and compactness. The same bound controls derivatives on a smaller initial real arc. As above sup on a smaller real arc <=C(M^(1/3)delta^(2/3)+delta). For delta<=1, the latter term is absorbed. In a half disk with diameter inside that arc, the two-constants theorem for the subharmonic log norm gives a fixed positive power of this smallness on an interior subdisk: ||f||<=C M^(1-theta)(M^(1/3)delta^(2/3))^theta with theta>0 uniform. If delta=0, analytic uniqueness already makes f zero. Propagate the interior smallness to the starting disk and around the loop: disks of radius r with enlarged disks of radius 4r are chosen inside the continued-sheet domains, with successive centers at distance <=r. Three circles bounds radius 2r by sqrt(m M) when radius r has bound m. The next radius-r disk is contained therein. A fixed number of steps, independent of R and transverse parameters, gives a final bound C exp(C(R+1)) delta^theta' for a fixed theta'>0. This also bounds the initial sheet on a common small real interval. Returned and original residuals differ by 2Ev because the branch changes sign. E has a uniform positive lower bound on the real torus. Hence sup_I'||v||<=C exp(C(R+1))delta^theta'. The interpolation bound yields 1<=C exp(C(R+1))delta^theta', or delta>=a exp(-bR). Constants can be enlarged to include delta not small and R=0. All paths and neighborhoods are fixed before R varies.

For a polynomial on T^n with coordinate degrees <=R, apply the slice estimate uniformly in the transverse box, integrate squared norms, then apply the Hilbert-valued L2 concentration inequality in each remaining coordinate successively to extend the norm from the box to T^(n-1). Each step costs only exp(CR), since n is fixed. Thus both ||Pv||² and ||Qv||² are >=a exp(-bR)||v||² (with new constants). Plancherel identifies these inequalities with lower bounds on the occupied and empty covariance compressions on S_R. At each fixed R, finite-torus compressions converge in norm to the infinite-volume matrices by Riemann sums; their minimum eigenvalues are at least half the positive lower bound for all sufficiently large tori. No simultaneous R comparable to torus side length is claimed.

In particular, fixed local Gaussian reductions have full rank. For a pure stationary target, evaluating the generator against its own projector gives minus the sum of jump variances; the coherent contribution vanishes. Each nonscalar local jump would have strictly positive variance, contradicting stationarity. This exact obstruction does not require (1), the activity constraint, or locality of K.

## 6. Matching nonlinear converse and linear achievable bound

For fixed finite-range target interactions, the enlargement B fits a cube of radius R+constant, b,J,m are O((R+1)^n), and D_d=O_d((R+1)^(nd)). Section 5 gives exponential lower bounds for both kappa_B and kappa_S, at fixed R and sufficiently large tori. Insert them in (3) and absorb the fixed polynomial factors into exponential constants to obtain the lower side of the theorem.

For the upper side, D>0 on the real compact torus implies a fixed complex polytube with Re D>0 by continuity. The analytic principal square root and P are bounded on a smaller closed tube. Shift Fourier contours to see exponential coefficient decay. Let A_R be the Hermitian Fourier truncation of P to S_R and choose gain c^dagger(A_R e_xj) and loss c((I-A_R)e_xj), K=0. These are degree one, uniformly bounded in total strength per anchor by absolute Fourier summability, translation invariant with positive activity and ratio one. The use of infinite-lattice Fourier coefficients on large tori is valid for R fixed without wrap; alternatively discrete coefficients converge at fixed R.

In momentum space, write G=A_R², F=A_R²+(I-A_R)²>=I/2. The charge-definite linear CAR covariance equation (obtained by the adjoint Lindblad action on c^dagger_i c_j) is dC/dt=G-{F,C}/2. Its stationary solution is C_R=F^(-1)G because F and G commute. The covariance difference evolves as exp(-Ft/2)(C(0)-C_R)exp(-Ft/2); operator norm decays at least exp(-t/2). Finite-dimensional stationary states exist by time averaging; all have this covariance. This is a covariance relaxation rate, not a global trace-norm mixing time. Without assuming P commutes with A_R, use F^(-1)<=2I and commutation of F with A_R to obtain

$$\nu_R=\operatorname{mean}\operatorname{tr}\{P(I-C_R)+QC_R\}
\le 2\operatorname{mean}\operatorname{tr}\{P(I-A_R)^2+QA_R^2\}
=2\operatorname{mean}\|A_R-P\|_F^2.$$

The last equality uses P²=P and cyclic trace. Exponential Fourier tails give the upper bound C exp(-cR). For each fixed R the discrete mean tends to the Brillouin integral at large V. No sharp exponential constant is supplied. The upper construction is a known type of projector truncation; the principal proposed residual is the converse against nonlinear fixed-degree reservoirs.

## 7. Examples and verification boundaries

For the Qi–Wu–Zhang two-band target H=sin(k_x)sigma_x+sin(k_y)sigma_y+(1+cos k_x+cos k_y)sigma_z, D=1+2(1+cos k_x)(1+cos k_y). Its restriction at z_y=1 is (z+2)(2z+1)/z, with simple zeros. A rational square in two variables would specialize to a rational square here: the valuation at z_y-1 is zero, permitting reduction of the rational square root. Thus D is nonsquare. Gap g=1. The one-dimensional trivial example sin(k)sigma_x+(2+cos k)sigma_z has the same nonsquare expression on its circle and can be deformed to 2 sigma_z without gap closure. The square example u=cos k_x+cos k_y, H=2u sigma_x+(1-u²)sigma_z, has D=(1+u²)² and admits the exact construction with radius <=2 and min E²=1. These examples distinguish algebraic square status from topology alone.

The analytical claims do not depend on numerical evidence. Previously executed floating-point consistency checks included 240 degree-variance tests for two through four local modes, weighted Gram matrices up to 256 words (maximum error 6.66e-16), a square-model frame check (covariance error 3.33e-16), and nine Qi–Wu–Zhang truncation radii on a 256-by-256 momentum grid (density approximately 7.1651e-11 at R=12). These were not interval-certified, do not optimize nonlinear dynamics, and are not independent validation of the monodromy argument. The exact examples above are directly reproducible without numerical tests.

## 8. Literature and unresolved scope

Closest mandatory comparisons:
- M. Goldstein, Dissipation-induced topological insulators: A no-go theorem and a recipe, SciPost Phys. 7, 067 (2019), https://doi.org/10.21468/SciPostPhys.7.5.067 and https://arxiv.org/abs/1810.12050. Gaussian targets/quadratic Lindblad topology obstruction and finite-range mixed approximation. Primary rendered text accessed.
- Q. Tang, R. Barad, X. Wen, Locality in Dissipative Ground-State Preparation, https://arxiv.org/abs/2610.40628 (2026). Linear-jump spectral analyticity and exponentially local preparation; weighted projectors and finite-range special cases are established ingredients. Primary rendered text accessed. Compare spectral factorization and exact construction, especially equations 21,23,25 in the previously inspected version.
- P. Westhoff, S. Murciano, M. Moroder, Locality-Preparation Time Tradeoffs in Dissipative Quantum Systems, https://arxiv.org/abs/2610.13784 (2026). Quadratic exact-target locality and preparation-time resource analysis; bibliographic record recovered, direct primary retrieval failed during packet preparation. Full comparison required.
- Related pure-state local stabilization criteria (Ticozzi–Viola, https://arxiv.org/abs/1304.4270) and approximation/concentration results should be searched. No exhaustive novelty clearance.

The qualitative pure-state support obstruction, spectral analyticity, weighted-projector recipe and exponential Fourier truncation are not proposed as new. The residual candidate is a matching stationary excitation-density range law for the specified two-band class, whose lower bound holds for arbitrary fixed-degree nonlinear jumps and bounded relative coherent control.

No claim about multiband or interacting target Hamiltonians, arbitrary increasing interaction degree, all topology, Hall response, ancillas, non-Markovian control, intrinsic generator gap, uniform global mixing, or experimental realizability of every modeled reservoir is made. In particular, no uniform lower bound over target Hamiltonians approaching square dispersion or gap closure is claimed. The quantifiers, algebraic specialization, analytic propagation, CAR variance and stationary balance are essential review obligations. A finding that the novelty is already subsumed by prior results would invalidate the novelty claim even if the proof is correct.
