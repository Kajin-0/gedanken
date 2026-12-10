# Positive-energy autonomous quantum laws
Revision SL-R1. Provisional standalone proof packet for adversarial review.

Units hbar=1. The question concerns exact **one-time** CPTP semigroups on a finite system, with one fixed normal product-environment state and one self-adjoint Hamiltonian bounded below. Infinite initial mean energy is allowed. This is not a process-tensor Markovianity claim, a local/efficient microscopic bath theory, or a finite-energy realization. The proofs are supplied in full; priority and correctness remain open to challenge.

Central claims: a generator-level necessary noise-span condition (A); a constructive sufficiency theorem for primitive real-diagonalizable generators with strictly positive conditional Choi noise (B); and a different sufficiency route for primitive Poisson-channel generators with commensurate real spectrum, allowing degenerate first-order noise (C). These are not asserted to classify all quantum semigroups.

The established positive-H scalar Cauchy mechanism is due to Burgarth--Facchi, https://arxiv.org/html/1705.01878v2. Related boundaries include https://arxiv.org/html/2309.03625v1, https://arxiv.org/html/2606.19510v1 and https://arxiv.org/html/2211.08351v3. Essentially commutative stochastic dilations are a different model: https://arxiv.org/html/1811.11784v2 and https://www.math.ru.nl/~maassen/papers/EssComDil.pdf. No priority for the standard Fourier, Choi, GKLS, Stinespring or polynomial ingredients is claimed.

Davies1972, https://link.springer.com/content/pdf/10.1007/BF00532512.pdf, Sec.3/Proposition2/Theorem3 and Sec.4/Theorem5, gives the outgoing-isometry route and unitary extension. Retaining a genuinely proper forward-invariant isometry cannot give a semibounded unitary generator: for H>=0 and a forward-invariant closed M, matrix elements from M to M^perp are bounded analytic in the lower half-plane and zero on a positive boundary interval. Schwarz reflection and the identity theorem make them zero for the whole group, so M reduces the group and its restriction is unitary. This standard analytic observation distinguishes that particular route; it does not certify originality or assert a no-go for all multitime processes.


# A. A local necessary obstruction

## 1. Model and statement

Let S have finite dimension d. Suppose a normal environment density eta, independent of the input, and a self-adjoint H bounded below generate exactly

    T_t(rho)=Tr_E[exp(-itH)(rho tensor eta)exp(itH)]=exp(t L)(rho), t>=0.

No finite energy moment of eta or of the input is assumed. Purification allows eta to be a unit vector after adding an inert reference. Shift the spectral floor so H>=0. Choose a traceless GKLS representation

    L(rho)=-i[K,rho]+sum_a L_a rho L_a^dag -1/2{Q,rho},
    Q=sum_a L_a^dag L_a,   Tr L_a=0,   K=K^dag.

Define the real subspace of Hermitian noise-annihilators

    V={X=X^dag : Tr X=0 and Tr(X L_a)=0 for every a}.

**Theorem A.** Every X in V obeys Tr(X Q)=0. Equivalently,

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

**Nonunitality is not excluded.** The full-rank replacement semigroup has jumps sqrt(gamma sigma_i)|i><j| for every i,j. Their total Q=gamma I. It passes (1) and Theorem B below realizes it. Pure replacement fails the independent long-time spectral-extremum theorem; (1) is not sufficient.

**Boundary instability.** Adding arbitrarily weak noise in enough missing directions makes the Hermitian annihilator trivial and removes this particular test. Therefore no robust finite-error exclusion or finite-data experiment follows without additional quantitative assumptions. The theorem must not be promoted to a universal prohibition on thermalization, dephasing or physical Markov approximations.

## 6. Position within the parent question

This is a proposed local necessary obstruction allowing infinite mean energy. It does not follow from the earlier finite-energy o(t) result, since the scalar derivatives here are forced by channel positivity in noise-null directions. It is not the long-time positive-observable depletion theorem, since the qutrit example preserves populations and biased thermal damping has full-rank equilibrium. The distributional Fourier lemma, Choi/Kraus positivity and GKLS identity gauge are standard tools; no priority claim is made for them. Closest exact primary comparisons and a hostile audit of the resulting generator implication are still needed. A complete stable-law classification remains open in this campaign.

