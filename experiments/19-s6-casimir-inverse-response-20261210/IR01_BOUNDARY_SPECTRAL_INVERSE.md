# Boundary spectral inference from magnetic coil measurements

Standalone provisional proof packet R1, 2026-12-10. This derives a conditional inverse test for the actual kind of measured observable, not a microscopic Au model or a resolution of the Casimir puzzle. Exact mathematical statements are separated from numerical geometry probes and missing experimental data. No independent validation or originality clearance.

## 1. The observable and operator precede the dielectric fit

For time dependence exp(-i omega t), put s=-i omega. In a transverse vector-potential description, the field-plus-matter Green operator has the schematic form

    G(s)=[mu0^-1 curl curl +epsilon0 s^2+Pi(s)]^-1,
    J_ind=-Pi(s) A.

Here Pi(s;r,r') is a boundary-dependent spatial kernel, with appropriate scalar-potential/charge blocks retained outside the transverse limit. The measured complex voltage/flux is a source-receiver matrix element of G, including calibrated coil profiles and receiver functional, not epsilon(omega,q) at one q. Boundary conditions and surface currents belong inside the operator. A planar reflection function is a special translation-invariant representation, not an assumption justified by a small vacuum wavelength parameter.

For normal charge-conserving matter the full four-current response satisfies the Ward/continuity identity, including contact and surface terms. A constant static pure-gauge vector potential must not drive physical current; in layer form this is a row-sum constraint. Reciprocity applies to unbiased nonmagnetic Cu with consistent port orientations. Causality, finite-frequency dissipative positivity, FDT noise positivity, microscopic contact/sum-rule weights and stability of the **completed field-plus-matter** operator are distinct constraints. Static material magnetic terms need not separately form a positive admittance: the signed-zero-atom qualification in the preserved C01-R1 remains binding. No universal replacement of this kernel by a positive scalar epsilon is made.

For example, a specified continuum Hamiltonian of nonrelativistic electrons with quadratic bare-mass kinetic energy obeys the full uniform-conductivity sum rule integral_0^infinity Re sigma_aa(omega)domega=pi n e^2/(2m_e), with conventional half weight for a delta atom at the integration endpoint. A truncated lattice/band model instead has its own kinetic/contact weight. Neither a fitted Drude weight nor measurements in the reported Hz window determine the full sum. This packet imposes no invented Au electron-density/oscillator-strength constraint and makes no finite-q positivity inference from that uniform sum rule. Those additional microscopic constraints are precisely absent from the relaxed inverse theorem below.

The following more specific theorem applies to a controlled low-frequency **Ohmic, magnetoquasistatic** null model with fixed body boundary. It tests that model class directly on coil observables; it is not valid at arbitrary optical/Matsubara frequency without a microscopic extension.

## 2. Boundary-derived matrix measure

Expand the conducting body's divergence-free currents, with zero outward boundary flux, in real basis functions. Let R>0 be their Ohmic resistance form and L>=0 their magnetostatic self-inductance form. For coil-source flux coupling B, eliminating the currents gives

    (R+sL) I=-s B u,
    Delta Z(s)=-s^2 F(s),
    F(s)=B^T(R+sL)^-1 B.                            (1)

Coil orientations fix signs of off-diagonal entries. The complete inductance including coil self terms must be positive; arbitrary B is not silently compatible with fixed measured coil inductances. For an experimental test, deembed the complex instrument transfer and the no-plate mutual impedance in a consistent passive port convention; then z_j=Delta Z_12(omega_j)/omega_j^2. A raw lock-in phase alone is not this calibrated quantity.

Whiten R and diagonalize T=R^-1/2 L R^-1/2. Its nonnegative eigenvalues are relaxation times tau. The spectral theorem gives

    F(s)=integral_[0,infinity) dM(tau)/(1+s tau),
    dM=B^T R^-1/2 dE_T R^-1/2 B >=0.                (2)

This is a **matrix-valued Stieltjes/relaxation measure on ports**. It preserves boundary geometry, reciprocity and dissipative positivity. Closed-loop current bases impose charge conservation directly. R also fixes the equilibrium Ohmic noise covariance via FDT; it cannot be varied independently of noise if that is measured. Infinite-dimensional use of (2) requires the relevant finite coupling forms/measure; the finite Galerkin theorem is sufficient for the stated diagnostics.

The diagonal noise alternative requires temperature and spectral conventions: for a reciprocal equilibrium port at temperature T, the symmetrized two-sided angular-frequency voltage spectrum is hbar omega coth[hbar omega/(2k_B T)] Re_H Z(omega). The classical limit is 2k_B T Re_H Z. Apply an added-noise version only after deembedding other dissipators at their actual temperatures. The reported source coil is cooled while the Cu plate is at 296 K, so a single-temperature FDT for the entire driven apparatus is not assumed. Dispersive/lossy ferrite and receiver backaction also require explicit modeling/deembedding; the simple disk probe uses a vacuum point receiver and does not resolve them.

Its diagonal spectral weights are positive, but its off-diagonal weights can have either sign. Thus a cross-coil transfer is not itself a positive scalar response. A phase or sign outside the prediction of a particular infinite slab is not, by itself, a violation of passivity or a theorem excluding all boundary-consistent local Ohmic systems.

## 3. Exact cross-only nonidentifiability, with its limitation

**Theorem1.** Given m distinct positive frequencies omega_j and arbitrary complex cross values z_j, there is a finite reciprocal positive matrix measure whose off-diagonal entry at s=-i omega_j equals z_j. No bound on its diagonal masses is promised.

**Proof.** Pick 2m distinct positive tau_l. Solve for real c_l in

    sum_l c_l/(1-i omega_j tau_l)=z_j.               (3)

The real square interpolation matrix is invertible. Otherwise a nonzero real c would give a rational function P(s)/Q(s) with deg P<=2m-1, zero at every -i omega_j. Reality gives zeros at +i omega_j too. These are2m distinct zeros, so P=0; distinct simple poles then force all c_l=0, a contradiction. Set

    M_l=[[|c_l|,c_l],[c_l,|c_l|]]>=0.

Then M=sum_l M_l delta_(tau_l) proves the claim. It also has a finite passive loop-network realization: choose loop R=I,L=diag(tau_l), and B rows sqrt(|c_l|)(1,sign(c_l)). Complete the coil inductance by L_port=B^T L^-1 B+I; its joint inductance matrix has positive Schur complement I. This is a physical passive reciprocal circuit realization, not merely a formal scalar fit.

The theorem does **not** construct the specified copper square or a microscopic Au Hamiltonian. A fixed body's R,L,B, known coil inductances and material priors restrict the class. The arbitrary completion may require large self-loading and unsuitable geometry. Its exact consequence is narrower: cross data alone cannot yield a passivity-only rejection without controlling those missing quantities. Even a bound on only one diagonal can be met by reducing its coupling and increasing the other diagonal, so both sides or another equivalent constraint are needed.

## 4. A robust dual certificate once self budgets are measured

Suppose the two diagonal masses satisfy M11(total)<=B1 and M22(total)<=B2. Put C=sqrt(B1 B2). Positivity of a matrix measure implies total variation |M12|(total)<=C: use a common trace measure, the pointwise2x2 determinant inequality, then Cauchy--Schwarz.

For any real coefficients a_j,b_j define

    g(tau)=sum_j [a_j Re k_j(tau)+b_j Im k_j(tau)],
    k_j(tau)=1/(1-i omega_j tau).

Every compatible cross dataset satisfies

    |sum_j [a_j Re z_j+b_j Im z_j]|<=C sup_(tau>=0)|g(tau)|. (4)

If observed z_j have certified complex-disk errors epsilon_j, a sufficient **robust incompatibility certificate** is that the observed left side exceeds the right side plus

    sum_j sqrt(a_j^2+b_j^2) epsilon_j.               (5)

This follows directly from the triangle inequality; it makes no inference from failure of a numerical fit. A continuous moment optimization can seek such coefficients, but a sampled tau grid alone is not a certified supremum.

**Completeness within this specified class.** These inequalities, for all real coefficient vectors, are also sufficient for compatibility with *some* positive matrix measure under these two diagonal mass budgets. To see this, identify complex m-vectors with real 2m-vectors and compactify tau in [0,infinity] by setting k_j(infinity)=0. The image of all real signed measures of total variation <=C is exactly the compact convex hull C conv{+k(tau),-k(tau)}. Its support function in direction (a,b) is C sup|g|. Finite-dimensional separation proves membership if and only if all (4) hold. Conversely, given any signed off-diagonal measure mu of variation <=C and B1,B2>0, set

    dM11=sqrt(B1/B2) d|mu|,
    dM22=sqrt(B2/B1) d|mu|,
    dM12=dmu.

The density matrix is positive semidefinite almost everywhere and its diagonal masses meet the budgets. If either budget vanishes, positivity forces mu=0. Caratheodory's theorem yields at most 2m+1 signed atoms; an atom at infinity contributes zero data and can be discarded. This is an exact finite-data feasibility characterization, not merely a family of necessary scalar bounds. It concerns a **relaxed matrix-measure class** with these mass budgets, not fixed geometry, microscopic sum rules, fixed coil inductances or a specified metal. In particular, its permitted atom at tau=0 need not admit a finite full-inductance completion with nonzero B; sufficiency in this relaxed class is not sufficiency for the complete physical device. Finite complex-disk error sets are handled by convex separation of this compact set from the uncertainty set; the support of the latter contributes exactly the margin (5).

An exact useful two-frequency instance, omega_b>omega_a, is

    |Re z_a-Re z_b|<=C (omega_b-omega_a)/(omega_b+omega_a). (6)

Indeed Re k_a-Re k_b=(omega_b^2-omega_a^2)tau^2/[(1+omega_a^2 tau^2)(1+omega_b^2 tau^2)] has its maximum at tau=1/sqrt(omega_a omega_b), with the stated value. A single signed atom saturates it. Add epsilon_a+epsilon_b for robust rejection. For the reported12/50Hz pair the factor is exactly19/31. Also |Im z_j|<=C/2. These are conditional tests on the **calibrated transfer F**, not directly on an arbitrarily normalized magnetic-field phase.

There is an exact polynomial certificate, avoiding a relaxation-time grid. With y=2pi tau, D=(1+12^2 y^2)(1+50^2 y^2) and P=(50^2-12^2)y^2,

    (19/31) D-P=(19/31)(1-600 y^2)^2>=0.

Also P>=0, proving the absolute-value supremum used in (6). More generally, multiply t+/-g(tau) by the positive denominator product_j(1+omega_j^2 tau^2). A proposed dual bound is valid exactly when both resulting real polynomials are nonnegative on tau>=0. Such a continuum check can use exact rational arithmetic and real-root or univariate polynomial positivity methods; a numerical sampled maximum is insufficient. No general polynomial solver or closest-priority clearance is claimed here.

For finite-frequency diagonal measurements, a known tau_max gives

    M_aa(total)<=(1+omega^2 tau_max^2) Re F_aa(-i omega). (7)

This follows from the minimum of Re k on[0,tau_max]. The corresponding low-frequency observable is Re Delta Z_aa(omega)/omega^2 -> M_aa(total). Bare coil resistance is not this plate-induced self-loading. FDT measurements of added self-noise are an alternative route with the proper spectral convention and calibration.

A conservative geometric bound is available for a bounded uniform Ohmic body of volume V. Write r_V=(3V/(4pi))^(1/3). The Newton kernel satisfies sup_r integral_V dr'/|r-r'|<=2pi r_V^2: among regions of volume V the largest integral fills the nearest ball (prove by moving any occupied farther volume into an unoccupied nearer shell). Schur's bound on the magnetostatic quadratic form then gives

    tau_max<=mu0 sigma r_V^2/2.                     (8)

This ignores divergence/boundary restrictions and is intentionally loose. It is valid for the stated uniform Ohmic form, not an arbitrary nonlocal metal. With V=.30*.30*.025m^3 and sigma5.77e7S/m it is about0.24s. A tighter eigenvalue bound or actual diagonal spectrum improves the certificate. No values for the unreported diagonal measurements are invented.

## 5. Boundary computation: a negative route rather than a fit

To test finite-boundary effects without adding a new constitutive fit, the companion finite_disk_probe.py uses axisymmetric azimuthal currents in a cylinder. They are exactly divergence free and tangent to every boundary. In annular/depth cells with unit current-density basis,

    R_ii=volume_i/sigma,
    L_ij=mu0 pi integral_0^infinity F_ri(k) F_rj(k) Z_zi,zj(k) dk,
    F_r(k)=integral_(cell r) r J1(kr)dr,
    Z_lm(k)=integral_(cell l) dz integral_(cell m)dz' exp(-k|z-z'|).

