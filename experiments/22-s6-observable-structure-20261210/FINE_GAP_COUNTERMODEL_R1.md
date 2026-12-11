# Identical leading state counts, incompatible kick thresholds — R1

2026-12-11 UTC. Proposed complete countermodel proof, awaiting independent challenge and priority clearance. This attacks the tempting inference that log N(E)~A E^delta alone determines the minimum power-sublinear energy kick. It does not refute the asymptotically unit-gain spectral criterion: the latter permits both references below. It exposes finer compositional spectral information required by a specified resource class.

## 1. Two references with the SAME leading density of states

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

## 2. A near-plateau survives EVERY fixed tensor power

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

## 3. Consequence for every power alpha<1

Let n_j=N_k(E0). Since the energy E0=k b occurs (put all k energies at b), the nth ordered energy is exactly lambda_(n_j)^[k]=E0. Equation (G6) implies for all sufficiently large j that N_k(E0+w)<2n_j, so

    lambda_(2 n_j)^[k]-lambda_(n_j)^[k]>w.

For every fixed alpha<1,

    w/(lambda_(n_j)^[k]+1)^alpha
       is of order b_j^(1-alpha)/(k^alpha 4^j)
       ->infinity.                               (G7)

The same conclusion for k=1 follows directly from the energy gap of width g_j, which is even larger. Thus NO finite k satisfies the power-kick increment criterion for ANY fixed alpha<1. The corresponding data indices stay nontrivial in every such power-bounded kick class.

Yet (G1) makes ordered energies slowly varying, so the larger class with arbitrarily close unit relative gain DOES implement the data shift with full auxiliary return, by the separate exact construction. Some unbounded o(E) kick rate is allowed; no fixed power E^alpha suffices.

Compare with the smooth reference: both have log N(E)~(log 2)sqrt(E) and finite positive-temperature Gibbs traces, but one has critical power exponent 1/2 and the other admits no fixed exponent below one. Leading spectral state counting therefore fails to preserve the specified quantitative operational prediction. The missing information is controlled rank-energy increments under finite additive tensor composition, not simply Hilbert-space dimension, Gibbs normality or the leading exponent/coefficient.

## 4. Boundaries and falsifiers

The construction is an exact abstract microscopic spectrum; no ordinary oscillator/metal/internal-locality implementation is asserted. g_j is a spectral gap width, not a degeneracy; m_e is the degeneracy. Only finitely many copies and finite-depth spatial operations are allowed at each fixed target; k cannot grow with j inside the asymptotic. The cutoff count calculation is not a numerical proof of (G6).

Attack especially the maximum in (G3), the explicit second-derivative bound (G4)--(G5), the exponential-vs-polynomial comparison in (G6), and the translation from a count plateau to rank-doubling gaps. The apparent route “leading density-of-states exponent sets minimum kick exponent” is refuted under these precise assumptions. It could reopen with quantitative local regularity assumptions on spectral counting gaps/increments, not by repeating the same leading-asymptotic hypothesis.
