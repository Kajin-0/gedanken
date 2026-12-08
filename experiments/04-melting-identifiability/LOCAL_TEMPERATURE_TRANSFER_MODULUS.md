# Sharp temperature-transfer modulus from local pair information

Exploratory theory, not novelty-cleared. Return to original information-complexity objective; preserve all previous failed physical and Si gates. No spending. Distinct calibration observation model, not another finite-window entropy construction.

## 1. Model and observation

Classical identical particles in d dimensions, repulsive measurable radial pair potential v>=0, common hard core a0>=0 and common known finite range R>a0. Potential vanishes outside R; allow arbitrarily high finite repulsion or infinity on the annulus D={u:a0<|u|<R}. Let V=|D|>0, V_R=volume ball radius R. At calibration beta_c=1/(k_B T_c) set b(u)=exp(-beta_c v(|u|)) in [0,1]; outside D the factors of all models agree. Known positive calibration activity z_c (units length^-d), same for the two models. Target inverse temperature beta, q=beta/beta_c=T_c/T, known common positive activity z. Dimensionless pressure p=lim log Xi/volume=beta P, not mechanical pressure itself. No quantum, attractions, electronic or phase labels.

Choose midpoint region A=ball radius a>0. Free isolated finite cavity B=ball radius a+R/2; alternatively observe unconditional B-marginal of any infinite-volume Gibbs measure with B radius a+3R/2 (guard width R). Compress configuration to 0 if empty, to pair radius r if exactly two particles in B with midpoint in A and displacement in D, and to residual otherwise. In formulas use a symmetric density on D with respect to displacement Lebesgue measure, equivalent to radial density with surface Jacobian because b is radial. This does not require ordering particles experimentally. Let p0=P(empty B), and j(u) the pair-event subprobability density. Gibbs density relative to unordered Lebesgue config measure gives

 j(u)=kappa p0 b(u), kappa=z_c^2 |A|/2.

For guarded B the exterior has no interaction with these particles; the empty and pair event share the same conditional normalizer for every exterior, so integrating gives the same identity. In the free cavity it is immediate. Repulsive DLR partition function <=exp(z_c |B|) uniformly over exterior; hence p0>=exp(-z_c |B|)>0. The factor 1/2 follows from unordered two-particle reference; the transform midpoint/displacement has unit absolute Jacobian. This is standard local Gibbs/Janossy inference, not a new inverse-identifiability principle.

For two calibration compressed laws with total variation distance delta, |p01-p02|+ integral_D |j1-j2| <=2delta (residual adds nonnegative term). Put p_min=min(p01,p02). From b1-b2=(j1-j2)/(kappa p01)+b2(p02-p01)/p01,

 L=||b1-b2||_{L1(D)} <= M delta,
 M=2 max(1/kappa,V)/p_min <= 2 max(1/kappa,V) exp(z_c |B|).

Known void masses can replace crude prior by their certified lower bound. Exact compressed law identifies b a.e., not just selected pair moments. No claim that conventional RDF alone supplies the event densities. Independent Gibbs assumption essential for guarded observation, consistent with previous entropy obstruction.

## 2. Pressure transfer with no phase/mixing assumptions

For arbitrary two finite-range repulsive Boltzmann factors B1,B2 in [0,1] (including hard cores), equal outside D, interpolate B_t=(1-t)B1+t B2, NOT the potentials. In finite free box Lambda, differentiate product of pair factors in grand partition function; each marked pair derivative is (B2-B1)(x-y) times partition function of remaining particles with additional interactions to x,y, excluding mutual marked bond. Its ratio to Xi_t is <=1 by repulsiveness. Thus
 |d log Xi_t/dt| <= z^2/2 integral_{Lambda^2} |B2-B1|(x-y) dx dy.
 All sums converge, bounded by ideal gas factorial series and differentiated marked-pair series. Divide by volume, integrate and use thermodynamic limits for stable tempered repulsions:
 |p2-p1|<=z^2/2 ||B2-B1||_1.