# B. Real-spectrum sufficiency

## 1. Precise theorem

Let L generate a finite-dimensional CPTP semigroup with the following properties:

- It is primitive, with a unique faithful stationary state sigma and convergence T_t->P_0, where P_0(rho)=sigma Tr rho.
- It is diagonalizable as a linear operator, with distinct nonzero spectral values -lambda_1,...,-lambda_R, all lambda_j>0 real. Repeated eigenvalues are combined into their spectral projections P_j, so Id=P_0+sum_j P_j and T_t=P_0+sum_j exp(-lambda_j t)P_j.
- Its conditional Choi noise is strictly positive: Q J_L Q>0 on range Q, where Q=I-|I>><<I|/d and Choi matrices are unnormalized, output first.

**Theorem B.** There exists a separable environment, a fixed normal state eta independent of the input, and a positive self-adjoint autonomous H with reduced channel T_t for every t>=0. The construction uses a finite, possibly enormous, channel alphabet and finitely many independent continuous Cauchy coordinates. The final parameter matching is exact; a limit of Hamiltonians is not used as the dilation.

The real diagonalizable spectrum and strict conditional noise are sufficient hypotheses, not asserted necessary. In particular, this theorem does not cover all generators passing Theorem A, complex dissipative eigenvalues or Jordan blocks. It includes many finite-temperature reversible generators, but no equilibrium state of the full bath is asserted. A commuting covariant Hamiltonian drift can be added as described below.

## 2. A uniform Choi margin

For the stated class there is c>0 such that

    J_(exp(t L)) >= c min(t,1) I,  t>0.                         (1)

At t near0, decompose the Choi matrix along |I>> and its orthogonal complement. Its lower-right block is t QJ_LQ+O(t^2), its off-diagonal block is O(t), and its upper-left scalar is d+O(t). A Schur complement therefore gives a smallest eigenvalue at least c_1 t for small t. For every finite later time the Choi matrix remains strictly positive: write T_t=T_(t-s) T_s for a small s>0 with J_Ts>=a I. Then J_Tt>=a T_(t-s)(I) tensor I, and T_u(I)>0. The latter follows from the invertible no-jump Kraus term exp(uG) for any finite GKLS representation. On compact time intervals continuity gives a positive minimum. At large t, primitivity gives J_Tt->sigma tensor I>0. Combining the three ranges proves (1).

This bound can be chosen uniform for a sufficiently small compact family of generators obtained by changing only the positive real decay rates, with fixed spectral projections and stationary sigma, while retaining strict conditional Choi positivity. The small-time Schur bounds are uniform, convergence at large t is uniform from a common spectral gap and bounded projections, and the intermediate compact argument is uniform. This is the only uniformity used below.

## 3. Positive channel vertices from even integer spectral degrees

Choose temporarily distinct even positive integers k_j, a positive integer n, and a large Boolean dimension m. Suppose

    A_n=-sum_j (k_j/n) P_j

is still a primitive GKLS generator with the same strictly positive conditional noise. For g in (Z2)^m define

    Psi_g=P_0+sum_j s_(k_j)(g)P_j,                            (2)

where s_k is the normalized elementary symmetric mean of the signs (-1)^g_i. These maps preserve trace and Hermiticity. At g=0, Psi_0=Id. If r=m^-1 sum_i(-1)^g_i and v=1-r^2, their ideal values

    P_0+sum_j r^(k_j)P_j=exp[-n log|r| A_n]                   (3)

are CPTP; at r=0 interpret the right side as P_0. All k_j are even, so negative r causes no different map. For n>=2, t=-n log|r| satisfies min(t,1)>=v. The uniform bound (1) therefore makes the Choi matrix of (3) at least c v I.

