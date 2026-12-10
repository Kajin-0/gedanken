# What dephasing data identify about static Hamiltonian ensembles
Revision ID-R1. Provisional standalone proof packet for bounded adversarial review.

A static Hamiltonian ensemble means one positive probability law of Hermitian system Hamiltonians, independent of the input state, with the same sampled Hamiltonian used throughout each realization. Excluding this class does not exclude time-dependent classical noise, all classical models with backaction, or all definitions of nonclassicality. Every model and claim below uses this exact scope.

Part A constructs explicit nonunique positive L1 ensembles for the same complete one-time qutrit semigroup, with signed representatives of unbounded negativity. Part B characterizes a different, oscillatory revival family and supplies a bounded positive-H nine-dimensional quantum model violating a finite static-ensemble inequality. The revival law is **not** a dissipative semigroup. The proofs have not received independent review, and no experimental data or implementation claim is supplied.

The inverse counterexample should be compared directly with Chen et al., https://arxiv.org/html/1811.09053v4 (current version22Aug2019), main uniqueness discussion and Supplementary Note8/Lemma4, especially the step following Eq105; and Supplementary Eq77. Its model uses real normalized L1 densities of diagonal Hamiltonians. General finite-direction tomography kernels are established mathematics; the proposed conflict concerns the stated identification claim. The original static-HE notion and non-HE unital examples predate this packet: https://arxiv.org/html/1703.09428v4. Sign-correlation polytope geometry and the familiar3/2 bound are established; compare https://arxiv.org/pdf/1309.3678 for a different temporal-measurement setting. No broad priority claim or conduct allegation is made.


# A. The observable quotient

## 1. The observable map

For a qutrit, fix the population basis and use the **traceless diagonal** Hamiltonian

    h(x,y)=diag((2x+y)/3,(y-x)/3,-(x+2y)/3).

Its gaps are x on01, y on12 and x+y on02. A fixed real normalized L1 density p on R2 gives one-time dephasing factors

    phi_01(t)=p_hat(t,0), phi_12(t)=p_hat(0,t),
    phi_02(t)=p_hat(t,t),
    p_hat(s,t)=integral p(x,y) exp[-i(sx+ty)] dx dy.          (1)

The other coherences are conjugates; populations are fixed. Complete process tomography at **every** free-evolution time supplies only these three Fourier lines. Diagonal/traceless restrictions and fixed matrix-basis conventions have already been imposed. They do not make this restricted Fourier map injective.

## 2. An explicit six-point kernel and two finite positive ensembles

Let the signed finite measure nu have coefficients

    +(2,1), -(1,2), -(2,0), +(0,2), +(1,0), -(0,1),

each of magnitude1. Its generating polynomial is

    H(z,w)=(z-1)(w-1)(z-w)
          =z^2 w-z w^2-z^2+w^2+z-w.                       (2)

The x, y and x+y marginals of nu all vanish. Equivalently H vanishes at z=1, w=1 and z=w. This verifies the kernel for all real observation times, not just a finite grid.

For a finite prototype, put mass1/3 on the three positive sites to obtain nu_plus, and mass1/3 on the three negative sites to obtain nu_minus. Each is a legitimate probability measure and they are distinct. Both x and y are uniform on{0,1,2}; x+y is uniform on{1,2,3}. Thus both finite diagonal ensembles generate exactly the same channels for every real time and every input state. A pointwise scalar energy floor can make each member positive. This finite example has no divergent-energy or distributional-state subtlety, although its common channel path is periodic, not a dissipative semigroup.

## 3. Smooth strictly positive alternatives for an exact Markov law

To meet an L1-density formulation and an exact semigroup simultaneously, let c(u)=1/[pi(1+u^2)], choose alpha=1/7,beta=2/5, and put

    p(x,y)=c(x-alpha)c(y-beta),  h=nu*p.

Then h is a real smooth L1 function, has integral0, and has zero marginals in all three directions. It is nonzero because its Fourier transform is

    h_hat(s,t)=exp[-|s|-|t|-i(alpha s+beta t)]
               H(exp(-is),exp(-it)).                     (3)

For any real u and shift a,

    c(u-a)/c(u)=(1+u^2)/(1+(u-a)^2)<=2(1+a^2).

Indeed u=(u-a)+a and 1+u^2<=2(1+a^2)[1+(u-a)^2]. Applying this to the two coordinates and adding the six bounds gives

    |h(x,y)|<=136 p(x,y).

Consequently the distinct densities

    p_plus=p+h/272, p_minus=p-h/272                        (4)

are everywhere at least p/2, normalized, smooth and L1. They have the same gap marginals as p and therefore the same exact semigroup:

    phi_01(t)=exp[-|t|-i alpha t],
    phi_12(t)=exp[-|t|-i beta t],
    phi_02(t)=exp[-2|t|-i(alpha+beta)t].                    (5)

For t>=0 this is a CPTP dephasing semigroup, directly witnessed by the positive density p. It also obeys phi_02(t)=phi_01(t)phi_12(t) for every t. Nevertheless (4) are **dependent** joint laws: their individual marginals remain c(x-alpha),c(y-beta), whose product is p, while h is nonzero. Equality of the characteristic functions on the diagonal does not imply independence of two variables.

