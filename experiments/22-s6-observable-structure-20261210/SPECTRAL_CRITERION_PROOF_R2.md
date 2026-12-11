# Energy-constrained stabilization of one-dimensional data transport
## Standalone proof packet — Revision B

All results below are proposed mathematical claims for adversarial review. No independent validation or priority certification is asserted. Natural logarithms are used. The finite-dimensional GNVW theorem, spatiality of normal type-I factor isomorphisms and eigenvalue min--max are established imports. The physical operations permitted here are deliberately explicit and broad; they do not include a promise of efficient control, internal locality, Gaussianity or laboratory implementation.

## 1. Model and main claim

In a bosonic (ungraded) system, at every site j in Z place a d-dimensional data space, d>=2, and one auxiliary Hilbert space H. Let h>=0 on H be an infinite-dimensional compact-resolvent Hamiltonian with zero ground energy and finite ground multiplicity. Multiplicities are included in ordered eigenvalues. On a finite interval X set

    K_X=sum_(j in X) h_j,

with zero reference energy on finite data. Replacing the data reference by any bounded onsite Hamiltonian gives the same local gate class, by absorbing bounded differences into the constants below.

A local unitary G and its inverse are admissible if for every eta>0 there are finite c_eta,c'_eta such that, as quadratic forms,

    G^dag K_X G<=(1+eta)K_X+c_eta I,
    G K_X G^dag<=(1+eta)K_X+c'_eta I.              (1)

The support X is finite. A circuit has finite spatial depth and uniformly bounded finite interval supports; finite blocking of sites is allowed. No initialized-only auxiliary return is accepted: the target endpoint is alpha tensor Id on the FULL auxiliary observable algebra, for a finite-dimensional data QCA alpha. Local finite-interval observable algebras are the full B(H_X), with spatial von Neumann tensor products on finite intervals. The circuit is an automorphism of the norm-closed local net; no infinite-volume vacuum unitary or infinite-temperature trace is assumed.

Let h^[k]=sum_(a=1)^k h_a on H^tensor k, and let lambda_n^[k] be its ordered energies, n=1,2,... . They tend to infinity. Define the following standard slow-variation condition, for a specified finite k:

    lambda_floor(a n)^[k] / lambda_n^[k] ->1
    as n->infinity, for every fixed a>0.            (2)

Only sufficiently large n are used, so zero ground energies cause no division issue. This is slow variation of energy with Hilbert-space rank, not slow variation of the counting function with energy.

**Theorem A.** Under the declared operations, precisely one of the following occurs.

* If (2) holds for some finite k>=1, EVERY finite-dimensional data QCA alpha can be implemented by an admissible finite-depth circuit while the entire original auxiliary algebra returns pointwise.
* If (2) fails for every finite k, exactly the data QCAs with GNVW index one can be so implemented.

No extra auxiliary Hilbert space per original site is required for the first statement. Spatial blocking supplies two finite groups of the already present auxiliaries. For a single chosen data shift on blocks, the nontrivial routing construction uses six disjoint spatial microlayers, followed or preceded by the requisite finite-data circuit corrections. The spatial range and blocking size can depend on alpha and k. This is not a classification of all infinite-dimensional QCAs or a fixed-geometry approximation theorem.

The theorem does not require Gibbs traces. A useful stricter operation class has a different answer:

**Theorem B.** Suppose Tr exp(-beta h)<infinity for every beta>0. If each local gate has bounded absolute additive energy difference G^dag K_X G-K_X, then only index-one finite-data QCAs can be implemented with full auxiliary return, regardless of whether (2) holds. Each gate may have its own finite bound; no uniform bound over a sequence of different circuits is inferred.

Thus finite Gibbs traces alone do not fix the answer in the larger class (1). Nor does the abstract separable Hilbert-space dimension. Spectral state counting and the admitted energy transformations are both part of the operational specification.

## 2. Two elementary energetic facts

Finite tensoring with identities and finite words preserve (1). For example, if G,H obey it, then

    (GH)^dag K(GH)<=(1+delta)^2 K+(1+delta)c_H+c_G.

Choose delta so that (1+delta)^2<=1+eta. Apply the same reasoning to inverses and iterate. All supports can be embedded in a common finite interval because K is additive and nonnegative. Bounded absolute additive differences also close under finite words, with the sum of their norm bounds, including repeated/inverse factors.

