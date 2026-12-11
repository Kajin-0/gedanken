# Mean and resolved-moment budgets are different gate classes — R1

2026-12-11 UTC. Proposed explicit countercheck supporting the distinction used by the mean-profile criterion; not a separately graded contribution or priority claim.

Let the reference Hilbert space have one zero-energy ground state and two eigenvectors for every n>=2, at energies a_n=n and b_n=n^8. Coincident energies in different pairs retain their finite multiplicity. The reference has compact resolvent and finite Gibbs trace at all beta>0. On each pair let G be a real rotation of angle theta_n=b_n^-1/2, fixing the ground state. This is one unitary direct sum, preserving the finite-mean-energy domain in both directions.

For Delta=G^dag K G-K, each pair has diagonal entries +u_n,-u_n and off-diagonal magnitude v_n, with

    u_n=(b_n-a_n)sin^2(theta_n)<=1,
    v_n=(b_n-a_n)|sin(theta_n)cos(theta_n)|<=sqrt(b_n).

For any state rho, let l_n,h_n be its populations on the low/high eigenvector of each pair. Positivity bounds the coherence magnitude by sqrt(l_n h_n). Cauchy--Schwarz then gives

    |Tr rho Delta|
       <=1+2 sum_n sqrt(b_n l_n h_n)
       <=1+2 sqrt[(sum_n l_n)(sum_n b_n h_n)]
       <=1+2 sqrt(E)<=3 sqrt(E+1), E=Tr K rho.

The same bound holds for G^-1. Hence G satisfies a uniform mean sqrt-energy budget. The estimate is first applied to finite pair truncations, then extended by the finite-energy domain bound and monotone/Cauchy limits. It is valid for mixed states and coherences across pairs; Delta has no inter-pair matrix elements.

However there is NO finite C with Delta<=C sqrt(K+I) as a quadratic form. If this held, its two-by-two block would be positive after subtraction, so the determinant condition would require

    v_n^2 <= [C sqrt(a_n+1)-u_n][C sqrt(b_n+1)+u_n]
           <= C sqrt(a_n+1)[C sqrt(b_n+1)+1].

But v_n^2~b_n and the right side is asymptotically of order C^2 sqrt(a_n b_n), whose ratio to b_n tends to zero because b_n/a_n=n^7. If the first diagonal factor is negative, positivity already fails. Thus no C works. In particular Jensen's inequality cannot be inverted to identify the two operation models.

The general criterion proves that their exact finite-data chiral-transport capability nevertheless agrees, by a separate necessity/sufficiency argument. For this particular reference the many low levels n make finite-block state counting polynomial, so both models preserve the index. The counterexample shows a strict difference of gate classes, not a counterexample to their task-specific equivalence. No claim about thermodynamic equivalence or every operational task follows.
