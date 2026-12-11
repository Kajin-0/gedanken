# Relative transport forces an autonomous finite-range generator to decouple

Revision N, 2026-12-11 UTC. SAME ninth campaign. Informal candidate proof, not independent validation or priority clearance. M and N are distinct: M concerns J's one-gate polynomial logarithm; N concerns the FULL spatial endpoint in an explicitly autonomous class. No S6 claim. The orbit-growth mechanism and the finite-dimensional index obstruction are established ingredients; the proposed transport to regular unbounded auxiliary dynamics needs external challenge.

## 1. Exact hypotheses, including the unbounded-domain boundary

Each site j in Z has a data matrix algebra D_j=M_d(C), d>=2, and finitely many bosonic modes, with their faithful local Weyl polynomial algebra B_j. Fixed finite-dimensional additional matter may be included in B_j. Let P_loc be the algebraic union of finite-support tensor products of these algebras. Linear independence and intersections refer to this actual tensor-product algebra, not to an auxiliary prepared sector or compressed field.

Consider an AUTONOMOUS well-posed Heisenberg dynamics alpha_t whose formal generator delta is a *-derivation on P_loc, with

    delta(P_X) subset P_(X+[-R,R])                             (N1)

for one finite R. A finite-range finite-degree polynomial interaction defines such a formal derivation. Merely writing one does not prove self-adjointness or existence of infinite-volume evolution. The physical class in this packet additionally requires:

(a) A faithful regular representation/realization, common dense core for the displayed local polynomial commutators, and an autonomous dynamics agreeing with them. At its proposed endpoint beta, generator-domain covariance holds:

    delta beta(A)=beta delta(A), A in P_loc.                   (N2)

For an actual self-adjoint autonomous H, this follows from e^(itH) commuting with H when the core/domain identifications with beta are valid. We do not infer it from a merely formal unbounded Hamiltonian.

(b) Whenever all iterated commutators of a bounded local data observable are bounded, the usual iterated Heisenberg integral/Taylor formula with norm remainder <= |t|^n ||delta^n(A)||/n! applies. This holds for a self-adjoint realization with these bounded commutators on a graph core, or the corresponding regular normal autonomous dynamics. It is a domain/uniqueness premise, not an assumption that arbitrary auxiliary bounded observables evolve continuously in OPERATOR NORM. Generic unbounded onsite groups need not have that latter property.

The target is exactly

    beta=alpha_T=shift_data tensor identity_FULL_aux, T finite nonzero,
    beta(D_j)=D_(j+1), beta(B_j)=B_j pointwise.                (N3)

Return of full bounded auxiliary algebras fixes their affiliated canonical generators and allows the stated polynomial endpoint identification; covariance on the physical core must still be checked for a proposed singular realization. Finite occupations, strong limits and return of one state do not imply N2/N3.

**N theorem.** No dynamics satisfying these hypotheses has endpoint N3. There is no assumption of a Gibbs trace, a bosonic Lieb-Robinson bound, occupation bandwidth, fixed energy gain, or finite auxiliary Hilbert dimension. Thus arbitrarily large stable polynomial interactions do not help in this specified autonomous class. The theorem does NOT cover finite time-dependent polynomial pulse sequences, a moving/global/nonlocal controller, nonlocal generator tails, or an ill-defined/singular domain realization.

## 2. Exact algebraic decoupling lemma

First suppose only that delta is a finite-range derivation of P_loc satisfying N2 with beta defined by N3. For X in D_j, covariance gives for every integer n

    delta(beta^n X)=beta^n(delta X).                         (N4)

The left side is supported wholly within [j+n-R,j+n+R]. On the right, the DATA support of delta X shifts by n but its AUXILIARY support stays within [j-R,j+R]. Choose |n|>2R. Its auxiliary supports are now disjoint. Equality in a faithful tensor-product polynomial algebra forces every nonidentity auxiliary coefficient to vanish. Consequently delta X is a finite-support DATA-ONLY bounded operator.

For Y in B_j, beta^nY=Y. Thus delta Y=beta^n(delta Y). For |n|>2R the data supports of these two local expressions are disjoint, whereas their auxiliary supports stay fixed. Their data intersection is scalar, so delta Y is AUXILIARY-ONLY. Linearity and Leibniz now give

    delta = delta_D tensor id + id tensor delta_B             (N5)

on the algebraic tensor product. This is a statement about the DERIVATION; it does not require choosing a unique local Hamiltonian density or overlooking density telescoping terms. Nor does it rely on expanding an infinite global H in a convergent unbounded operator series.

