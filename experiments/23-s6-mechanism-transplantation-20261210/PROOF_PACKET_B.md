# Gaussian kernel completion protects finite-data information flow

Standalone revision B — 2026-12-11 UTC. This replaces A as the active candidate. Complete scoped informal derivation, same-session only. No independent validation, priority clearance, physical universality or S6 claim. A is retained as the earlier narrower formulation, including its then-open slice obligation.

## 1. Precise result

There are finitely many ordinary oscillator modes per site, a finite-dimensional data system, and no bound on the squeezing strength or energy gain of a fixed gate. Define the finite-mode control algebra C_m below using bounded Gaussian KERNEL operators, integrable mixtures of them, and operator-norm closure. Gates are arbitrary unitary finite matrices with entries in the corresponding C_m. They need not themselves be Gaussian: data-controlled Gaussian pulses, finite data interference, multimode Gaussian mixing, and arbitrary finite-Fock-sector operations are included.

**Claim.** A finite-depth bounded-range circuit in this class whose endpoint is a finite-dimensional data QCA tensor the identity on the FULL auxiliary algebra has data GNVW index one. Conversely index-one data QCAs have data-only circuits and hence are allowed. For every finite block and p!=q, every rectangular Hilbert-space unitary C^p tensor H_m -> C^q tensor H_m has distance exactly one from M_(q,p)(C_m).

This is a result about a specified control algebra and exact full auxiliary return. It does NOT classify arbitrary unbounded polynomial Hamiltonians, arbitrary strong limits, finite-energy approximation, or state-specific auxiliary return. Its achieved significance and originality remain unknown.

## 2. Gaussian kernels and the completion

Use the Bargmann realization F_m of L²(R^m), with measure pi^(-m) exp(-|z|²) d^(2m)z, and reproducing vectors k_w(z)=exp(z^T conjugate(w)). A nonzero bounded Gaussian kernel operator K has kernel

 K(z,conjugate(w)) = c exp[ z^T A z/2 + z^T B conjugate(w)
                   + conjugate(w)^T C conjugate(w)/2
                   + d^T z + e^T conjugate(w) ],              (B1)

where c!=0, A,C are symmetric complex m by m matrices, and the displayed kernel defines a BOUNDED operator. Zero is also allowed. B may be singular. This includes affine Gaussian unitaries, finite-rank coherent Gaussian kernels, Gaussian filters, and modewise pure-state projections. Calling a formal quadratic exponential Gaussian does not waive the boundedness hypothesis.

Affine Gaussian unitaries have kernels (B1): they take the vacuum to a pure Gaussian vector, and the Weyl intertwining identity takes its displacement orbit to another Gaussian displacement orbit; evaluating these coherent matrix elements gives exactly (B1). Their vacuum overlap is nonzero at every finite squeezing. No singular infinite-squeezing limit is included by this observation.

Necessarily ||A||<1 and ||C||<1. Indeed K k_0 and K* k_0 are nonzero Fock vectors with Gaussian entire functions of these quadratic coefficients. Takagi factorization reduces their square integrability to one complex variable. A singular value greater than one gives a positive quadratic direction; equality leaves a flat real direction on which a linear exponential cannot be integrable at both ends. Thus every singular value is strictly less than one. Linear terms do not change this necessity.

For clarity include integrable Gaussian mixtures directly. A generating operator is a strong/weak integral integral K_x dmu(x), where mu is a finite complex measure, K_x is strongly measurable, every K_x is a bounded Gaussian kernel operator, and integral ||K_x|| d|mu|(x)<infinity. Equivalent weighted finite measures may be used. Let C_m be the operator-norm closed linear span of all these operators. The class is defined concretely in the physical oscillator representation, not as an abstract crossed-product quotient. For m=0 take C_0=C.

## 3. Product and one-sided inverse lemmas

**Lemma 1.** Products and adjoints of Gaussian kernel operators are Gaussian kernel operators. If K,L are nonzero, their product is nonzero, and its mixed kernel matrix is

 B_(KL) = B_K (I-A_L C_K)^(-1) B_L.             (B2)

