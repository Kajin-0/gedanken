# Energy-norm continuity protects data chirality through quasilocal limits — R1

2026-12-11 UTC. Complete proposed scoped proof, awaiting independent review and closest-priority clearance. The tracial-state construction below is KNOWN: Goffeng--Rennie--Usachev, arXiv:1811.06923v1, Theorem3.22, extends earlier Voiculescu/Connes results. Norm-continuous elements of an automorphism action and C*-functional calculus are also standard. The candidate transport is the finite-prefix cut-slicing obstruction, its norm gap, and the resulting energetic QCA/finite-time consequence. Do not promote the known trace lemma as a discovery.

## 1. The standard energy-continuous algebra

For h>=0 with compact resolvent and Z(beta)=Tr exp(-beta h)<infinity for every beta>0, let

    A_h={a in B(H): ||exp(ith)a exp(-ith)-a||->0 as t->0}. (E1)

This is the usual norm-continuous C*-subalgebra for the energy automorphism action. Strong continuity on individual vectors is insufficient. On a finite spatial interval use A_(K_I), with K_I=sum h_j and zero-energy finite data. Tensoring with identity embeds A_(K_I) into A_(K_J) for I subset J. Write E for the norm closure of their union in the full local observable net. It is a unital C*-algebra, not the full B(H) at infinite temperature.

Smooth energy averages a_epsilon=integral f_epsilon(t)exp(ith)a exp(-ith)dt, for a smooth L1 approximate identity with L1 derivative, converge in norm to a whenever a belongs to A_h. Their commutators with h are bounded, with bound ||a|| ||f'_epsilon||_1. Thus bounded-commutator elements are norm dense in A_h. Conversely a bounded commutator implies norm continuity by its Lipschitz estimate. With a Schwartz averaging function whose Fourier transform has compact support, these smooth approximants have bounded energy-transition frequency support in the h eigenbasis. This explains the topology; it is not a claim that every physical control is band limited.

## 2. A known trace lemma and its explicit elementary proof

For a bounded a with bounded [h,a], Duhamel and Schatten Holder give

    ||[exp(-beta h),a]||_1
       <=integral_0^beta ||exp(-s h)[h,a]exp(-(beta-s)h)||_1 ds
       <=beta ||[h,a]|| Z(beta).

The Holder exponents are beta/s and beta/(beta-s); the two heat factors contribute Z(beta)^(s/beta) and Z(beta)^((beta-s)/beta). Endpoints are interpreted by operator norm. Normalized Gibbs states therefore satisfy

    |Tr rho_beta(ab-ba)|<=beta ||[h,a]|| ||b||.

Any weak-* cluster state as beta->0 is tracial on bounded-commutator elements; norm density extends traciality to A_h. It is normalized and positive. No normal trace on all B(H), faithfulness, unique limit or finite heat-capacity bound is assumed. This is the special positive-Hamiltonian case of the known spectral-triple result cited below, reproduced to make assumptions transparent.

Consequently there is NO invertible rectangular operator

    T:C^p tensor H -> C^q tensor H,

with all its finite matrix entries in A_h, when p!=q. If one existed, C*-functional calculus in M_p(A_h) would make U=T(T^dag T)^(-1/2) a rectangular unitary with entries in A_h. Extending the tracial state by the unnormalized finite matrix trace gives

    p=tau_p(U^dag U)=tau_q(U U^dag)=q,

a contradiction. In particular a Hilbert-space unitary between these two spaces has distance EXACTLY one from the rectangular A_h operators: distance below one would give an invertible T, and T=0 attains distance one. This is a norm statement, not an energy-constrained diamond-distance assertion.

## 3. Exact cut slicing survives norm limits

Represent the lattice on the incomplete tensor product determined by one chosen pure data/auxiliary ground vector at each site. This is used only to take ordinary type-I half-chain closures; it is faithful on the local net. Local observables are strongly dense in B(H_left) and B(H_right), respectively. Finite-excitation product vectors form a dense set on each half. No global Gibbs trace is needed.