This follows from the azimuthal magnetostatic Green function. Each k contributes a positive Gram form, so L>=0. For layer width d_z, Z_self=2d_z/k-2(1-exp(-kd_z))/k^2; distinct layers give exp[-k(|l-m|-1)d_z](1-exp(-kd_z))^2/k^2. Source/receiver couplings are integrated through the layer thickness, rather than treating this25mm plate as a uniform thin current sheet. The source moment points downward, matching the explicit experimental orientation. The model retains finite conductivity, thickness and radial boundary; displacement-current corrections are omitted under the actual tiny k0 h.

Computed disk radii0.15,0.2121,0.30m are controls, **not** bounds on the square's mutual transfer (no monotonicity of that cross entry is assumed). Mesh comparison at0.15m changes the sample field magnitudes by at most0.2%; the0.30m disk approaches the independent infinite-slab Hankel calculation within about0.17% in magnitude. At0.15m the tested magnitude changes are about0.2--1.9%, and every computed imaginary part keeps the planar Drude sign. This fails to explain the reported11--28% amplitude/phase disagreement. It also disproves reliance on k0 r alone as a general lateral-size error parameter, without proving the paper's actual finite-square error large. No experimental uncertainty-certified square-plate calculation or reconciliation is claimed.

## 6. The actual shared spatial observable domain