For two positive compact-resolvent Hamiltonians A,B and a unitary W between their spaces, two-sided inequalities of the form (1) imply that their ordered energies a_n,b_n satisfy a_n/b_n->1 whenever they diverge. Indeed min--max gives b_n<=(1+eta)a_n+c_eta and the reverse inequality. Conversely, if a_n/b_n->1, matching ordered eigenbases gives such a W: each scalar inequality holds outside a finite set of ranks, and the exceptional finite set is covered by c_eta. This is a spectral matching statement in the declared unrestricted control class, not a claim about canonical/smooth/efficient transformations.

## 3. Exact cut factorization forces energy-controlled absorption

We first treat a canonical data QCA with a p-dimensional subcell shifting right and a q-dimensional subcell shifting left. All other data and all auxiliaries are fixed. p,q are positive integers, possibly one. Their ratio is the multiplicative GNVW index in this orientation.

At a fixed spatial cut any finite-depth circuit can be factored

    U=(U_L tensor U_R)V,                           (3)

where U_L,U_R are half-chain circuits and V is a finite word of original gates and inverses supported in a finite causal interval I. Move the half-chain factors of each layer to the left in time order; conjugates of crossing gates involve only the finite preceding causal cone. This proves (3) and ensures V obeys the same energetic gate class. It is an identity of local automorphisms, without a global infinite tensor-product unitary assumption.

On I write the physical left/right Hilbert spaces as

    H_L=C^p tensor A,       H_R=C^q tensor B,

where A,B contain all other finite data factors and auxiliary sites in their respective parts of I. The reference energies on the two sides are I_p tensor K_A and I_q tensor K_B. Half circuits preserve each full half-chain algebra. The canonical endpoint moves the p crossing subcell into the right half and removes the q crossing subcell from it. Intersecting the resulting algebra equality with B(H_I), where V is supported, gives

    V^dag [ I_(C^p A) tensor B(C^q B) ] V
       = B(C^p) tensor I_A tensor I_(C^q) tensor B(B). (4)

After regrouping the source as (C^q tensor A) tensor (C^p tensor B), the right side is the complete second type-I factor. The equality is normal on the finite-interval von Neumann algebras. A normal isomorphism of full type-I factors is implemented by a Hilbert-space unitary, so (4) implies

    V=W_L tensor W_R, up to tensor regrouping,
    W_L:C^q tensor A -> C^p tensor A,
    W_R:C^p tensor B -> C^q tensor B.               (5)

More explicitly, implement the right-factor isomorphism by W_R and compose V with its inverse there. The remaining unitary commutes with every right-factor operator and therefore is W_L tensor I. Both W's are onto isometries. If finite dimensions prevent their existence, the proposed circuit already fails.

The energetic inequalities descend to each factor. Fix a normalized finite-energy vector in the other input factor and apply V's inequality to product vectors. Positivity of the two output reference energies shows that W_R maps the source form domain into the target form domain and gives

    W_R^dag(I_q tensor K_B)W_R
       <=(1+eta)(I_p tensor K_B)+b_eta I.          (6)

Use V^-1 and a finite-energy vector in the opposite output factor for the reverse inequality. The constants are finite, although they need not be uniform in eta. The same applies to W_L. This argument accounts for domains; it does not subtract undefined unbounded forms.

## 4. Necessity of the block spectral criterion

Let E_n be the ordered energies of K_B. Equation (6), its reverse and min--max imply

    E_ceil(n/q)<=(1+eta)E_ceil(n/p)+b_eta,
    E_ceil(n/p)<=(1+eta)E_ceil(n/q)+b'_eta.          (7)

If p!=q, choose n to be a multiple of the larger finite dimension where appropriate and divide by the diverging source energy. Let eta decrease to zero. Monotonicity then implies

    E_floor(c n)/E_n ->1,    c=max(p/q,q/p)>1.      (8)

For an explicit rounding argument, if p>q take the first inequality of (7) at rank p m; if p<q take the second at rank q m. This directly gives E_ceil(c m)/E_m->1. Iterating the ceiling map l times gives a rank at least c^l m, with energy ratio tending to one. Any fixed factor a>1 is bounded by such a c^l, so monotonicity proves its ratio tends to one. For a<1 invert this argument at floor(a n), using a slightly larger fixed factor to absorb roundings. In particular E_(n+1)/E_n->1; there is no assumed continuity of the rank sequence.

K_B is a finite sum of the original auxiliary h's, with only a finite zero-energy data degeneracy g. Thus E_n=lambda_ceil(n/g)^[k] for some finite k, after padding I if needed. A fixed finite repetition of a monotone sequence is slowly varying if and only if the sequence itself is. Equation (8) therefore forces (2) for that k.

