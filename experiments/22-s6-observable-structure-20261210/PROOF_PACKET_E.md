# Spectral energy budgets and exact directional quantum transport

Standalone proof packet — Revision E

Proposed mathematical claims for adversarial review. No independent validation or priority certification is asserted. All physical resource premises are explicit below. Natural logarithms are used unless a base is shown. This packet is self-contained apart from standard min--max, elementary Hilbert-space operator facts and the finite-dimensional GNVW theorem stated where used. It does not claim a hardware realization, experimental measurement or universal bosonic/QFT classification.

## 1. Operational gate model

Use the uniform bosonic lattice with finite data C^d, d>=2, one infinite-dimensional auxiliary H per original site, and fixed nonnegative compact-resolvent reference h with zero ground energy. Finite data reference energy is zero. On finite supports K_X=sum h_j. A data QCA here is a unitary locality-preserving automorphism with strictly finite spreading on the finite-dimensional data chain. Endpoints are such data QCAs alpha tensor identity on ALL auxiliary operators. Circuits have finite depth and bounded spatial range. Finite blocking is allowed, with no new auxiliary system per original site.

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

For completeness, the intersection with finite support is verified by a normal product-state conditional expectation onto I. It commutes with conjugation by V, maps the right half algebra onto B(C^q tensor B), and maps the canonically shifted right half onto the right side of (M4). Conversely each finite-support element of these factors already belongs to the respective half algebra. This proves the equality without assuming a global infinite-volume vacuum unitary. All finite-interval algebras here are full type-I algebras. A normal isomorphism of full type-I factors is spatial, as follows directly from matrix units: their minimal projections map to rank-one projections, choose one vector in the image of E_00 and obtain the others by the images of E_i0. Normality makes their sum the identity strongly, so these vectors form a complete orthonormal basis; the basis-matching unitary implements the isomorphism. Consequently, after regrouping source factors,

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
* psi(x)=x^alpha, 0<alpha<1, gives the complete power-kick criterion. For the explicit reference lambda_n=(log n)^r, r>1, the exact critical exponent is alpha_c=1-1/r, unchanged by finite blocking. A complete proof of this threshold follows in Section6 below.
* psi(x)=x gives the ordinary affine mean-energy-growth gate class. It permits the data index exactly when some finite additive tensor power has bounded rank-doubling energy ratio. Thus fixed finite gain does not erase every conceivable compact-resolvent spectrum. For example e_n=exp(n)-1, n>=0, gives N_k(E)<=C_k[log(E+1)]^k and lambda_n^[k]>=exp(c_k n^(1/k)); a bounded doubling ratio would force polynomial rank growth, a contradiction.
* The separate arbitrarily-close-unit-gain class corresponds to slow variation of some block energy sequence, as proved in Section7; no fixed profile is required. It can allow operations excluded by every fixed power-sublinear profile. It must not be collapsed into any one alpha class.

The classification is for exact embedded finite-data QCAs and full auxiliary return, under explicit spatially local reversible energy budgets. It is not a universal minimal-statistic theorem or classification of all bosonic dynamics. Leading state counting can discard the needed rank-increment information, even with identical coefficients and finite Gibbs traces; the explicit countermodel in AppendixA proves this. Internal locality, gauge/parity, finite control complexity, experimental noise and arbitrary unbounded finite-time evolution remain separate physical premises.

Known imports are GNVW, normal type-I spatiality, min--max, scalar concavity/Jensen and the established mean-energy-envelope framework. The fixed-profile necessity/sufficiency and its transported consequences are proposed candidate contributions; no priority language or independent validation is justified yet.


## 6. Sharp power thresholds, with the growth and convolution proofs

Take psi(x)=x^alpha, 0<=alpha<1. The criterion (M2) forces

    lambda_n^[k]=O((log n)^(1/(1-alpha))).         (M8)

Indeed x_j=lambda_(2^j)^[k]+1 obeys x_(j+1)<=x_j+C x_j^alpha. Concavity of x^(1-alpha) gives x_(j+1)^(1-alpha)-x_j^(1-alpha)<=C(1-alpha). Sum over j and use rank monotonicity.

For the explicit reference lambda_n=(log n)^r, r>1, its Gibbs traces are finite for every beta>0 and log N(E)~E^(1/r). Each fixed k has

    log N_k(E)~k^(1-1/r) E^(1/r),
    lambda_n^[k]~(log n/k^(1-1/r))^r.              (M9)

A self-contained convolution argument suffices: the lower count takes all k individual energies <=E/k. For the upper count partition each individual energy into bins of width epsilon E, and use its cumulative count at the bin's upper edge. There are finitely many bins for each fixed epsilon,k. Concavity maximizes the sum of the k powers at equal energies, with total energy at most E+k epsilon E. The number of bins contributes O(1) in the logarithm. Let E grow, then epsilon decrease to zero. Invert the resulting monotone count to obtain (M9).

If alpha<1-1/r, (M8) contradicts (M9) for every finite k. Conversely the mean-value theorem bounds (log(2n))^r-(log n)^r by a constant times [(log n)^r+1]^(1-1/r), so k=1 satisfies (M2) at alpha=1-1/r and every larger alpha. Thus the exact critical exponent is

    alpha_c=1-1/r.                                (M10)

Energy rescaling changes constants, not this threshold. It is not claimed to follow for an arbitrary spectrum merely from a leading count of the same exponent: AppendixA refutes that tempting inference.