For B2>=B1 pointwise, a uniform lower bound also holds. Removing all particles within distance R of either marked particle guarantees additional factors equal one. Partition ratio is at least probability of this void under interpolated free measure, >=exp(-z |U|)>=exp(-2 z V_R) for union U of two R-balls intersected with Lambda; split partition by inside/outside U, discard repulsive terms involving inside U to prove Xi<=exp(z |U|) Xi_{Lambda without U}. In van Hove boxes normalized pair integration converges to full displacement integral by bounded support. Therefore
 (z^2/2) exp(-2z V_R)||B2-B1||_1 <= p2-p1 <= (z^2/2)||B2-B1||_1.
 Constants conservative but strictly positive at fixed resources. Upper marked-pair comparison overlaps earlier near-contact work; lower uses same elementary insertion structure.

At target beta, B_i=b_i^q. For 0<q<=1, |x^q-y^q|<=|x-y|^q, Jensen on D gives ||B2-B1||_1<=V^(1-q)L^q. For q>=1 derivative <=q gives <=qL. Hence
 |p2-p1| <= z^2/2 * { V^(1-q)(M delta)^q for 0<q<=1; q M delta for q>=1 }.
 May cap factor norm at V. Applies to arbitrary equilibrium pressures including possible coexistence (no statement on kink persistence). At fixed physical target temperature mechanical pressure differences multiply by k_B T. If a uniform finite calibration energy cap v<=U on D is independently known, b>=exp(-beta_c U) and even for q<1 one gets Lipschitz constant q exp[(beta_c-beta)U], so sublinear exponent is a resource-class obstruction requiring unbounded admissible repulsion.

## 3. Sharpness at fixed geometry, range and activities in free-cavity experiment

Define modulus as supremum of absolute target pressure difference over model pairs with calibration compressed-law TV<=delta. Upper as above. For q<1 take b1=t,b2=2t on D (0<t<=1/2), common hard core/outside; both potentials finite off hard core, repulsion diverges logarithmically as t->0. Ordered unnormalized calibration weights imply full free-cavity TV<=1-Xi_1/Xi_2<=log Xi_2-log Xi_1 <=|B| z_c^2 V t/2. First inequality follows from common probability mass >=Xi_1/Xi_2. Compressed TV no greater. At target ||B2-B1||_1=V(2^q-1)t^q, pressure lower above gives positive constant times t^q. Choose t proportional to delta. For q>=1 take b1=c in (0,1), b2=c+t<1 on D. Calibration TV again O(t); target difference in weights asymptotically q c^(q-1)t; lower bound O(t) with positive coefficient. Thus optimal pressure modulus Theta(delta^min(1,q)) in isolated free-cavity model. This also holds for full free-cavity law TV (upper from data processing, lower from full-law bound). No sharpness asserted for arbitrary dense infinite-volume marginal observation. Step potentials suffice for this proof; no force/curvature-bounded lower witness. Uniform finite cap restores linear modulus, possibly large constant. This is a pressure-prediction theorem, not a melting-temperature minimax theorem.

## 4. Connection and hard limit for melting

Suppose a reference equilibrium pressure p1(mu) at fixed target beta has a density jump [rho_-,rho_+] at mu0=log z0 in chosen units. Pick rho_* strictly inside with m=min(rho_*-rho_-,rho_+-rho_*)>0. Convexity gives p1(mu)-rho_* mu >= p1(mu0)-rho_* mu0 + m |mu-mu0|. On a compact interval around mu0 use z_max in transfer bound to get uniform pressure discrepancy E. Then if endpoints farther than 2E/m, p2(mu)-rho_* mu attains interior minimum; every minimizer there lies within 2E/m and rho_* belongs to its subgradient. This is conditional density-marker stability already used in prior continuum work, now linked to an observation modulus. It does NOT prove persistence of a kink, a liquid/solid density jump, or melting temperature. Uniform pressure control alone cannot distinguish a genuine first-order transition from rapid crossover. Do not present the sharp pressure exponent as sharpness of the melting observable.

