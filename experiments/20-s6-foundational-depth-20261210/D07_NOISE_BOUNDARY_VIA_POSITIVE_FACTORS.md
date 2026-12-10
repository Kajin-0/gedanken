# A different route through a degenerate noise boundary

2026-12-10, 21:11 UTC. Complete scoped derivation reported by the exposed author; no independent validation or originality clearance. This removes the strict-noise hypothesis in a real commensurate-spectrum class. It does not solve the complex-spectrum or irrational boundary problem.

## 1. Statement

Let Psi be a finite-dimensional CPTP map and a>0. Suppose L=a(Psi-Id) is primitive with faithful stationary sigma, and diagonalizable with only real eigenvalues 0,-lambda_j, lambda_j>0. Assume the rates are commensurate: there is a time scale n>0 with k_j=n lambda_j distinct positive **even integers**. Such n can be enlarged without changing this condition. No strict conditional Choi noise is assumed.

**Theorem.** The semigroup exp(tL), t>=0, has an exact autonomous self-adjoint dilation H>=0 with a fixed normal product environment state. The construction is a finite channel code with finitely many continuous Cauchy coordinates. It has infinite initial mean energy; no efficient/local/finite-energy realization is asserted.

This is a different sufficient mechanism from D04's open-cone spectral tuning. It uses the **actual** Poisson-channel representation of L and no perturbation off its noise face. A general Hamiltonian term in D01's gauge representation cannot just be discarded. A commuting covariant drift may be lifted as in D04. The theorem here requires exactly L=a(Psi-Id).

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

has time parameter u>=-n log(7/8)>0, with the limit P_0 at r=0. Its Choi margin is at least a fixed c>0 independent of m and w. The recurrence estimate proved in D03 is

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

It has stationary I/3. Population decay rates of Psi-Id are1/4 and3/4, and every coherence decays at rate1. Its missing |0><2| and |2><0| Kraus directions make conditional Choi noise non-strict; D04's hypotheses fail. At n=8 the degrees are(2,6,8). Exact rational principal-minor checks certify every weight vertex for m=16; m=8 fails. The code is not allocated. This example has primitive population transport through an intermediate level, not a mere replacement semigroup. Known stochastic channels and polynomial/group tools are not claimed new.

The mathematical object changed from arbitrary perturbation of spectral rates to a polynomial of the **actual** jump channel. The factorization preserves the noise face at the endpoints, where uniform first-order margins fail. Incommensurate rates, Jordan blocks, general noncommuting Hamiltonian drift and complex modes remain open. Arithmetic restrictions of this finite Boolean representation have not been proved intrinsic physical restrictions. A limit through rational rate vectors would not settle existence, since exact stable-dilatability is not generally closed (D04/D01).