For a general finite-dimensional data QCA alpha with nontrivial index p/q, invoke the established GNVW theorem: after sufficiently large finite blocking there is a canonical p/q subcell shift on the SAME blocked finite-data algebra with the same index, and their quotient is a finite-data circuit. The prime factors of p,q divide the uniform onsite data dimension; large blocking makes both subcell factors available. Composing by that zero-reference-energy data circuit reduces any proposed implementation of alpha to the canonical case above. No infinite-dimensional classification is imported in this reduction. This proves necessity in Theorem A. If the index is one, the finite-data GNVW circuit itself is already admissible.

## 5. Two-channel routing converts local absorption into an exact construction

Suppose (2) holds for a finite k. Put B=H^tensor k and b=h^[k]. For any finite integer r>=2, the ordered energies of C^r tensor B are lambda_ceil(n/r)^[k], whereas those of B are lambda_n^[k]. Condition (2) makes their ratio tend to one. Matching eigenbases gives a unitary

    W:C^r tensor B -> B                            (9)

satisfying (6) and its reverse for every eta>0. This is energetic absorption of one finite data factor. Alone it does not route the data while restoring the auxiliary, so the following cancellation is essential.

Block enough original sites to provide two disjoint groups B1,B2 of k auxiliaries each and an r-dimensional data subcell D. Other data/auxiliaries in the block are spectators. Both groups have reference energy b. Regard

    R=D tensor B1,        L=B2

as two complete channels. For vectors x in R,y in L define the matched swap

    P_W(x tensor y)=W^dag y tensor W x.            (10)

It is an involutive unitary on the fixed R tensor L Hilbert space. It has asymptotically unit relative energy gain: W and W^-1 satisfy the energetic inequalities, so the sum of the two channel energies does as well. This applies onsite and between neighboring blocks.

Apply matched swaps onsite at every block, then apply them between L_j and R_(j+1). The cross swaps commute because they use disjoint subcells; split even and odd block bonds into two disjoint physical layers. Track the complete channel vectors: after the onsite step R_j'=W^dag L_j and L_j'=W R_j. After the cross step,

    R_(j+1)''=W^dag L_j'=R_j,
    L_j''=W R_(j+1)'=L_(j+1).

Thus the three-microlayer endpoint is the right shift of D AND B1, together with the left shift of B2. The W's cancel exactly; there is no initialized-state approximation or residual basis twist.

Next implement the left shift of B1 and right shift of B2 by the same ordinary two-channel SWAP construction with identical channel spaces. Each such swap exactly preserves b_1+b_2. It takes three disjoint microlayers. Composing cancels BOTH auxiliary shifts and leaves precisely

    right shift of D tensor Id_(B1,B2).            (11)

This is an equality of all operator algebras and hence holds on arbitrary entangled auxiliary inputs. The cancellation works even if b is a nonlinear/irregular function of rank; it never estimates pairwise energy from the largest internal digit.

There is no new auxiliary per original site: a spatial block with at least 2k sites already contains the two groups. For the original one-site data shift, no structural theorem is needed to undo blocking: on each block cyclically rotate its data slots so the last becomes first, then shift that first slot right by one block. The other slots then come from their predecessor in the same block and the first comes from the previous block's last slot, exactly the original one-site shift. For any prescribed canonical p/q shift use a large enough block to expose p- and q-dimensional data subcells. Implement their right/left shifts in sequence, reusing the same B1,B2 because each operation returns them exactly. Compose the finite-data GNVW circuit correction. All depths and spatial ranges are finite, which proves sufficiency and the “every alpha” conclusion in Theorem A.

For completeness these matched-swap gates also admit bounded local generators with the property (1) at EVERY intermediate time. Choose W as a rank-eigenbasis permutation. In the product energy basis P_W is an involutive permutation. Put Delta=P_W K P_W-K. It is diagonal, P_W Delta P_W=-Delta, and |Delta| commutes with P_W. Spectral-ratio matching gives |Delta|<=eta K+c_eta for every eta>0. For Q(theta)=cos(theta)I+i sin(theta)P_W,

    Q^dag K Q-K=sin^2(theta)Delta
                     +i sin(theta)cos(theta)[K,P_W].

Both Delta and i[K,P_W] have absolute value |Delta|. Therefore the form difference is bounded in magnitude by 2|Delta|, and (1) follows after rescaling eta. A generator proportional to I-P_W is bounded. No bound on its energy commutator, controller bandwidth or finite control description follows.

## 6. Bounded-kick obstruction for every finite-Gibbs spectrum

Assume the stricter hypothesis of Theorem B. The cut residual V in (3) has a finite bound

    ||V^dag K_I V-K_I||<=B0.                       (12)

Use its exact tensor factorization (5). The total energy difference is X tensor I+I tensor Y, where

    X=W_L^dag(I_p tensor K_A)W_L-I_q tensor K_A,
    Y=W_R^dag(I_q tensor K_B)W_R-I_p tensor K_B.

