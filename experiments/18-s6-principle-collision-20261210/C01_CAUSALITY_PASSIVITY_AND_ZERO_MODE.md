# Causality, passivity and the zero-frequency weight of a nonlocal metal response

Standalone provisional proof packet R1, 2026-12-10. This is a scoped constitutive-model compatibility audit and countermodel construction. No resolution of the Casimir puzzle, experimental contradiction, independent validation or originality clearance is asserted. The known negative-loss restriction is explicitly prior art.

## 1. Exact constitutive channel and conventions

Use SI units, time convention exp(-i omega t), Laplace frequency s with Re s>0, gamma>0, omega_p>0, and one fixed transverse spatial mode of wave number q>=0. Let b=v q>=0 with v>0, and D=epsilon_0 omega_p^2. The printed transverse ansatz in arXiv:2010.00998 Eq.(14) and arXiv:2104.06351 Eq.(6) is equivalent to

    epsilon_A(s,q) = 1 + omega_p^2 (s+b)/[s^2(s+gamma)],
    sigma_A(s,q) = D (s+b)/[s(s+gamma)].              (1)

Here J=sigma E is the induced material current, and epsilon=1+sigma/(epsilon_0 s). The q used in the original entropy calculation is the wave number parallel to a planar interface. Do not replace it by the magnitude of a three-dimensional wave vector without recalculating the surface impedance. Sections2--3 concern the homogeneous Fourier constitutive channel itself. Section4 uses the original q-parallel TE formula, not the distinct later fully three-dimensional prescription.

For an initially unexcited passive channel, supplied work W(t)=integral_(-infinity)^t E(u)J(u)du is nonnegative for every real finite input history and every t. For a spatial Fourier mode the same statement holds per normalized mode volume (or for a real cosine profile normalized to unit spatial mean square). A near-field source need not obey q<=omega/c. Causality alone means analyticity with retarded support; it does not impose this work inequality.

## 2. Complete passivity criterion and a finite cyclic-work falsifier

The exact partial fractions are

    sigma_A(s)=D0/s + D1/(s+gamma),
    D0=D b/gamma,    D1=D(1-b/gamma).                (2)

**Theorem1.** For this channel, passivity holds if and only if 0<=b<=gamma. It is temporally causal for every real b.

**Sufficiency.** Set x(t)=integral_(-infinity)^t E(u)du and y(t)=integral_(-infinity)^t exp[-gamma(t-u)]E(u)du. Then J=D0 x+D1 y, dot x=E, and dot y=E-gamma y. Starting from zero,

    W(t)=D0 x(t)^2/2 + D1 y(t)^2/2
                         + gamma D1 integral_(-infinity)^t y(u)^2du.  (3)

This is nonnegative when D0,D1>=0. Analyticity of (1) in Re s>0 gives causal retarded distributions even when either weight is negative, so temporal causality is insufficient.

**Necessity and smooth physical witness.** For b>gamma, D1<0. Any nonzero smooth compact input E with integral E=0, followed by complete relaxation, has x(final)=y(final)=0 and

    W(final)=gamma D1 integral y(t)^2dt <0.           (4)

Such a field can be written E=-dot A with a compact smooth vector potential. In a finite periodic volume its magnetic and electric fields have finite energy and return to zero; it is a legitimate impressed-current transverse test, not an assumed freely propagating plane wave. A surface-only external implementation requires its own coupling/boundary analysis and is not claimed here. Negative material work under (4) would supply energy to the imposed source from an initially passive equilibrium medium.

For an explicit closed-form diagnostic, use E=E0 on[0,tau], -E0 on[tau,2tau], and zero otherwise. This square profile can be smoothed; it is only used for the formula

    W = D1 E0^2/gamma^2
                    [2 gamma tau -3+4 exp(-gamma tau)-exp(-2 gamma tau)]. (5)

The bracket B(z) has B(0)=0 and B'(z)=2(1-exp(-z))^2>0 for z>0. Hence its sign is positive for every tau>0. Equation(4), not an ideal discontinuous switching assumption, provides the smooth witness. If b<0, the negative D0 contribution makes a sufficiently long constant input produce negative work; the stated physical ansatz has b>=0. This completes the criterion.

Equivalently, for omega>0,

    Re sigma_A(-i omega)=D(gamma-b)/(omega^2+gamma^2).  (6)

The sign restriction in (6) is already printed in EPJC80:900 Eq.(26) and explicitly acknowledged after Eq.(23) of Universe8:574(2022). No discovery is assigned to it. A negative dissipative kernel also cannot serve as the positive noise covariance of an equilibrium FDT bath. This statement applies to the *full tested constitutive channel*; a subcomponent of a larger response need not itself be passive (see Section6).

