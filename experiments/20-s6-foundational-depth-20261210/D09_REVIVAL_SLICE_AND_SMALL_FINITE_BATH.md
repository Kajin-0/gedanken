# A revival slice identifies the correct classical hull

2026-12-10, 21:28 UTC. Provisional complete proof, same exposed author; no independent validation or priority clearance. This is an unexpected operational consequence of D08, **outside the semigroup-only quantifier** of the original parent: a nonunitary finite-dimensional semigroup cannot revive to the identity. Its value is a finite-resource discriminator for microscopic autonomous models. It is not presented as a solution of the semigroup classification or an S6 result.

## 1. Entire oscillatory family, with a positive finite-energy quantum realization

Let Psi be any CPTP map on a finite d-dimensional system and tau>0. Put kappa=pi/(2tau) and

    F_t=cos^2(kappa t)Id+sin^2(kappa t)Psi.                  (1)

There exists one finite environment initially in a pure state, and one bounded positive time-independent Hamiltonian H, realizing(1) exactly for every real t. If Psi has Kraus rank r, environment dimension1+r suffices, ||H||=pi/tau, and every initial system input has mean total energy pi/(2tau).

Proof: take the identity embedding V_0 psi=psi tensor0 and a Stinespring embedding V_1 of Psi using the orthogonal bath flags1,...,r. Their ranges are orthogonal. Define the self-adjoint involution R exchanging V_0 psi and V_1 psi, identically on the orthogonal complement. Let H=kappa(I-R)>=0. On the initial code,

    exp(-itH)V_0 psi=exp(-ikappa t)[cos(kappa t)V_0 psi
                                      +i sin(kappa t)V_1 psi].

The cross terms have zero partial bath trace because of the orthogonal flags. This proves(1); H has only energies0 and2kappa. Its initial expectation is kappa because <R> initially vanishes. In particular F_tau=Psi and F_(2tau)=Id. This uses the standard Stinespring/reflection mechanism, not a newly asserted dilation principle.

## 2. Exact criterion for a static system-Hamiltonian ensemble

Here a static ensemble is a positive probability measure of finite Hermitian system matrices h, independent of the system input, used with the **same** h throughout each realization: F_t=integral Ad_(exp(-ith)) dmu(h). There is no restriction on commutativity or on the energies of ensemble members.

**Theorem.** Family(1) has such a static ensemble if and only if

    Psi belongs to conv{Ad_V : V=V^dag, V^2=I}.             (2)

Necessity: the identity channel at2tau has a rank-one Choi matrix. A positive mixture of unitary-channel Choi projectors can equal it only when exp(-i2tau h) is scalar almost surely. Therefore exp(-itau h), after removing a scalar phase, is a Hermitian involution almost surely. Evaluating at tau gives(2). This uses extremality of the identity channel and the group law, not a uniqueness assumption for an inverse density.

Sufficiency: take a convex representation by Hermitian involutions V. A finite such representation exists by finite-dimensional convexity/Caratheodory; the generating set is compact. For each V use equal probabilities on the two **positive** member Hamiltonians h_plus=kappa(I+V), h_minus=kappa(I-V). Their opposite commutator terms cancel, giving cos^2(kappa t)Id+sin^2(kappa t)Ad_V. Average over V to obtain(1). Thus(2) is necessary and sufficient for the **whole time law**, not merely its two sampled channels. It does not assert all microscopic baths are static ensembles.

For a Schur/dephasing channel Psi_C(rho)_jk=C_jk rho_jk, C positive semidefinite with diagonal1, its preservation of all basis populations at tau forces the V in(2) to be diagonal almost surely. Hence

    (1) has a static ensemble iff C in conv{s s^T:s_j in{+1,-1}}.
                                                               (3)

The right side is the established sign-correlation/cut polytope. It is generally a proper subset of the real positive-semidefinite unit-diagonal correlation matrices (the elliptope). No novelty for these convex bodies, their triangle inequalities or their quantum/classical correlation distinction is claimed. The transported operational statement is the exact revival-slice equivalence. For d=2 every real such C is in the sign hull. A real multigap obstruction first occurs at d=3; complex qubit examples are a different known possibility.

## 3. A nine-dimensional positive-H countermodel

Take three real bath unit vectors in the plane orthogonal to the initial bath vector e_0:

    b_0=e_1,
    b_1=(e_1+sqrt(3)e_2)/2,
    b_2=(-e_1+sqrt(3)e_2)/2.

Their Gram matrix is

    C=[[1,1/2,-1/2],[1/2,1,1/2],[-1/2,1/2,1]].            (4)

Let v_j=(e_0-b_j)/sqrt(2) and define conditional Hamiltonians

    H_j=(pi/tau)|v_j><v_j|,
    H=sum_j |j><j| tensor H_j.                            (5)

System and bath are qutrits: total Hilbert dimension9, bath initially e_0. Each H_j is positive rank one with energies0,pi/tau. At tau its unitary is I-2|v_j><v_j|, which sends e_0 to b_j; at2tau it is I. Direct evolution gives every coherence cos^2(kappa t)+C_jk sin^2(kappa t), exactly(1). The conditional Hamiltonians do not commute. All domains and energy moments are finite, and no continuum, Cauchy state, control pulse, reset or limit is used.

For any signs s_0,s_1,s_2,

    s_0 s_1+s_1 s_2-s_0 s_2<=1.

Matrix(4) instead gives C_01+C_12-C_02=3/2, violating(3). This is the familiar three-correlation elliptope/sign-hull gap. Its maximum over real PSD correlation matrices is3/2: writing c=<b_0,b_2>, the expression is at most sqrt(2+2c)-c, whose maximum is3/2 at c=-1/2. The numerical bound coincides with established Boole/Leggett--Garg geometry; no new Tsirelson bound is claimed. Here the operational assumptions are static Hamiltonian ensembles and a revival of one-time channels, rather than noninvasive sequential measurements.