The unit-gain-versus-power distinction can also be seen without a spectral gap construction. For lambda_n=exp(sqrt(log n))-1, ordered energies are slowly varying, yet N_k(E)<=N_1(E)^k implies lambda_n^[k]>=exp(sqrt(log n/k))-1. No finite k has the polylogarithmic upper growth (M8), for any alpha<1. The arbitrarily-close-unit-gain construction in Section7 still works. An o(E) resource class is therefore not interchangeable with a fixed power E^alpha.

## 7. The arbitrarily-close-unit-gain limit

Instead of (M1), require for each gate and inverse, for EVERY eta>0, a finite additive c_eta with

    E_out<=(1+eta)E+c_eta.                         (M11)

This is equivalent to the corresponding affine quadratic-form bound for all states. It is stronger than mere fixed finite relative gain, and does not impose exact energy conservation. Finite words preserve it: choose small deltas so the finite product of (1+delta)'s is <=1+eta. In the exact cut decomposition, fixed-vector tests and min--max give two-sided bounds E_ceil(n/q)<=(1+eta)E_ceil(n/p)+c_eta and the reverse. For p!=q, take ranks p n or q n as appropriate and let eta decrease to zero. The result is E_ceil(c n)/E_n->1 for one fixed c>1. Iterate the ceiling map and squeeze by monotonicity to obtain every fixed rank factor a>0.

Thus a necessary condition is slow variation of the ordered energy sequence of SOME finite h^[k]:

    lambda_floor(a n)^[k]/lambda_n^[k]->1
    for every fixed a>0.                          (M12)

Finite zero-energy data degeneracy simply repeats eigenvalues finitely often and does not change this property. Conversely (M12) makes rank matching C^r tensor B to B have relative energy excess tending to zero for every finite r. The same matched-swap and exact auxiliary-cancellation construction then satisfies (M11), including its bounded-generator interpolation: its energy-basis difference |Delta|<=eta K+c_eta bounds every partial-time difference by 2|Delta|. Blocking supplies the two groups. Therefore (M12) is necessary and sufficient for every finite-data index to be implementable under (M11); otherwise only index one is implementable.

Ordinary finite collections of positive-frequency oscillators have N_k(E)~C_k E^(s k), so no finite block satisfies (M12). In contrast log N(E)~A E^delta, 0<delta<1, gives lambda_n~(log n/A)^(1/delta), so k=1 does. Finite Gibbs traces exist in both examples. No infinite-temperature trace or generic entropy-continuity theorem is used in this classification.

## Appendix A. Identical leading state counts do not preserve kick thresholds

### A1. Two references with the SAME leading density of states

Fix A=log 2. The smooth reference has ordered energies

    lambda_n^smooth=(log n/A)^2, n=1,2,... .

Then log N_smooth(E)~A sqrt(E). By the power-kick classification, it permits nontrivial finite-data transport with full auxiliary return if and only if alpha>=1/2, for the gate class G^dag K G<=K+C(K+I)^alpha and its inverse, 0<=alpha<1.

Construct another h on a direct sum of finite energy eigenspaces. For j>=2 define exact integers

    b_j=2^(2^j),     g_j=b_j/2^j.

All nonnegative integer energies e are allowed EXCEPT those strictly in the intervals (b_j,b_j+g_j). The endpoints b_j,b_j+g_j remain allowed. At every allowed positive e use multiplicity

    m_e=2^floor(sqrt(e)),

and set m_0=1. There are finitely many states below every finite energy, so h has compact resolvent and unique ground. Its Gibbs trace is finite for all beta>0 because m_e<=exp(A sqrt(e)) and the integer-energy sum converges.

The relative width g_j/b_j=2^-j tends to zero. For every large E there is an allowed e<=E with e/E->1 uniformly as E grows; if E is in a deleted interval use e=b_j. Therefore

    log N_h(E)~A sqrt(E).                          (G1)

The upper bound is log N_h(E)<=A sqrt(E)+log(E+1). The lower bound is the log multiplicity at that allowed e, equal to A sqrt(e)+O(1). Thus the two references have EXACTLY THE SAME stated leading asymptotic, including A, and normal Gibbs states at every positive temperature.

Every fixed k-fold additive tensor sum still obeys log N_(h^[k])(E)~A sqrt(k E), by the finite-bin/concavity convolution argument. Thus the asymptotically unit-gain theorem permits every finite-data index for this h already from k=1. None of this implies a power-kick implementation.

### A2. A near-plateau survives EVERY fixed tensor power

For k=1 the deleted intervals themselves give large rank-doubling gaps, and the conclusion below follows directly. Fix k>=2. Write b=b_j, g=g_j, and take

    E0=k b,       w=floor(g^2/(16 b)).             (G2)

Both g/b->0 and w/g->0. Along sufficiently large j, w tends to infinity. All k-copy states whose individual energies are <=b already have total energy <=E0. Any extra state counted between E0 and E0+w must therefore have at least one energy >=b+g, because (b,b+g) has no levels.

For any k nonnegative energies e_i with sum<=k b+w and at least one e_i>=b+g, concavity of square root bounds their total entropy exponent by

    sum sqrt(e_i)
       <=sqrt(b+g)+(k-1)sqrt(b+(w-g)/(k-1)).       (G3)

