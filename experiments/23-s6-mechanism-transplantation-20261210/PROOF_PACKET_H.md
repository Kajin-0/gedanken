# A stable simultaneous Kerr–squeeze control exposes the phase boundary

Revision H, 2026-12-11 UTC. SAME ninth campaign. A–G preserved. Candidate exact operator proof; no independent validation or priority clearance. A scalar quartic-plus-quadratic Hamiltonian supplies a different physical mechanism from C's spin–boson revival. It does NOT prove an exact finite-pulse full-return router or settle the pure irrational-Kerr generated algebra. No S6 claim.

## 1. The actual Hamiltonian and the distinction being tested

On one oscillator, use the dimensionless ideal control

    H_g=N²+N+g(a²+a*²), 0<g<=1,
    D=N²+N, t_0=pi/4.                          (H1)

Times are in units of inverse Kerr coefficient; g is the quadratic drive strength divided by that coefficient. The detuning +N is intentional. Both parity sectors are retained. This is simultaneous evolution under H_g, not an assumed norm limit of alternating pulses. It is a specified ideal polynomial oscillator model, not a microscopic all-occupation derivation for a material device.

Claim H1: Gaussian gates together with U_g=exp(-it_0 H_g) generate, in their operator-norm C*-completion, the two-step unilateral phase shift T|n>=|n+2> on BOTH parity sectors. Consequently the trace-compatible Gaussian completion of B cannot contain U_g. Through E's separately stated completion and coherent-control premises, the completed-model rectangular routing and finite-primitive approximation conclusions also become available from this scalar Hamiltonian. None of these completion consequences is exact finite pulse synthesis.

Claim H2: if C_G denotes B's norm-closed integrable bounded Gaussian-kernel completion, then

    dist(U_g,C_G) >= |J_1(g/sqrt(2))| >0,        (H2)

where J_1 is the first Bessel function. In particular the ordinary alternating products of free rational Kerr and quadratic squeezing, with t_0 divided into n equal substeps, converge strongly to U_g but their operator-norm error stays at least this positive constant for EVERY n. The trace on C_G cannot be extended by assuming strong closure.

The parent exact full-return problem remains open. In particular exp(i theta N²) plus Gaussian WORDS at irrational theta is a different algebra; the simultaneous Hamiltonian (H1) is not silently placed in it.

## 2. Self-adjointness, stability and finite mean energy

The perturbation a²+a*² is N-bounded, hence D-bounded with relative bound zero. Kato–Rellich makes H_g self-adjoint on D(N²), with the finite-Fock vectors an essential self-adjoint core. Its form is bounded below: the quadratic term is bounded in absolute expectation by 2|g|<N+1>, and N² dominates it. The precise lower constant is immaterial and may be added as an energy origin. The dynamics is a single on-site control, so no unbounded intersite locality assertion is made.

Its propagator obeys the finite mean-number bound, in both time directions,

    <N+1>_t <= exp(4|g||t|)<N+1>_0.             (H3)

To justify this beyond formal commutators, first truncate H by the spectral projections P_L of N. They commute with N, and the finite-dimensional calculation gives

    |d<N>/dt| <=4|g| |<P_L a² P_L>|
                 <=4|g|<N+1>.

The last inequality follows from |<a²>|<=sqrt(<N><N+1>) and remains valid with the commuting projections inserted (or by the adjacent-Fock coefficient inequality). Gronwall gives an L-independent form estimate. The truncated self-adjoint operators converge to H_g in strong resolvent sense because they converge on its finite-Fock core; their propagators converge strongly on compact time intervals. Lower semicontinuity of the number form transfers the inequality to the true propagator, first on finite-Fock inputs and then on D((N+1)^(1/2)). This use of strong convergence proves an ENERGY INEQUALITY, not norm convergence or C*-membership. Thus every fixed physical primitive here preserves finite mean oscillator energy.

## 3. An explicit parity-sector normal form, modulo compact remainders

On parity epsilon=0,1, write |2m+epsilon>=|m>, L|m>=m|m>, and let S|m>=|m+1>. Then

    D_epsilon=4L²+(4epsilon+2)L+epsilon²+epsilon,
    a*²=S lambda_epsilon(L),
    lambda_epsilon(m)=sqrt((2m+epsilon+1)(2m+epsilon+2)).

The exact identity

    lambda_epsilon(m)=2m+epsilon+3/2+O(1/(m+1))

shows that replacing the weight by 2L+epsilon+3/2 changes the Hamiltonian by a BOUNDED COMPACT weighted shift. With C=S+S*,

    H_g = D_epsilon+g{L,C}+g(epsilon+1/2)C+K_0, (H4)

where K_0 is bounded compact and self-adjoint.