Proof. Adjoints conjugate and interchange the two arguments. For products integrate K(z,conjugate(w))L(w,conjugate(y)) against the Bargmann measure. The integration quadratic has real part bounded above by

 -[1-(||C_K||+||A_L||)/2]|w|²,

up to linear terms. This is strictly negative definite. Ordinary convergent Gaussian integration therefore gives a nonzero determinant prefactor and another entire Gaussian. Solving the stationary linear equations w=C_K conjugate(w)+B_K^T z+e_K and conjugate(w)=A_L w+B_L conjugate(y)+d_L gives the mixed term (B2). Invertibility of I-A_L C_K also follows from ||A_L C_K||<1. Boundedness follows from boundedness of the product. This proof covers singular B; it does not assume a nondegenerate canonical graph.

**Lemma 2.** If B_K is invertible, K is injective and has dense range.

Proof. The vectors K k_w, as w varies over C^m, are nonzero scalar multiples of

 g_t(z)=exp(z^T A z/2+t^T z), with t ranging over ALL C^m.

This family is total. To see that explicitly, displacing g_0 by the Weyl operator D(alpha) produces a nonzero scalar multiple of g_(alpha-A conjugate(alpha)). The real-linear map alpha -> alpha-A conjugate(alpha) is invertible because ||A||<1. Thus these g_t are exactly the Weyl orbit of a nonzero vector up to scalars. Irreducibility of the finite-mode Weyl representation makes its orbit total. Consequently range(K) is dense. Applying the same argument to K*, whose mixed coefficient is B_K*, proves ker(K)=0. Displacements d,e merely translate the full parameter set.

**Lemma 3.** For bounded equal-mode Gaussian operators, KL=lambda I with lambda!=0 implies LK=lambda I.

Proof. The identity kernel has mixed matrix I. Equation (B2) therefore forces B_K and B_L to have full rank. Lemma 2 gives dense range(L). The equality KL=lambda I also gives ||L v||>=(|lambda|/||K||)||v||, so range(L) is closed. L is consequently bijective with bounded inverse, K=lambda L^(-1), and LK=lambda I. The finite and EQUAL number of input/output modes is essential to the rank argument. It cannot be replaced by abstract infinite-dimensional Hilbert-space dimension.

## 4. Thermal scalar selection, including nonunitary and degenerate kernels

Set N=sum a_j* a_j and rho_beta=(1-exp(-beta))^m exp(-beta N). Let f_beta(T)=Tr(rho_beta T). For every bounded Gaussian kernel K,

 lim_(beta->0+) f_beta(K) = lambda if K=lambda I,
                           0 otherwise.                       (B3)

Proof. The normalized coherent diagonal is

 <z|K|z> = exp(-|z|²) K(z,conjugate(z)).

In the 2m real coordinates this is a bounded complex Gaussian function c exp(-x^T M x/2+l^T x). Its real quadratic part is nonnegative; its real linear part must vanish on the nullspace of that quadratic part, otherwise it would be unbounded in one direction. The thermal state is a positive coherent mixture with a centered Gaussian law whose variance tends to infinity as beta->0.

If Re M is nonzero, complete the square in the modulus. Integrating a bounded Gaussian decaying along at least one real direction against that broad probability law tends to zero, with a bound O(v^(-r/2)) when r=rank(Re M)>0 and v is the variance. If Re M=0, boundedness forces Re l=0. For M=iD, l=i b, with D real symmetric and b real, the Gaussian integral has modulus at most

 |c| det(I+v² D²)^(-1/4).

When D!=0 this tends to zero. When D=0 but b!=0, the integral is c exp(-v|b|²/2), also tending to zero. The only remaining case is a constant coherent diagonal. The entire kernel expansion, or polarization of its power series, shows that a constant normalized coherent diagonal forces K=lambda I. This proves (B3), including rank-deficient filters and pure-mode projections. No semiclassical fixed-point nondegeneracy is required.