Product-vector tests first prove both forms bounded: fix one finite-energy normalized vector and vary the other. Domain mappings follow as in Section3, and the inverse provides the reverse domains. Each compared positive Hamiltonian has ground energy zero. Testing on a source ground vector and the inverse image of a target ground vector gives inf X<=0<=sup X and inf Y<=0<=sup Y. Since spectra of a tensor sum add at their extremes, (12) implies ||X||,||Y||<=B0.

Min--max for the bounded perturbation Y bounds corresponding ordered source/target energies within B0. Their Gibbs traces are p Z_B(beta) and q Z_B(beta), respectively. Every finite tensor product retains the assumed finite positive-temperature Gibbs traces. Consequently

    exp(-beta B0) p Z_B(beta)
       <=q Z_B(beta)<=exp(beta B0) p Z_B(beta),
    |log(p/q)|<=beta B0 for every beta>0.           (13)

Let beta decrease to zero: p=q. Index-one finite-data circuits give the converse. This proves Theorem B. The argument uses eigenvalue comparison, not the false assertion that the matrix exponential is operator monotone. If Gibbs traces exist only for beta>beta_c>0, (13) gives only the necessary bound B0>=|log(p/q)|/beta_c. Sufficiency at that threshold is not asserted.

## 7. Explicit regimes, failure cases and consequences

**Ordinary oscillators preserve the data index in class (1).** For any finite number s of ordinary positive-frequency oscillators, counting the nonnegative lattice points in an energy simplex gives N(E) asymptotic to C E^s. Every finite block again has a positive power-law count. Its ordered energies grow as a positive power of rank, violating (2). Theorem A therefore preserves precisely the index-one restriction. It imposes no exact energy conservation. It does exclude fixed nonzero squeezing; finite-energy preservation with a fixed gain greater than one is a different gate class.

**An intermediate, non-power-law example erases it.** On ell^2(N_0), take the explicit ordered energies

    e_n=exp(sqrt(log(n+1)))-1, n=0,1,2,... .        (14)

They have finite Gibbs trace for EVERY beta>0: e_n/log(n+1) tends to infinity, so the summand is eventually bounded by (n+1)^-2. Yet e_floor(a n)/e_n->1 for every a>0. Thus k=1 works and the two-group construction realizes every finite-data index using only the existing auxiliaries in spatial blocks. The exact counting function is floor(exp(log(E+1)^2)); it is neither polynomial nor of the form log N(E)~A E^delta for 0<delta<1. This case is not supplied merely by a stretched-exponential counting theorem.

For this spectrum absorption can be written directly as W|a,n>=|r n+a>, a=0,...,r-1. Its excess energy is o(e_n), but unbounded along n. Hence the matched gates obey (1) and have bounded generators, while Theorem B forbids replacing them by bounded-kick gates with the same full-algebra endpoint. This displays the operational distinction explicitly; “finite mean energy” or “bounded generator norm” alone does not identify the needed resource class.

**Stretched-exponential spectra also erase it.** If log N(E)~A E^delta, 0<delta<1, inversion gives lambda_n~(log n/A)^(1/delta), so k=1 already satisfies (2). The construction above obtains the endpoint without requiring an additive internal digit-tower model or a semiclassical control description. Compact resolvent and the stated count, not an uncontrolled differentiation of a spectral asymptotic, justify this inversion.

**Finite ordinary dimensions remain protected.** If H is finite dimensional, (2) is not applicable and the ordinary finite-dimensional GNVW theorem forbids a nontrivial index after any finite ancillary stabilization. Infinite-dimensionality itself is therefore necessary but not sufficient in the present energy-constrained problem.

**What the criterion retains and loses.** The energy reference is physical input, not a units convention. Positive rescaling of all energies, bounded reference perturbations and fixed finite zero-energy degeneracies preserve (2). The criterion examines finite additive tensor powers because composition is part of the operation class. It does not declare two Hamiltonians equivalent for thermodynamics, optical response, internal locality or every operational task. Its task is exact finite-data directional transport with full auxiliary return under the explicitly stated local gates.

**Open physical and mathematical boundaries.** Deciding slow variation of an arbitrary finite tensor convolution can remain difficult; the theorem is a spectral criterion, not a universal algorithm for arbitrary encoded spectra. No claim that every superpolynomial counting function satisfies it is made. The theorem does not classify arbitrary bosonic QCAs, noisy channels, finite-error resource optima or all finite-time unbounded Hamiltonian drives. Internal spatial locality, parity/gauge constraints, Gaussian/canonical restrictions and finite hardware complexity can forbid the rank-matching controls. No quantum-field anomaly is claimed removed in its actual physical category.