Suppose a unitary V on this representation satisfies the canonical p/q cut-algebra equality for a nontrivial data countershift with auxiliary identity. Taking the half-chain von Neumann closures of that equality gives, after regrouping the crossing zero-energy data factors,

    V=W_L tensor W_R,
    W_L:C^q tensor H_left -> C^p tensor H_left,
    W_R:C^p tensor H_right -> C^q tensor H_right.  (E2)

This is the same normal type-I spatiality proof as for a finite cut. It follows from the algebra equality, not an assumption that V is a product in the original physical split.

**Lemma.** If p!=q, such a V has distance exactly one from E. In particular it cannot belong to E.

Proof. Suppose a finite-support energy-continuous operator A approximates V with ||A-V||<1. Choose unit finite-excitation vectors v,u in the source/target LEFT regrouped factors with c=<u,W_L v> satisfying |c|>||A-V||. This is possible: fix one finite-excitation v and approximate the unit vector W_L v by finite-excitation u. Enlarge a finite interval I to contain the support of A and of these vectors' non-vacuum excitations.

Slice the left factor:

    T=<u|A|v>,      ||T-c W_R||<=||A-V||<|c|.     (E3)

Thus T is invertible between the RIGHT source and target spaces. Because A,u,v have finite spatial support, T=t_I tensor Id_tail, where t_I maps C^p tensor B_I to C^q tensor B_I for a finite right interval, and invertibility of T forces invertibility of t_I.

The finite-prefix operator t_I is energy continuous. To verify this rather than assume a slice respects the action, write its right energy orbit as the left matrix element of A's TOTAL energy orbit, between the left vectors evolved by their respective left reference energies. The total orbit is norm continuous by hypothesis, while the fixed left vectors evolve strongly continuously. The resulting matrix element is norm continuous. Finite p,q then mean its individual rectangular entries belong to A_(K_BI).

The finite-prefix Hamiltonian has finite Gibbs trace at every beta>0: it is a finite tensor product of the original h with finite zero-energy data degeneracy. Section2 forbids the invertible t_I when p!=q. This contradicts (E3). Hence no such finite A is within distance one. By density the same holds for all A in E, and A=0 attains distance one. This proves the lemma. The argument requires no uniform bound on the approximants' energy commutators.

## 4. Circuit and finite-time consequences

For a finite-depth circuit of local unitaries in A_(K_X), its finite cut residual is a word in such unitaries/inverses on a finite interval and belongs to E. Half-circuit factors preserve half algebras. A nontrivial finite-data index with complete auxiliary return would therefore produce (E2), contradicting the lemma. The established finite-data GNVW reduction handles general alpha: after blocking, compose an energy-conserving finite-data circuit correction to get a canonical p/q endpoint. Index-one data circuits give the converse.

The same argument covers finite-time drives under the following precise assumptions. The spatial interaction terms H_X(t) have uniformly bounded finite range, norm and coordination; t->H_X(t) is norm continuous on the finite time interval, and H_X(t) belongs to A_(K_X) at every time. Finite-volume Hamiltonians and propagators then belong to the corresponding energy-continuous algebra, by norm Riemann/Dyson approximation and C*-closure. No uniform bound on [K_X,H_X(t)] is required.

Cut the interaction into the two halves plus the finitely many cut-crossing terms. In volume I_L, its interaction-picture cut cocycle V_L is finite support and energy continuous. Standard dimension-independent Lieb--Robinson bounds for bounded finite-range interactions make V_L converge in NORM to a quasilocal unitary V_infinity. The boundary-comparison estimate for the evolved cut term is summable (indeed exponential) in L at fixed finite time. The full infinite dynamics factors into the two half dynamics and this cut cocycle. Hence V_infinity belongs to E.

If the endpoint is alpha tensor auxiliary identity with nontrivial finite-data index, correct to the canonical p/q representative and absorb the finite-data correction into the cut factorization. Its cut unitary remains in E, yet satisfies (E2). The lemma rules it out. Conversely index-one data circuits are bounded finite-time data drives in this class. This proves the exact endpoint obstruction in finite time for ANY auxiliary reference with all positive-temperature Gibbs traces, without thermal regularity or an information-entropy-tail argument.