Put A=S-S*, s=g/4 and W=exp(sA). Since [L,A]=C is bounded, W preserves D(L²). The bounded commutator expansion gives

    W* L W=L+sC+R_s,                          (H5)

where R_s is smoothing: L^j R_s and R_s L^j are bounded compact for EVERY finite j. Indeed [C,A]=2P_0. Every subsequent nested commutator of P_0 with A has finite support within an interval growing only linearly with commutator order, while the exponential series has factorial denominators. Multiplying by any power of L leaves an absolutely norm-convergent compact series. This proves the assertion, including the domain operations in squaring (H5).

It follows that

    W* D_epsilon W
      =D_epsilon+g{L,C}+g(epsilon+1/2)C+(g²/4)C²+compact.

Commutators of W with C are compact, since the corresponding Toeplitz symbols commute. Conjugate (H4) by W and use C²=S²+S*²+2I-P_0:

    W H_g W* =D_epsilon-g²/2 I+B+compact,
    B=-(g²/4)(S²+S*²).                        (H6)

The remaining nonconstant term can be removed by an explicit COMPACT gauge. Define

    f(L)=[D_epsilon(L+2)-D_epsilon(L)]^(-1),
    K=-(g²/4)[S² f(L)-f(L)S*²].

The denominator is strictly positive on all m>=0 and grows linearly. K is compact and skew-adjoint, and exact evaluation on the core gives [D_epsilon,K]=B. The commutator is bounded. Hence V=exp(K) preserves D(D_epsilon), V-I is compact, and

    V(D_epsilon+B)V*=D_epsilon+compact.         (H7)

For example integrate exp(uK)[K,D]exp(-uK); its first term is -B, and its difference from -B is compact because K is compact and B bounded. All other bounded compact remainders remain compact. Thus, as self-adjoint operators on their transported domains,

    V W H_g W* V* =D_epsilon-g²/2 I+K_1,       (H8)

K_1 bounded compact self-adjoint. This is an elementary finite-order quantum normal form, not an asserted full asymptotic diagonalization or a strong-to-norm Trotter step.

Bounded-perturbation Duhamel then implies for EVERY fixed t

    exp(-itH_g)
       =exp(itg²/2) W* exp(-itD_epsilon) W+compact. (H9)

To check the compact conclusion with unbounded D, conjugation of a compact operator by a strongly continuous unitary group is norm-continuous; approximate it by finite rank operators. The Duhamel integral is therefore an operator-norm integral of compact operators. V-I is also compact. This justifies (H9) directly.

## 4. Rational revival exposes a nonconstant Toeplitz phase on BOTH sectors

Let q_C denote the Calkin quotient. Write z=q_C(S), w(z)=exp((g/4)(z-z^(-1))). At t_0=pi/4, the FREE unitary E=exp(-it_0 D) is a rational number-polynomial revival, hence belongs to B's Gaussian completion. More concretely, on the two sectors

    E_0|m>=i^m|m>, E_1|m>=(-i)(-i)^m|m>,
    E_epsilon S E_epsilon*=zeta_epsilon S,
    zeta_0=i, zeta_1=-i.                       (H10)

The extra detuning +N in (H1) makes both zeta values different from one. From (H9), the echo Q=U_g E* has symbol

    q_C(Q_epsilon)=exp(it_0 g²/2)
       exp[(g/4)((zeta_epsilon-1)z
                         -(bar zeta_epsilon-1)z^(-1))]. (H11)

It is a continuous phase of a nonconstant REAL first harmonic, with amplitude g/sqrt(2). Since 0<g<=1, that phase stays in an arc of length less than 2pi after removing the known scalar phase. Continuous functional calculus recovers the real harmonic by its single-valued logarithm ON THAT ARC. The possible isolated eigenvalues of an actual compact perturbation do not obstruct quotient functional calculus: one can choose a continuous function on its full spectrum whose restriction to the quotient arc is the desired logarithm.

Conjugating by the available number rotation exp(i pi N/4) rotates z by i. The two recovered real harmonics are independent and solve linearly for z and z^(-1). Thus the concrete generated parity-sector algebra has an element X_epsilon whose Calkin symbol is EXACTLY z. In particular X_epsilon is Fredholm of index -1.

This argument has not assumed S belongs to the algebra to begin with: it is an analysis coordinate on the ambient Hilbert space. To lift the symbol to S, observe X*X-I and XX*-I are compact elements of the generated algebra and cannot both vanish, since a unitary has index zero. That algebra is irreducible on the parity sector: commuting with all number rotations makes a commuting operator diagonal, and the squeezing group connects neighboring parity-sector Fock levels, forcing all diagonal values equal. An irreducible C*-algebra containing a nonzero compact contains all compacts (spectral projection of a compact positive element followed by irreducibility gives the finite matrix units and their norm closure). Hence X-S is itself in the algebra, so S belongs to it. Parity projectors are available Gaussian rotations, allowing the construction in BOTH corners and their direct sum T.