Each of (4) gives a normal positive-H autonomous dilation in the campaign's precise model: take the environment L2(R2) with wavefunction sqrt(p_plus) or sqrt(p_minus), and the decomposable system Hamiltonian h(x,y)-min spec h(x,y)I. These are positive self-adjoint multiplication operators on their maximal domains with dense bounded-label cores. The common scalar floor changes no coherence. Initial mean energy need not be finite. The Markov example is not a finite-energy counterexample to a known energy no-go.

Under the common convention h=(lambda_3 L_3+lambda_8 L_8)/2 for Gell-Mann matrices, lambda_3=x, lambda_8=(x+2y)/sqrt(3). This invertible change of coordinates converts (4) into distinct ordinary L1 densities in that Cartan parameterization, with Jacobian sqrt(3)/2 in the reverse direction. No arbitrary global-energy coordinate or change of basis accounts for the kernel.

## 4. Negativity is not a function of these data without quotienting

For every real M, q_M=p+M h is normalized, real and L1 and has exactly the same one-time channels as p. At x=alpha,y=beta+1, the quantities after multiplication by pi^2 are p=1/2 and h=-2/5; hence q_2=-3/10<0 there and on a neighborhood. This is a signed smooth ensemble representing a law with an explicit positive ensemble. Its negativity does not establish nonexistence of all positive representations.

Moreover, since h is nonzero, integrable and has zero integral, integral(h_-) is positive. On {h<0}, integral(q_M)_- >= M integral(h_-)-integral_{h<0}p tends to infinity as M increases. Apparent negativity can thus be unbounded within one observable fiber. A representation-dependent measure must not be called an identified property of the channel law without an additional selection rule. An intrinsic feasibility question asks whether the fiber contains **any** positive probability measure; an intrinsic negativity functional would optimize over the fiber as well. This does not invalidate qubit Fourier uniqueness or prove that all qutrit laws have positive representations.

The same mechanism exists for any finite set of Fourier lines in dimension r>=2. Choose a nonzero translation a_l perpendicular to each observed direction v_l and convolve the finite signed measures (delta_0-delta_(a_l)). Their Fourier product vanishes on every observed line and is not identically zero. Convolution with a smooth positive product-Cauchy density gives a nonzero L1 kernel; finite translation ratios are bounded, so sufficiently small positive and negative perturbations remain probabilities. The resulting finite-projection nullspace is an established tomography structure, not claimed novel. Its application prevents using a restricted matrix Fourier homomorphism as an injective full transform.

## 5. A different observable distinguishes the alternatives

The finite ensembles in Sec.2 can be separated by two intervals. Prepare coherence01, evolve for duration s, cyclically permute 0->1->2->0, evolve for duration t, and undo the permutation. With the same static hidden Hamiltonian in both intervals, the resulting coherence factor is p_hat(s,t), rather than one of the three lines in(1).

At s=pi,t=pi/2, (2) gives nu_hat=-4, so the two finite ensembles differ by -4/3 in that coherence factor. For (4) the difference is -exp[-3pi/2-i(alpha pi+beta pi/2)]/34, also nonzero. Varying independently signed gap durations (orientation reversals use permutations) supplies the full two-dimensional characteristic function and restores ordinary Fourier uniqueness in the static model. One additional setting separates these explicit pairs; a finite number of added directions does not identify an arbitrary joint law. This is a controlled multitime observable and must not be inferred from one-time process tomography or a quantum-regression assumption.


# B. Revival slices and a small finite bath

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

For a static ensemble V=exp(-itau h), round its diagonal entries to their phases, giving diagonal unitary W. By the rounding lemma below, E||V-W||<=sqrt(2eta), and the nth-time coherence coefficients differ from those of W^n by at most2n sqrt(2eta). Apply(6) to W. If the five actual real process coefficients differ by at most epsilon from the target values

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


# Rounding lemma used in the population-leakage bound

For any finite unitary V, choose the diagonal unitary W whose jth phase is that of V_jj, arbitrarily if V_jj=0. Write ell(V)=sum_(j!=k)|V_jk|^2. Unitarity gives sum_j(1-|V_jj|^2)=ell(V), and (1-r)^2<=1-r^2 for0<=r<=1. Hence ||V-W||_F^2<=2ell(V). For a static positive ensemble, eta=E ell(V) implies E||V-W||_op<=sqrt(2eta). The telescoping sum V^n-W^n=sum_(l=0)^(n-1)V^l(V-W)W^(n-1-l) gives ||V^n-W^n||_op<=n||V-W||_op. Therefore

    |E[(V^n)_jj conjugate((V^n)_kk)]-E[W_jj^n conjugate(W_kk^n)]|
        <=2n sqrt(2eta).

The expression on the first side is exactly the process matrix coefficient <j|Phi_(n tau)(|j><k|)|k>. This proves the correction for arbitrary static member Hamiltonians; diagonal Hamiltonians were not assumed in the leakage-tolerant data test. Population-calibration uncertainty must be included in eta_upper. The raw data certificate and the distance-to-target certificate have different error accounting, as stated explicitly in Part B.
