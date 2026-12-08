# Nonconvex anharmonic enclosure and the missing strain variable

2026-12-08 UTC. Extends ANHARMONIC_FRAME_AND_BLOCK_CERTIFICATE.md. Previous Si and continuum gates remain failed; no material simulation, DFT or spending. Distinguish two different model classes and a negative result for asymmetric boundary constraints.

## 1. Nonconvex positive harmonic mixtures: exact rank enclosure

Use the preceding scalar graph reference, with translations removed, harmonic-whitened Z standard Gaussian in n=N-1 dimensions, bond y_e=v_e dot Z, sum v_e v_e^T=I. Replace dimensionless total bond potential y^2/2 by phi_e(y)=-log integral exp(-s y^2/2) dnu_e(s), with probability measure nu_e on [a,b], 0<a<=b<infinity. Independent hidden stiffnesses across bonds; the finite-graph inequality below also holds with any common joint mixing law, but block factorization then requires independence across blocks. This is an annealed integral over stiffnesses, not quenched average of log Z. Normalization phi_e(0)=0; fixed positive temperature. Can realize finite discrete mixtures by tracing local internal states with stiffness and energy offsets in a temperature-independent joint Hamiltonian, but the dimensionless effective weights generally vary with temperature. No claim of physical atomic potential or exact liquid model.

A binary mixture with soft stiffness a, stiff b, stiff prior weight p has phi'=y E_y s and phi''=E_y s-y^2 Var_y s under posterior tilted by exp(-s y^2/2). For p>1/2, at y^2=2 log[p/(1-p)]/(b-a) the posterior weights equal and curvature=(a+b)/2-(b-a)log[p/(1-p)]/2. E.g. a=.1,b=10,p=.99 gives y=.9634869176, curvature -17.6958432582; .25,4,.95 gives y=1.2531430308, curvature -3.39582308594. Thus not a convex-potential extension in disguise; phi itself remains even, strictly increasing for positive y and globally confining. Prior art Biskup-Spohn https://doi.org/10.1214/10-AOP548 (https://arxiv.org/abs/0704.3086), also Cotar-Deuschel-Mueller https://doi.org/10.1007/s00220-008-0659-2 and 2026 arXiv:2608.14526. The mixture model and conditional Gaussian representation are established.

For hidden stiffness realization s define H_s=sum s_e v_e v_e^T, aI<=H_s<=bI. Relative partition Z_rel=E_s det(H_s)^(-1/2), G=-log Z_rel. Let I be any fixed subspace of codimension r; P is isometry into I. Constrained harmonic-relative correction G_I=-log E_s det(P^T H_s P)^(-1/2), with empty determinant 1. In basis I and I-perp, Schur complement C_s has inverse equal to the I-perp compression of H_s^-1, so aI_r<=C_s<=bI_r. Determinant factorization det H_s=det(P^T H_s P) det C_s gives
 b^(-r/2) <= exp[-(G-G_I)] <= a^(-r/2)
by pointwise determinant inequality and averaging the same positive mixing weights. Hence
 (r/2) log a <= G-G_I <= (r/2) log b.
Exact and volume uniform; no inverse acoustic gap, log-concavity, weak nonconvexity, correlation decay or uniqueness of Gibbs phase required. Sharp constants over this mixture class: deterministic stiffness a or b saturates respective endpoint (these extremizers are harmonic, not genuinely nonconvex). If a>=1, monotone lower bounds under removing constraints; otherwise two-sided interval, intersect prior intervals to nest. Geometric midpoint reference sqrt(ab) in physical stiffness units makes rank interval symmetric: |G-G_I|<=r log(b/a)/4, using ratio of maximum/minimum physical stiffnesses. Reference change must consistently include harmonic contribution.

For uniform periodic cubic graph mark boundary S of all sites with any coordinate multiple of block spacing ell. r=|S|-1, zero boundary blocks factor independently. On torus sides divisible by ell, G_I/N=G_block(ell)/ell^d. Therefore per-site bulk correction lies in interval centered at G_block/ell^d plus [log(a),log(b)]*[1-(1-1/ell)^d]/2. Width = .5 log(b/a) [1-(1-1/ell)^d]<=d log(b/a)/(2ell). Other side lengths: tile full cells and leave strips in boundary, O(ell/L) correction to fraction vanishes. Same limsup/liminf argument as previous quartic note proves periodic thermodynamic limit of correction; no uniform spectral gap. Finite block integrations or mixing sums still require numerical enclosure; exact summation over binary stiffnesses is exponential in number of edges. Thus not necessarily efficient. The result remains valid at stiffness contrast 100 in explicit nonconvex example. No claim of novelty of Schur complements, Gaussian mixtures or gradient free-energy existence. Candidate combination is explicit sharp harmonic-relative codimension certificate including nonconvex models, not priority-cleared.