To justify the boundary value b+g: maximize the other k-1 terms at equal remaining energy. The resulting concave expression in the first energy decreases once it exceeds the mean (k b+w)/k, and b+g exceeds that mean. Hence its maximum on the constrained set occurs at b+g. If other spectral gaps remove some of these energies, the upper bound remains valid.

There is an explicit bound without an uncontrolled Taylor remainder. For |x|<=g, Taylor's theorem and the second derivative of square root give

    sqrt(b+x)<=sqrt(b)+x/(2 sqrt(b))
                         -x^2/[8(b+g)^(3/2)].     (G4)

The offsets in (G3) are g and (w-g)/(k-1), all of magnitude at most g. For j>=3, g/b<=1/8 and (1+g/b)^(3/2)<4/3. Summing (G4), retaining only the first negative square, and using w<=g^2/(16b), gives

    RHS(G3)<=k sqrt(b)+g^2/(32 b^(3/2))
                             -3g^2/(32 b^(3/2))
             =k sqrt(b)-g^2/(16 b^(3/2)).          (G5)

This bound holds for every fixed k>=2 once the stated interval/rounding conditions hold; it does not rely on a numerically fitted remainder.

The multiplicity of a fixed energy tuple is at most exp[A sum sqrt(e_i)]. There are at most (floor(E0+w)+1)^k ordered energy tuples. The states with all energies b have multiplicity m_b^k, so

    N_k(E0)>=exp[A k sqrt(b)-k A].

Consequently

    0<=N_k(E0+w)/N_k(E0)-1
      <=(E0+w+1)^k exp[k A-A g^2/(16 b^(3/2))]
      ->0.                                       (G6)

Indeed g^2/b^(3/2)=sqrt(b_j)/4^j=2^(2^(j-1)-2j), which grows faster than log b_j. Thus the entropy deficit dominates the polynomial energy-tuple prefactor. This establishes a true multiplicative near-plateau of the spectral COUNT, not just a gap in the set of possible summed energies. The two-copy summed energy support can fill gaps while the dominant multiplicities remain frozen.

### A3. Consequence for every power alpha<1

Let n_j=N_k(E0). Since the energy E0=k b occurs (put all k energies at b), the nth ordered energy is exactly lambda_(n_j)^[k]=E0. Equation (G6) implies for all sufficiently large j that N_k(E0+w)<2n_j, so

    lambda_(2 n_j)^[k]-lambda_(n_j)^[k]>w.

For every fixed alpha<1,

    w/(lambda_(n_j)^[k]+1)^alpha
       is of order b_j^(1-alpha)/(k^alpha 4^j)
       ->infinity.                               (G7)

The same conclusion for k=1 follows directly from the energy gap of width g_j, which is even larger. Thus NO finite k satisfies the power-kick increment criterion for ANY fixed alpha<1. The corresponding data indices stay nontrivial in every such power-bounded kick class.

Yet (G1) makes ordered energies slowly varying, so the larger class with arbitrarily close unit relative gain DOES implement the data shift with full auxiliary return, by the separate exact construction. Some unbounded o(E) kick rate is allowed; no fixed power E^alpha suffices.

Compare with the smooth reference: both have log N(E)~(log 2)sqrt(E) and finite positive-temperature Gibbs traces, but one has critical power exponent 1/2 and the other admits no fixed exponent below one. Leading spectral state counting therefore fails to preserve the specified quantitative operational prediction. The missing information is controlled rank-energy increments under finite additive tensor composition, not simply Hilbert-space dimension, Gibbs normality or the leading exponent/coefficient.


The gap model is an exact abstract spectrum. No ordinary-material, internal-locality, minimum hardware size or laboratory realization is claimed. Only finitely many copies are allowed at any fixed target; k cannot grow with j in (G6). The proof controls spectral COUNT plateaus, even when summed energy supports fill the one-copy gaps.

## Appendix B. A finite tensor power can activate the criterion

The finite-k quantifier is essential, not an arbitrary stabilization allowance. The following spectrum fails one-copy slow variation but satisfies it for two copies, while all Gibbs traces are finite.

### B1. An explicit finite-Gibbs reference spectrum

Let the allowed integer energy set be

    S={0} union union_(j>=0) {4^j,4^j+1,...,2*4^j}.

Set g_0=1. For each allowed positive integer e let

    L_e=floor(log_2 e)+1,
    g_e=2^floor(e/L_e).

Take H to be the Hilbert direct sum of C^(g_e), e in S, with h=e I on that summand. Thus h>=0 has compact resolvent and unique ground state. All degeneracies are exact integers. Put A=(log 2)^2. As e grows along S,

    log g_e=A e/log e [1+O(1/log e)]+O(1).          (A1)

This follows directly from L_e=(log e)/(log 2)+O(1). In particular log g_e=o(e), so Z(beta)=sum_(e in S) g_e exp(-beta e)<infinity for every beta>0: eventually g_e<=exp(beta e/2), and the remaining sum is bounded by a convergent integer-energy geometric series.

### B2. The one-copy ordered energy is not slowly varying

Let n_j=N_h(2*4^j). There are no energies strictly between 2*4^j and 4^(j+1). Consequently

    lambda_(n_j)=2*4^j,
    lambda_(n_j+1)=4*4^j.

Since 2 n_j>=n_j+1,

    lambda_(2 n_j)/lambda_(n_j)>=2.