Let chi(K) denote (B3). Lemma 3 gives

 chi(KL)=chi(LK).                                 (B4)

If either product is a nonzero scalar identity, Lemma 3 says the other is the SAME scalar. If neither is scalar, both sides vanish; zero cases cause no problem. This is the additional structural step beyond a generic observation-map quotient.

Products and adjoints of the defining mixtures remain mixtures by Lemma 1 and Fubini, with product norm majorant ||K_x||||L_y||. Limits (B3) pass through integrals by dominated convergence. The trace-class pairing commutes with the weak integral, by finite-rank trace-class approximation. The norm-one functionals f_beta then converge on the norm closure C_m, defining a unital positive trace tau_m by (B4). Positivity follows by taking limits of f_beta(T* T), not by assigning signs to Gaussian coefficients. This establishes that C_m is a concrete unital C*-algebra with the required trace.

Faithfulness, amenability of this trace, stable finiteness, and a trace on B(H_m) are NOT claimed. Its restriction to the Weyl algebra is the familiar nonregular trace, not a new Weyl trace.

## 5. Slice closure: the formerly missing transport mechanism

**Lemma 4.** For any splitting of finitely many modes into L,R and any u,v in H_L,

     ( <u| tensor I ) C_(L+R) ( |v> tensor I )
                       is a subset of C_R.                    (B5)

Proof. First choose coherent u,v and a single Gaussian kernel. Its partial matrix element is obtained by fixing the left input/output complex variables in (B1), with the coherent normalization factors. The remaining kernel is a nonzero Gaussian of the same form on R and is bounded by ||u||||v||||K||. This allows singular mixed matrices; complete SWAP gives a rank-one kernel, not a unitary, so Gaussian UNITARIES alone would not be closed under this operation.

For an integrable family the sliced family remains strongly measurable and has the integrable norm majorant ||u||||v||||K_x||. The partial matrix element is therefore an allowed mixture. Finite linear combinations of coherent states give finite sums, and those vectors are dense in H_L. The slice map is bounded in u,v and operator norm. Norm closure proves (B5) for arbitrary u,v and every member of C_(L+R). Adding finite-dimensional data indices just takes finite matrices and sums. Tensoring by identity and permuting modes preserve the Gaussian kernels and the completion.

Rank-one kernels between coherent states generate all compact operators by norm closure, so finite-Fock-sector operations are included. The trace vanishes on them. For disjoint finite blocks the traces factor, first on Gaussian kernels (a tensor product is scalar only when both nonzero factors are scalar) and then by integration/norm closure. None of these closure statements takes arbitrary strong limits.

## 6. Rectangular obstruction and exact distance

For p!=q there is no invertible T in M_(q,p)(C_m). If it existed, C*-functional calculus makes U=T(T* T)^(-1/2) a rectangular unitary with entries in C_m. The unnormalized matrix extension of tau_m gives

 p=sum_(i,j) tau_m(U_ij* U_ij)
  =sum_(i,j) tau_m(U_ij U_ij*)=q,                 (B6)

a contradiction. A Hilbert-space unitary W between these rectangular spaces thus has distance exactly one from that matrix algebra: ||W-T||<1 would make W* T invertible by a Neumann series, whereas T=0 attains one.

This remains true despite arbitrary fixed squeezing. It is a norm obstruction over all input energies, not a bound in an energy-constrained diamond norm.

## 7. Spatial transport with full auxiliary return

Here is the exact cut argument, so the new implication does not rely on a trace alone. A finite-depth finite-range circuit can be factored at a spatial cut as (U_L tensor U_R)V, where V is a finite-support word in the gates. After blocking, the established finite-data GNVW classification reduces an endpoint with nontrivial index to the canonical p/q countershift, p!=q, by a data-only circuit. These finite-data corrections have scalar oscillator entries and are allowed.

