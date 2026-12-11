# Exact spectral criterion for concave mean-energy budgets — R1

2026-12-11 UTC. Complete proposed scoped proof, awaiting independent review and priority clearance. This transports the cut/rank/cancellation mechanism into an operational mean-energy constraint. It strictly distinguishes a bound involving psi(mean K) from the generally stronger operator bound involving psi(K). They are not declared equivalent as operation classes; the theorem proves that they have the SAME specified finite-data-transport capability.

## 1. Operational gate model

Use the uniform bosonic lattice with finite data C^d, d>=2, one infinite-dimensional auxiliary H per original site, and fixed nonnegative compact-resolvent reference h with zero ground energy. Finite data reference energy is zero. On finite supports K_X=sum h_j. Endpoints are finite-dimensional data QCAs alpha tensor identity on ALL auxiliary operators. Circuits have finite depth and bounded spatial range. Finite blocking is allowed, with no new auxiliary system per original site.

Fix a finite-valued nonnegative, nondecreasing concave scalar function psi on [0,infinity), with psi(1)>0. Choose a positive reference-energy unit E_* and express energies numerically in it, so K+1 means K+E_* I in physical units. A local gate G is allowed when there are finite nonnegative constants C_G,C'_G such that for EVERY finite-energy state rho, including arbitrary mixtures and reduced states of entangled inputs,

    Tr K G rho G^dag <= E+C_G psi(E+1),
    Tr K G^dag rho G <= E+C'_G psi(E+1),
    E=Tr K rho.                                   (M1)

The same profile psi is used for all gates; constants can depend on the gate. These are forward and inverse upper bounds. General energy-limited channels and their mean-energy envelopes are established concepts. Here the target and reversible/local circuit constraints are additional data.

Let lambda_n^[k] denote ordered eigenvalues of the finite additive tensor power h^[k]. The spectral condition is

    For some finite k>=1 and C<infinity,
    lambda_(2n)^[k]-lambda_n^[k]
       <=C psi(lambda_n^[k]+1) for every n.         (M2)

Eventual bounds are equivalent by enlarging C over finitely many exceptions.

**Theorem.** If (M2) holds, every finite-dimensional data QCA is implementable in class (M1) with full auxiliary return. If (M2) fails for every k, exactly the index-one finite-data QCAs are implementable. The constructive gates in fact satisfy the stronger form inequalities G^dag K G<=K+C psi(K+I) and their reverse, and have bounded generators whose whole interpolation obeys these bounds. Thus the same criterion governs the stronger resolved-moment operation model. This equivalence concerns only this operational target class, not all channels or thermodynamic tasks.

## 2. Legitimate closure uses scalar envelopes, not nonlinear operator order

For x>=1, nonnegative concavity gives psi(x)<=psi(1)x. Also psi(a x)<=a psi(x) for a>=1. Let f_C(E)=E+C psi(E+1). Then

    f_C(E)+1 <=[1+C psi(1)](E+1),
    f_D(f_C(E))
       <=E+{C+D[1+C psi(1)]}psi(E+1).             (M3)

Monotonicity and the two gate bounds imply finite-word closure for all states; inverses are handled in reverse order. Tensoring with a spectator preserves the class because its energy adds unchanged and psi is increasing. The argument is scalar and valid even if psi is NOT operator monotone. It does not equate expectation psi(K) with psi(expectation K).

## 3. Exact local algebra forces a spectral inequality

For a canonical p/q data countershift, factor any putative circuit at a cut as U=(U_L tensor U_R)V with V supported on a finite causal interval. V is a finite word and obeys (M1). Removing the two crossing data subcells writes the finite left/right spaces as C^p tensor A and C^q tensor B. Full auxiliary return and the canonical endpoint force

    V^dag[I tensor B(C^q tensor B)]V
       =B(C^p) tensor I_A tensor I_q tensor B(B).  (M4)

The equality follows by intersecting the half-chain algebra action with the finite support of V; conditional expectation onto that support also verifies the intersection. All finite-interval algebras here are full type-I algebras. Spatiality of their normal isomorphisms gives, after regrouping source factors,

    V=W_L tensor W_R,
    W_L:C^q tensor A->C^p tensor A,
    W_R:C^p tensor B->C^q tensor B.                (M5)

To verify the decomposition, implement the right-factor isomorphism by W_R. Composing V with its inverse makes the resulting unitary commute with the complete right factor, hence it is W_L tensor I.

Fix a normalized finite-energy vector in the other input factor. The nonnegative sum of output energies and (M1) first prove finite energy of each W output. The same procedure for V^-1 establishes reverse form domains. The energy of W_L on that fixed vector is a fixed finite number. Subtract it from the total MEAN energy inequality. A fixed input-energy offset and a fixed additive number can be absorbed into the coefficient of psi(E+1), since psi is positive there and has the scaling bound in Section2. Thus W_R and W_R^-1 obey a budget of the form (M1) between their two Hilbert spaces.

Let E_n be the ordered energies of K_B. On the span of the first n source energy eigenvectors, EVERY normalized vector has energy at most the nth source eigenvalue. Its image under W_R has mean energy at most f_C of that number. Eigenvalue min--max therefore gives

    E_ceil(n/q)<=E_ceil(n/p)+C psi(E_ceil(n/p)+1),   (M6)

