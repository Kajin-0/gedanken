# Exact full-return qubit routing under an explicit intensity-dependent bosonic drive

Revision J, 2026-12-11 UTC. SAME ninth campaign. Earlier packets and reviews preserved. Candidate standalone construction, not independently verified or priority-cleared. The control is a SPECIFIED nonpolynomial number-dependent ideal Hamiltonian. It is not claimed to follow from pure Kerr/Gaussian words, a finite polynomial Hamiltonian, or an established microscopic device. No S6 claim.

## 1. Result and the precise resource

Each site of an infinite one-dimensional chain has ONE data qubit D and TWO oscillator auxiliaries A,B. There is a six-layer, finite-range, piecewise constant Hamiltonian drive whose endpoint is

    right shift of EVERY data qubit tensor IDENTITY on the FULL auxiliary algebra.

No auxiliary state, vacuum, finite occupation cutoff, flag initialization, extra oscillator, environment or reset is used. Each local Hamiltonian is nonnegative, has compact resolvent, is essentially self-adjoint on finite-Fock vectors with domain D(N_A+N_B), changes each oscillator occupation by at most one in a matrix element, and is bounded above and below by fixed multiples of N_A+N_B plus a finite constant. The local propagators preserve finite mean number with a uniform affine bound. They act for fixed finite times; there is no limiting pulse sequence.

The extra exact control resource is the intensity-dependent coefficient

    f(N_A)=sqrt(2N_A+1).                        (J1)

It is a smooth spectral function on N_A>=0, NOT a polynomial in Q_A,P_A. Together with ordinary mode exchange and a qubit transition, it realizes an oscillator ladder on the FULL qubit-oscillator system. Having such an EXACT all-occupation response is a substantive ideal control premise, not microscopic validation. Thus this is a concrete counterexample to a no-go based only on spatial finite range, finite Fock bandwidth, stability, a common number-operator domain and at-most-linear energy growth. It does NOT settle whether pure Kerr plus Gaussian control, or general finite polynomial control, can achieve exact routing.

The elementary channel encoding and the solved beam-splitter/perfect-transfer mechanism are established mathematics. The claimed residual to assess is the explicit stable finite-band Hamiltonian transport with full algebra return and its resource boundary.

## 2. The encoded oscillator is not an extra subsystem

Use |d,n>, d=0,1, n>=0 on D tensor H_A. Define the unitary BETWEEN Hilbert spaces

    W: C² tensor H_A -> H_c, W|d,n>=|2n+d>.      (J2)

Here H_c is merely notation for the target oscillator coordinate, not a third physical mode. Let sigma_+=|1><0|, sigma_-=|0><1| and P_1=|1><1|. On the original physical factors put

    b*=sigma_+ sqrt(2N_A+1)+sqrt(2) sigma_- a_A*,
    b =sigma_- sqrt(2N_A+1)+sqrt(2) sigma_+ a_A. (J3)

All different-factor terms commute where indicated; the order of a_A and functions is not rearranged. On finite-Fock vectors,

    b*|0,n>=sqrt(2n+1)|1,n>,
    b*|1,n>=sqrt(2n+2)|0,n+1>.

These are exactly the usual oscillator raising weights at m=2n+d. Therefore b=W^* a_c W and b*=W^* a_c* W after taking closures, and

    [b,b*]=I on the finite core,
    b*b=2N_A+P_1=:M_c.                         (J4)

In particular the annihilator domain is D((2N_A+P_1)^(1/2)), equivalently the usual mean-number form domain with the two-dimensional factor. There is one encoded oscillator representation on the FULL physical space, not a restriction to its even sector. The data bit is encoded as the least-significant occupation digit and is not fixed.

## 3. A coercive stable Hamiltonian implements the encoded matched swap exactly

Couple this encoded oscillator to the second physical auxiliary a_B. Set

    M=M_c+N_B=2N_A+P_1+N_B,
    J_x=(b* a_B+a_B* b)/2,
    H_enc=2pi M+pi(M/2-J_x).                   (J5)

The overall factors set a gate duration of one in dimensionless time, with hbar=1. Equivalently scale the whole Hamiltonian and inversely scale the duration. This asserts no hardware parameter values.