## 2. General cubic-quartic frame enclosure; practical failure

Different model: total bond phi(y)=y^2/2+gamma y^3/3+tau y^4/4, tau>0, oriented edges fixed. Harmonic-whitened residual W=sum(gamma_e y_e^3/3+tau_e y_e^4/4). Uniform gamma,tau used in tests. phi'' minimum=1-gamma^2/(3tau); global coercivity phi>= (1/2-gamma^2/(9tau))y^2. For rho=gamma^2/tau<4, derivative y phi'(y)>0 for y!=0, unique bond minimum at 0. Thus 3<rho<4 is genuinely nonconvex with unique minimum and positive quadratic coercivity. Quartic tails give finite integrals for all finite gamma,tau>0, but do not require such wider parameter claims for numerical results.

Geometric Gaussian BL (prior note) applies to all nonnegative integrable test functions, even without convexity. With frame leverage c_e, lower bound:
 G>=sum_e c_e A_cubic(gamma_e sqrt(c_e),tau_e c_e),
 A_cubic(g,t)=-log E exp[-g X^3/3-t X^4/4], X standard normal.
Proof substitute exp[-W_e(sqrt(c_e)X)/c_e]. Centered covariance-scaled Gaussian variational upper remains n(r-1-log r)/2+(3r^2/4)sum tau_e c_e^2 because odd terms have zero expectation. Optimize r as previous note. Gaussian correlation upper is NOT valid for general asymmetric cubic. Global inversion of full Gaussian shows G(gamma)<=G(0) (cosh odd cubic sum >=1), but this does not bound magnitude from below beyond above BL. No block rank theorem for arbitrary cubic, see section 3.

For d=3 homogeneous torus c->1/3, scalar bulk bounds if limit exists (also bounds liminf/limsup); no existence proof here for asymmetric cubic. At 1687 K and three independent components, illustrative frame full interval widths meV/atom:
|tau|rho=0|rho=1|rho=3.2|rho=3.8|
|---:|---:|---:|---:|---:|
|.05|.06964261|5.29873922|21.20128479|29.24874377|
|.1|.22404180|9.34409381|44.70243892|74.46084982|
|.5|1.92242199|23.18172582|118.99684158|180.91403959|
|1|3.64592800|27.91693631|125.40358414|176.05675340|
No realistic material parameters; even convex asymmetric example rho=1 fails earlier .50 meV budget. A large interval is a failure of the certificate, not evidence actual error is large.

## 3. Exact obstruction: one endpoint constraint can have extensive cost

On an open scalar chain with L oriented bonds (L+1 sites, one endpoint anchored), harmonic reference bonds y_i independent standard Gaussians. Actual one-bond normalized density f(y)=exp[-phi(y)]/Z_phi, phi as section 2 with gamma>0, tau>0 and e.g. rho=1 uniformly convex. Pairing positive and negative y shows E_f y<0 since phi(y)-phi(-y)=2gamma y^3/3>0 for y>0. Minimum at y=0 does NOT imply mean strain zero at positive temperature.

Pin the second endpoint to zero. This is exactly one independent constraint (rank one), sum_i y_i=0. Let S_L=sum_i y_i and f^{*L} its density. Ratio of constrained partition functions uses same coarea normalization in both models. Gaussian reference density at 0=(2pi L)^-1/2. Therefore
 G-G_I=log[f^{*L}(0) sqrt(2pi L)].
No ambiguity of dimensions: both corrections normalized against reference with matching constraints. Define K(t)=log E_f exp(t y). Finite for all real t from quartic tail, strictly convex, K'(0)<0 and derivative eventually positive (full real support, growth at least linear with arbitrary positive slopes). Unique t_*>0 with K'=0. I(0)=-K(t_*)>0, sigma^2=K''(t_*)>0. Tilted density f_*(y)=exp[t_* y-K(t_*)] f(y) has zero mean. Exact convolution identity f^{*L}(0)=exp[-L I(0)] f_*^{*L}(0). Smooth quartic-exponential density and derivatives integrable imply characteristic function integrable, nonlattice and finite variance. Standard density local CLT (or Fourier split into near-zero Taylor Gaussian, compact away from zero |char|<1, integrable tails) gives sqrt(2pi L) f_*^{*L}(0)->1/sigma. Thus
 G-G_I=-L I(0)-log sigma+o(1).
