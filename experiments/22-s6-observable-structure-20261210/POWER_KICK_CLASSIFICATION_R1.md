# Rank-energy increment criterion for power-bounded kicks — R1

2026-12-11 UTC. Proposed complete theorem, not independent validation or priority clearance. Same bosonic lattice/data/auxiliary model and full-algebra endpoint as the standalone spectral criterion Revision B. This quantifies the resource hierarchy rather than treating every sublinear energy change alike. It is a refinement of that single parent result, not a separately graded discovery count.

## 1. Gate class and criterion

Fix alpha in [0,1). Each local unitary G and its inverse satisfy, for some finite constants,

    G^dag K G<=K+C_G(K+I)^alpha,
    G K G^dag<=K+C'_G(K+I)^alpha.                 (P1)

All are quadratic-form inequalities. The constant energy I is one chosen positive reference energy unit; replacing it by any positive E_* gives the same class after changing constants. C has units energy^(1-alpha). This is not an exact energy conservation law. For alpha=0 it is precisely bounded absolute additive kicks.

Let lambda_n^[k] denote the rank-ordered energies of the finite additive tensor power h^[k]. The criterion is

    For some finite k>=1 and C<infinity,
    lambda_(2n)^[k]-lambda_n^[k]
        <=C(lambda_n^[k]+1)^alpha for all n.       (P2)

It is equivalent to an eventual inequality because finitely many exceptions are absorbed into C.

**Theorem.** If (P2) holds, every finite-dimensional data QCA can be implemented with full auxiliary return by a finite-depth circuit in class (P1). If (P2) fails for every finite k, exactly the index-one data QCAs can be implemented. There are no added auxiliaries per original site; finite spatial blocking and the two-group cancellation construction use the already present ones. Every constructed gate admits a bounded generator with (P1) throughout its interpolation, though its energy commutator need not be bounded.

## 2. Noncommuting closure, with the operator-order step explicit

Let F=K+I>=I. For a gate G obeying (P1),

    G^dag F G<=F+C_G F^alpha<=(1+C_G)F.

For 0<alpha<1 the Loewner--Heinz operator-monotonicity theorem gives

    G^dag F^alpha G=(G^dag F G)^alpha
                      <=(1+C_G)^alpha F^alpha.    (P3)

For alpha=0 the corresponding statement is the identity. This is an actual operator-order result, not substitution of a scalar concave function into a noncommuting inequality without justification. Functional calculus and unitary conjugation commute; the order on unbounded positive operators is the form order.

For two gates G,H on one finite interval,

    (GH)^dag K(GH)
       <=H^dag K H+C_G H^dag F^alpha H
       <=K+[C_H+C_G(1+C_H)^alpha]F^alpha.

The same argument for inverses proves finite-word closure. Tensoring identities preserves the class because K_X<=K_total, the sums commute on disjoint factors, and alpha-power is increasing. Finite-data gates changing no auxiliary reference energy are included. Fixed bounded data-reference perturbations change only the constants.

## 3. Cut absorption gives necessity

Use the exact finite-cut factorization and type-I spatial decomposition proved in Revision B: after reducing a nontrivial finite-data index to its canonical p/q countershift, the cut residual V factors, in regrouped input factors, into

    W_L:C^q tensor A -> C^p tensor A,
    W_R:C^p tensor B -> C^q tensor B.

The cut residual obeys (P1) by Section2. Fix a finite-energy product vector in the other factor. Since K_A and K_B commute in this factorization and 0<=alpha<1, the scalar subadditivity inequality gives the operator inequality

    (K_A+K_B+I)^alpha<=K_A^alpha+(K_B+I)^alpha.

Thus the product-vector estimate descends to

    W_R^dag(I_q tensor K_B)W_R
       <=I_p tensor K_B+C_R(I_p tensor K_B+I)^alpha, (P4)

after absorbing the finite fixed-vector expectation into C_R; the same holds for W_R^-1. Domain mappings follow from positivity exactly as in the original cut proof. No unbounded form differences are subtracted before their domains are established.

Let E_n be the ordered energies of K_B. Min--max applied to (P4) gives, for p>q at ranks p n,

    E_ceil(c n)<=E_n+C(E_n+1)^alpha,   c=p/q>1.    (P5)

For p<q use the inverse comparison, with c=q/p. Iterate the ceiling rank map finitely many times until c^l>=2. Iterating the scalar energy function x->x+C(x+1)^alpha preserves a bound x+C_l(x+1)^alpha: at every finite step x_next+1<=(1+C)(x+1), so its alpha-power is bounded by a constant times (x+1)^alpha. Monotonicity therefore implies

    E_(2n)-E_n<=C_l(E_n+1)^alpha.

K_B is a finite tensor sum of original h's with only a finite zero-energy data multiplicity g, so E_n=lambda_ceil(n/g)^[k]. Taking n=g m proves (P2) for that k. If B is finite dimensional, the unequal finite data factors in W_R are impossible already. The general finite-data reduction is the established GNVW theorem, not an infinite-dimensional index assumption.

## 4. Sufficiency by the SAME compositional construction

Assume (P2). Finite iteration of rank doubling proves for every fixed integer r>=2 that

    lambda_(r n)^[k]-lambda_n^[k]
         <=C_r(lambda_n^[k]+1)^alpha.              (P6)