Under W tensor I_B this is an ordinary two-mode passive beam-splitter Hamiltonian plus a commuting number term. It is useful to prove EVERYTHING directly on its finite invariant shells. The eigenspace M=L has orthonormal basis

    |d=m mod 2, n_A=floor(m/2), n_B=L-m>, 0<=m<=L. (J6)

Its dimension is L+1. J_x is precisely the spin-L/2 matrix, with off-diagonal coefficient sqrt((m+1)(L-m))/2. The spectrum of M/2-J_x is 0,1,...,L. Thus on every shell

    2pi L I <= H_enc|_L <=3pi L I.             (J7)

The direct sum of these Hermitian finite matrices is self-adjoint with domain

    {psi: sum_L ||H_enc|_L psi_L||²<infinity}
      =D(M)=D(N_A+N_B),                        (J8)

where equality uses (J7) and N_A+N_B<=M<=2(N_A+N_B)+1. Finite-Fock vectors are a graph core. The resolvent is compact because shell multiplicities are finite and eigenvalues go to infinity with L. This removes the infinitely degenerate zero-energy issue of using only M/2-J_x. Each local Gibbs partition sum is finite for all positive inverse temperatures. These are stability/domain statements about the IDEAL local Hamiltonian, not a thermodynamic claim about the whole driven lattice.

The spin-pi rotation has the EXACT phase

    exp(i pi J_x)|m,L-m>=i^L|L-m,m>.

The factor exp(-i pi M/2) cancels i^L and exp(-i2pi M)=I because M has integer spectrum. Therefore, at time one,

    exp(-iH_enc)=P_W,
    P_W|d,n_A,n_B>
       =|n_B mod 2, floor(n_B/2), 2n_A+d>.     (J9)

This is a self-adjoint involutive unitary. There is NO occupation-dependent residual phase. Equivalently it is the matched swap (W* tensor W) between R=D tensor H_A and L=H_B. The derivation is exact on each finite shell; direct sum and unitarity extend it to every state and every bounded observable.

The displayed physical expansion contains only the following off-diagonal couplings and their adjoints:

    sigma_+ sqrt(2N_A+1) a_B,
    sqrt(2) sigma_- a_A* a_B.                  (J10)

Each changes both oscillator occupations by at most one and the qubit by one transition. The first is intensity dependent; the second is qubit-assisted ordinary mode exchange. Neither hides a long-range occupation-space edge n->2n. The long-distance occupation transfer arises from the EXACT finite-chain beam-splitter dynamics inside shells (J6), as in the solved Krawtchouk/perfect-transfer chain. Its hopping strengths grow linearly with shell energy, so bounded-Hamiltonian propagation/index theorems do not apply.

## 4. Mean energy, time and spatial locality

M is exactly conserved at ALL times of this local pulse. Hence, in quadratic-form sense for every state of finite mean physical oscillator number,

    <N_A+N_B>_t <= <M>_0 <=2<N_A+N_B>_0+1.     (J11)

The same bound holds backwards and for entanglement with arbitrary external reference systems. The common-domain and core statements are already exact direct-sum results; no formal commutator or unproved differential inequality is needed. For disjoint gates the bound adds; a fixed finite number of layers retains a finite affine bound in each finite causal cone.

Switch the finitely many gate layers at fixed times. Each term acts on at most adjacent physical sites, with fixed degree of overlap and the same formula independent of position. Each layer is a product of disjoint local gates, so its action on a local bounded observable uses only a finite product. This defines an automorphism of the full local algebra without postulating a global self-adjoint sum in an unspecified infinite-volume representation. It is an exact finite-range circuit/drive. We make no generic Lieb–Robinson claim for arbitrary unbounded intersite interactions.

The gates may require active switching/work relative to a chosen physical bare energy, especially the ordinary counterflow swaps below. The construction does not assume energy is free or declare a nonlinear effective coefficient exact in an actual device. Its proved resource statement is finite duration, finite spatial range, finite occupation bandwidth, stable ideal generators and finite affine number amplification.

## 5. Spatial cancellation and pointwise return of EVERY auxiliary operator

At site j write R_j=D_j tensor H_(A_j), L_j=H_(B_j), and use the same W at every site.