The recurrence-derived bound from the symmetric-mean lemma below,

    |s_k(g)-r^k| <= 3^k v/m, m>=2k,                         (4)

gives

    ||J_Psi_g-J_ideal|| <= [sum_j 3^(k_j)||J_Pj||/m] v.

Thus (2) is CPTP for all g once m is large enough. At r=+/-1 the error is exactly0 and the map is Id. This is a continuum-uniform proof over all Boolean vertices, not a sampled CP test. Large auxiliary size is permitted; no efficiency statement follows from the loose exponential bound.

## 4. Tune arbitrary real decay rates exactly with a finite positive walk

Integer powers alone would force commensurate rates. The following positive spectral tuning removes that restriction.

Use any fixed rate unit so lambda_j are numerical positive reals. Choose a small epsilon>0 and the strictly increasing function

    f(x)=x+epsilon sum_(s=1)^R (1-exp(-s x)), x>=0.

Let x_j=f^-1(lambda_j). As epsilon decreases, x_j->lambda_j. Because the conditional noise of L is strictly positive, epsilon can be chosen so that L_x=-sum_j x_j P_j remains a GKLS generator with strict noise. It is primitive with the same sigma, since its other eigenvalues remain strictly negative.

For increasing n, choose distinct even positive integers k_j with k_j/n->x_j. Choose a finite m=m_n growing sufficiently fast that (2) is CP, m>=2 max_j k_j, and 3^(max k_j)/m->0; for example an eventual integer multiple exceeding n^2 3^(2 max k_j) suffices. For s=1,...,R set

    r_s=nearest integer to s m/(2n).

For large n these are nonzero valid Hamming weights. Let

    B_(j,s)=1-s_(r_s)(k_j),                                 (5)

where s_r(k) denotes the normalized symmetric mean of degree r for a string of weight k. Hypergeometric duality gives s_(r_s)(k_j)=s_(k_j)(r_s). Applying (4) to degree k_j, not to the possibly large degree r_s, shows

    B_(j,s)->1-exp(-s x_j)=:B_infinity(j,s).

Indeed, (1-2r_s/m)^(k_j)->exp(-s x_j), and the error is at most 3^(k_j)/m. The limit matrix is invertible: writing z_j=exp(-x_j), its entries are 1-z_j^s. Factor 1-z_j from row j; the remaining columns 1,1+z,...,1+...+z^(R-1) are a degree-ordered polynomial basis, so their determinant is a nonzero Vandermonde at the distinct z_j.

Define the rate vector exactly by

    q=B^-1 (lambda-k/n).                                    (6)

Since lambda_j-x_j=epsilon sum_s[1-exp(-s x_j)], we have q->epsilon(1,...,1). Thus every q_s is strictly positive for all sufficiently large finite n and m. Fix one such finite pair, also meeting the CP requirement in Sec.3. This is the final construction, not a limiting Hamiltonian.

On G=(Z2)^m, take a symmetric continuous-time random walk with single-bit flip rate1/(2n) for each bit and, for each s, total jump rate q_s distributed uniformly among all strings of Hamming weight r_s. The character chi_A(g)=product_(i in A)(-1)^g_i has decay rate

    Lambda_A=|A|/n+sum_s q_s[1-s_(r_s)(|A|)].                 (7)

By (5)--(6), every character of degree k_j has rate exactly lambda_j. Averaging (2) under the walk started at0 therefore gives

    sum_g w_g(t)Psi_g=P_0+sum_j exp(-lambda_j t)P_j=T_t.      (8)

All transition rates are nonnegative, and every vertex is a channel. No signed probabilities, data-dependent environment or approximation of the target rates has been hidden in (8).

## 5. One positive autonomous Hamiltonian for that walk

Choose orthogonally flagged Kraus isometries V_g of all the finite channels (2), with V_0 psi=psi tensor0. Define commuting self-adjoint shift unitaries R_h V_g=V_(g+h) for every group element h, extended by identity outside the active code. For every nonzero h used in the walk, let its rate be a_h>=0 (combining duplicate h if needed), and introduce an independent Cauchy variable y_h of scale a_h. On the finite S+B space at each continuous label define

    H(y)=sum_(h:a_h>0)[y_h R_h+|y_h|I]>=0.                   (9)

