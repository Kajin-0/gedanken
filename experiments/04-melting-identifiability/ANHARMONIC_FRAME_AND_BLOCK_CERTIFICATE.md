# Gapless anharmonic free-energy bounds and a convergent boundary hierarchy

2026-12-08 UTC. Constructive extension of GAPLESS_PHONON_MOMENT_CERTIFICATE.md. No new spending, DFT, MD or physical material data. Earlier failed Si data and continuum gates remain unchanged.

## 1. Model
Connected finite graph N sites, M unordered edges, one scalar displacement per site, uniform translation removed (or pin one vertex with same convention in both models). U=sum_e [k_e (u_i-u_j)^2/2+g_e (u_i-u_j)^4/4], k_e>0,g_e>=0. Classical, fixed geometry, no liquid, defects, cubic/softening terms or general rotation-invariant central force model. Three independent components give three times scalar result. Let beta=1/(kBT), H harmonic Hessian on quotient, b_e incidence row, u=beta^-1/2 H^-1/2 Z for standard normal Z in rank n=N-1. v_e=sqrt(k_e) H^-1/2 b_e^T, y_e=v_e dot Z. Then sum_e v_e v_e^T=I, c_e=||v_e||^2 in (0,1], sum c_e=n. Bond leverage c_e is stiffness times effective resistance, bounded without a uniform acoustic gap. tau_e=g_e/(beta k_e^2), W(Z)=sum tau_e y_e^4/4, G=-log E exp(-W)=beta(F-F_harm).