1. Apply P_W within every site, exchanging encoded R_j and L_j.
2. Apply P_W between R_(j+1) and L_j for every bond. Color even and odd bonds into two disjoint-site layers if desired. As tensor-factor gates, this matching is disjoint: every R and every L is used once.

Tracking arbitrary Hilbert-space inputs x_j in R_j and y_j in L_j gives, after these two matchings,

    R_j carries x_(j-1), L_j carries y_(j+1).    (J12)

Indeed after the first matching R_j=W*y_j,L_j=W x_j; the second gives R_(j+1)=W*W x_j and L_j=WW*y_(j+1). This is an OPERATOR identity of the wires: W*W=I_R and WW*=I_L, with no restriction on x,y. Both D and A move one site right and B moves one site left.

3. Apply ordinary oscillator swaps A_j<->B_j within every site.
4. Apply ordinary swaps A_j<->B_(j+1) on every bond, again in two colors.

These ordinary matchings move A one site LEFT and B one site RIGHT. They cancel the two auxiliary flows in (J12) while leaving D's right shift. The ordinary swap itself is generated in time one by the analogue of (J5) with b replaced by a_A and M=N_A+N_B, with the same positive coercive number term. It needs no prepared oscillator state.

Thus six disjoint-site layers suffice, all with the stated stable finite-band generators. For every bounded data operator X_j and bounded local auxiliary operator Y, the endpoint (with a consistent Heisenberg/Schoedinger shift convention) is the data right-shift automorphism on X_j and exactly Y on auxiliaries. The wire identity proves the endpoint on arbitrary joint local operators, hence on entangled states, not just on products or a diagonal occupation basis. It restores auxiliary matrix units and Weyl operators, so it restores the FULL auxiliary algebra, not one state or a few moments.

The finite-data shift has nontrivial GNVW index (qubit dimension two, up to the reciprocal convention). There is no contradiction with the finite-dimensional theorem: the local Hilbert factors and the local generator norms here are infinite. There is no need to appeal to a norm limit, functional calculus extraction or E's K-theoretic existence theorem to build these gates.

## 6. Why this is a distinct and limited answer to the parent

The binary channel matching (J2) is the familiar abstract Hilbert-hotel mechanism. That mechanism alone was already present in earlier work and is NOT a discovery. The stronger concrete statement here is its realization by the finite-band, energy-linear, coercive, explicit square-root intensity-dependent Hamiltonian (J5), including exact phases, domains and a full-return spatial circuit. The representation change supplies its physical implementation formula instead of assuming an arbitrary bounded operator with a hidden infinite-energy action.

The precise hidden resource is not an unreturned auxiliary channel; both physical oscillator algebras return pointwise. It is occupation-dependent nonlinear control that changes which finite data factor is part of the canonical oscillator ladder. The creation matrix at high occupation has the schematic angular form sigma_+ +exp(i phi)sigma_-, whose eigenbranches exchange after one 2pi turn. A scalar globally labeled Gaussian canonical branch is not an adequate description of it. This last observation is explanatory; the proof relies on the exact ladder weights and shell Hamiltonian, not on a claimed general classification by monodromy.

The exact function sqrt(2N+1) is not supplied by the allowed Gaussian plus pure Kerr word algebra, nor by a demonstrated finite polynomial sequence. Polynomial approximations on a finite occupation interval cannot establish equality on the full auxiliary algebra. A microscopic derivation valid at all occupations, a bounded-control-amplitude implementation, robustness uniform in all occupation, or a finite polynomial replacement would be ADDITIONAL results, not consequences of (J9). Generalized Bose operators and intensity-dependent Jaynes–Cummings models are well-established; closest-source reduction and the originality of this particular transport must still be assessed.

Thus J provides an exact positive construction under a transparent stable nonlinear-control premise, while the owner's narrower irrational-Kerr/simultaneous-polynomial question remains open. Its achieved significance is not inherited from that parent. No S6, independent review, experimental realization or microscopic validation is asserted.


## 7. A precise obstruction to replacing this ladder by a polynomial

This is a limitation of the PRESENT radix mechanism, not a no-go for every polynomial router. Let d>=2, R=diag(0,1,...,d-1) on a d-level data factor, and suppose a d-by-d matrix b of FINITE polynomials in a,a* satisfied

    b*b=d N+R.                                  (J13)

No such polynomial b exists, even without requiring [b,b*]=I.