The direct integral on L2 of the finite collection of y_h is self-adjoint on its maximal domain with compact-support dense core. The initial environment is bath flag0 times the normalized square root of the product probability density. Averaged conjugation by each factor is exp[t a_h(Ad_Rh-Id)]. The R_h commute, so their product gives precisely the walk and (8). This proves the theorem.

There is at least one nonzero single-bit rate. Its initial expectation of R_h is0 by orthogonal flags, hence the mean of its positive term equals E|y_h|=infinity for every system input. The state is normal but not in the energy form domain. The number of variables and finite bath dimension can be extremely large; the proof establishes existence only. It supplies neither finite-energy physics nor a local many-body realization.

If L additionally commutes with a finite-dimensional system time-translation group generated by K, so do all its spectral projections and all vertices (2). Choose charge-resolved Kraus operators of each covariant vertex, and give their bath flags the opposite system energy change, initial flag0. Then K_tot=K tensor I+I tensor K_B intertwines every V_g with K and commutes with every R_h. Adding the bounded positive shift K_tot-min spec(K_tot)I to (9) yields exp(t L) followed by the exact commuting system rotation. This is a symmetry lift, not permission to append an arbitrary noncommuting drift.

## 6. A sharp parent-level consequence

For a qutrit let D(rho)=N rho N-1/2{N^2,rho}, N=diag(-1,0,1). Theorem A excludes an exact normal semibounded dilation of exp(tD). Fix any faithful diagonal sigma and epsilon>0. Then

    L_epsilon=D+epsilon(P_sigma-Id)

has strictly positive conditional Choi noise (the faithful replacement part is positive on every traceless direction), a faithful primitive limit P_sigma, and real diagonalizable spectrum: population modes have decay epsilon, nearest coherences epsilon+1/2, and the outer coherence epsilon+2. The theorem supplies an exact positive-H dilation for **every epsilon>0**, although epsilon=0 is excluded. Thus the set of exact stable-dilatable laws is not closed at this generator. The perturbation obeys ||L_epsilon-D||_diamond<=2epsilon and the compact-time channel distance is <=2epsilon T by Duhamel/contractivity. This illustrates the exact-versus-robust boundary, not a new general approximate-simulation theorem.

The result gives a mechanism for broad positive constructions and a counterattack on an overbroad no-go. It does not establish that faithfulness plus Theorem A is sufficient for every generator. Complex/Jordan structure and degenerate noise tangent cones are genuine remaining questions, not refutations of this technique or the parent. Krawtchouk/finite-group Fourier theory, Choi positivity, finite Stinespring isometries and the Cauchy identity are established tools. The claimed transported sufficiency and its full closest-priority comparison are provisional and require adversarial reconstruction.

# C. A noise-boundary factorization

## 1. Statement

Let Psi be a finite-dimensional CPTP map and a>0. Suppose L=a(Psi-Id) is primitive with faithful stationary sigma, and diagonalizable with only real eigenvalues 0,-lambda_j, lambda_j>0. Assume the rates are commensurate: there is a time scale n>0 with k_j=n lambda_j distinct positive **even integers**. Such n can be enlarged without changing this condition. No strict conditional Choi noise is assumed.

**Theorem.** The semigroup exp(tL), t>=0, has an exact autonomous self-adjoint dilation H>=0 with a fixed normal product environment state. The construction is a finite channel code with finitely many continuous Cauchy coordinates. It has infinite initial mean energy; no efficient/local/finite-energy realization is asserted.

This is a different sufficient mechanism from Theorem B's open-cone spectral tuning. It uses the **actual** Poisson-channel representation of L and no perturbation off its noise face. A general Hamiltonian term in Theorem A's gauge representation cannot just be discarded. A commuting covariant drift may be lifted as in Theorem B. The theorem here requires exactly L=a(Psi-Id).