and a reverse inequality with another finite constant. Notice that an operator inequality with psi(K) has not been inferred. The subspace bound suffices for min--max.

For p>q take ranks p n in (M6); for p<q use the reverse inequality at ranks q n. This gives E_ceil(c n)<=f_C(E_n), c=max(p/q,q/p)>1. Iterate a finite number of times until c^l>=2. Equation (M3) and monotonicity give E_(2n)-E_n<=C_l psi(E_n+1). K_B is h^[k] with only a finite data degeneracy g, so E_n=lambda_ceil(n/g)^[k]. Taking n=g m proves (M2). Finite-dimensional B cannot admit unequal finite data multiplicities in (M5) at all.

General finite-dimensional alpha reduces after finite blocking to a canonical p/q shift times a finite-data circuit by the established GNVW theorem. Such correction circuits have zero auxiliary-energy change. Thus any nontrivial index forces (M2); index-one circuits are always allowed.

## 4. Rank matching supplies sufficiency without changing the operation model

Assume (M2), and put b=h^[k] on B=H^tensor k. Finite iteration of rank doubling, using (M3), bounds every fixed rank multiplication:

    lambda_(r n)-lambda_n<=C_r psi(lambda_n+1),    (M7)

for any fixed finite r. Rank matching W:C^r tensor B->B then has nonnegative source-to-target excess delta(N)=lambda_N-lambda_ceil(N/r), bounded by C_r psi(source_energy+1). Its inverse lowers reference energy. This is a scalar bound in the chosen eigenbasis, hence an actual resolved-moment form bound for W.

On a spatial block use two disjoint existing groups B1,B2 of k original auxiliaries, and a data subcell D=C^r. Define R=D tensor B1, L=B2, and the involutive matched swap

    P_W(x tensor y)=W^dag y tensor W x.

In its energy-product basis the total energy difference is delta(n_R)-delta(n_L). Its magnitude is bounded by C_r[psi(E_R+1)+psi(E_L+1)]<=2 C_r psi(K+I). Thus its energy difference is controlled as a form by psi(K+I), and scalar Jensen's inequality gives the desired mean bound (M1) for all states. No operator-monotonicity property of psi is needed at this diagonal-construction step.

Apply matched swaps onsite, then between L_j and R_(j+1), splitting the latter into the two disjoint bond colors. The exact endpoint is R shifted right, L shifted left: the adjacent W and W^dag cancel on every channel vector. Then ordinary swaps of identical B1,B2 channels implement B1 left/B2 right. These preserve b_1+b_2 exactly and cancel both auxiliary shifts. Six microlayers leave just D shifted right and ALL original auxiliaries pointwise fixed. Arbitrary entangled input states follow from the unitary operator identity.

A block with at least 2k original sites already supplies B1,B2. For a pure original-site data shift, cyclically rotate the data slots within every block and shift the first slot one block right; this equals the original shift. Canonical p/q subcell shifts and the finite-data GNVW correction give every alpha. No added data/auxiliary ancilla is hidden in blocking.

For intermediate times the rank-matched P_W is an energy-basis involution. Its diagonal energy difference Delta obeys |Delta|<=2C_r psi(K+I), and |i[K,P_W]|=|Delta|. Consequently cos(theta)I+i sin(theta)P_W has energy difference bounded by 4C_r psi(K+I), for every theta. A bounded generator proportional to I-P_W produces it. Jensen again gives (M1). This completes sufficiency and the stronger-operation-model statement.

## 5. Operationally distinct budgets and actual scope

* psi=1 gives the complete bounded-additive-kick rank-gap criterion. If all positive-temperature Gibbs traces exist, its necessary rank growth lambda_n=O(log n) is impossible.
* psi(x)=x^alpha, 0<alpha<1, gives the complete power-kick criterion. For the explicit reference lambda_n=(log n)^r, r>1, the exact critical exponent is alpha_c=1-1/r, unchanged by finite blocking. The growth proof and matching construction are in POWER_KICK_CLASSIFICATION_R1.md.
* psi(x)=x gives the ordinary affine mean-energy-growth gate class. It permits the data index exactly when some finite additive tensor power has bounded rank-doubling energy ratio. Thus fixed finite gain does not erase every conceivable compact-resolvent spectrum. For example e_n=exp(n)-1, n>=0, gives N_k(E)<=C_k[log(E+1)]^k and lambda_n^[k]>=exp(c_k n^(1/k)); a bounded doubling ratio would force polynomial rank growth, a contradiction.
* The separate arbitrarily-close-unit-gain class corresponds to slow variation of some block energy sequence; no fixed profile is required. It can allow operations excluded by every fixed power-sublinear profile. It must not be collapsed into any one alpha class.

The classification is for exact embedded finite-data QCAs and full auxiliary return, under explicit spatially local reversible energy budgets. It is not a universal minimal-statistic theorem or classification of all bosonic dynamics. Leading state counting can discard the needed rank-increment information, even with identical coefficients and finite Gibbs traces; the fine-gap countermodel proves this. Internal locality, gauge/parity, finite control complexity, experimental noise and arbitrary unbounded finite-time evolution remain separate physical premises.

Known imports are GNVW, normal type-I spatiality, min--max, scalar concavity/Jensen and the established mean-energy-envelope framework. The fixed-profile necessity/sufficiency and its transported consequences are proposed candidate contributions; no priority language or independent validation is justified yet.