Thus the one-copy condition lambda_(2n)/lambda_n->1 fails. In particular no energy-controlled rank matching C^2 tensor H to H with asymptotically unit relative gain exists. This is a spectral, not a coordinate, obstruction.

### B3. Two copies do have slowly varying ordered energies

We prove for the additive two-copy Hamiltonian h^[2]=h tensor I+I tensor h that

    log N_2(E) ~ A E/log E.                        (A2)

For a lower bound split large E into two cases. If floor(E) lies in an allowed band, the states with energy floor(E) in one copy and zero in the other already give log N_2(E)>=log g_floor(E)~A E/log E. Otherwise E lies, up to harmless integer rounding, in a gap [2a,4a], a=4^j. Choose e_1,e_2 in the preceding allowed band [a,2a] with e_1+e_2=floor(E). Such integers always exist. They are both a fixed positive fraction of E, between E/4-O(1) and E. Therefore (A1), uniformly over these fractions, gives

    log(g_(e1) g_(e2))
       =A(e1+e2)/log E [1+o(1)]~A E/log E.

This yields the lower bound for all large E, not just band/gap endpoints.

For the upper bound there are at most (floor(E)+1)^2 ordered energy pairs. Uniformly split each e_i<=E into small e_i<E/log^2 E and large e_i>=E/log^2 E. Small terms contribute log g_(ei)<=C E/log^2 E=o(E/log E). For large terms, (A1) and log e_i>=log E-2 log log E give

    sum_i log g_(ei)
       <=[A+o(1)] E/[log E-2 log log E]+o(E/log E)
       =[A+o(1)] E/log E.

The logarithm of the number of energy pairs is O(log E), negligible compared with E/log E. This proves the upper bound and (A2).

Inverting (A2), with t=log n, gives

    lambda_n^[2] ~ (t/A) log t.                    (A3)

Indeed substituting E=(1+-epsilon)(t/A)log t into (A2) puts log N_2(E) below/above t for sufficiently large t, then let epsilon decrease to zero. Equation (A3) implies lambda_floor(c n)^[2]/lambda_n^[2]->1 for every c>0. The two-copy criterion holds, while the one-copy criterion fails.


Consequently the original lattice permits the shift through four-site blocks using Section7, although a one-site criterion would incorrectly forbid it. This is an exact compositional counterexample, not a general claim of novelty for entropy smoothing under composition.

## 8. Established inputs, closest comparison and exact limitations

The finite-dimensional theorem used here is: one-dimensional bosonic finite-data QCAs have a multiplicative positive rational index; index one is equivalent to a finite-data circuit; two QCAs on the same data algebra with equal index differ by such a circuit; after enough blocking a prescribed index is represented by counterpropagating finite subcells. This is GNVW, not a proposed new index. See Gross, Nesme, Vogts and Werner, arXiv:0910.3675v2, https://arxiv.org/abs/0910.3675v2 ; it is also stated explicitly in Ranard, Walter and Witteveen, arXiv:2012.00741v2, Theorem4.4, https://arxiv.org/html/2012.00741v2 (that source uses the logarithmic index convention). The pure data-shift construction additionally has the direct blocking/rotation proof in Section4.

Unrestricted infinite-dimensional stabilized trivialization is direct prior art: Jones, Sopenko and Thorngren, arXiv:2608.26456v1, Proposition4.17 and Remark4.18, https://arxiv.org/html/2608.26456v1 . Their isomorphism H to H tensor H has no fixed reference-energy profile. Absorption and SWAP routing as general ideas are known. The candidate distinction here is the fixed-h, finite-block, profile-dependent necessity and sufficiency, together with the explicit consequences showing which spectral summaries fail.

Mean-energy envelopes, energy-limited maps and affine form inequalities are established: Van Luijk, arXiv:2405.10259v2, Section2 and Proposition2.11, https://arxiv.org/html/2405.10259v2 . A nonlinear mean bound is generally different from a resolved-moment form bound; the present proof uses the mean condition for necessity and constructs moment-controlled gates for sufficiency. It does not identify their full operation classes. This is also not the energy-battery implementation resource of Chiribella, Yang and Renner, arXiv:1908.10884, https://arxiv.org/abs/1908.10884 , or Yang, Renner and Chiribella, arXiv:2212.11708, https://arxiv.org/abs/2212.11708 . Local transient energy control, spatial constraints and full auxiliary return are the specified resources here.

Spectral min--max, eigenbasis matching, concavity, Jensen, regular variation and microcanonical convolution are standard mathematics. No claim of novelty for any of those ingredients, a new unrestricted QCA classification, or a new general entropy-concavification principle is made. Exact closest-priority clearance for their use in this fixed-reference energetic classification remains open.

The theorems concern exact finite-depth spatial circuits on the declared full local operator algebras. They do not classify all bosonic QCAs, noisy channels, asymptotic finite-error costs, arbitrary unbounded continuous-time Hamiltonians, or physical implementations constrained by internal locality, gauge/parity, canonical structure or finite controller complexity. The constructed generators are bounded; their reference-energy commutators can be unbounded, and no finite spectral control bandwidth is asserted. No QFT anomaly is declared removable in its actual physical operation category. No empirical numbers or observed disagreement are assumed.