## 2. Nonperturbative bounds
Define A(a)=-log E exp(-a X^4/4), X standard Gaussian. Gaussian geometric BL (Chen, Dafnis, Paouris https://arxiv.org/abs/1306.2410) with unit rows w_e=v_e/sqrt(c_e), frame weights c_e, and f_e(x)=exp(-tau_e c_e x^4/4) yields G>=sum c_e A(tau_e c_e). Royen Gaussian correlation (https://arxiv.org/abs/1512.08776) on intersections of symmetric convex sublevel sets, then layer-cake integration, gives G<=sum A(tau_e c_e^2). Independent scaled Gaussian variational trial with covariance rI gives G<=n(r-1-log r)/2+3r^2 sum tau_e c_e^2/4. Its minimum has r=2/(1+sqrt(1+12 sum tau_e c_e^2/n)). Both upper bounds valid, take minimum. These are standard tools, no priority claim.

Uniform nearest-neighbor periodic cubic graph in d dimensions (side>=3), M=dN, all c=(N-1)/(dN), common tau. Bulk enclosure: A(tau/d)<=G/N<=min[d A(tau/d^2),(r-1-log r)/2+3tau r^2/(4d)], r=2/(1+sqrt(1+12tau/d)). For d=1 upper correlation and lower coincide in limit, exact A(tau). For d>=2 Gaussian upper tighter near tau=0. A(a)=3a/4-3a^2+O(a^3), via finite moments and one-sided exponential Taylor remainder, not convergence of infinite perturbation series. Gaussian upper expands 3tau/(4d)-9tau^2/(4d^2)+O(tau^3); interval width 3tau^2/(4d^2)+O(tau^3) for d>=2. Gaussian-only width has this expression also at d=1, but the combined interval there is exact.

## 3. Boundary hierarchy
Choose nonempty boundary S of s vertices. I is subspace of whitened coordinates for which boundary displacements equal (zero after anchoring one boundary vertex). Orthogonal projections P_I,P_B onto I and complement. Independent Gaussian parts Z_I,Z_B; complement rank s-1. Let G_I=-log E exp(-W(Z_I)), c_I,e=||P_I v_e||^2, h_e=||P_B v_e||^2=c_e-c_I,e, sum h_e=s-1 by frame trace. Claim:
 0<=G-G_I<= (3/4) sum tau_e h_e(2c_e-h_e) <= (3/2) max_e(tau_e c_e)(s-1).
Proof lower: H(z_B)=E_I exp[-W(Z_I+z_B)] is even log-concave by Prekopa, maximized at zero. Average over B. Proof upper: Gibbs variational trial Q=Q_I tensor gamma_B, dQ_I/dgamma_I=exp(-W(Z_I)+G_I). Relative entropy D(Q||gamma)=G_I-E_QI W(Z_I). Symmetry of Q_I gives centered bond X_e, BL variance inequality gives E X_e^2<=c_I,e since Hessian of negative log density >=I on I. Independent Gaussian boundary bond Y_e has variance h_e. Exact expansion E[(X_e+Y_e)^4-X_e^4]=6 E X_e^2 h_e+3h_e^2. Substitute into variational principle. The estimate is uniform in the harmonic gap and finite at any nonnegative tau. Even convex W essential; no quantum or general cubic/nonconvex extension established. When S disconnects interiors, zero boundary integrals factor into blocks including all boundary-interior edges; boundary-boundary edges contribute zero. Removing boundary constraints monotonically increases G_I by same conditional Prekopa argument. Intersect successive valid intervals for nested enclosures.

Uniform cubic torus side L, block spacing ell>=2, S all sites with any coordinate multiple of ell. If L multiple of ell, fraction s/N=1-(1-1/ell)^d, interior block has (ell-1)^d sites, G_I/N=G_block(ell)/ell^d. Therefore:
 0<=G/N-G_block(ell)/ell^d <= (3tau/(2d))[1-(1-1/ell)^d] <= 3tau/(2ell).
For other L tile complete ell cells, mark leftover strips boundary; their relative volume O(ell/L) vanishes at fixed ell. Hence limsup/liminf bulk G/N share each interval and width tends to zero as ell->infinity, proving existence of bulk correction along cubic periodic tori and constructive convergence. Dyadic lower bounds nested via common multiple tori. Combine with frame bounds. Requires accurate enclosed finite-block integrals; this theorem does not make high-dimensional integration cheap. For cycle N, ell divides N, c=1-1/N, h=1/ell-1/N, exact block width per site (3/4) tau h(2c-h). No optimal general surface exponent claim.

## 4. Executed numerical checks
calculations/anharmonic_frame_check.py, exact local and remote Git blob 60a2ffda81b13855ba67a2f1cf7b607b6a511ca6; SHA256 556b8d5e34231c09e2581bc54a5f6bbafad7a2bdb44820ad07dc5c5c827c800a. Stdout SHA256 3b67a0815160a909226ed96f167a6589c90814de6a189f0f61e99a1829d4f649. Replay OPENBLAS_NUM_THREADS=1 python calculations/anharmonic_frame_check.py. Exploratory, no preregistration, interval certification or actual material data. Initial repo source differed by one harmless semicolon; restored exact bytes in 09f86b4df40fe65cad4e1d109f25d6d81fdc9263 before documenting.
- 36 cycles N=3,4,8,16,32,64, tau=.01,.1,.5,1,5,10. Exact conditional bond integral formula: convolution at zero of phi(x)exp(-tau x^4/4), divided by Gaussian sum density (2pi N)^-1/2. Numerical FFT convolution on each bond [-12,12], mesh .01 and .005. All pass frame bounds; max mesh difference/site 1.66533453694e-16, min observed margin/site 9.03426442932e-7. Mesh agreement not rigorous tail/error enclosure.
- 12 small graph cases triangle,K4,diamond (4-cycle plus diagonal), tau_e=t linspace(.5,1.5,M), t=.01,.1,.5,1; direct 64/96 node tensor Gauss-Hermite, max quadrature difference total G 4.49590470408e-9; all pass, max frame residual 2.22044604925e-16.
- 24 N64 cycle block cases ell=4,8,16,32 and six tau; all pass, maximum observed fraction (G-G_I)/width .950434259881.
- 104 small graph boundary cases (all subsets size>=2 across three graphs and four couplings); direct null space and quadrature on I; max trace residual 4.44089209850e-16, quadrature difference 1.25538782147e-9, max observed fraction of width .981415599202; all pass.
176 comparison cases total (48 frame+128 block); reuse some integrals, not independent random samples. No full 3D interacting anharmonic simulation. All outputs regenerated by script.

N64 cycle tau=.1 actual G/N=.05553229571677859:
|ell|lower|upper|
|---:|---:|---:|
|4|.034125272800823385|.06461233334769839|
|8|.04504788020082612|.060300565747701124|
|16|.050936484735615996|.057693076532491|
|32|.053983546437072524|.056272364796447524|
Frame interval [.055502127061903286,.05567592219744581] is narrower here.

## 5. Illustrative bulk cubic numerical feasibility
Three independent scalar components, T=1687 K chosen only for planning comparison (not Si data). kB=8.617333262145e-5 eV/K. Frame scalar dimensionless bounds and total width:
|tau|lower G/N|upper G/N|width meV/atom|
|---:|---:|---:|---:|
|.01|.00246754748923|.00247540812132|.00342820431|
|.05|.0117625097281|.0119221953485|.06964260959|
|.1|.0223321429721|.0228458550985|.22404179513|
|.2|.0409306161152|.0423778385135|.63116731612|
|.5|.0845574021704|.0889653809834|1.92242198590|
|1|.1367545524698|.1451144097173|3.64592799859|
|5|.331604002975|.352815934079|9.25101604319|
|10|.445191181409|.471916515367|11.65553913955|
At stipulated tau=.05, harmonic m32 width .322019 plus quartic .069643 gives .391662 meV/atom combined classical harmonic+anharmonic interval width, not a reference phase or material certificate. At tau=.1 m32 total .546061 fails .50 planning budget; m64 harmonic .044024 plus .224042=.268066. At tau=.5 block ell=512 width .637605 meV/atom, ell=1024 .319114 but (1023)^3=1,070,599,167 scalar interior coordinates; NOT integrated. At tau=.1 ell=128 width .507099, ell=256 .254544, frame .224042 already tighter. Worst-case bound may be loose; no claim required block actually that large. Convergence not computational efficiency.

## 6. Prior art, limitations, decision
Direct inputs established: Brascamp-Lieb 1976 https://doi.org/10.1007/978-3-642-55925-9_36; geometric Gaussian BL https://arxiv.org/abs/1306.2410; Royen GCI https://arxiv.org/abs/1512.08776; anharmonic variational oscillators https://doi.org/10.1103/PhysRevA.47.838; crystal perturbation https://doi.org/10.1103/PhysRev.139.A1189; gradient Gibbs covariance https://doi.org/10.1007/s00440-014-0580-x; gradient thermodynamic limit https://arxiv.org/abs/2105.03940. Targeted search not exhaustive quantitative finite-volume surface-tension literature. Candidate distinction: explicit harmonic-relative boundary interval using projected local variances and quartic coefficients, paired with cheap frame bound. No originality clearance. Convex fixed-network model lacks physical melting, bond rearrangement, cubic/nonconvex interactions, general quantum corrections, electronic and liquid/configurational free energy. No real material force field certified. GO for targeted novelty and substantial generalization or block-cost reduction; NO-GO for physical melting prediction or manuscript. No spending or CI. Do not add routine graph checks without distinct objective. Prior Si and continuum failures preserved.
