# Spectral growth and energetic stabilization — working revision R1

2026-12-11 UTC. Proposed scoped theorem with full derivation. No independent validation or originality clearance. This develops the parent beyond an ordinary-oscillator example. Natural logarithms; the local positive reference Hamiltonian and the allowed gates are fixed physical/mathematical data, not a change of units.

## 1. A general sufficient thermodynamic premise

For a nonnegative local Hamiltonian h with compact resolvent, write

    Z(beta)=Tr exp(-beta h), rho_beta=exp(-beta h)/Z(beta).

Assume Z(beta)<infinity for every beta>0 and, for some beta0>0,

    C0=sup_(0<beta<=beta0) beta Tr(h rho_beta)<infinity. (17)

The ordinary oscillator collection satisfies this with C0 equal to its number of modes. Condition (17) is more informative than finite Gibbs trace; the binary-tower countermodel violates it. It is not asserted necessary for every possible preservation result.

For 0<t<1/2, integration of -d log Z(u)/du=E_u h gives

    log[Z((1-t)beta)/Z(beta)] <= -C0 log(1-t)

at sufficiently small beta. In particular the Gibbs variable X=beta h has a uniformly bounded exponential moment at t=1/2. Standard scalar Taylor remainder, or differentiation of this bounded moment at an interior point, gives a finite uniform bound on Var_(u beta)(beta h) for u in [1/2,3/2]. A direct bound is E[X^2]<=16 exp-moment at 1/2, after reducing beta0 if needed. Hence the centered logarithmic moment-generating functions have second derivative bounded by a fixed constant on |t|<=1/4. Finite products retain this property by addition.

The argument of Section 3 in THERMAL_FLOW_PROOF_R1.md now applies with different finite constants: if a finite-support unitary V has asymptotically unit relative energy gain, then D(V rho_beta V^dag||rho_beta)->0, and every finite-support physical marginal entropy change tends to zero. Indeed beta E_beta K is bounded by (17); the gain bound gives D<=eta C+beta c_eta. The variational inequality and the uniform centered moment bound control beta Delta E_J by O(sqrt(D)+D), and the marginal Gibbs identity controls Delta S_J. Finite-dimensional zero-energy data factors do not alter these estimates.

Consequently no finite-depth circuit of such gates can implement a nontrivial finite-dimensional GNVW index on data while returning the entire auxiliary algebra. The converse for index one is the usual finite-data circuit. This generalization uses (17), not an unproved rule that an arbitrary finite partition function supplies uniform entropy continuity.

## 2. Regular power-law spectra

Let the channel counting function, including multiplicity, satisfy

    N(E)=Tr 1_[0,E](h) ~ C E^p,    C>0, p>0.        (18)

An elementary Laplace asymptotic gives

    Z(beta) ~ C Gamma(p+1) beta^(-p),
    beta E_beta h -> p, beta^2 Var_beta h -> p,
    S(rho_beta)=p-p log beta+log[C Gamma(p+1)]+o(1). (19)

To justify moments rather than differentiate an uncontrolled asymptotic, write Z as the Stieltjes integral of exp(-beta E) against dN(E), integrate by parts, and rescale E=x/beta. The bound N(E)<=C'(1+E^p) supplies dominated convergence. Apply the same argument to E exp(-beta E) and E^2 exp(-beta E), using integration by parts for their derivatives. These establish the moment statements separately. They also imply (17).

Take right and left channels with such spectra, parameters (p_R,C_R),(p_L,C_L). For their complete counterpropagating shifts, chiral thermal mutual information is the difference of their Gibbs entropies. From (19) and the preceding obstruction, an allowed circuit requires

    p_R=p_L,             C_R=C_L.                  (20)

Conversely, equality implies their rank-ordered eigenvalues have ratio one. Matching eigenvectors by rank gives W with W^dag h_L W<=(1+eta)h_R+c_eta and its reverse for every eta>0. The matched-swap construction implements the counterflow in three spatially disjoint microlayers. Thus (20) is an exact necessary/sufficient criterion within this regular power-law class and the declared energetic gate model. A bounded additive kick is NOT generally promised: that stronger result in the oscillator case uses its explicit lattice-simplex remainder.