A rank-one boundary constraint causes an extensive harmonic-relative correction difference, even for uniformly convex total potential (rho=1). Refutes any unrestricted extension of prior rank-only error bound to arbitrary asymmetric graph potentials. Not a counterexample to periodic zero-strain block comparison; here the free open chain is allowed to thermally expand, the pinned chain is not. Do not infer absence of surface bounds at matching imposed strain. It is an ensemble mismatch rather than an instability of the harmonic gap.

Constructive correction: adding the linear term -t_* y to phi centers the tilted density, and the linear work sums to zero on the constrained subspace. Thus constrained partition unchanged by this tilt, while unconstrained G increases by L I(0), leaving G_tilt-G_I -> -log sigma = O(1). This is the precise 1D strain-matching repair, not a proof of a 3D uniform rank bound for centered non-Gaussian asymmetry. The work term is Legendre thermodynamics (established), not a new saddlepoint method. In real crystals thermal expansion and stress/strain ensemble must be treated consistently before applying local vibrational corrections. Density local CLT and exponential tilting prior art e.g. https://numdam.org/articles/10.1051/ps/2010010/. No claim of novel general large-deviation theory.

## 4. Executed checks and reproducibility

calculations/nonconvex_boundary_check.py exact local/remote Git blob d81aa07713052017ddf3ab5e7d26024a607e2139; SHA256 2eb207517a1ecbe94327e0ff0e199b45c5f0feec44d61776239b5d255b743425. Stdout SHA256 addfe0f22878e7f9118c7a34e99fafb5b79847d8b150a86174dbce35b962c82e. Replay OPENBLAS_NUM_THREADS=1 python calculations/nonconvex_boundary_check.py. NumPy/SciPy floating point, not interval-certified; exploratory choices, no preregistration. No full three-dimensional material integration.

Mixture cases: triangle, K4 and cycle8; six parameter triples (.5,2,.5),(.1,10,.5),(.25,4,.2),(.8,1.25,.7),(.1,10,.99),(.25,4,.95). Exhaustive binary stiffness enumeration and all boundary subsets size>=2, 1572 comparisons, no violations within 1e-10 tolerance, minimum observed margin .0100882709862. Determinant evaluation numerical, not exact rational. Reused full integrals. Includes two explicit negative-curvature mixtures.

Cubic cases: triangle and K4, tau=.05,.2,1 and rho=0,1,3.2,3.8; 24 comparisons, all pass 1e-7 tolerance; max 64/96-node tensor Gauss-Hermite discrepancy 1.59076885e-9, min margin .000242484791. 16 bulk illustrative width calculations listed above. No cubic block proof assumed.

Path cases: three parameter pairs, L=8,32,128,512; two FFT meshes .02,.01 with successive convolution squaring and crop to +/-16sqrt(L). No rigorous truncation/alias bound, so mesh agreement not a numerical certificate. Analytic local CLT supplies asymptotic; numerical checks support it. Maximum observed mesh difference <=2.85e-14. Results:
|tau|rho|E y|tilt|I(0)|sigma|G-G_I at L512|
|---:|---:|---:|---:|---:|---:|---:|
|.1|1|-.2216271663|.2459162353|.02690995729|.9311521798|-13.7066258114|
|.1|3.8|-1.1247068443|.6013060216|.29522425449|1.1093587762|-151.2586817175|
|.5|1|-.2262047011|.3552733702|.03970757960|.7825307678|-20.0851861125|
At L512 residual relative to -L I-log sigma is respectively -6.02371e-5,-8.12476e-5,-1.27393e-4, dimensionless total correction. All full outputs reproducible from script. Total 1572+24+12=1608 comparison cases, 16 additional illustrative bulk calculations. Do not count separate meshes as independent trials. No actual melting calculation, material, quantum or CI validation.

## 5. Decision

Nonconvex even centered stiffness mixtures admit exact gap-independent sharp codimension bounds; general asymmetry does not, even within strictly convex total potentials unless compatible strain information is supplied. This is a meaningful correction to the previous extension plan, not a universal nonconvex free-energy solver. Cubic frame bound practically fails on the stipulated 10 K target scale; no reason to continue routine small-graph tests. Strong prior art in gradient Gibbs mixtures, saddlepoint analysis, convexity and determinant inequalities; novelty of specific certificate and strain obstruction combination unverified. Next decisive target if continuing: exploit stress/strain matching to prove a three-dimensional finite-size certificate for asymmetric uniformly convex gradient models, or obtain a genuinely distinct result that reduces computational cost. Do not claim phase equilibrium or liquid thermodynamics. No material prediction or manuscript readiness; no new spending.