Decisive review targets are (M4)--(M6), finite-word closure and min--max under the MEAN budget; the constructive full-auxiliary cancellation and original-lattice blocking; extraction of every rank factor from one nontrivial p/q; the all-fixed-k count plateau in AppendixA; and the quantifier distinction in AppendixB. Prove a counterexample or identify an exact established reduction if possible. Finite simulations do not independently establish any of these infinite-dimensional implications.


## 9. A different control category: the standard energy-continuous algebra

The next theorem uses a standard observable algebra and a directly KNOWN Gibbs-limit trace result; those are not proposed discoveries. The candidate consequence is the cut-slicing norm obstruction and its finite-time transport. These controls are different from a mean-energy-profile budget. Membership in the energy-continuous algebra is an additional uniform norm property; it is not imposed on every physical operation.

### E1. The standard energy-continuous algebra

For h>=0 with compact resolvent and Z(beta)=Tr exp(-beta h)<infinity for every beta>0, let

    A_h={a in B(H): ||exp(ith)a exp(-ith)-a||->0 as t->0}. (E1)

This is the usual norm-continuous C*-subalgebra for the energy automorphism action. Strong continuity on individual vectors is insufficient. On a finite spatial interval use A_(K_I), with K_I=sum h_j and zero-energy finite data. Tensoring with identity embeds A_(K_I) into A_(K_J) for I subset J. Write E for the norm closure of their union in the full local observable net. It is a unital C*-algebra, not the full B(H) at infinite temperature.

Smooth energy averages a_epsilon=integral f_epsilon(t)exp(ith)a exp(-ith)dt, for a smooth L1 approximate identity with L1 derivative, converge in norm to a whenever a belongs to A_h. Their commutators with h are bounded, with bound ||a|| ||f'_epsilon||_1. Thus bounded-commutator elements are norm dense in A_h. Conversely a bounded commutator implies norm continuity by its Lipschitz estimate. With a Schwartz averaging function whose Fourier transform has compact support, these smooth approximants have bounded energy-transition frequency support in the h eigenbasis. This explains the topology; it is not a claim that every physical control is band limited.

### E2. A known trace lemma and its explicit elementary proof

For a bounded a with bounded [h,a], Duhamel and Schatten Holder give

    ||[exp(-beta h),a]||_1
       <=integral_0^beta ||exp(-s h)[h,a]exp(-(beta-s)h)||_1 ds
       <=beta ||[h,a]|| Z(beta).

The Holder exponents are beta/s and beta/(beta-s); the two heat factors contribute Z(beta)^(s/beta) and Z(beta)^((beta-s)/beta). Endpoints are interpreted by operator norm. Normalized Gibbs states therefore satisfy

    |Tr rho_beta(ab-ba)|<=beta ||[h,a]|| ||b||.

Any weak-* cluster state as beta->0 is tracial on bounded-commutator elements; norm density extends traciality to A_h. It is normalized and positive. No normal trace on all B(H), faithfulness, unique limit or finite heat-capacity bound is assumed. This is the special positive-Hamiltonian case of the known spectral-triple result cited below, reproduced to make assumptions transparent.

Consequently there is NO invertible rectangular operator

    T:C^p tensor H -> C^q tensor H,

with all its finite matrix entries in A_h, when p!=q. If one existed, C*-functional calculus in M_p(A_h) would make U=T(T^dag T)^(-1/2) a rectangular unitary with entries in A_h. Extending the tracial state by the unnormalized finite matrix trace gives

    p=tau_p(U^dag U)=tau_q(U U^dag)=q,

a contradiction. In particular a Hilbert-space unitary between these two spaces has distance EXACTLY one from the rectangular A_h operators: distance below one would give an invertible T, and T=0 attains distance one. This is a norm statement, not an energy-constrained diamond-distance assertion.

### E3. Exact cut slicing survives norm limits

Represent the lattice on the incomplete tensor product determined by one chosen pure data/auxiliary ground vector at each site. This is used only to take ordinary type-I half-chain closures; it is faithful on the local net. Local observables are strongly dense in B(H_left) and B(H_right), respectively. Finite-excitation product vectors form a dense set on each half. No global Gibbs trace is needed.

Suppose a unitary V on this representation satisfies the canonical p/q cut-algebra equality for a nontrivial data countershift with auxiliary identity. Taking the half-chain von Neumann closures of that equality gives, after regrouping the crossing zero-energy data factors,

    V=W_L tensor W_R,
    W_L:C^q tensor H_left -> C^p tensor H_left,
    W_R:C^p tensor H_right -> C^q tensor H_right.  (E2)

This is the same normal type-I spatiality proof as for a finite cut. It follows from the algebra equality, not an assumption that V is a product in the original physical split.

**Lemma.** If p!=q, such a V has distance exactly one from E. In particular it cannot belong to E.

Proof. Suppose a finite-support energy-continuous operator A approximates V with ||A-V||<1. Choose unit finite-excitation vectors v,u in the source/target LEFT regrouped factors with c=<u,W_L v> satisfying |c|>||A-V||. This is possible: fix one finite-excitation v and approximate the unit vector W_L v by finite-excitation u. Enlarge a finite interval I to contain the support of A and of these vectors' non-vacuum excitations.

Slice the left factor:

    T=<u|A|v>,      ||T-c W_R||<=||A-V||<|c|.     (E3)

Thus T is invertible between the RIGHT source and target spaces. Because A,u,v have finite spatial support, T=t_I tensor Id_tail, where t_I maps C^p tensor B_I to C^q tensor B_I for a finite right interval, and invertibility of T forces invertibility of t_I.