## 3. Positive spectral measure, fixed sum rule and unavoidable repair

Consider the class of scalar passive conductivities with the spectral representation

    sigma(s,q)=integral_[0,infinity) s/(s^2+Omega^2) dmu_q(Omega),
    mu_q>=0,    mu_q([0,infinity))=D_tot(q)<infinity.  (7)

This is the standard positive spectral/Herglotz representation with reality symmetry and no instantaneous conductivity, with finite oscillator strength. It is an explicit hypothesis, not a claim that every fitted spatially nonlocal parameter automatically has this form. It follows for a passive current channel with the usual proper high-frequency asymptotic sigma(s)~D_tot/s. Any interband/current spectral weight must be included in D_tot.

For xi>0,

    0 <= xi sigma(xi,q) <= D_tot(q),
    lim_(xi->0) xi sigma(xi,q)=mu_q({0})<=D_tot(q).   (8)

Both follow by dominated convergence from xi^2/(xi^2+Omega^2) in[0,1]. The zero-frequency atom is a spectral resource, not determined by analyticity alone.

In the conduction-only ansatz D_tot=D. Its measure is

    mu_A = D0 delta_0
           + [2 D1 gamma/(pi(Omega^2+gamma^2))] dOmega. (9)

The continuous density integrates to D1. The formula reconstructs (2) by an elementary partial-fraction integral. It is a signed measure when b>gamma: the zero atom exceeds the entire high-frequency oscillator strength. This is stronger information than analyticity of epsilon.

For b>gamma, any passive response with the same D_tot=D differs on the imaginary axis by at least

    |epsilon_pass(xi,q)-epsilon_A(xi,q)|
       >= (omega_p^2/xi^2) (b-gamma)/(xi+gamma).      (10)

Indeed (8) puts epsilon_pass<=1+omega_p^2/xi^2, while epsilon_A exceeds this plasma envelope by the right side. One cannot repair passivity while leaving all these imaginary-axis values arbitrarily close. With finite additional spectral mass, replace D by D_tot in the envelope. As gamma->0 at fixed b>0, D0=D b/gamma eventually exceeds any fixed finite D_tot, so a finite passive background cannot repair that asymptotic pole weight.

The positive-measure framework and envelope are established mathematical tools; the exact repair distance here is a direct application. Dedicated closest-proof originality comparison remains incomplete.

## 4. The low-temperature applicability domain cannot be ignored

The perfect-crystal entropy calculation arXiv:2104.06351 fixes v of Fermi-velocity order and assumes gamma(T)=B T^2 with B>0 in its low-temperature range. For every fixed q>0, the ansatz's conduction-only passive condition q<=q_c(T)=gamma(T)/v eventually fails. This is an applicability conflict, not a logical inconsistency between Nernst's theorem and equilibrium electrodynamics.

One can quantify why this is not merely an irrelevant ultraviolet restriction. At plate separation d>0 the TE zero-Matsubara pressure in the q-parallel model is

    P_TE,0 = -k_B T/(2 pi) integral_0^infinity
                       q^2 r_0(q)^2/[exp(2dq)-r_0(q)^2] dq. (11)

Within the passive interval |r_0|<=1. Its contribution therefore obeys

    |P_TE,0^(q<=q_c)| <= k_B T q_c^2/(8 pi d),
    |P_TE,0^(q<=q_c)| / [k_B T zeta(3)/(8 pi d^3)]
                                      <= (d q_c)^2/zeta(3). (12)

Proof: replace r_0^2 by1 and use exp(2dq)-1>=2dq. The denominator on the second line is the magnitude for ideal TE reflection. Thus the part inside the ansatz's passive domain accounts for a vanishing fraction of an ideal-sized zero-mode contribution as T->0 at fixed d. For gamma proportional to T^2 this upper bound is O(T^5) in pressure, whereas an ideal-sized TE zero mode is O(T).

This is not a bound on the *full* Casimir entropy: other Matsubara terms, implicit material temperature dependence, backgrounds and microscopic surface response must be handled before differentiating a free energy. It establishes only that the unmodified extrapolation cannot be justified by discarding its passive-domain restriction as an insignificant large-q detail. Residual gamma0>0 instead gives a fixed q_c; no gamma0->0 conclusion is silently transferred to a dirty sample.

## 5. Changing the object: passive completions retain a real inverse problem