## 2. Channel vertices as polynomials of the original channel

Put A=-nL=na(Id-Psi). Write P_0(rho)=sigma Tr rho and P_j for the nonzero spectral projections. For Boolean dimension m>=max k_j define the normalized Krawtchouk polynomial

    b_w(x)=K_w(x)/binom(m,w),
    sum_(w=0)^m K_w(x) z^w=(1-z)^x(1+z)^(m-x).

Here K_w is a real polynomial in x of degree w; generalized binomial coefficients define it away from integer x. At integer k in[0,m], hypergeometric duality gives b_w(k)=s_k(w), the degree-k symmetric sign mean at Hamming weight w. Hence

    b_w(A)=P_0+sum_j s_(k_j)(w)P_j=:Phi_w.                 (1)

This is a finite-dimensional polynomial functional calculus. Diagonalizability is used: matching values at the eigenvalues is enough. It would not suffice for Jordan blocks. Every map(1) preserves trace and Hermiticity; the question is complete positivity.

## 3. Near-endpoint positivity from positive real factors

The monic polynomials p_w(x)=(-1)^w w! K_w(x)/2^w obey

    x p_j=p_(j+1)+(m/2)p_j+[j(m-j+1)/4]p_(j-1).           (2)

This follows by differentiating the displayed generating function and comparing coefficients (or direct substitution). Thus the w roots of K_w are the eigenvalues of the real symmetric w-by-w Jacobi matrix with diagonal m/2 and off-diagonals sqrt[j(m-j+1)]/2, j=1,...,w-1. This determinant recurrence also proves the root statement, without an uninspected root-location theorem.

Each row's sum of off-diagonal absolute values is at most sqrt(w m). Therefore every root x_l satisfies

    x_l>=m/2-sqrt(w m)>=m/4,  1<=w<=m/16.                 (3)

Choose m>=4na. Then these roots are positive and x_l>=na. Because b_w(0)=1,

    b_w(A)=product_(l=1)^w [Id-A/x_l]
          =product_l [(1-na/x_l)Id+(na/x_l)Psi].            (4)

Every factor in(4) is a convex combination of two CPTP maps. Their composition is CPTP. This proves all near-zero weight vertices at once, even when the first-order Choi noise has a kernel. No strictly positive first-order margin was used. Weight0 is Id.

For the opposite endpoint, at **integer** k,

    s_k(m-w)=(-1)^k s_k(w).

All k_j are even; the spectral resolution in(1) therefore gives Phi_(m-w)=Phi_w. The other endpoint and its neighborhood are CP as well. This identity is not extended to arbitrary real x or Jordan derivatives.

## 4. Middle weights from a strictly positive finite-time channel

For every u>0, J_(exp(uL)) is strictly positive, despite degenerate first-order noise. Indeed,

    exp(uL)=exp(-au) sum_(r=0)^infinity (au)^r Psi^r/r!.

If its Choi matrix had a nonzero null vector, positivity and the strictly positive coefficients would make that vector null for J_(Psi^r) for **all** r. It would then be null for J_(exp(vL)) for every v, and for the limit J_P0=sigma tensor I>0, a contradiction. Consequently there is a uniform Choi margin c>0 on u>=u_0 for any fixed u_0>0, by compactness on finite intervals and convergence to the faithful replacement at infinity.

For middle weights m/16<=w<=15m/16, let r=1-2w/m. Then |r|<=7/8, and

    P_0+sum_j r^(k_j)P_j=exp[-n log|r| L]

has time parameter u>=-n log(7/8)>0, with the limit P_0 at r=0. Its Choi margin is at least a fixed c>0 independent of m and w. The recurrence estimate proved in the symmetric-mean lemma below is

    |s_k(w)-r^k|<=3^k(1-r^2)/m,  m>=2k.

Thus the Choi perturbation in(1) has norm at most sum_j 3^(k_j)||J_Pj||/m. For a sufficiently large finite m it is smaller than c, proving all middle vertices CP. Together with(4) and endpoint reflection this covers every vertex. There is no claim that a particular small m meets the analytic bound.

