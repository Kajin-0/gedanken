# A finite-channel construction for primitive real-spectrum quantum laws

Provisional complete proof D04, 2026-12-10. One exposed author, no independent validation or priority clearance. The purpose is a broad sufficiency theorem for the same parent question, rather than further examples of a previously converged core. Exact one-time channels, a normal product environment and H>=0 are required; no finite initial energy or efficient/local hardware is claimed.

## 1. Precise theorem

Let L generate a finite-dimensional CPTP semigroup with the following properties:

- It is primitive, with a unique faithful stationary state sigma and convergence T_t->P_0, where P_0(rho)=sigma Tr rho.
- It is diagonalizable as a linear operator, with distinct nonzero spectral values -lambda_1,...,-lambda_R, all lambda_j>0 real. Repeated eigenvalues are combined into their spectral projections P_j, so Id=P_0+sum_j P_j and T_t=P_0+sum_j exp(-lambda_j t)P_j.
- Its conditional Choi noise is strictly positive: Q J_L Q>0 on range Q, where Q=I-|I>><<I|/d and Choi matrices are unnormalized, output first.

**Theorem D04.** There exists a separable environment, a fixed normal state eta independent of the input, and a positive self-adjoint autonomous H with reduced channel T_t for every t>=0. The construction uses a finite, possibly enormous, channel alphabet and finitely many independent continuous Cauchy coordinates. The final parameter matching is exact; a limit of Hamiltonians is not used as the dilation.

The real diagonalizable spectrum and strict conditional noise are sufficient hypotheses, not asserted necessary. In particular, this theorem does not cover all generators passing D01, complex dissipative eigenvalues or Jordan blocks. It includes many finite-temperature reversible generators, but no equilibrium state of the full bath is asserted. A commuting covariant Hamiltonian drift can be added as described below.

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

The recurrence-derived bound from D03,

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

For a qutrit let D(rho)=N rho N-1/2{N^2,rho}, N=diag(-1,0,1). D01 excludes an exact normal semibounded dilation of exp(tD). Fix any faithful diagonal sigma and epsilon>0. Then

    L_epsilon=D+epsilon(P_sigma-Id)

has strictly positive conditional Choi noise (the faithful replacement part is positive on every traceless direction), a faithful primitive limit P_sigma, and real diagonalizable spectrum: population modes have decay epsilon, nearest coherences epsilon+1/2, and the outer coherence epsilon+2. The theorem supplies an exact positive-H dilation for **every epsilon>0**, although epsilon=0 is excluded. Thus the set of exact stable-dilatable laws is not closed at this generator. The perturbation obeys ||L_epsilon-D||_diamond<=2epsilon and the compact-time channel distance is <=2epsilon T by Duhamel/contractivity. This illustrates the exact-versus-robust boundary, not a new general approximate-simulation theorem.

The result gives a mechanism for broad positive constructions and a counterattack on an overbroad no-go. It does not establish that faithfulness plus D01 is sufficient for every generator. Complex/Jordan structure and degenerate noise tangent cones are genuine remaining questions, not refutations of this technique or the parent. Krawtchouk/finite-group Fourier theory, Choi positivity, finite Stinespring isometries and the Cauchy identity are established tools. The claimed transported sufficiency and its full closest-priority comparison are provisional and require adversarial reconstruction.
