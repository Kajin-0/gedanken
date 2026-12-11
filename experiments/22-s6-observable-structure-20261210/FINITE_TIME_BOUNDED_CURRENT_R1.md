# Finite-time extension with bounded local energy currents — working R1

2026-12-11 UTC. Proposed complete scoped proof. Not independently reviewed or priority-cleared. This formulation addresses the genuine gap between strict finite-depth circuits and finite-time dynamics with spatial tails. It requires bounded interactions and bounded local reference-energy commutators; it does not cover all bosonic Hamiltonians.

## 1. Precise assumptions

Use finite d-level data and finitely many ordinary oscillators per spatial site, with K_X=sum omega_a N_(j,a), positive frequencies bounded below. Finite data carry zero reference energy. Let the time-dependent interaction h_X(t), 0<=t<=T<infinity, have uniformly bounded spatial range R, uniformly bounded norm J, and a uniformly finite number of terms through each site. Assume sufficient piecewise continuous time dependence for the propagators. Every h_X(t) preserves the form/operator domain of K_X and its commutator

    j_X(t)=i[h_X(t),K_X]

extends to a bounded operator of norm <=J_K, uniformly in X,t. This can equivalently be imposed as a C^1(K_X) bounded-commutator premise. The energy current need not vanish. The reference onsite free dynamics K itself can be included by going to its interaction picture; it commutes with K and preserves all these norms. General unbounded hopping/couplings require additional estimates and are not included.

Bounded finite-range interactions have the usual norm Lieb--Robinson estimate, independent of local Hilbert dimension. We import that established estimate, with constants depending on R,J and coordination. All statements are about the resulting automorphisms of the full local observable net, including the entire auxiliary algebra. No vacuum-preservation assumption is required here.

## 2. A uniformly energy-controlled cut cocycle

Split the generator at one cut into H_0=H_L+H_R and the finite sum h_c of terms crossing the cut. In a symmetric finite interval I_L of radius L, delete the terms outside it and set

    g_L(t)=U_(0,L)(t)^dag h_c(t) U_(0,L)(t),
    i dV_L/dt=g_L(t)V_L(t), V_L(0)=I.

Each V_L is supported in I_L. The ordinary interaction-picture identity factors the finite-volume full propagator as U_(0,L)V_L. Norm locality of the evolved cut operator gives, for all large L,

    ||V_(L+1)(T)-V_L(T)||<=C_T exp(-mu L).         (T1)

This follows by the usual Duhamel boundary comparison of U_(0,L)^dag h_c U_(0,L) for the two intervals, then integrating the generator difference. Hence V_L converges in norm to a quasilocal cut unitary V_infinity. In the infinite net the full automorphism factors into the two half-chain automorphisms and this inner cut cocycle.

Crucially, there is a uniform bound

    ||[K_(I_L),g_L(t)]||<=M_T,
    ||V_L(T)^dag K_(I_L)V_L(T)-K_(I_L)||<=B_T=T M_T, (T2)

independent of L. Here is its justification, rather than an assumption of energy-sensitive locality. Conjugate the first commutator by U_(0,L). The conjugated reference energy differs from K_(I_L) by a time integral of the evolved sum of local currents j_X. Its commutator with h_c is a sum of commutators of evolved bounded j_X with h_c. The norm Lieb--Robinson bound makes the term for X decay exponentially in the distance from X to the cut, uniformly over this bounded time interval. Summing that exponential in one spatial dimension is finite, independent of L. The unevolved [K,h_c] is a finite sum of bounded current terms. One can take M_T bounded by a cut-current constant plus C T J_K ||h_c|| exp(vT), with C determined by range/coordination. Duhamel's formula is legitimate in each finite volume by the bounded-commutator/domain premise. Integrating [K,g_L] proves the second inequality. A bound only on the extensive sum of currents would not justify this step without locality; individual local bounded currents are used.

## 3. Information tails are controlled, not assumed harmless

At each beta>0 locally purify the product of maximally mixed data and oscillator Gibbs states. Define each cross-half mutual information as the supremum of its finite-window mutual informations; equivalently use relative entropy on the two indicated subalgebras. Relative entropy is invariant under algebra isomorphisms, so the two physical half-chain automorphisms do not change these cross quantities. This is the standard invariance/inductive-limit property of mutual information, not a new index definition.