The finite-prefix operator t_I is energy continuous. To verify this rather than assume a slice respects the action, write its right energy orbit as the left matrix element of A's TOTAL energy orbit, between the left vectors evolved by their respective left reference energies. The total orbit is norm continuous by hypothesis, while the fixed left vectors evolve strongly continuously. The resulting matrix element is norm continuous. Finite p,q then mean its individual rectangular entries belong to A_(K_BI).

The finite-prefix Hamiltonian has finite Gibbs trace at every beta>0: it is a finite tensor product of the original h with finite zero-energy data degeneracy. Section2 forbids the invertible t_I when p!=q. This contradicts (E3). Hence no such finite A is within distance one. By density the same holds for all A in E, and A=0 attains distance one. This proves the lemma. The argument requires no uniform bound on the approximants' energy commutators.

### E4. Circuit and finite-time consequences

For a finite-depth circuit of local unitaries in A_(K_X), its finite cut residual is a word in such unitaries/inverses on a finite interval and belongs to E. Half-circuit factors preserve half algebras. A nontrivial finite-data index with complete auxiliary return would therefore produce (E2), contradicting the lemma. The established finite-data GNVW reduction handles general alpha: after blocking, compose an energy-conserving finite-data circuit correction to get a canonical p/q endpoint. Index-one data circuits give the converse.

The same argument covers finite-time drives under the following precise assumptions. The spatial interaction terms H_X(t) have uniformly bounded finite range, norm and coordination; t->H_X(t) is norm continuous on the finite time interval, and H_X(t) belongs to A_(K_X) at every time. Finite-volume Hamiltonians and propagators then belong to the corresponding energy-continuous algebra, by norm Riemann/Dyson approximation and C*-closure. No uniform bound on [K_X,H_X(t)] is required.

Cut the interaction into the two halves plus the finitely many cut-crossing terms. In volume I_L, its interaction-picture cut cocycle V_L is finite support and energy continuous. Standard dimension-independent Lieb--Robinson bounds for bounded finite-range interactions make V_L converge in NORM to a quasilocal unitary V_infinity. The boundary-comparison estimate for the evolved cut term is summable (indeed exponential) in L at fixed finite time. The full infinite dynamics factors into the two half dynamics and this cut cocycle. Hence V_infinity belongs to E.

If the endpoint is alpha tensor auxiliary identity with nontrivial finite-data index, correct to the canonical p/q representative and absorb the finite-data correction into the cut factorization. Its cut unitary remains in E, yet satisfies (E2). The lemma rules it out. Conversely index-one data circuits are bounded finite-time data drives in this class. This proves the exact endpoint obstruction in finite time for ANY auxiliary reference with all positive-temperature Gibbs traces, without thermal regularity or an information-entropy-tail argument.

One may add the unbounded onsite free reference K by passing to its interaction picture. Energy continuity makes this conjugated bounded interaction norm continuous in time, preserving supports/norms and membership in A_(K_X). Arbitrary unbounded intersite hopping, merely strong time dependence, and arbitrary controls without this internal energy-norm regularity are not covered. The needed Lieb--Robinson hypotheses and cut norm convergence are standard imports, not new locality theorems.

### E5. Exposed resources and sharp boundaries

Bounded energy commutators imply (E1), so this result contains the bounded-current finite-time no-go as a special case and strengthens its spectral scope. More generally it protects the index even for some norm-energy-continuous gates that need not map every finite-energy input to finite-energy output. It is an additional operation topology, not just another mean-energy budget.

For a slow-rank spectrum with finite Gibbs traces, the mean-profile/asymptotically-unit-gain constructions implement the data shift with bounded generators. Therefore at least one required gate/generator FAILS (E1). This cannot be inferred solely from an unbounded commutator: a norm-continuous orbit can have no bounded derivative. There is a direct stronger diagnostic for the matched permutation. If its basis transition energies Delta_n are unbounded, choose t_n=pi/|Delta_n|. Then t_n->0 and

    ||exp(it_n K)P exp(-it_n K)-P||=2.

Indeed one transition basis vector acquires phase -1 and the norm difference cannot exceed two. For the log-square spectrum, rank absorption has unbounded delta(N)~2 log(r) log(N), so the explicit matched-swap construction exhibits this maximum orbit discontinuity. Arbitrarily small RELATIVE energy excess does not remove its unbounded fixed-amplitude transition frequencies.

This norm-regularity premise is strong and excludes some familiar operations. On an ordinary oscillator, a nonzero Weyl displacement has exp(itN)D(z)exp(-itN)=D(exp(it)z). Distinct displacements have norm distance two: their relative displacement is the exponential of a nonzero quadrature with real spectrum, hence its unitary spectrum is the full circle. Thus the displacement's energy orbit is not norm continuous, despite its valid finite-mean-energy/sublinear-gain bound. The theorem is a specified-control-category obstruction, not a claim that every standard laboratory operation meets its hypotheses. Ordinary unbounded linear/quadratic intersite generators require a different physical formulation.

A global endpoint commuting with the reference energy is not by itself forbidden: the ideal data shift already commutes with total auxiliary energy. The theorem requires the cut cocycle to lie in the NORM CLOSURE of finite-support energy-continuous operators, as supplied by the stated local controls. Global energy continuity without that spatial closure would be an invalid replacement premise.