Proof. In the Weyl-ordered polynomial filtration, the leading symbol of b*b is the positive matrix b_k(x,p)*b_k(x,p). It cannot cancel on real phase space unless b_k is zero. Because the right side has degree two, b must have degree at most one. Write b=Aa+B a*+C, with constant d-by-d matrices. Comparing a*², N, constants and a* coefficients in (J13) gives

    A*B=0, A*A+B*B=d I,
    B*B+C*C=R, A*C+C*B=0.

But B*B<=R<d I, so A*A=d I-B*B>=I and A is invertible. A*B=0 then forces B=0; the linear coefficient gives C=0. The constant equation would give R=0, a contradiction. All identities are on the finite-Fock core, where the Weyl polynomial representation is faithful. This proves the scoped obstruction.

Conversely the known radix identification W_d|s,n>=|dn+s> gives the explicit nonpolynomial ladder

    b_d* = sum_(s=0)^(d-2) |s+1><s| sqrt(dN+s+1)
                        +sqrt(d)|0><d-1|a*,
    b_d* b_d=dN+R.

The same shell Hamiltonian and six-layer counterflow work for a d-level shift, with the mean-number bound d E+d-1. These are the same construction and proof, not an independent discovery count.

The square-root occupation dependence is therefore load-bearing for this EXACT evenly interleaved radix ladder. A finite polynomial approximation cannot preserve its exact number relation on all occupations. This does not exclude another encoding, a polynomial Hamiltonian acting through a different mechanism, a nonelliptic/other-boundary route, or a physically derived larger system. It tells precisely what the solved oscillator-swap analogue requires and what remains missing in transporting it to the polynomial-only parent.


## 8. An explicit hostile witness for any slice-compatible trace

The trace failure in this model can be located without an abstract spatial-cut theorem. Let V_d:H->H, V_d|n>=|2n+d>, d=0,1. These satisfy

    V_d* V_e=delta_(de) I,
    V_0 V_0*+V_1 V_1*=I.

The data matrix entry of the actual matched swap is exactly

    (P_W)_(d',d)=(V_(d')* tensor V_d) SWAP_(A,B).

Multiply by the available ordinary oscillator SWAP. The first-oscillator matrix element <0|V_0*|0>=1 then yields V_d as a right-oscillator slice of this actual two-mode control entry. Thus any unital scalar auxiliary algebra containing the necessary data entries, ordinary swaps and their finite-mode slices contains BOTH V_0,V_1. A normalized trace would give

    1=tau(V_0 V_0*)+tau(V_1 V_1*)=tau(I)+tau(I)=2,

an impossibility. These are the standard Cuntz isometries, not a newly named invariant. The new obligation discharged is their exact extraction from the displayed finite-band control, rather than assuming they were physical primitives. A trace on an unsliced smaller gate algebra would not answer the owner's question. The number-space dilation resource is explicit, with no extra output channel or prepared-state return.


## 9. Exact calibration versus energy-constrained stability

There is a concrete uniform-topology fragility, not an omitted positive robustness claim. Suppose the beam-splitter coefficient in (J5) is multiplied by 1+epsilon while its commuting M terms retain their ideal values. For small epsilon the generator remains self-adjoint on D(M), stable and of the same finite bandwidth. Its time-one gate differs from P_W by the commuting factor exp(i pi epsilon J_x). Along epsilon=1/k, k=1,2,..., choose any shell with a J_x eigenvalue k. That factor is -1 on the corresponding state, so the gate OPERATOR-NORM error is exactly 2 for every k, despite epsilon->0.

For a normalized state (possibly purified with a reference) of finite mean M, the same error satisfies

    ||(U_epsilon-P_W)psi||²
       <=2pi|epsilon|<|J_x|> <=pi|epsilon|<M>.

Here 2-2cos x<=2|x| and |J_x|<=M/2 on each shell. The induced trace distance is at most 2sqrt(pi|epsilon|<M>). Thus energy-constrained stability and uniform all-state operator norm are sharply different. This is the familiar unbounded beam-splitter generator effect, transported to the actual router, not an invented novelty claim. Exact full auxiliary return in J is an exact ideal-model theorem; neither a prepared-state criterion nor a finite-energy numerical fidelity can replace it.