Once T and the Gaussian group are present, C's no-trace argument and E's concrete boundary quotient/multiplicity transport apply. These are pinned consequences with their own hypotheses, not independent new proofs of their whole routing claim.

## 5. A positive norm gap for every rational alternating approximation

Here the claim uses the actual B completion C_G, which contains compact kernels and is closed under normalized rotation integrals. For a bounded operator X define its number-difference Fourier component

    E_2(X)=(1/(2pi)) integral_0^(2pi)
                     exp(-2it) R_t X R_t* dt.

It is a contraction. Every X in C_G satisfies

    Tr(rho_beta E_2(X)*E_2(X))->0.              (H12)

To make this enabling input explicit: for an individual bounded Gaussian K, its squared thermal Fourier norm is the second Fourier coefficient in t of Tr(rho_beta K*R_t K R_t*). B's scalar selector makes its pointwise limit zero except if K*R_t K R_t* is scalar. A nonzero scalar at any t gives a bounded one-sided Gaussian inverse; B's equal-mode rank lemma and positive-Gaussian rigidity make K a scalar Gaussian unitary. For such a unitary, the scalar relation is the commutation of its affine canonical map with the rotation R_t, possibly up to a scalar. Unless K is a centered rotation, these t form a measure-zero set. For a centered rotation the integrand is constant, whose second Fourier coefficient is zero. Dominated convergence proves (H12) on Gaussian kernels. Minkowski and dominated convergence extend it through integrable Gaussian mixtures, then through norm closure. This uses B's exact proved inputs, not a trace on a smaller uncompleted algebra.

The echo (H11) has, in E_2, a coefficient a_epsilon S on each parity sector, up to a compact, with

    |a_epsilon|=|J_1(g/sqrt(2))|.

Indeed exp(a z-bar a z^(-1)) has z coefficient

    a sum_(j>=0) (-|a|²)^j/(j!(j+1)!),
    a=(g/4)(zeta_epsilon-1).

This is the defining series for the stated Bessel magnitude. Thermal weights of the two parity sectors each tend to 1/2, and compact contributions vanish in thermal L2. Therefore

    lim Tr(rho_beta E_2(Q)*E_2(Q))=|J_1(g/sqrt(2))|².

For X in C_G, (H12), the thermal L2 triangle inequality and ||E_2||<=1 imply ||Q-X||>=|J_1(g/sqrt(2))|. Right multiplication by the rational revival E preserves C_G, proving (H2). Positivity of the gap for 0<g<=1 follows already from the alternating defining series:

    J_1(g/sqrt(2)) >= g/(2sqrt(2))(1-g²/16)>0. (H13)

Each factor exp(-it_0 D/n) is a rational number-polynomial revival and each exp(-it_0 g(a²+a*²)/n) is Gaussian. Every finite alternating product lies in C_G. The self-adjoint sum on the common core satisfies the unitary Lie–Trotter STRONG product theorem. Thus

    (exp(-it_0 D/n) exp(-it_0 g(a²+a*²)/n))^n
                     ->U_g strongly,

but its norm distance to U_g is at least (H13), uniformly in n. No assertion about a particular growing-energy state attaining that distance or an energy-constrained norm is made.

## 6. Significance boundary and next mechanism

The concrete result is a phase-boundary mechanism from a stable scalar Kerr-plus-squeeze Hamiltonian and a quantitative strong/norm synthesis separation. It exposes why finite rational revivals do not justify treating simultaneous noncommuting controls as Gaussian completions. Its compact gauge is an ANALYSIS device; it was not declared a physically synthesizable gate.

For the original question, the new on-site primitive can replace C's pulse as an input to the completed-algebra result. Exact finite polynomial routing remains unproved: functional calculus, K-theoretic rectangles and arbitrary precision limits do not give a finite pulse sequence. Arbitrary pure irrational Kerr words, general intermode dynamics and a slice-compatible invariant for them remain open. The appropriate next challenge is finite-energy exact synthesis or a replacement invariant on the actual continuous-control class, not another assertion that absence of a trace implies routing.

Known ingredients include oscillator Jacobi normal forms, Toeplitz phase symbols, compact perturbation Duhamel, Bessel Fourier series, Lie–Trotter and prior B/E inputs. The candidate transport and its exact priority must be challenged against primary quantum normal-form/Kerr control literature. No independent validation, formal checking, microscopic prediction or S6 result is claimed.