One may add the unbounded onsite free reference K by passing to its interaction picture. Energy continuity makes this conjugated bounded interaction norm continuous in time, preserving supports/norms and membership in A_(K_X). Arbitrary unbounded intersite hopping, merely strong time dependence, and arbitrary controls without this internal energy-norm regularity are not covered. The needed Lieb--Robinson hypotheses and cut norm convergence are standard imports, not new locality theorems.

## 5. Exposed resources and sharp boundaries

Bounded energy commutators imply (E1), so this result contains the bounded-current finite-time no-go as a special case and strengthens its spectral scope. More generally it protects the index even for some norm-energy-continuous gates that need not map every finite-energy input to finite-energy output. It is an additional operation topology, not just another mean-energy budget.

For a slow-rank spectrum with finite Gibbs traces, the mean-profile/asymptotically-unit-gain constructions implement the data shift with bounded generators. Therefore at least one required gate/generator FAILS (E1). This cannot be inferred solely from an unbounded commutator: a norm-continuous orbit can have no bounded derivative. There is a direct stronger diagnostic for the matched permutation. If its basis transition energies Delta_n are unbounded, choose t_n=pi/|Delta_n|. Then t_n->0 and

    ||exp(it_n K)P exp(-it_n K)-P||=2.

Indeed one transition basis vector acquires phase -1 and the norm difference cannot exceed two. For the log-square spectrum, rank absorption has unbounded delta(N)~2 log(r) log(N), so the explicit matched-swap construction exhibits this maximum orbit discontinuity. Arbitrarily small RELATIVE energy excess does not remove its unbounded fixed-amplitude transition frequencies.

This norm-regularity premise is strong and excludes some familiar operations. On an ordinary oscillator, a nonzero Weyl displacement has exp(itN)D(z)exp(-itN)=D(exp(it)z). Distinct displacements have norm distance two: their relative displacement is the exponential of a nonzero quadrature with real spectrum, hence its unitary spectrum is the full circle. Thus the displacement's energy orbit is not norm continuous, despite its valid finite-mean-energy/sublinear-gain bound. The theorem is a specified-control-category obstruction, not a claim that every standard laboratory operation meets its hypotheses. Ordinary unbounded linear/quadratic intersite generators require a different physical formulation.

A global endpoint commuting with the reference energy is not by itself forbidden: the ideal data shift already commutes with total auxiliary energy. The theorem requires the cut cocycle to lie in the NORM CLOSURE of finite-support energy-continuous operators, as supplied by the stated local controls. Global energy continuity without that spatial closure would be an invalid replacement premise.

The all-positive-beta trace premise matters. For h_n=a log(n+1), Gibbs traces exist only above beta_c=1/a. Rank absorption changes energy by at most a log r, so the matched gates have bounded energy commutators and belong to A_h; two-group cancellation implements the data shift in finite time. This is a genuine boundary countermodel, not a contradiction.

Equation (E1) is a uniform operator-norm condition. For compact-resolvent finite-volume h, strong continuity can be uniform on each compact set of energy-constrained input vectors while failing in full operator norm. The discontinuity witnesses necessarily escape any fixed finite energy sublevel/compact input set. No finite-energy laboratory protocol is claimed to verify a universal high-energy norm condition.

## 6. Priority and audit obligations

The trace lemma is directly known, with a primary collision at Goffeng--Rennie--Usachev Theorem3.22; their introduction credits Voiculescu and Connes. The norm-continuous algebra, smooth averaging, functional calculus and standard trace obstruction to rectangular unitaries are established. The candidate is the specific cut-slicing transfer to full-algebra QCA transport and its continuous-time consequence. Compare exact prior theorem(s), rather than use absence of a keyword search as novelty proof.

Attack (E2) in the infinite product representation, finite-prefix support/invertibility in (E3), continuity of the rectangular slice, and the finite-time cut-cocycle norm limit. Distinguish a known trace result from a reduction that actually subsumes the QCA statement. No same-session check is independent validation. No S6, hardware, QFT-anomaly or general unbounded-Hamiltonian claim is made.