The all-positive-beta trace premise matters. For h_n=a log(n+1), Gibbs traces exist only above beta_c=1/a. Rank absorption changes energy by at most a log r, so the matched gates have bounded energy commutators and belong to A_h; two-group cancellation implements the data shift in finite time. This is a genuine boundary countermodel, not a contradiction.

Equation (E1) is a uniform operator-norm condition. For compact-resolvent finite-volume h, strong continuity can be uniform on each compact set of energy-constrained input vectors while failing in full operator norm. The discontinuity witnesses necessarily escape any fixed finite energy sublevel/compact input set. No finite-energy laboratory protocol is claimed to verify a universal high-energy norm condition.



The trace input has a direct prior-art identification: Goffeng, Rennie and Usachev, *Constructing KMS states from infinite-dimensional spectral triples*, arXiv:1811.06923v1, Theorem3.22 and Remark1.1, https://arxiv.org/pdf/1811.06923v1 . The positive-reference case above is an elementary specialization. See also Goffeng, Mesland and Rennie, arXiv:1903.02463v2, Theorem2.3 and following discussion, https://arxiv.org/pdf/1903.02463v2 . Their tracial obstruction and its Cuntz-algebra consequences are known. No claim of inventing a norm-continuous subalgebra, trace construction or C*-functional-calculus argument is made.

For the finite-time step use the established dimension-independent locality/boundary estimates of Nachtergaele, Sims and Young, arXiv:1810.02428v2, Theorems3.1,3.4,3.5, https://arxiv.org/pdf/1810.02428v2 . In the present bounded finite-range model they yield norm convergence of the cut cocycle. Arbitrary unbounded intersite terms are outside the theorem.

Additional decisive review targets are the infinite-half type-I closure, selection of the finite-excitation slice in (E3), invertibility and energy continuity of its finite prefix, the exact distance-one assertion, and the finite-time cut-cocycle factorization. This theorem does NOT identify energy continuity with a mean-energy bound; the Weyl displacement example explicitly distinguishes them. An exact prior reduction subsuming the QCA consequence would remove its novelty claim without changing the validity of the established trace lemma.


## 10. Completion: the exact energy-continuous endpoint criterion without Gibbs assumptions

### C1. Statement

Let h>=0 be any infinite-dimensional compact-resolvent onsite reference, with zero ground energy, on the uniform bosonic data/auxiliary lattice. No partition-function assumption is imposed. Use A_(K_I), the standard norm-energy-continuous algebra on a finite interval, and E, its spatially quasilocal norm closure, as defined in Section9 above.

The condition is

    For some finite k>=1,
    sup_n [lambda_(2n)^[k]-lambda_n^[k]]<infinity.  (C1)

Then the following are equivalent:

1. At least one nontrivial finite-data QCA index can be implemented with full auxiliary return by finite-depth local energy-continuous gates.
2. Every finite-data QCA can be so implemented.
3. At least one nontrivial finite-data QCA index can be implemented with full auxiliary return by a finite-time drive of the bounded finite-range, norm-time-continuous, locally energy-continuous interactions specified in Section9.
4. Every finite-data QCA can be so implemented in finite time.
5. Condition (C1) holds.

If (C1) fails for every finite k, only index-one data QCAs are implementable in either operation class. The norm-distance-one cut obstruction also holds in this general protective case. This is not a classification of every infinite-dimensional QCA or unbounded intersite Hamiltonian.

### C2. Energy-continuous rectangular unitaries can be smoothed without losing invertibility

Let K_s=I_p tensor b and K_t=I_q tensor b for a finite-block Hamiltonian b. Suppose U:C^p tensor B->C^q tensor B is a rectangular Hilbert-space unitary with norm-continuous energy orbit exp(itK_t)U exp(-itK_s). Smooth that orbit using an L1 approximate identity with L1 derivative. The resulting T_epsilon converges to U in norm and its energy intertwining commutator

    D=K_t T_epsilon-T_epsilon K_s

is bounded. The adjoint has the corresponding bounded reverse commutator. For small epsilon, T_epsilon is invertible and A=T_epsilon^dag T_epsilon>=a I for some a>0.

The polar unitary P=T_epsilon A^(-1/2) has a bounded energy intertwining commutator too. Here is an explicit estimate, avoiding an unproved inverse-closure assertion. With T=T_epsilon,

    [K_s,A]=T^dag D-D^dag T,
    ||[K_s,A]||<=2||T||||D||.

Use

    A^(-1/2)=(1/pi) integral_0^infinity t^(-1/2)(A+t)^(-1)dt.

The resolvent commutator identity and the integral give

    ||[K_s,A^(-1/2)]||
       <=||[K_s,A]||/(2 a^(3/2)).

Consequently

    ||K_t P-P K_s||
       <=||D||/sqrt(a)+||T||^2||D||/a^(3/2)<infinity. (C2)

These identities first hold on the reference domains; bounded commutators and resolvent calculus extend them, preserving the domains. Thus P has bounded absolute additive energy difference between its source and target. Norm approximation need not preserve this bound uniformly; finiteness for ONE sufficiently close smoothed polar unitary is enough.

More generally an invertible rectangular energy-continuous T has an energy-continuous polar unitary by C*-functional calculus, and then the preceding smoothing applies. Therefore existence of an invertible energy-continuous rectangle implies existence of a bounded-kick rectangular UNITARY on the same finite prefix.