Dense void acquisition remains a major barrier; for a=.1R, guarded 3D B radius 1.6R, log10 guaranteed p0 floor=-7.45131406045 z_c R^3. At z_c R^3=10 the certified lower floor is ~10^-74.51, not an actual void probability nor lower bound on necessary sample cost. Exact local law input is not finite-data TV estimator; continuous nonparametric empirical distribution can have TV=1 against continuous truth. No practical dense observation model, no phase-specific entropy, no actual compound prediction.

## 5. Executed check and prior-art boundary

Source calculations/local_transfer_check.py, exact executed Git blob fe189ba3436aa31fb8039a6ddef93c97b056c360; SHA256 89a3351b3315bda0c666d3f460fd31236c0fa872363501c897351387e0628166; stdout SHA256 c72d1d18068550d1a54a2190f5c9409b64f782e92ff74647866b63832a748d26. Replay python calculations/local_transfer_check.py (mpmath 55 decimal digits, bisection 190 steps, not rigorous interval arithmetic). One-dimensional hard rods, core 1, R=1.5<2, so nearest-neighbor exact renewal equation z[b exp(-p)+(1-b)exp(-Rp)]/p=1. Free calibration cavity length 1.8<2, at most two particles a.s.; midpoint interval length .3. Exact integrals for Z=1+z_c L+z_c^2[b((L-1)^2-(L-R)^2)+(L-R)^2]/2 and pair event z_c^2 (L-R)(R-1)p0 b. Conditional on pair event radius density uniform over shell for tested constant b, so TV of three event masses equals compressed law TV. 3 calibration and 3 target activities (.2,1,3), 5 q values (.25,.5,1,2,4), 5 t values (10^-1,-2,-4,-6,-8), 225 cases. All inverse, void, direct upper/lower and transfer inequalities pass. Max observed pressure/direct upper ratio .56076158237; min pressure/lower ratio 1.7397302312. At zc=z=1, last two points:
 q .25 TV 5.27240771758e-10, pressure_delta .00014549803417, slope .25089621593
 q .5 TV 5.27240771758e-10, pressure_delta 3.17922208247e-6, slope .500041380207
 q 1 TV 5.02653784033e-10, pressure_delta 8.00846301698e-10, slope 1.00000003798
 q 2 TV 5.02653784033e-10, pressure_delta 3.87954682083e-10, slope 1.00000045952
 q 4 TV 5.02653784033e-10, pressure_delta 4.8002589506e-11, slope 1.00000131132.
 These are deterministic exact-formula comparisons, not independent physical experiments. No 1D first-order transition. No 3D pressure computation or calibration data.

Closest retrieved prior art: Frommer/Hanke inverse Henderson variational framework https://doi.org/10.1007/s11005-022-01563-w ; Henderson uniqueness rigorous https://arxiv.org/abs/1903.03317 ; Wang et al. pair-statistics sensitivity https://doi.org/10.1063/5.0027257 (DOI not verified here; use https://collaborate.princeton.edu/en/publications/sensitivity-of-pair-statistics-on-pair-potentials-in-many-body-sy/ as verified source); finite-range Gibbs point process estimation and Papangelou local intensities https://doi.org/10.1111/sjos.12616 ; nonparametric pairwise interactions https://www.cambridge.org/core/journals/advances-in-applied-probability/article/poisson-limits-and-nonparametric-estimation-for-pairwise-interaction-point-processes/1212DDBAD194FC8446AD4DF961221F8E ; information-matching active learning https://doi.org/10.1186/s41313-026-00086-4 . Fisher information and goal-oriented experimental design already established; no novelty claim for covariance/Fisher propagation. Janossy odds, insertion bounds and scalar Holder inequality are standard. Exact combination and pressure-modulus priority not established; source search not full-text priority audit.

Decision: GO for sharp pressure transfer and diagnostic of calibration energy cap; NO-GO for melting theorem or publication. Next only if we can remove rare-void data requirement through a realistic observation model or get an independently justified phase-selective observable with robust latent heat and actual phase persistence. Avoid routine temperature ratios/other toy pressure examples. Preserve earlier continuum and silicon gates. No DFT, MD, interval certification, material result, CI, spending or manuscript.