Use full type-I local observable algebras for the physical data and auxiliary system, not just Gaussian probes. Full auxiliary return and the canonical data endpoint imply that V maps the complete right factor onto the right factor with its finite data multiplicity changed from p to q. Intersecting the half-algebra identity with V's finite support gives the same identity for finite-interval full type-I factors: a normal product-state conditional expectation onto that interval commutes with conjugation by V and preserves both specified half factors. Every normal isomorphism of full type-I factors is spatial, as is seen by mapping matrix units, choosing a unit vector in the image of one rank-one projection, and using the images of E_i0 to construct a complete orthonormal basis. Consequently, after the data factors are regrouped,

 V=W_L tensor W_R,
 W_L:C^q tensor H_L -> C^p tensor H_L,
 W_R:C^p tensor H_R -> C^q tensor H_R.             (B7)

The residual unitary commutes with the complete right factor and therefore lies in its left commutant, proving the tensor factorization. These are rectangular unitaries, not finite-dimensional matrices.

Choose left data basis vectors and left coherent vectors u,v such that c=<u|W_L|v>!=0. Such a pair exists since coherent vectors span densely and W_L is nonzero. The corresponding partial matrix element of V is c W_R. Every entry of V lies in the joint C_(L+R), by the gate definition and Lemma 1. Lemma 4 therefore places the entries of W_R in C_R. Equation (B6) forbids this when p!=q. This proves the circuit claim. The standard finite-dimensional index-one circuit converse supplies the reverse implication. The only imported classification here is finite-D GNVW; infinite-dimensional QCA classification is not assumed.

An additional conditional extension is immediate: if a finite-time local evolution admits an operator-NORM approximable cut cocycle in these finite-block algebras and the same type-I half-factor identity, it has the same obstruction. The usual bounded finite-range interaction theorem supplies such a cut approximation when the interactions are norm regular and take values in C_X. Generic unbounded intersite polynomial hopping is NOT covered by that bounded-interaction theorem. No new unbounded Lieb–Robinson bound is asserted.

## 8. A continuous unbounded control class that is included

On a finite block let the finite data have fixed orthogonal projections P_j summing to I, and consider

 H_0(t)=sum_j P_j tensor Q_j(t),
 H(t)=H_0(t)+B(t) tensor I,

where Q_j(t) are real finite-mode quadratic Hamiltonians with well-defined Gaussian propagators and B(t) is a bounded integrable finite-data drive. The free propagator is block diagonal Gaussian. In its interaction picture the Dyson expansion for B has operator norm bound (integral ||B||)^n/n!. Each matrix entry of each term is a finite sum of integrals of Gaussian words over a time simplex, with integrable norm majorants. The SERIES converges in norm, even though each integral need only be a strong integral. Thus the finite-time propagator belongs to M_d(C_m). Integrable compact perturbations can also be included: they belong to C_m, and Gaussian conjugation preserves compactness; the same integral/Dyson reasoning applies.

This covers genuinely unbounded data-conditioned quadratic control with finite-data mixing in this block-diagonal leading form. It does NOT cover a general leading quadratic coefficient matrix with noncommuting data coefficients, such as Q² sigma_x+P² sigma_z. A strong unbounded Trotter formula does not close that gap.

## 9. Limits, falsifiers and remaining parent obstruction

- Finite-rank approximations can converge strongly to arbitrary bounded maps; chi is not strong-continuous. Thus finite-energy universality is compatible with this no-go.
- An abstract number-basis Hilbert hotel does compress channels, but cannot belong to the traced completion: (B6) gives an explicit exclusion, not a proof that every physical controller lies in it.
- Gaussian unitary slicing alone fails (complete SWAP gives a rank-one filter). Enlarging to bounded Gaussian kernels repairs precisely this failure. Arbitrary mixtures are handled explicitly rather than by asserting Gaussian norm continuity.
- Proper isometries in a zero-trace ideal are not ruled out by a nonfaithful trace. Only the stated full rectangular unitary is excluded.
- Auxiliary return on one prepared state is weaker than return of ALL operators and is not covered.
- Arbitrary polynomial/Kerr controls and continuous noncommuting matrix-valued quadratic leading terms remain the main missing mechanism. Determine whether their propagators lie in a larger slice-closed traced algebra, or construct a concrete admissible routing gate outside it. Classical completeness and energy regularity may matter there, but neither is claimed sufficient here.

