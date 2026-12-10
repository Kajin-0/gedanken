# A local noise obstruction to lower-bounded autonomous dilation

Provisional derivation D01, 2026-12-10. Units hbar=1. Complete scoped proof reported by the same exposed author; no independent review or priority clearance. This is a necessary condition, not a classification or a finite-noise empirical certificate.

## 1. Model and statement

Let S have finite dimension d. Suppose a normal environment density eta, independent of the input, and a self-adjoint H bounded below generate exactly

    T_t(rho)=Tr_E[exp(-itH)(rho tensor eta)exp(itH)]=exp(t L)(rho), t>=0.

No finite energy moment of eta or of the input is assumed. Purification allows eta to be a unit vector after adding an inert reference. Shift the spectral floor so H>=0. Choose a traceless GKLS representation

    L(rho)=-i[K,rho]+sum_a L_a rho L_a^dag -1/2{Q,rho},
    Q=sum_a L_a^dag L_a,   Tr L_a=0,   K=K^dag.

Define the real subspace of Hermitian noise-annihilators

    V={X=X^dag : Tr X=0 and Tr(X L_a)=0 for every a}.

**Theorem D01.** Every X in V obeys Tr(X Q)=0. Equivalently,

    Q belongs to span_R{I, L_a+L_a^dag, i(L_a-L_a^dag)}.             (1)

This condition is intrinsic to the generator: unitary changes of a minimal traceless jump list preserve the noise subspace and Q; adding identity parts to jumps changes Q only within the displayed span. It is invariant under changes of system basis.

## 2. Half-line Fourier lemma

**Lemma.** Let nu be a finite real signed measure supported on [0,infinity), nu(total)=0, and F(t)=integral exp(-iEt)dnu(E). If F(t)=c t+o(t) as t decreases to0 through positive values, then Re c=0.

**Proof.** Reality gives F(-t)=conjugate F(t). Thus F(epsilon t)/epsilon converges pointwise on the real line to

    (Re c)|t|+i(Im c)t.

The convergence also holds in tempered distributions. Indeed, |F(u)|<=C|u| for |u|<=delta by the assumed asymptotic. For |epsilon t|>delta use |F(epsilon t)|/epsilon<=||nu||/epsilon<=(||nu||/delta)|t|. A constant times |t| therefore dominates the scaled functions globally, uniformly for small epsilon, and is integrable against every Schwartz test function. Each scaled Fourier transform is supported on [0,infinity), so the distributional limit has the same support. With convention Fourier_+(F)(omega)=integral exp(i omega t)F(t)dt, the Fourier transform of |t| equals -2/omega^2 away from omega=0, whereas the transform of i t is supported at0. A nonzero Re c would therefore produce support at negative omega. Contradiction. This uses the elementary distributional identity (|t|)''=2 delta(t), which gives the stated transform away from0. QED.

The lemma does not assert finite first absolute moment of nu and does not differentiate its spectral integral. It avoids a false dominated-convergence step for infinite-energy states. Its input is the finite signed measure, not a distributional or improper bath state. A lower spectral floor different from0 is removed by a scalar phase; since F(0)=0 the linear coefficient is unchanged.

## 3. Choi tangent geometry forces the relevant derivative

Use vectorization |A>>=sum_ij A_ij |i>_out|j>_in and the unnormalized Choi matrix J_t=(T_t tensor Id)(|I>><<I|). Let

    G=-iK-Q/2,
    J_L=sum_a |L_a>><<L_a|+|G>><<I|+|I>><<G|.

The finite-dimensional semigroup is analytic: J_t=|I>><<I|+t J_L+O(t^2). Define the compressed unitary

    A(t)=(I tensor <eta|)exp(-itH)(I tensor |eta>).

It is one Kraus operator of T_t (choose an environment basis beginning with eta), so

    R_t=J_t-|A(t)>><<A(t)|>=0.                                  (2)

Strong continuity of the unitary group and finite d give A(t)->I in matrix norm. For X in V, the zeroth and first order terms of <<X|J_t|X>> vanish, so this scalar is O(t^2). Consequently

    0<=<<X|R_t|X>><=O(t^2),   <<I|R_t|I>>=o(1).

The Cauchy--Schwarz inequality for a positive matrix gives <<X|R_t|I>>=o(t). Meanwhile tracelessness of the jumps implies

    <<X|J_t|I>>=d t Tr(XG)+O(t^2).

Combining with (2) and <<A(t)|I>>=d+o(1) yields the actual finite one-sided expansion

    f_X(t):=Tr[X A(t)]=t Tr(XG)+o(t).                           (3)