This transports the result beyond one particle species. An oscillator of energy spacing omega has p=1,C=1/omega. A quantum particle of mass M in a square Dirichlet box of area A has p=1,C=AM/(2 pi hbar^2). For this example no general-boundary Weyl theorem is needed: the exact energies are a(n_1^2+n_2^2), n_i>=1, a=pi^2 hbar^2/(2MA). Counting lattice squares in a quarter disk of radius R=sqrt(E/a) places the count between pi(R-sqrt(2))^2/4 and pi R^2/4, for R>=sqrt(2). Thus C=pi/(4a), the stated value. A d-dimensional zero-energy data factor multiplies C by d. Choosing AM/(2 pi hbar^2)=d/omega therefore permits an exact counterflow of the qudit-plus-oscillator channel and the particle channel under asymptotically unit energy gain. Unequal coefficients obstruct it. This is not a Gaussian or smooth classical canonical transformation; no physical realization of the rank-matching control is provided. The general spectral geometry is established mathematics, not a novelty claim.

## 3. A contrasting broad spectral class

Now suppose instead that

    log N(E) ~ A E^delta,     A>0, 0<delta<1.        (21)

All Gibbs traces are still finite at positive beta. We construct allowed local circuits erasing every prescribed finite qudit shift; the entire auxiliary algebra returns pointwise. Thus the no-go above cannot be generalized to this spectral class by retaining only normality and finite partition functions.

### A model with the required spectral growth

Fix an integer digit dimension d>=2, and r=1/delta-1>0. On the vacuum incomplete tensor product of internal d-state digits, define

    B_(r,d)=sum_(k>=1) k^r n_k,   n_k=0,...,d-1.

It is a nonnegative self-adjoint diagonal operator on a separable Hilbert space, with finite-dimensional bounded sublevels. Its partition function is

    Z_(r,d)(beta)=product_(k>=1) sum_(a=0)^(d-1) exp(-beta a k^r).

Let f_d(u)=log sum_(a=0)^(d-1) exp(-a u). Riemann sums yield

    log Z_(r,d)(beta) ~ a_(r,d) beta^(-1/r),
    E_beta B_(r,d) ~ [a_(r,d)/r] beta^(-1-1/r),
    Var_beta B_(r,d) ~ [a_(r,d)(r+1)/r^2] beta^(-2-1/r),
    a_(r,d)=integral_0^infinity f_d(x^r) dx>0.      (22)

The differentiated sums are bounded by integrable functions at zero and infinity; deriving them directly avoids differentiating an uncontrolled asymptotic. Gibbs concentration follows because Var/E^2 tends to zero.

These formulas imply the microcanonical asymptotic

    log N_(r,d)(E) ~ b_(r,d) E^(1/(r+1)),
    b_(r,d)=(r+1)[a_(r,d)/r]^(r/(r+1)).             (23)

Here is a direct argument. The upper bound N(E)<=exp(beta E)Z(beta), optimized at beta=[a/(rE)]^(r/(r+1)), gives b. For a lower bound take a fixed epsilon in (0,1), use the Gibbs probability of the window [(1-epsilon)E_beta,(1+epsilon)E_beta], which tends to one by the variance estimate, and count its states. Each has Gibbs probability at most exp[-beta(1-epsilon)E_beta]/Z. Thus log N((1+epsilon)E_beta)>=log Z+beta(1-epsilon)E_beta+o(1). Insert (22), then let epsilon decrease to zero. This recovers the same b. The continuously diverging E_beta supplies all sufficiently large target energies; alternatively its asymptotic monotonicity and inversion give the same bound.

### The chiral circuit has asymptotically unit energy gain