## 10. Verification and significance boundary

The low-temperature/high-temperature formulas, rank identities, a degenerate SWAP slice and a finite-window number-router countermodel are tested by deterministic receipts. Those finite checks are not a proof of the infinite-dimensional theorem. This proof is an informal same-session derivation; the Gaussian product/rank/totality lemmas, complex-oscillatory thermal limit, integral closure and spatial factorization warrant external adversarial review.

Closest-source uncertainty: Weyl traces are known; metaplectic/Gaussian semigroup structure is known; GNVW is known; unrestricted infinite-dimensional erasure is known. The possible residual is the concrete slice-closed Gaussian control completion and its hybrid finite-data operational obstruction. This could be an existing corollary in operator-algebra or Gaussian-QCA literature. No flagship qualification or achieved S rating follows without priority reduction and independent checking. The general physically natural unbounded-boson problem remains open.

## 11. Exact fractional-revival nonlinear controls are already included

Non-Gaussianity alone is not the missing mechanism. For any integer-coefficient polynomial P in m commuting number operators and any positive integer q, the gate

    F=exp[2 pi i P(N_1,...,N_m)/q]

is in the FINITE linear span of Gaussian rotations. Indeed P(n+q e_j)-P(n) is divisible by q for every integer n, so its phase is a function on (Z/qZ)^m. Its finite discrete Fourier expansion is

    F=sum_(k in (Z/qZ)^m) c_k
          exp[2 pi i sum_j k_j N_j/q],
    c_k=q^(-m) sum_(r in (Z/qZ)^m)
          exp[2 pi i (P(r)-k dot r)/q].           (B8)

This is an exact identity on the ENTIRE Fock space, not an occupation cutoff. Each summand is a Gaussian unitary. Thus the circuit no-go includes finite words of multimode Gaussian gates, exact rational fractional-revival Kerr/higher number-polynomial gates, finite data controls and compact operations. Arbitrarily large q is allowed for each fixed gate; a sequence q->infinity in a merely strong topology is not operator-norm closure. Arbitrary irrational-time Kerr gates are not decided by this identity. This isolates a specific next lever rather than asserting that a generic non-Gaussian pulse must destroy the obstruction.

## 12. Primary references and exact imports

- Finite-D QCA classification imported: Gross–Nesme–Vogts–Werner, [arXiv:0910.3675](https://arxiv.org/abs/0910.3675). The operational reduction needed here is index-one iff finite-depth circuit and a canonical finite p/q shift representative after blocking and finite-data circuit correction. Prior campaign E pins the same import and its source access; it is not a new classification here.
- Known Weyl trace/approximation baseline: Lledó–Martínez, [2111.15221v2](https://arxiv.org/html/2111.15221v2), Section 3, Theorem 3.1. This alone does not put Gaussian implementers or their slices into that Weyl algebra.
- Known Gaussian semigroup structure: Dereziński–Karczmarczyk, [1701.07297v2](https://arxiv.org/html/1701.07297v2), Sections 6 and 11, and Giacchi–Rodino–Tramontana, [2601.22252v1](https://arxiv.org/html/2601.22252v1), Proposition 4.2, Lemma 4.4. No novelty is claimed for Gaussian integration or their polar-decomposition results. The elementary kernel-rank proof above handles degeneracies directly instead of silently importing an invertible semigroup statement.
- Unrestricted infinite-dimensional comparison: Jones–Sopenko–Thorngren, [2608.26456v1](https://arxiv.org/html/2608.26456v1), Proposition 4.17 and Remark 4.18. Its abstract Hilbert-space splitting is not an admissibility proof for this control algebra.

Actual access, source hashes, gaps and additional closest leads are recorded in LITERATURE.md and SOURCE_MANIFEST.json. The unexamined oscillator-C*-algebra lineage remains a priority blocker, not evidence of novelty.
