# Observable independence, repetition and hidden composition resources

Provisional derivation, 2026-12-10. All spaces below are finite-dimensional. No independent validation, originality clearance, universal real/complex discrimination or S6 result is claimed. This is an exact test of a necessary obstruction identified by primitive backcasting, not a new interpretation imposed on existing experiments.

## 1. Question, conventions and load-bearing premises

Real quantum theory (RQT) here means positive real symmetric density matrices, real symmetric POVM effects, real Kronecker composition, and arbitrary such local measurements on the systems held by a laboratory. A laboratory may jointly measure its systems from two repetitions. This last access is stronger than measuring each repetition separately. It requires no exchange of systems between the two laboratories.

For a bipartite state rho on H_A tensor H_B let a=Tr_B rho, b=Tr_A rho and p=a tensor b. Say rho is **one-use operationally independent** (OI) if

    Tr[rho(E tensor F)] = Tr[a E] Tr[b F]

for all local real effects E,F. Classical communication of recorded outcomes to test their correlation is allowed; it does not supply a joint quantum measurement across A:B.

An **iid repetition** in this theorem means the state rho tensor rho on (A1 B1)(A2 B2). This is an explicit structural premise about the repeat preparation. It is not derived from one-copy tests, and must not be smuggled in as theory-independent experimental knowledge. After regrouping, local tests act on A1 A2 and B1 B2. Correlated repetitions are separately treated in Section4.

## 2. Exact two-use obstruction for every finite real bipartite state

**Theorem1.** A one-use OI real state remains OI on two iid repetitions, regrouped as A1 A2:B1 B2 and admitting arbitrary real local measurements, if and only if rho=p. A single pair of local swap measurements suffices to witness any failure. Its sign-outcome covariance is exactly

    C_swap = ||rho - a tensor b||_2^2.                 (1)

Here ||.||_2 is the Hilbert--Schmidt norm, with full trace and no dimension normalization.

**Proof.** The real symmetric operator space on a tensor product decomposes orthogonally as

    Sym(A tensor B) = [Sym(A) tensor Sym(B)]
                       direct-sum [Skew(A) tensor Skew(B)].

Effects span Sym(A) and Sym(B): any real symmetric matrix is a real linear combination of effects by spectral decomposition. Thus OI is equivalent to X=rho-p being orthogonal to Sym(A) tensor Sym(B). In particular Tr[p X]=0, so

    Tr[rho^2] - Tr[a^2] Tr[b^2] = Tr[X^2].            (2)

Let S_A swap A1 with A2, and S_B swap B1 with B2. They are real symmetric involutions, so (I plus/minus S_A)/2 and (I plus/minus S_B)/2 are valid local POVMs. The standard swap trace identity gives

    <S_A> = Tr[a^2],   <S_B> = Tr[b^2],
    <S_A S_B> = Tr[rho^2]

on rho tensor rho. Equations(1)--(2) follow. Two-use OI makes C_swap=0 and hence X=0. Conversely rho=p gives a tensor b tensor a tensor b and after regrouping it is (a tensor a) tensor (b tensor b), which is OI for every local measurement. This proves both directions. Nothing about an unobserved complex measurement is used.

In terms of the binary plus-outcome effects, their covariance is C_swap/4. The same formulas hold in ordinary complex quantum theory, but there one-use local tomography already forces rho=p; the extra test is redundant. If grouped access is forbidden, or if rho tensor rho is replaced by a correlated repeat state, the proof's implication does not follow.

**Quantitative statement with explicit hypotheses.** Suppose every one-use effect covariance has absolute value at most epsilon1, and the covariance of the plus outcomes of the two local swap tests on an iid repetition has absolute value at most epsilon2. Put X=rho-p. Since a and b themselves are effects, |Tr[p X]|<=epsilon1. The swap identity now reads C_swap=||X||_2^2+2Tr[p X], whence

    ||X||_2^2 <= 4 epsilon2 + 2 epsilon1.             (3)

Conversion to trace distance incurs sqrt(dim A dim B). No dimension-free device-independent product-state certificate is asserted. Approximate iid implementation error would require its own bound and is not silently included in (3).

## 3. Explicit invisible correlation and its activated measurement

Let J=[[0,-1],[1,0]], and for |t|<=1 let

    omega_t = (I_4 - t J tensor J)/4.

It is real symmetric positive, with eigenvalues (1+t)/4 and (1-t)/4, each twice. Its one-rebit marginals are I_2/2. For every real symmetric E,F, Tr[J E]=Tr[J F]=0, so all one-use local probabilities factor. Nevertheless

    ||omega_t - I_4/4||_2^2 = t^2/4,
    C_swap(omega_t tensor omega_t) = t^2/4.          (4)

Thus the hidden term becomes a cross-laboratory statistical correlation using only local collective measurements on two iid repeats. The imaginary unit is notation for a possible proof representation, not an accessible forbidden local observable. At t=0 the obstruction vanishes; at |t|=1 it is maximal within this family.

This state and its one-copy invisibility are known (Caves/Fuchs/Rungta; modern real-network and complexness-frame literature). No new resource state or failure of local tomography is claimed. The point tested here is stability of the *independence predicate* under the stated repeat operation.

## 4. Sharp correlated-repetition escape and its memory cost