## 8. Closest established inputs and review targets

* Gross, Nesme, Vogts and Werner, *Index theory of one dimensional quantum walks and cellular automata*, arXiv:0910.3675v2, https://arxiv.org/abs/0910.3675v2 . The finite-dimensional index, index-one circuit theorem and shift/circuit structural reduction are imports. They are also stated explicitly in Theorem4.4 of Ranard, Walter and Witteveen, arXiv:2012.00741v2, https://arxiv.org/html/2012.00741v2 . Neither provides the reference-energy spectral condition (2) as an assumption in its finite-dimensional theorem.
* Jones, Sopenko and Thorngren, *Quantum cellular automata and invertible phases of matter*, arXiv:2608.26456v1, https://arxiv.org/html/2608.26456v1 , Proposition4.17 and Remark4.18. Unrestricted infinite-dimensional stabilized trivialization is direct prior art. Its isomorphism H to H tensor H has no fixed reference-energy control. The unrestricted triviality, absorption idea and SWAP-circuit lineage are not claimed as discoveries here. The candidate distinction is necessity and sufficiency under (1) for a FIXED h, including the blocking/catalytic construction and the contrasting bounded-kick theorem.
* Van Luijk, *Energy-limited quantum dynamics*, arXiv:2405.10259v2, https://arxiv.org/html/2405.10259v2 . Operator-inequality/graph-norm energy constraints and their composition belong to established energy-limited dynamics. Equation (1) is a restriction within that framework. Slow variation and spectral min--max are standard mathematics, not renamed new concepts.

Priority clearance remains incomplete. A referee should try to falsify specifically: the exact half-algebra equality (4) and spatial factorization (5); the form-domain descent to (6); extraction of block slow variation from a nontrivial rational index; the six-layer routing and full auxiliary cancellation; the use of blocking to supply two groups without adding auxiliaries; and the independent-factor bounded-kick/trace argument in (13). Numerical finite-rank checks cannot validate these infinite-dimensional implications. No previous review verdict, project history or repository access is needed to check this packet.


## Appendix: the finite tensor-power condition cannot be replaced by a one-site condition

Here is an explicit reference h for which (2) fails at k=1 but holds at k=2, while all positive-temperature Gibbs traces are finite. Let the allowed energies be the nonnegative integers in

    S={0} union union_(j>=0) [4^j,2*4^j].

The interval notation includes integer energies only. Ground degeneracy is one. At each positive allowed energy e set

    L_e=floor(log_2 e)+1,    g_e=2^floor(e/L_e),

and let h=e I on a g_e-dimensional summand. With A=(log 2)^2,

    log g_e=A e/log e [1+O(1/log e)]+O(1).          (15)

All Gibbs traces are finite since log g_e=o(e). Compact resolvent follows because each bounded energy interval contains only finitely many finite-dimensional summands.

For n_j=N_h(2*4^j), lambda_(n_j)=2*4^j while lambda_(n_j+1)=4*4^j. Thus lambda_(2 n_j)/lambda_(n_j)>=2. One-copy slow variation fails and direct local absorption C^2 tensor H to H is not admissible under (1).

For two copies we claim

    log N_2(E)~A E/log E.                          (16)

If floor(E) is in an allowed band, the multiplicity g_floor(E) with the second copy in its ground state supplies this lower bound. If E lies in a gap [2a,4a], a=4^j, choose integers e1,e2 in [a,2a] with e1+e2=floor(E). Both are fixed positive fractions of E. Equation (15) uniformly gives log(g_e1 g_e2)~A E/log E. This proves a lower bound for every sufficiently large E.

For an upper bound at most (floor(E)+1)^2 energy pairs are counted. Separate each pair energy into e_i<E/log^2 E or e_i>=E/log^2 E. Small terms contribute at most O(E/log^2 E)=o(E/log E) to log multiplicity. For large terms, log e_i>=log E-2 log log E, so (15) and e1+e2<=E bound their sum by [A+o(1)]E/log E. The logarithm of the number of pairs is O(log E), negligible. This proves (16).

Writing t=log n, inversion gives lambda_n^[2]~(t/A)log t. This is slowly varying in n and verifies (2) for k=2. Theorem A therefore implements the data shift on the original lattice using finite spatial blocks, although the one-site absorption criterion would forbid it. Theorem B still excludes bounded-kick implementations. The effect is an exact asymptotic consequence of additive composition of this specified spectrum; no claim of a new general entropy-concavification principle, minimum physical circuit size or experimental realization is made.