### C3. Necessity for both strict circuits and finite-time cut limits

For a canonical p/q data countershift, the exact cut algebra factors the cut unitary as W_L tensor W_R in the regrouped left/right factors. For a strict circuit the cut word is finite support and energy continuous. For the stated finite-time drive its cut unitary lies in E by the norm Lieb--Robinson boundary approximation.

Take a finite-support energy-continuous approximation A to that cut unitary with error less than one. Choose finite-excitation left vectors u,v with c=<u,W_L v> larger in modulus than that error. The same slice proof gives

    T=<u|A|v>=t_I tensor Id_tail,
    ||T-c W_R||<|c|.

It is invertible, and its finite prefix t_I is an invertible energy-continuous rectangle C^p tensor B_I->C^q tensor B_I. The continuity proof uses the total energy orbit of A between strongly evolved left vectors; no finite-dimensional entropy or global Gibbs trace is introduced.

By Section2 there is a bounded-kick rectangular unitary on that prefix. Min--max therefore gives

    |E_ceil(n/q)-E_ceil(n/p)|<=B0<infinity

for the ordered energies of K_BI. For p!=q, take ranks p n or q n and iterate the resulting fixed-factor rank bound until it dominates rank doubling. This yields E_(2n)-E_n<=l B0. Removing the fixed zero-energy data multiplicity proves (C1) for a finite additive tensor power of the original h.

The general finite-data QCA reduces to this canonical p/q case by its established GNVW data circuit correction; these corrections are exactly energy continuous. Thus both operation classes force (C1). If (C1) fails for all k, the identical slice argument forbids ANY approximant to the exact canonical cut unitary within norm distance below one, so its distance to E is exactly one (zero attains one).

### C4. Sufficiency and actual resources

Condition (C1) is the bounded-kick case of the spectral rank-increment criterion. Rank matching C^r tensor B to B, for B with Hamiltonian h^[k], then has a bounded absolute energy excess, for every finite r. The two-group matched counterflow followed by ordinary reverse auxiliary counterflow implements a data shift with full auxiliary identity in six microlayers. Spatial blocking supplies the groups from existing sites. Original-site rotation and GNVW corrections give all finite-data QCAs.

Every matched swap P has bounded [K,P], since P^dag K P-K is bounded and P is unitary. The bounded generator proportional to I-P is therefore energy continuous. A smooth external-time ramp of that generator implements each layer in finite time while preserving its local support; data corrections have zero reference-energy commutator. Thus the same construction belongs to the specified finite-time class. This proves all equivalences.

In particular energy-continuous control and uniformly bounded-kick control have the SAME exact finite-data routing capability, despite being different operation classes. Finite Gibbs traces at all positive beta force failure of (C1) for every k, so the earlier trace obstruction follows. A Hagedorn threshold alone does not decide (C1); the ordered rank increments do.

### C5. Closest coarse-operator literature and significance boundary

Energy-continuous operators are norm limits of bounded energy-transition-band operators, by smooth averaging with compact Fourier support. This is closely related to established band-dominated/uniform Roe operator algebras; no new algebra or paradoxical-compression principle is being named as a discovery.

Ara, Li, Lledo and Wu, *Amenability and uniform Roe algebras*, arXiv:1706.04875v2, Theorems2.6 and4.9, proves equivalences among amenability, traces, absence of proper infiniteness and absence of unital Leavitt subalgebras for metric spaces with BOUNDED GEOMETRY. The primary statement and definition were inspected. The natural energy-rank metric |E_n-E_m| (or a boundedly equivalent genuine metric separating degeneracies) need not have bounded geometry: an energy window of fixed width can contain arbitrarily many states. Our high-density examples do violate that premise. Therefore one cannot silently apply that exact theorem here; failure of its premise is NOT evidence of novelty. More general coarse/inverse-semigroup operator-algebra results may still subsume parts of the classification and require exact comparison.

The candidate remaining contribution is the explicit spectral/rank criterion transported through spatial cut factorization and auxiliary cancellation into the stated QCA/finite-time capability. It may be a synthesis/corollary of established structures rather than a foundational new theorem. The fine-gap and finite-composition countermodels remain precise deductions to test against that literature. Priority and independent correctness gates are open; no S6 or universal physical-control claim is made.


The primary coarse-algebra comparator is Ara, Li, Lledo and Wu, arXiv:1706.04875v2, Theorems2.6 and4.9, https://arxiv.org/pdf/1706.04875v2 . The bounded-geometry condition was checked and must not be dropped silently. Its failure in high-density spectra is a hypothesis distinction, not originality evidence. For the ordinary oscillator the identification of rotationally continuous operators with band-dominated matrices is also explicitly established by Robert Fulsche, *Rotationally-Continuous Operators on the Fock Space*, Theorem2.3, published9September2026, https://link.springer.com/article/10.1007/s00020-026-02866-6 . No new norm-continuous algebra or general paradoxicality theorem is claimed.

The additional decisive review target is whether smoothing and the polar estimate (C2) really preserve the required rectangular reference domains and bounded commutator, and whether that supplies necessity of (C1) from the quasilocal slice without any uniform current bound or Gibbs trace. The converse uses the already explicit bounded-kick six-layer construction. If established coarse-operator/Leavitt-module results directly subsume this transport, identify their exact hypotheses and reduction.
