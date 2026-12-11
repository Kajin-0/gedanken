# Exact cut absorption and energetic index obstruction — working R1

2026-12-11 UTC. Proposed proof, not independently reviewed or originality-cleared. This is a distinct representation of the same parent question: use exact boundary operator algebras rather than entropy continuity. It resolves a previously open bounded-kick formulation within the stated circuit model. The type-I spatial-isomorphism fact, min--max principle and finite-dimensional GNVW reduction are established imports, not novelty claims.

## 1. A cut unitary must absorb the boundary data factors

Take a canonical counterpropagating finite-data QCA: a p-dimensional subcell shifts right, a q-dimensional subcell shifts left, and all other data and the entire auxiliary algebra return. p,q are positive integers; q=1 gives a pure right shift. Choose a spatial cut, and factor a putative finite-depth circuit as

    U=(U_L tensor U_R)V,

with V supported on a finite interval I, as in THERMAL_FLOW_PROOF_R1.md. This is an identity of local automorphisms; no global vacuum representation is required. Half circuits preserve the corresponding full half-chain algebra. Consequently the target action determines V's action on that algebra.

Remove the two crossing subcells from the remaining finite left/right Hilbert spaces A,B. Input and output factorizations on I are

    H_L=C^p tensor A,       H_R=C^q tensor B.

The reference energies are zero on these finite data factors. Let K_A,K_B>=0 include all other reference energies and have ground energy zero. Intersect the half-chain algebra equality with the finite local algebra B(H_I); outside I, V is the identity. The right-half equality becomes

    V^dag [I_(C^p A) tensor B(C^q B)] V
       = B(C^p) tensor I_A tensor I_(C^q) tensor B(B). (C1)

In the source regrouping (A tensor C^q) tensor (C^p tensor B), the right side is the complete second type-I factor. A normal isomorphism between full type-I factors is spatial. Therefore (C1) forces, up to regrouping and phases,

    V=W_L tensor W_R,
    W_L:C^q tensor A -> C^p tensor A,
    W_R:C^p tensor B -> C^q tensor B,               (C2)

where W_L,W_R are Hilbert-space unitaries between the indicated spaces. To see the last step explicitly, first implement the right-factor isomorphism by W_R. Compose V with its inverse on that factor. The resulting unitary commutes with every operator on the second factor, so is W_L tensor I. This argument is valid for finite or separable infinite factors. If their dimensions do not permit either unitary, existence already fails. It uses the FULL auxiliary algebra, not the return of one initialized auxiliary state.

## 2. Bounded energy kicks cannot hide a nontrivial data index

Suppose each original gate G has a finite bounded absolute reference-energy difference G^dag K G-K on its support. Inverses have the same norm and finite words retain a finite bound. Thus for some B0<infinity,

    ||V^dag K_I V-K_I||<=B0.                       (C3)

In the source regrouping of (C2), define quadratic-form differences

    X=W_L^dag(I_p tensor K_A)W_L-I_q tensor K_A,
    Y=W_R^dag(I_q tensor K_B)W_R-I_p tensor K_B.

Their sum is X tensor I+I tensor Y, and (C3) bounds its absolute value by B0. These forms are well-defined on the source form domains: a finite-energy product input has a finite-energy output under V; positivity and the product form (C2) imply finite energy for each output factor. Applying the same observation to V^-1 establishes the reverse domain inclusion.

Fix a normalized finite-energy vector in the first factor. The product-vector inequality from (C3) gives a finite upper and lower bound for every expectation of Y. Hence Y extends to a bounded self-adjoint operator; similarly X does. Both comparisons have operators with the same zero ground energy on each side. Testing on a source ground vector and on the inverse image of a target ground vector proves

    inf X<=0<=sup X,       inf Y<=0<=sup Y.

Since sup(X tensor I+I tensor Y)=sup X+sup Y and likewise for infima, (C3) then implies ||X||,||Y||<=B0. A finite bound, without this sharper constant, is already sufficient below.

Assume Z_B(beta)=Tr exp(-beta K_B) is finite for EVERY beta>0. The source Hamiltonian for W_R has Gibbs trace p Z_B(beta), while its target has q Z_B(beta). By min--max, a bounded form perturbation of norm <=B0 changes each ordered eigenvalue by at most B0. Summing their exponentials yields

    exp(-beta B0) p Z_B(beta)
       <=q Z_B(beta)<=exp(beta B0) p Z_B(beta).

Cancel the finite nonzero trace:

    |log(p/q)|<=beta B0, for every beta>0.           (C4)

Let beta decrease to zero. Necessarily p=q. This proof requires no uniform bound on beta E_beta or on heat capacity, and no entropy continuity theorem.