Failure of (1) outside its domain does not refute spatially nonlocal solutions of the Casimir puzzle. For any 0<=f(q)<=1 with f(0)=0, the family

    sigma_f(s,q)=D[f(q)/s +(1-f(q))/(s+gamma)]         (13)

is causal, passive and has the same total mass D. At q=0 it is exactly Drude. At real frequencies omega>=omega_min>0,

    |epsilon_f-epsilon_D| / |epsilon_D-1|
                                = f(q) gamma/omega
                                <= gamma/omega_min. (14)

The same ratio is f gamma/xi on the positive imaginary axis. Yet the static transverse stiffness is lim_(xi->0) xi sigma_f=D f(q), freely variable within its spectral budget. No microscopic Au realization or Nernst satisfaction is claimed for arbitrary f.

For a concrete planar TE channel take f_0(q)=0 and f_k(q)=q^2/(q^2+kappa_*^2), kappa_*>0. It is local in the normal coordinate and nonlocal in plane; the electric tensor can select the in-plane transverse projector while keeping the other components Drude. Positivity of those eigenchannels supplies a passive planar response. TE fields decouple and require no additional longitudinal boundary condition. This defines a mathematically consistent effective medium, not an isotropic full-k replacement of the source formula.

Its static TE reflection is

    r_f(0,q)=[q-sqrt(q^2+omega_p^2 f(q)/c^2)]
                          /[q+sqrt(q^2+omega_p^2 f(q)/c^2)]. (15)

For f_0 it vanishes; for f_k it is nonzero. At q->0, with eta=omega_p^2/(c^2 kappa_*^2),

    r_f(0,q)->(1-sqrt(1+eta))/(1+sqrt(1+eta)).        (16)

Thus these completions specify different static magnetic screening. A successful passive fit is not merely “a different off-shell electric extrapolation”: this missing finite-q magnetostatic datum is physical. An independent low-frequency magnetic/TE reflection measurement at q of order1/d can distinguish the models; no hardware sensitivity claim is made.

At fixed T,d,kappa_* and gamma->0, all nonzero-Matsubara TE terms of (13) converge to the same plasma terms, while (15) remains f-dependent. Dominated convergence is valid: epsilon_f(i xi)<=1+omega_p^2/xi^2, |r_TE|<=1, and the vacuum propagation factor exp[-2d sqrt(q^2+xi_n^2/c^2)] provides a summable/integrable majorant for n>=1. Hence the limiting TE pressure difference is precisely the difference of (11), nonzero for f_k versus f_0. Finite-band optical indistinguishability under (14) therefore does not stably fix the TE zero-mode contribution in this class.

The familiar Drude/plasma noncommuting-limit mechanism is prior art. This construction is an explicit passive alternative and an assumptions discriminator, not a claimed new solution or a general impossibility of response reconstruction. Exact data at all positive frequencies plus adequate asymptotics can determine the analytic function; the statement concerns finite-band, finite-error recovery and the singular zero-frequency limit.

## 6. Scientific scope, prior art and falsifiers

The strongest proven content is a complete work criterion for the printed channel, a finite cyclic falsifier, spectral-budget/repair bounds, a passive-domain bound on one thermal-pressure sector, and passive countermodels showing what remains undetermined. Known sign restrictions, Herglotz mathematics and Drude/plasma limit issues are not novel principles. No S5/S6 result, manuscript readiness or independent review follows.

If a material response includes interband terms, passivity must be tested on their sum; negative loss in an arbitrarily separated component is insufficient to diagnose the whole material. If D_tot grows or the response has a different high-frequency asymptotic, Section3's fixed-mass conclusion does not apply unchanged. If the constitutive parameter is not a current-to-total-electric-field response, the work pairing must be derived before using (3). If full-k dispersion, a surface current layer, finite slab geometry or a different additional boundary condition is used, recompute reflection and do not reuse (15) by notation alone.