For the paper's point-dipole planar representation,

    B_x=-mu0 m/(4pi) integral_(k0)^infinity q^2 J1(qx) r_s(omega,q)
                              exp[-2h sqrt(q^2-k0^2)]dq. (9)

Suppose two candidate reflections agree below Q>k0, and |delta r_s|<=M above Q. **M is an explicit hypothesis; passivity alone does not bound evanescent reflection by1 near arbitrary resonances.** Put A=2h sqrt(1-(k0/Q)^2). Since |J1|<=1, their fields differ by at most

    mu0 |m| M/(4pi) exp(-AQ)
                        [Q^2/A+2Q/A^2+2/A^3].      (10)

This is the elementary exponential-tail integral. It holds for the stated planar observable, not automatically for every finite body. For h=.042m,m=2.98e-3Am^2,Q=1000m^-1 and negligible k0, the bound is about1e-39 M tesla, already vastly below the quoted nT errors. Casimir wave numbers near1/(500nm) are much higher still. Thus continuation across q is a **microscopic/material prior**, not information directly present in the coil kernel. Copper-versus-Au identification is another independent prior.

Equation(10) by itself does not construct two microscopic Au models with different Casimir forces; nor does it prove physical nonidentifiability once a fully fixed Hamiltonian is assumed. It establishes the severe domain suppression any such inverse claim must overcome. For direct sensitivity to a specified q without exponentially large gain, source/receiver height must be comparable to1/q or a justified microscopic relation must transport the measurement. Finite-frequency data also do not stably determine a zero-frequency spectral atom without additional assumptions; the prior C01 treatment is preserved rather than claimed new here.