Fold the known chiral half-plane SWAP drive into these internal digits, as in SPECTRAL_GROWTH_COUNTERMODEL_R1.md, replacing qubit swaps by d-state digit swaps. At each physical step an occupied digit moves only a bounded number of internal indices. Since (k+c)^r/k^r tends to one for fixed c, for every eta>0 the energy change of every high-index digit is bounded in magnitude by eta times its initial energy. The finitely many lower-index digits contribute a finite additive constant because each n_k<=d-1. Summing proves (1) for every local block gate and its inverse. The endpoint is the data d-state shift and identity on all internal digits.

Every block swap P is an involution. Put D=P K P-K. It is diagonal, and P D P=-D, so |D| commutes with P. The intermediate energy difference of cos(theta)I+i sin(theta)P is sin^2(theta)D+i sin(theta)cos(theta)[K,P]. Both D and i[K,P] have absolute value |D|. Thus the intermediate form difference is bounded by 2|D|, and it too has arbitrarily small relative energy excess. Bounded local generators proportional to I-P realize the eight microlayers. There is no finite control-description or internal spatial-locality promise.

### Transport to any Hamiltonian obeying (21)

Scale B_(r,d) by a positive constant c so its coefficient b_(r,d)c^(-delta) equals A. Equation (21) and (23) show that the nth ordered energies of h and c B_(r,d) both have asymptotic value (log n/A)^(1/delta). Their ratio tends to one. Rank matching therefore gives a unitary between the two local auxiliary spaces that obeys the energetic inequalities in both directions. Conjugate each local block gate of the model by the tensor product of these local matchings. The gain inequalities compose, the circuit depth/range remain finite, and the data shift/auxiliary identity endpoint is unchanged. The original Hamiltonian h is not replaced by a limit operator.

Hence every specified finite data shift is energetically trivialized on an auxiliary obeying (21), even though each gate and each partial interpolation has asymptotically unit energy gain. The construction is exact on all auxiliary inputs, not an initialized-ancilla assertion.

## 4. General finite-dimensional data QCAs

For completeness, the same construction erases any finite collection of oppositely directed finite-dimensional shifts. Use a finite collection of digit towers (one for each required channel dimension) with the same exponent r. Their logarithmic partition functions add, so their product again has asymptotic (21), with some finite positive coefficient; scale all weights to match A and rank-match to the original h as above. Each tower drive returns its own auxiliary exactly; finite composition preserves the gate condition.

The finite-dimensional GNVW theorem reduces any one-dimensional data QCA, after finite spatial blocking, to a finite-data circuit composed with finitely many such subcell shifts. Finite-data circuit gates have bounded reference energy changes. The blocked auxiliary Hamiltonian also has stretched-exponential counting with the same delta. For L copies its coefficient is A L^(1-delta): the lower bound counts all products with each energy at most E/L; for the upper bound partition each energy into bins of width epsilon E, count products in the finitely many admissible bins, and maximize sum E_j^delta at equal E_j by concavity. The total bin width increases the energy by at most L epsilon E; then let epsilon decrease to zero. The finite number of bins contributes only O(1) to the logarithm. This avoids assuming an unproved Gibbs-variance estimate for general h. Therefore all finite-dimensional data QCAs admit this energetic stabilization in the class (21). This reduction imports the standard GNVW structural theorem; it is not a new finite-dimensional classification.

## 5. What has and has not been classified

Two broad regimes have different answers under the SAME local relative-energy-gain rule. Regular power-law local spectra preserve the finite-dimensional data obstruction; stretched-exponential spectra (21) erase it through an exact construction. Intermediate, irregular, lacunary and logarithmically corrected growth classes are not classified. This is not a theorem that any superpolynomial growth suffices, or a universal sharp boundary at one exponent.

The statement concerns abstract spatially local gates with controlled reference energy. A local field theory may impose internal locality, parity, gauge, smoothness or controller constraints not captured by spectral counting. No chiral QFT anomaly is declared removable under its actual physical operations. The spectral matching may be computationally intricate. The counterpart classification for all bosonic QCAs and generic finite-time Hamiltonian evolution remains open. Closest-primary priority comparisons are incomplete; achieved original significance remains unknown.