Primary anchors: [Klimchitskaya/Mostepanenko2010.00998](https://arxiv.org/abs/2010.00998), Eq.(14), Sec.6 Eqs.(25)--(26); [2104.06351](https://arxiv.org/abs/2104.06351), Eq.(6), low-T gamma=B T^2 and q-parallel reflection; [Universe8:574(2022)](https://doi.org/10.3390/universe8110574), Eq.(22)--(23) and immediately following explicit limited-applicability/passivity statement. General positive-real/Herglotz theory and fluctuation-dissipation positivity are standard imports. Actual access and unresolved quantitative-priority questions are in the companion source ledger. No allegation of an unacknowledged sign error or experimental falsification is made.

## 7. Microscopic countermodel: a zero atom need not mean conducting transport

A tempting stronger inference from Section5 would be false: a finite-q zero-frequency atom is not by itself evidence of superconductivity or a gapless conducting material. Static magnetization current and uniform transport are different responses. Their limiting procedures are established physics, e.g. Scalapino/White/Zhang, PRL68:2830(1992) and PRB47:7995(1993); only primary abstract/metadata and an author-review indexed explanation were inspected here, not a new proof audit of those papers.

An exact gapped countermodel makes the distinction explicit. Take one spinless charge of magnitude e and mass m in a two-dimensional isotropic harmonic trap of frequency Omega0, with an immobile neutralizing center, initially in its nondegenerate ground state. Couple by minimal coupling to A_y(x,t); the infinitesimal linear term is (e/m) p_y A_y(x,t) and the quadratic term is e^2 A_y(x,t)^2/(2m). Since A_y is independent of y, there is no ordering ambiguity. Matter excitation energies are (n_x+n_y) hbar Omega0, with gap hbar Omega0.

For the diagonal Fourier response to the transverse profile exp(i q x), set

    u=hbar q^2/(2m Omega0),   D_at=e^2/m,
    P_n(u)=exp(-u)u^n/n!,     Omega_n=(n+1)Omega0.

Ground-state oscillator matrix elements give |<n|exp(i q x)|0>|^2=P_n(u), while p_y excites only n_y=1 with squared matrix element m hbar Omega0/2. The usual second-order ground-energy/Kubo denominator is hbar Omega_n. The complete current-to-electric-field response is therefore

    sigma_at(s,q)=D_at f(u)/s
             + sum_(n>=0) w_n(u) s/[s^2+Omega_n^2],
    w_n(u)=D_at P_n(u)/(n+1),
    f(u)=1-(1-exp(-u))/u,  f(0)=0.                  (17)

To check the formula without a response convention shortcut, the vector-potential kernel is K_at=s sigma_at. Its diamagnetic term is D_at and its paramagnetic term is -sum_n w_n Omega_n^2/(s^2+Omega_n^2); resolving D_at into its residual static part and the oscillator weights gives (17). Also

    sum_n P_n(u)/(n+1)=integral_0^1 exp[-u(1-t)]dt
                                =(1-exp(-u))/u.

Thus all residues in (17) are nonnegative and the total spectral mass is exactly D_at. The atom has a strictly positive zero-frequency atom for every q>0, despite a gapped, confined matter spectrum. At q=0 that atom vanishes and the sole response is the ordinary Lorentz oscillator D_at s/(s^2+Omega0^2), with no dc transport. Moreover

    0<=f(u)=integral_0^1(1-exp(-u t))dt<=min(1,u/2),
    f(u)=u/2+O(u^2).                               (18)

The static kernel is therefore O(q^2), as expected for orbital magnetic response, rather than a finite uniform Meissner stiffness. A nonuniform static A represents a magnetic field; a spatially curling zero-frequency electric drive instead ramps that field. Interpreting its reactive 1/s term as stationary uniform conduction would change the experiment.

For a single pinned atom the full response also couples distinct Fourier modes. Equation(17) is its diagonal quadratic response, and is also the diagonal response in a uniform independent-center average. It is **not** an exact homogeneous half-space Casimir calculation, a metal model, a claim about full-k surface boundary conditions, or a proof that any f in (13) has this microscopic realization. Its role is a physically admissible countermodel to the overly broad interpretation of a zero atom. Nonrelativistic minimal coupling and infinitesimal linear response are explicit assumptions.

This changes the primitive used in the audit: the zero-frequency measure must be identified as a particular current/field response with specified q and limits. The passive-domain failure remains established for the printed channel; the stronger inference that every passive magnetic completion requires superconductivity is rejected. No new significance is assigned to the harmonic-oscillator example or the established transport-versus-magnetic distinction.

## 8. A second countermodel: material work versus full electromagnetic port passivity

The work definition in Section1 is the strong passivity condition for the isolated current channel. It must not be asserted for every separated magnetic-material contribution. A noncyclic change of static field changes the material Hamiltonian and may lower its ground energy. Cyclic material work and passivity of the complete electromagnetic port are the appropriate distinct tests. This qualification matters for applying positive-measure results to spatial dispersion.

For an explicit gapped paramagnetic dipole let, in units hbar=1,

    H_mat(A)=-(Delta/2) sigma_x-g A sigma_z,
    J=-partial H_mat/partial A=g sigma_z,
    E=-dot A,       Delta>0,

where g includes the finite-q conversion from vector potential to magnetic field at the dipole. Its zero-field ground state is unique. Define C=2g^2/Delta. The linear-response current kernel is

    J(s)= [C Delta^2/(s^2+Delta^2)] A(s),
    sigma_mag(s)=J/E=-C/s+C s/(s^2+Delta^2).          (19)

The positive excitation residue is C, whereas the zero atom is -C. The high-frequency 1/s coefficient is zero. This is not a positive measure of the restricted form(7); the lower bound0 in(8) would be false for this separated material channel.

The exact ground energy is

    E0(A)=-sqrt[(Delta/2)^2+g^2 A^2].

An adiabatic ramp0->A_f performs negative material work E0(A_f)-E0(0)<0. This is allowed: it ends at a different Hamiltonian. For every cyclic A(t) with A(initial)=A(final)=0, exact quantum evolution from the ground state obeys

    W_mat=integral E J dt
         =<H_mat(0)>_final-E0(0)>=0.                (20)

Thus a negative zero atom in a separated susceptibility is not by itself a cyclic-work violation. The finite-frequency negative weight in (2) for b>gamma is different: its witness(4) is cyclic in A, so this countermodel does **not** rescue that ansatz.

Add the static electromagnetic/coil energy K_field A^2/2 with K_field>C. The inequality sqrt(a^2+x)<=a+x/(2a) gives

    K_field A^2/2+E0(A)-E0(0)
                          >=(K_field-C)A^2/2>=0.

The full small-signal port admittance, up to an optional capacitive term, is

    Y_full(s)=K_field/s+sigma_mag(s)
             =(K_field-C)/s+C s/(s^2+Delta^2),       (21)

which has positive spectral weights. Restoring the field energy, rather than changing coordinates in a material-only parameter, restores the appropriate strong port passivity. This is standard energy accounting illustrated by a complete two-level countermodel, not a new thermodynamic law. A finite Maxwell mode has analogous magnetic field stiffness; the dipole example is not a bulk constitutive model for Au.

The upper envelope used for the repair argument is more robust than positivity of a zero atom. If cyclic spectral passivity gives a positive finite-frequency measure but permits a real signed zero coefficient,

    sigma(s)=D0/s+integral_(0,infinity) s/(s^2+Omega^2)dmu(Omega),
    mu>=0,    D_tot=D0+mu((0,infinity)),

then still xi sigma(xi)<=D_tot, since the nonzero-frequency multiplier is <=1. The lower bound0 need not hold. Consequently the pole-budget upper bound and the b>gamma repair obstruction remain valid in this larger class when the stated finite high-frequency mass is fixed. This does not replace a derivation of the actual material work pairing or surface response.

More precisely, for a fixed transverse field mode with vacuum/magnetic stiffness K_field>0 and electric coefficient C_field>=0, complete the port as

    Y(s)=C_field s+K_field/s+sigma(s).

Within this finite-measure spectral class, **Y is positive real if and only if K_field+D0>=0**. Sufficiency follows because each term C_field s, (K_field+D0)/s and s/(s^2+Omega^2) has nonnegative real part for Re s>0. Necessity follows by taking s>0 down to zero: sY(s)->K_field+D0 by dominated convergence, since the nonzero-frequency measure has no atom at zero. Thus the material static coefficient obeys the explicit interval

    -K_field <= D0 <= D_tot,
    D0 <= xi sigma(xi) <= D_tot.                    (22)

These are elementary positive-real network consequences under the stated current and mode-energy definitions, not a general tensor/half-space passivity theorem. They display exactly why a signed static magnetic term can be admissible, while excess positive zero weight cannot be hidden by adding a lossless field stiffness.

For a full material with additional components the low-temperature upper-budget application requires that its **total** zero coefficient is D b/gamma+O(1) and its total high-frequency coefficient stays bounded. A singular component with a compensating divergent negative zero coefficient could alter that premise; then the entire measured kernel must be reconstructed. No such cancellation or its absence in a real sample is proved here. Component-wise diagnosis never substitutes for that obligation.

The distinction between physical passivity under Maxwell constraints and stronger constitutive conditions is explicitly discussed in Cassier/Joly/Kachanovska1703.05178v1 Sec.2.2--2.3; those definitions and the warning about their converse were inspected. Section8 records why that warning is load-bearing here. It prevents a false universal inference from the initial representation, while retaining the actual cyclic falsifier and identifying the invariant upper spectral budget.