Choose B=H^tensor k with b=h^[k]. Rank matching W:C^r tensor B->B has target energy lambda_N and source energy lambda_ceil(N/r). Equation (P6), with harmless integer adjustments, bounds their nonnegative difference by C_r(source_energy+1)^alpha. The reverse W^-1 lowers energy and obeys (P1) directly.

For the matched swap P_W between R=C^r tensor B1 and L=B2, the energy difference in the rank-product basis is delta(n_R)-delta(n_L), where delta(N)=lambda_N-lambda_ceil(N/r)>=0. Equation (P6) bounds its magnitude by a constant times

    (E_R+1)^alpha+(E_L+1)^alpha<=2(K+I)^alpha.

Hence the matched swap and its inverse belong to (P1). Onsite matched swaps followed by the two disjoint bond colors shift R right and L left. Ordinary swaps of identical B1,B2 channels then cancel both auxiliary shifts. This is exactly the six-microlayer, full-algebra cancellation proof; it does not presume an initialized auxiliary. Finite spatial blocking supplies B1,B2, and within-block data rotation recovers a pure original-site shift. Canonical data shifts and GNVW corrections give all finite-data QCAs.

For intermediate times the matched swap is an energy-basis involution. With Delta=P_W K P_W-K, |Delta| is bounded by C(K+I)^alpha and commutes with P_W; both Delta and i[K,P_W] have absolute value |Delta|. Consequently cos(theta)I+i sin(theta)P_W has energy difference bounded by 2C(K+I)^alpha, as a form. Its generator is bounded. This proves the interpolation statement without applying an operator absolute-value monotonicity rule to a general noncommuting form.

## 5. Two sharp deductions

### Bounded kicks

At alpha=0, (P2) is a bounded rank-doubling gap. Iterating gives lambda_n^[k]=O(log n). Such a spectrum has a divergent Gibbs trace for sufficiently small beta>0: the summands are bounded below by a constant times n^(-beta C). Thus finite Gibbs traces at EVERY positive beta rule out (P2), agreeing with the independent partition-trace proof. This is a complete bounded-kick criterion for arbitrary compact-resolvent h, not just the sufficient finite-Gibbs no-go.

The all-positive-beta condition cannot be replaced by existence at some beta. For h|n>=a log(n+1)|n>, a>0, rank absorption W|s,n>=|r n+s> changes energy by an amount between zero and a log r. The matched swaps have bounded kicks; the construction implements the data shift with auxiliary identity. Here Z(beta)=sum_(n>=0)(n+1)^(-a beta) is finite only for beta>1/a. The fixed-cut trace lower bound remains necessary; saturation of its exact B0 constant for the full circuit is not claimed.

### A sharp exponent for log-power spectra

Condition (P2) implies the growth bound

    lambda_n^[k]=O((log n)^(1/(1-alpha))).         (P7)

To prove it, let x_j=lambda_(2^j)^[k]+1. The concavity of x^(1-alpha) gives

    x_(j+1)^(1-alpha)-x_j^(1-alpha)<=C(1-alpha).

Sum in j and interpolate by monotonicity. This growth consequence alone is not sufficient; the increment condition is finer.

Take the explicit reference spectrum e_n=(log(n+1))^r with r>1. Its positive-temperature Gibbs traces are all finite. One-copy counting satisfies log N(E)~E^(1/r). For each fixed k, finite tensor convolution gives

    log N_k(E)~k^(1-1/r) E^(1/r),
    lambda_n^[k]~(log n/k^(1-1/r))^r.              (P8)

For clarity, the lower count puts each energy below E/k. For the upper count split each coordinate energy into finitely many bins of width epsilon E, bound the count in each bin by its cumulative count, and maximize sum E_i^(1/r) using concavity. The energy overhead is at most k epsilon E. The finite number of bins is negligible in the logarithm. Let epsilon decrease to zero. This proves (P8) without differentiating a spectral asymptotic.

If alpha<1-1/r, (P7) contradicts (P8) for EVERY finite k. Conversely the mean-value theorem gives

    (log(2n))^r-(log n)^r<=C_r[(log n)^r+1]^(1-1/r),

so k=1 satisfies (P2) at alpha=1-1/r and at every larger alpha. Thus the EXACT critical kick exponent for this reference is

    alpha_c=1-1/r.                                (P9)

The endpoint is any nontrivial finite-data index with full auxiliary return. The critical exponent is unchanged by any finite spatial blocking/copies in this example. This is a mathematical resource threshold for the declared operation class, not a battery-energy or finite-time laboratory law.

## 6. Why the asymptotically unit-gain class is strictly larger

For e_n=exp(sqrt(log(n+1)))-1, slow rank variation permits all data indices by Revision B. Yet N_k(E)<=N_1(E)^k implies

    lambda_n^[k]>=exp(sqrt(log n/k))-1.

This grows faster than every power of log n for any fixed k. Equation (P7) therefore forbids every nontrivial index for EVERY fixed alpha<1. The allowed asymptotically unit-gain circuit needs an energy-change rate that is o(E) but exceeds each fixed E^alpha along suitable high-energy sequences. Thus “sublinear” is not one resource budget.

No critical exponent for an arbitrary spectrum is inferred from a leading count alone. FINE_GAP_COUNTERMODEL_R1.md tests that stronger tempting claim. The gate class (P1), type-I descent and exact cancellation are the load-bearing assumptions. Standard operator monotonicity, spectral matching, GNVW and microcanonical convolution are imports. Closest-primary originality and independent correctness review remain open; no S6 claim follows.