## 7. What can actually be concluded

Primary v2 reports disagreement with a specific planar Drude analysis; this campaign has neither remeasured it nor certified a new material response. The raw complex trials/calibration covariance and diagonal loading needed for (4)--(7) were not found in the supplied source archive. No robust certificate has been evaluated on invented data. The finite-boundary route was executed and was not a successful explanation. A scalar random-phase background subtraction can bias amplitude but cannot by itself reverse the separately measured phase.

One actionable additional measurement set is calibrated plate-induced diagonal loading of **both** ports (or equivalent FDT self-noise) plus complex mutual transfer on the same body, with common uncertainty and finite-boundary geometry. Both budgets are needed for this cross-only passivity criterion; known coil-inductance, geometry or material constraints can substitute for them. No universal minimal-measurement theorem is asserted. This enables a genuine convex dual test in the measured domain. To constrain Au thermal Casimir response additionally requires matched material and q/frequency information or a validated microscopic Ward/sum-rule-preserving surface kernel. A passive network is not that kernel. No full joint inverse solution, actual-data incompatibility, microscopic Au pair, S5/S6 result or priority clearance is asserted.

Primary anchors: Dhital et al.[2611.25856v2](https://arxiv.org/abs/2611.25856v2), Eq.(5), Sec.III--VII and source archive; Wang[2502.10656v1](https://arxiv.org/abs/2502.10656v1), current/contact terms, layer Ward condition and Eq.(31)--(34),(54); [PIER167:1--12(2020), imperfect finite disk shielding](https://www.jpier.org/issues/volume.html?paper=19090908) at abstract scope; established eddy-current R/L and matrix Stieltjes/Foster theory. The moment/PSD/duality ingredients and finite-disk problem have substantial prior art. Dedicated closest-proof originality comparison of this conditional measurement certificate is incomplete. The full proof is reported by one exposed author, not independently validated.

Additional primary priority check: [Grabovsky,2101.02775v5](https://arxiv.org/html/2101.02775v5), Sec.2.1--2.4, Theorems2.4 and2.6 and Sec.4 already treat scalar Stieltjes interpolation and noisy reconstruction with optimality certificates. Thus reconstruction/certification is not an original principle here. [Bolotnikov--Sakhnovich](https://www.math.wm.edu/~vladi/bs.pdf), Sec.2, Theorems2.2--2.5, gives the operator-valued representation and fundamental matrix inequalities. Indeed H(z)=integral dM(tau)/(tau-z) gives F(s)=H(-1/s)/s. The matrix-measure framework is established; the present proof specializes it to the limited cross-port/budget diagnostic. No stand-alone mathematical novelty is asserted from this derivation.