Each individual coherence of this example **does** have a positive static scalar-frequency distribution: (1+C_jk)/2 at frequency0, and (1-C_jk)/4 at each frequency+/-pi/tau. The obstruction is joint compatibility across gaps. It cannot be detected by checking the three scalar Fourier spectra for negativity separately.

## 4. A two-time scalar inequality and explicit error bounds

For a positive joint phase law, cos x+cos y-cos(x+y)<=1+sin x sin y. Taking expectations and applying Cauchy--Schwarz yields

    S(tau):=Re[phi_01(tau)+phi_12(tau)-phi_02(tau)]
      <=1+1/2 sqrt{[1-Re phi_01(2tau)][1-Re phi_12(2tau)]}. (6)

This applies to all positive static **diagonal** Hamiltonian ensembles without exact revival or a spectral-support assumption. It uses two independently prepared free-evolution durations, with no intervention between them. The five real coherence components suffice. Equation(6) is a valid necessary inequality, not asserted a complete criterion for arbitrary time laws.

It also gives a conservative robust exclusion for **arbitrary** static member Hamiltonians. Use the actual process coefficient C_jk(t)=<j|F_t(|j><k|)|k>, and define total population leakage at tau

    eta=sum_(j!=k)<j|F_tau(|k><k|)|j>.

For a static ensemble V=exp(-itau h), round its diagonal entries to their phases, giving diagonal unitary W. As proved in D08, E||V-W||<=sqrt(2eta), and the nth-time coherence coefficients differ from those of W^n by at most2n sqrt(2eta). Apply(6) to W. If the five actual real process coefficients differ by at most epsilon from the target values

    at tau: (1/2,1/2,-1/2),
    at2tau: (1,1) on01,12,

then every compatible static ensemble must obey

    1/2 <= (7/2)epsilon+8 sqrt(2eta).                     (7)

To verify: the target gives S>=3/2-3epsilon. Rounding changes S by at most6sqrt(2eta). Both deficits on the right side of(6) are at most epsilon+4sqrt(2eta), so the right side contributes at most1+epsilon/2+2sqrt(2eta). Combining gives(7). No moments, independence or noise stationarity were hidden in the argument.

For example epsilon<=1/16 and eta<=1/2048 make its right side at most15/32<1/2. This is an exact rational robustness certificate, with gap1/32. Measurement/calibration confidence intervals must supply the actual upper bounds; these numbers are a synthetic sufficient design target, not measurements or a claim that a particular apparatus meets them. The original ideal model has eta=epsilon=0.

Static-ensemble exclusion does **not** exclude externally time-dependent classical noise, classical models with backaction, all noncontextual models, or all notions of classicality. Time-dependent random phases can be chosen to agree at a finite set of times. There is no device-independent claim. Positivity of the constructed Hamiltonian, finite energy, fixed normal product state and autonomous dynamics are exact.

### Linear dual form: direct use with measured data

The arithmetic--geometric mean bound in(6) gives an especially simple linear inequality. Define

    W=4 Re[phi_01(tau)+phi_12(tau)-phi_02(tau)]
        +Re phi_01(2tau)+Re phi_12(2tau).

Every positive static diagonal ensemble obeys W<=6. There is an explicit pointwise certificate:

    6-[4(cos x+cos y-cos(x+y))+cos(2x)+cos(2y)]
      =4(1-cos x)(1-cos y)+2(sin x-sin y)^2>=0.            (8)

For arbitrary static member Hamiltonians, the rounding argument gives

    W(C)<=6+32 sqrt(2eta).                                (9)

If each of the five measured real coefficients has an absolute error at most epsilon, then |W_hat-W(C)|<=14epsilon. Thus the directly applicable data certificate is

    W_hat>6+32 sqrt(2 eta_upper)+14epsilon.                 (10)

Here eta_upper must already include the population-calibration uncertainty. No target fitting is required. Equation(7) describes exclusion of every static candidate within epsilon of the exact target; it is not a promise that an arbitrary noisy realization meets(10). This distinction avoids counting or omitting the measurement uncertainty twice.

The exact model has W=8. For dephasing channels,8 is also the immediate quantum upper bound: the Gram geometry above bounds the three-correlation expression by3/2, and each second-time real coherence is at most1. This is the same established elliptope geometry, not a new universal quantum bound or a claim about other temporal-correlation frameworks.

## 5. What remains of the original parent

D01--D07 remain the semigroup investigation; they are preserved and not replaced by a claim about revivals. D08's inverse ambiguity showed that a different observable or representation can be more informative than another attempted complex-mode construction. The finite nine-dimensional model and inequality(7) give a direct operational consequence of that insight. They warrant bounded adversarial/priority review before further elaboration. Closest questions: known mixed-Hermitian-unitary channel geometry, static versus dynamic Hamiltonian ensembles, classicality witnesses for dephasing, and correlation-polytope/Leggett--Garg results. A general static inverse problem may inherit cut-polytope complexity through(3), but a primary-proof-level complexity import has **not** been completed, so no NP-completeness or gap-hardness claim is made here.

The original unresolved discriminator remains cyclic complex dephasing with mu/gamma=3/10 (D06), and the general real irrational noise boundary. No proof that either is possible/impossible has appeared. A broader classification could still be consequential; no bounded new construction for those cases has yet survived the present constraints. An external adversarial report on the exact current proofs or a concrete noncommutative joint-marginal lever would reopen that proof search. This is a scientific checkpoint, not a claim of resource exhaustion or foundational closure.