## 5. Finish with one finite Hamiltonian

Use Phi_g=Phi_(weight g) on G=(Z2)^m. A walk with bit-flip rate1/(2n) has degree-k character mean exp(-k t/n). Since k_j/n=lambda_j, averaging(1) gives exactly exp(tL). Encode the finitely many channels by orthogonally flagged Stinespring isometries V_g, with V_0 the identity embedding. Commuting involutions R_i shift those codes by e_i and act identically on their orthogonal complement. Independent Cauchy coordinates x_i of scale1/(2n) give

    H(x)=sum_i[x_i R_i+|x_i|I]>=0.

Its direct-integral multiplication operator is self-adjoint on the maximal domain with a dense bounded-coordinate core. The square root of the product Cauchy density, at bath flag0, is a fixed normal unit vector. Averaged conjugation gives the bit walk and the required channels. The initial mean energy is infinite for every system input, as each nontrivial R_i has zero initial expectation and E|x_i| diverges.

The proof selects one sufficiently large finite m. It does not infer existence from a limit of Hamiltonians or approximations of the target rates.

## 6. Exact boundary fixture and remaining obstruction

Take a=1 and the classical measure-and-prepare channel

    Psi(rho)=sum_(i,j) P_ij rho_jj |i><i|,
    P=[[3/4,1/4,0],[1/4,1/2,1/4],[0,1/4,3/4]].

It has stationary I/3. Population decay rates of Psi-Id are1/4 and3/4, and every coherence decays at rate1. Its missing |0><2| and |2><0| Kraus directions make conditional Choi noise non-strict; Theorem B's hypotheses fail. At n=8 the degrees are(2,6,8). Exact rational principal-minor checks certify every weight vertex for m=16; m=8 fails. The code is not allocated. This example has primitive population transport through an intermediate level, not a mere replacement semigroup. Known stochastic channels and polynomial/group tools are not claimed new.

The mathematical object changed from arbitrary perturbation of spectral rates to a polynomial of the **actual** jump channel. The factorization preserves the noise face at the endpoints, where uniform first-order margins fail. Incommensurate rates, Jordan blocks, general noncommuting Hamiltonian drift and complex modes remain open. Arithmetic restrictions of this finite Boolean representation have not been proved intrinsic physical restrictions. A limit through rational rate vectors would not settle existence, since exact stable-dilatability is not generally closed (Theorem B/Theorem A).

# Symmetric-mean lemma and its complete error estimate

For signs z_i in{+1,-1}, let r=m^-1 sum z_i, v=1-r^2, and s_j=binom(m,j)^-1 sum_(|A|=j) product_(i in A)z_i. Then s_0=1,s_1=r, |s_j|<=1 and

    s_(j+1)=[m r s_j-j s_(j-1)]/(m-j).

This follows by multiplying the elementary symmetric sum by sum z_i and counting terms with/without a repeated index, using z_i^2=1. The binomial expression also shows hypergeometric duality s_k(w)=s_w(k), where w is Hamming weight: count pairs of subsets with an intersection of size l in the two possible orders.

For m>=2s and j<=s, |s_j-r^j|<=3^j v/m. Indeed, put e_j=s_j-r^j. Subtracting the power recurrence gives

    e_(j+1)=[m r e_j-j e_(j-1)-j r^(j-1)v]/(m-j).

If |e_j|<=A_j v/m, this is bounded by [2A_j+A_(j-1)+2j]v/m. With e_0=e_1=0, A_j=3^j works because 2*3^j+3^(j-1)+2j<=3^(j+1) for j>=1. At v=0 the errors vanish exactly. For independent signs of common mean u, expectation s_j=u^j exactly. This proves every symmetric-mean fact used in B and C, including endpoint control.

No finite numerical fixture proves a universal theorem here. The open cases include complex/Jordan spectra, irrational rates on a degenerate noise face, and general noncommuting coherent drift. The noisy-boundary nonclosedness consequence in B is an exact-law distinction, not a robust experimental exclusion.