Let P_H be the spectral measure of H. Then f_X(t) is the Fourier transform of

    dnu_X(E)=Tr_S[X (I tensor <eta|)dP_H(E)(I tensor |eta>)].

This is a finite real signed measure, supported on [0,infinity), with total mass Tr X=0. For example, diagonalizing the finite Hermitian X expresses it as a finite real linear combination of probability measures, bounding its total variation by Tr|X|. The lemma applies to (3), giving Re Tr(XG)=0. Since Tr(XK) is real, Re Tr(XG)=-Tr(XQ)/2. This proves the theorem.

The derivation requires neither a derivative of A as a matrix nor any energy moment. It only forces derivatives along noise-null Hermitian tests. A scalar common phase or singular behavior within the first-order noise span is not excluded; these are exactly the freedoms that preserve the known positive dephasing models and the replacement construction.

## 4. Equivalent scalar jump-intensity form

If (1) holds, choose complex a_a and real q so that Q=q I+sum_a(a_a^* L_a+a_a L_a^dag). Put M_a=L_a-a_a I. Then

    sum_a M_a^dag M_a=(q+sum_a |a_a|^2)I=lambda I, lambda>=0.

The identity-shift gauge changes only the Hamiltonian term: with H_cross=(a_a^* L_a-a_a L_a^dag)/(2i) summed over a, D_M=D_L-i[H_cross,.]. Thus the same generator has representation

    L=-i[K-H_cross,.]+lambda(Psi-Id),
    Psi(rho)=lambda^-1 sum_a M_a rho M_a^dag,                    (4)

where Psi is CPTP when lambda>0. At lambda=0 the dissipator is absent. Conversely such a representation has scalar total jump intensity and satisfies (1). Equation(4) is a representation condition, not a claim that the associated Poisson clock is itself realized by a positive Hamiltonian. In particular (4) alone does not give an autonomous dilation.

## 5. Explicit consequences and counterattacks

**Single Hermitian noise.** For L_1=L_1^dag and no other noise, (1) says L_1^2 is in span_R{I,L_1}. A real polynomial x^2-bx-a has at most two roots, so three distinct eigenvalues violate it. A qutrit with L_1=diag(-1,0,1) and any Hamiltonian K is excluded: X=diag(1,-2,1) annihilates I,L_1, but Tr(X L_1^2)=2. Its standard dephasing semigroup is completely positive and has faithful stationary states when K=0. Thus faithful invariant support is insufficient. For at most two distinct eigenvalues and commuting K, the known positive-H Cauchy block-dephasing construction is sufficient. No claim of sufficiency for noncommuting K.

**Biased thermal amplitude damping without extra dephasing.** Let L_down=sqrt(a)|0><1| and L_up=sqrt(b)|1><0|, with a,b>0. Q=diag(b,a); X=diag(1,-1) annihilates both jumps and I. Condition (1) requires a=b. Hence a!=b is excluded even though the stationary state diag(a,b)/(a+b) is full rank. The result is stronger in scope than a no-go for depletion to a pure ground state; it requires exact channels down to arbitrarily short times and a fixed normal product environment, not merely an exponential fit to populations. Coherent drift does not repair this particular noise-null test. At a=b the obstruction vanishes; an explicit positive-H Pauli lift exists and will be checked separately.

**Nonunitality is not excluded.** The full-rank replacement semigroup has jumps sqrt(gamma sigma_i)|i><j| for every i,j. Their total Q=gamma I. It passes (1) and the companion construction realizes it. Pure replacement fails the independent long-time spectral-extremum theorem; (1) is not sufficient.

**Boundary instability.** Adding arbitrarily weak noise in enough missing directions makes the Hermitian annihilator trivial and removes this particular test. Therefore no robust finite-error exclusion or finite-data experiment follows without additional quantitative assumptions. The theorem must not be promoted to a universal prohibition on thermalization, dephasing or physical Markov approximations.

## 6. Position within the parent question

This is a proposed local necessary obstruction allowing infinite mean energy. It does not follow from the earlier finite-energy o(t) result, since the scalar derivatives here are forced by channel positivity in noise-null directions. It is not the long-time positive-observable depletion theorem, since the qutrit example preserves populations and biased thermal damping has full-rank equilibrium. The distributional Fourier lemma, Choi/Kraus positivity and GKLS identity gauge are standard tools; no priority claim is made for them. Closest exact primary comparisons and a hostile audit of the resulting generator implication are still needed. A complete stable-law classification remains open in this campaign.