Theorem1 does not forbid a common hidden carrier across repetitions. The following theorem quantifies one such escape, for the perfect canonical two-rebit carrier omega=omega_1. It is not a theorem about every possible real simulation or unknown-dimensional self-test.

**Theorem2 (canonical carrier tradeoff).** Let tau be any real state on 2n rebits A1,...,An,B1,...,Bn, n>=1. Suppose (i) every pair marginal tau_(Ak Bk) is exactly omega; and (ii) tau is OI across the laboratory partition A1...An:B1...Bn for all real local POVMs. Then

    S(tau_A) <= 1 bit,   S(tau_B) <= 1 bit,
    sum_k S(tau_Ak) - S(tau_A) >= n-1 bits,          (5)

and likewise for B. Here S is the usual spectral/von Neumann entropy in base2. The last quantity is the total correlation *between emitted systems at one laboratory*, not an assertion about a classical memory register or minimal apparatus dimension. The bound is sharp for every n. In particular locally iid maximally mixed emissions cannot satisfy these conditions for n>=2.

**Proof.** Write J_Ak for J on the k-th A rebit, etc. The real symmetric involution T_k=-J_Ak J_Bk has expectation1 because the pair marginal is omega. Positivity implies T_k tau=tau: the nonnegative operator I-T_k has zero expectation, hence annihilates the support. Different T_k commute.

For j!=k define the real symmetric local involutions Q_A,jk=J_Aj J_Ak and Q_B,jk=J_Bj J_Bk. Since T_j T_k=Q_A,jk Q_B,jk, their joint expectation is1. OI at the laboratory partition implies

    1 = <Q_A,jk> <Q_B,jk>.

Both factors lie in [-1,1], so each is +1 or -1, with the same sign on A and B. A local marginal is therefore supported on a definite eigenspace of every Q_A,1k, k=2,...,n. These n-1 involutions commute and are independent. The corresponding joint eigenspace has real dimension2: its projector is

    2^(-(n-1)) product_(k=2)^n (I+s_k J_A1 J_Ak).

Only the identity term in the expansion has nonzero trace; every nonempty subset contains a J on some index k>=2 and hence is traceless. The projector's trace is 2^n/2^(n-1)=2. This also proves the eigenspace exists for each sign pattern without an unproved stabilizer count. For n=1 its dimension is already2. Consequently each marginal entropy is at most1. Every single-rebit marginal is I_2/2, of entropy1, so (5) follows.

**Sharp real countermodel.** For m>=1 use the complex vectors v_plus=(1,i)/sqrt2 and v_minus=conjugate(v_plus) solely to define the real matrix

    Gamma_m = ( |v_plus><v_plus|^tensor m
                 + |v_minus><v_minus|^tensor m )/2.  (6)

It is real, positive, trace1, rank2 with eigenvalues1/2,1/2. This follows because the two complex tensor vectors are orthogonal conjugates. Every one-rebit marginal is I_2/2 and every two-rebit marginal is omega. Gamma_(2n) therefore has the required pair marginals, while its A and B marginals are Gamma_n, each of entropy1.

For a real symmetric local E, the expectations in the two conjugate vectors are equal real numbers. The same is true for F. Hence the mixture in (6) gives Tr[Gamma_(2n)(E tensor F)]=Tr[Gamma_n E]Tr[Gamma_n F]. Thus it is OI across A^n:B^n despite n-1 bits of local temporal total correlation, attaining (5).

Already at n=2 its local Q_A,12 and Q_B,12 are deterministically -1. For the iid repeat omega tensor omega, they each have mean0 and their product has mean1: observable cross-laboratory covariance1. The common-carrier escape transfers that dependence into locally measurable correlation between repetitions. No future intervention choice or signaling between laboratories is needed for these algebraic statements.

## 5. What follows, and what does not

There are three different promises: independent outcomes in one partitioned use; an iid repeat at the copy partition; and arbitrary joint local access after grouping repetitions. Real quantum theory permits the first without a product state, but cannot retain all three for a nonproduct state. The canonical perfect-carrier version makes the escape quantitative: maintaining the first under joint local access consumes at least n-1 bits of local temporal total correlation. This is a concrete transported consequence of the same compositional-stability issue that appears in probability and causal networks, not an analogy between words.

This does not contradict Hoffreumon/Woods2603.19208v1 Theorems1--2, which reproduce complex protocols using an allowed real representation with hidden correlations. Their theorem does not promise that the real simulator assigns tensor-iid repeats of a chosen nonproduct carrier. It does not contradict Renou et al.2101.10873, which assumes a different preparation independence premise. It supplies no theory-independent certification of repeat-state factorization, and a provider allowed to assign globally correlated hidden carriers can use (6). Arbitrary real-to-complex operational equivalence is not proved or refuted here.

The full parent question would require an operationally warranted, noncircular account of repeat preparation and allowed collective interventions, with a universal consequence beyond the canonical encoding and known local-tomography/network results. The present exact theorem closes a necessary stability test but does not supply that missing account. Its achieved foundational significance remains unknown; do not assign it the parent question's tier.

Established imports: symmetric/skew matrix decomposition, swap purity identity, basic support positivity, spectral entropy rank bound, and the known omega/Gamma complexness carrier. Dedicated closest-proof comparison remains open. All statements above are complete scoped derivations reported by one exposed author; no independent review or priority endorsement is implied.