**Scoped conclusion.** For arbitrary nonnegative compact-resolvent auxiliary Hamiltonians with finite Gibbs trace at every positive temperature, bounded-additive-energy-kick finite-depth circuits cannot implement a nontrivial finite-data GNVW index while returning the full auxiliary algebra. Conversely index-one finite-data QCAs are finite data circuits with zero auxiliary energy kick. The general finite-data statement imports the usual GNVW reduction, after finite blocking/data circuit corrections, to the canonical p/q countershift. Such corrections do not change auxiliary energy, and finite blocking preserves finite Gibbs traces.

This is stronger in spectral scope than the earlier entropy proof, but applies to a narrower gate class. The binary-tower and stretched-exponential constructions have UNBOUNDED sublinear kicks; they do not refute it. Fixed squeezing has an unbounded energy difference too. Ordinary energy-conserving gates satisfy it, but exact conservation is unnecessary. Exponential of noncommuting operators is not assumed operator monotone: (C4) uses eigenvalue min--max.

If the Gibbs trace exists only above an inverse-temperature threshold beta_c>0, the same argument gives B0>=|log(p/q)|/beta_c by taking beta down to beta_c. This is only a necessary condition. No full-QCA construction saturating it, or sufficiency at a Hagedorn threshold, is claimed. If only one positive-temperature trace exists, one obtains its finite-beta lower bound rather than impossibility.

## 3. A necessary spectral condition for the larger gain class

Now weaken (C3) to asymptotically unit relative energy gain, in both directions, as in the earlier theorem. Product-vector tests in (C2), fixing a finite-energy vector in the other factor, imply for every eta>0

    W_R^dag(I_q tensor K_B)W_R
       <=(1+eta)(I_p tensor K_B)+c_eta,

and the reverse comparison for W_R^-1. The constants may depend on the fixed vector and eta but are finite. Tensoring and finite circuit words preserve this class, as already proved.

Let E_n be the ordered eigenvalues of K_B, including multiplicity. Min--max gives

    E_ceil(n/q)<=(1+eta)E_ceil(n/p)+c_eta,
    E_ceil(n/p)<=(1+eta)E_ceil(n/q)+c'_eta.          (C5)

If p!=q and K_B is infinite dimensional, E_n tends to infinity. Divide (C5) by the relevant diverging energies, then let eta decrease to zero. With c=max(p/q,q/p)>1 this implies

    E_floor(c n)/E_n ->1.                          (C6)

Harmless integer roundings are controlled by monotonicity; for example squeeze them between nearby fixed multiples. Iterating this relation and using monotonicity shows

    E_floor(a n)/E_n ->1 for every a>0.             (C7)

Thus the ordered energy sequence on the finite cut block B must be slowly varying as a function of Hilbert-space rank, in the standard regular-variation terminology. This is a NECESSARY condition for erasing any nontrivial finite-data index in the declared larger gate class. It is not yet a sufficient condition. In particular a finite polynomial upper bound on N_B(E) rules it out: (C7) implies E_n grows more slowly than n^epsilon for every epsilon>0 (iterate a fixed factor with ratio eventually below a^epsilon), whereas N_B(E)<=C(1+E^P) implies E_n is at least order n^(1/P).

The block B, not necessarily one unblocked site, is the object constrained in (C7). Tensor-product convolution can regularize irregular spectra; no unsupported inference from a blocked spectrum to a single-site spectrum is made. In the regular power-law regime every finite block fails (C7), agreeing with the entropy obstruction. The stretched-exponential spectra satisfy it and have a separate explicit construction. Intermediate/irregular slow-rank cases remain open.

## 4. Historical failed shortcut; subsequently resolved by a different composition

Update 2026-12-11: the standalone spectral-criterion Revision B now proves sufficiency using two block auxiliary groups and catalytic counterflow cancellation. The direct single-group digit argument below still fails for the stated reason; its failure did not imply impossibility. The previous open-sufficiency status is superseded.

### Why the direct shortcut failed

Slow variation allows rank matching C^d tensor H to H with arbitrarily small relative energy gain. That local absorption is necessary, but does not automatically implement a spatial data shift with auxiliary identity. An ordinary encoded-digit swap leaves a counterpropagating internal digit. A folded infinite SWAP array also mixes digits between physical sites; controlling the highest digit at each site does not control the SUM of nonlinear site energies. Splitting one high-rank occupation can produce two outputs of comparable energy, or merging can do the reverse. The additive tower construction avoids this through additive internal weights. This failure is a missing compositional premise, not a refutation of (C7) or a proof that every slowly varying spectrum works.

## 5. Remaining obligations and significance

Hostile audit (C1), the normal spatial-isomorphism step, form domains and the reduction to p/q before promotion. Compare existing energetic-index, quantum Hilbert-hotel and type-I support-algebra literature at the exact hypotheses; lack of a search hit is not novelty evidence. No full infinite-dimensional index classification, continuous-time theorem, minimum physical work law, independent validation, or S6 significance is assigned. The benefit of this formulation is an exact obstruction in a spectral regime where the previous entropy technique genuinely fails, plus a necessary rank-spectrum condition exposing a compositional gap.