For V_L, only the finite references and outputs in I_L matter. The earlier exact Gibbs proof applies to this arbitrary finite-support unitary, not just a circuit. With m_L<=c(L+1) modes, (T2) yields

    D_beta(V_L)<=beta B_T,
    |chi_beta(V_L)|<=2 sqrt(m_L beta B_T)+3 beta B_T. (T3)

One must still control the limit L->infinity; ordinary trace-norm continuity at infinite local dimension would be invalid. Here is an explicit repair. Compare V_L and V_(L+1) using their common finite reference region I_(L+1). Their purified outputs have half trace distance <=t_L=C_T exp(-mu L). Reference marginals agree and their reference energy is <=m_(L+1)/beta. For sufficiently large L, Winter's conditional-entropy Meta-Lemma17 with epsilon=t_L, epsilon'=2t_L, delta=t_L/(1+2t_L), plus the elementary oscillator maximum-entropy bound in FINITE_ERROR_RESOURCE_BOUND_R1.md, gives

    |I_cross(V_(L+1))-I_cross(V_L)|
       <=C'_T exp(-mu L)(L+1)[L+1+log(1+1/beta)].  (T4)

This holds separately for each cross-half mutual information, not only their difference. The constants depend on finite onsite mode/data counts and frequencies, not on beta or L. Extra references in the larger interval are untouched for V_L, so introducing them does not change its cross mutual information. The right side is summable in L. Its tail from L onward is bounded by the same exponential times a polynomial of degree two and log(1+1/beta).

For clarity, the limit so obtained equals the actual cross-half mutual information of V_infinity. Lower semicontinuity of relative entropy under local state convergence gives I_cross(V_infinity)<=liminf I_cross(V_L). For the opposite inequality, retain the finite input-reference/output windows containing the support of V_L. On these windows V_infinity and V_L outputs differ by at most the norm tail in (T1); the same finite-reference conditional-entropy estimate gives an error of the order on the right of (T4). Data processing makes the full V_infinity mutual information at least this window value. Let L grow. Both inequalities identify the limit; no divergent entropy subtraction occurs. The argument works with finite-window normal states; no infinite-temperature trace on B(ell^2) is introduced.

It follows that

    |chi_beta(V_infinity)-chi_beta(V_L)|
       <=C''_T exp(-mu L)(L+1)[L+1+log(1+1/beta)]. (T5)

Choose L=ceil(a log(1/beta)) for any a>0 at small beta. The right side tends to zero, and (T3) tends to zero since m_L beta=O(beta log(1/beta)). Therefore

    chi_beta(U)=chi_beta(V_infinity)->0 as beta->0. (T6)

## 4. Exact target consequence and scope

If the endpoint is a finite-dimensional data QCA alpha and identity on the full oscillator algebra, its cross information is the established finite-data chiral value log ind_GNVW(alpha), independent of beta. Equation (T6) forces ind_GNVW(alpha)=1. Thus a finite-time drive satisfying the declared bounded-interaction/bounded-current hypotheses cannot implement nontrivial finite-data chirality with auxiliary identity, despite the presence of unbounded oscillator Hilbert spaces and norm-locality tails.

Conversely any index-one finite-data QCA is a finite-depth data circuit, hence a piecewise bounded data Hamiltonian drive with zero oscillator energy current. The endpoint classification is only this embedded finite-data class, not every bosonic locality-preserving automorphism. The stretched-exponential folded-tower drive violates the bounded-current premise: its bounded generators have unbounded (though sublinear) reference-energy commutators. Unbounded ordinary hopping, continuum field internal locality and drives without a fixed current bound remain outside this proof.

## 5. Audit obligations

The uniform current estimate (T2), the exact identification of the mutual-information limit and half-algebra invariance are load bearing. Standard Lieb--Robinson, relative entropy and Winter continuity are imported at their actual hypotheses. The proof above spells out their transport to this model, but is not independent validation. Closest primary priority for energetic bosonic index obstructions remains open; no first/new/S6 claim, hardware construction or laboratory measurement is asserted.