N4 with the auxiliaries removed also makes delta_D translation covariant. On each finite-dimensional data block its finitely many images have finite norms. A translation-covariant finite-range derivation on this spin algebra is generated by a uniformly bounded finite-range spin interaction. Here is a constructive local verification in the polynomial Hamiltonian setting: expand each original finite-range interaction in data matrix units and normally ordered auxiliary monomials. The coefficients of all nonscalar auxiliary monomials in commutators with data matrix units vanish by N4. Retain only the identity-auxiliary coefficients. These finite data operators generate exactly delta_D, with the same finite range. A canonical traceless local interaction basis removes density telescoping freedom; translation covariance then gives uniform coefficients. A periodic version gives the same conclusion after finite blocking.

For the statement restricted to polynomial Hamiltonians this constructive extraction suffices; a general abstract-derivation reconstruction theorem is not silently imported. One may equivalently include the existence of this bounded finite-range delta_D as the explicit hypothesis when using a nonpolynomial local algebra.

## 3. Why the decoupled data generator controls the ACTUAL evolution

Let A be data-local. Repeated application of delta agrees with delta_D and is bounded. For a bounded finite-range spin interaction, counting connected sequences of interaction supports gives

    ||delta_D^n(A)|| <= C_A C^n n! n^s                    (N6)

for constants depending on the initial finite support and interaction bound, with fixed s. Each new commutator expands the support by a fixed amount; at stage k only O(k+|supp A|) terms can meet it, and each commutator costs at most twice a fixed term norm. The product of these linear bounds gives N6 (absorbing fixed powers of n into constants/radius if preferred).

By hypothesis(b), for |t| small enough the Taylor remainder tends to zero in norm. Thus alpha_t(A) equals the norm Taylor series of the standard spin dynamics generated by delta_D. Both evolutions therefore agree on data observables for a nonzero time interval, then on the norm closure of the data algebra by isometry, and at every finite time by subdividing t and the group law. This rules out an unspoken strong-to-norm extrapolation on the full auxiliary algebra or a different unbounded evolution with the same formal derivative but different data endpoint.

It follows that alpha_T restricted to data is an ordinary finite-time bounded finite-range spin Hamiltonian evolution. Its logarithmic GNVW/ALPU index is zero; the data shift has index log d !=0. The required contradiction is the established spin theorem, not a claimed extension of the index to arbitrary bosonic ALPUs.

The precise primary input is Ranard/Walter/Witteveen arXiv2012.00741v2, Theorem5.15/Corollary5.16 and Section6.1 (Corollary6.1). It applies ONLY after decoupling to finite-dimensional uniformly bounded spin interactions with their ordinary Lieb-Robinson bounds. No bound for the original unbounded bosonic system is assumed or deduced.

## 4. Mechanism transplantation, hostile cases and scientific boundary

The solved analogue is Zimboras/Farrelly/Farkas/Masanes arXiv2006.10707v5 SectionII.2 Lemma1: an autonomous logarithm is invariant under conjugation by its endpoint, so coefficients follow operator orbits; growing supports obstruct locality. Their fractal finite-spin QCA has no gliders. Our endpoint instead HAS gliders: the data shift. What grows is the relative separation of a moving data factor and a stationary auxiliary factor. Working with generator images/intersections, rather than a global Pauli expansion, preserves that mechanism for polynomial unbounded auxiliaries. The surviving pure data part is then eliminated by the known spin index theorem. This is an exact use of the mechanism, not proof by analogy; whether the combined corollary is already known remains OPEN.

Hostile cases:

* J's six driven layers evade N2 for any ONE local autonomous generator; N does not refute J or claim that driven nonpolynomial controls fail.
* Replacing a polynomial drive by a local autonomous bosonic clock with the clock returned on its FULL algebra falls under N, if all hypotheses hold. A prepared clock/program state, a controller that moves, a single global clock coupled nonlocally, or an approximate endpoint does not satisfy those hypotheses. Nagaj/Wocjan arXiv0802.0886v1 explicitly uses prepared program/input states and probabilistic readout, not this full-return endpoint.
* If both data AND auxiliaries shift together, N4 does not separate their supports and the decoupling step fails. If the data has no shift, beta=id and arbitrary periodic interacting dynamics may exist. These are essential failure cases.
* An infinite auxiliary space or absence of any compatible trace cannot defeat N, because no trace was used. Conversely failure of a trace under a driven polynomial gate does not yield an autonomous router.
* Finite rings, finite-window controllability, arbitrary long-range generators and merely formal nonsymmetric/unclosed polynomial expressions are outside the theorem. Stability alone does not establish the domain hypotheses; any actual microscopic model must supply them.

The parent is reduced, not closed: a successful regular finite-polynomial implementation of the FULL router would have to use genuine time dependence (or leave another stated premise), not a local autonomous all-return polynomial controller. M separately forbids an autonomous polynomial implementation of J's particular local matched swap even with finitely many returned matter modes. No new exact time-dependent polynomial router is constructed here; that remains the strongest live missing mechanism. Achieved originality/significance unknown, M3 informal proof only, no S6.
