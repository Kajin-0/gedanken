# Composition activates an energetically unavailable local absorption — R1

2026-12-11 UTC. Complete proposed countermodel/deduction, not independently validated or priority-cleared. This shows why the finite tensor-power quantifier in the spectral criterion is load bearing. Microcanonical smoothing/concavification under composition is an established mechanism; no novelty is claimed for that general idea. The scoped candidate deduction is its exact consequence for energy-constrained data transport with full auxiliary return.

## 1. An explicit finite-Gibbs reference spectrum

Let the allowed integer energy set be

    S={0} union union_(j>=0) {4^j,4^j+1,...,2*4^j}.

Set g_0=1. For each allowed positive integer e let

    L_e=floor(log_2 e)+1,
    g_e=2^floor(e/L_e).

Take H to be the Hilbert direct sum of C^(g_e), e in S, with h=e I on that summand. Thus h>=0 has compact resolvent and unique ground state. All degeneracies are exact integers. Put A=(log 2)^2. As e grows along S,

    log g_e=A e/log e [1+O(1/log e)]+O(1).          (A1)

This follows directly from L_e=(log e)/(log 2)+O(1). In particular log g_e=o(e), so Z(beta)=sum_(e in S) g_e exp(-beta e)<infinity for every beta>0: eventually g_e<=exp(beta e/2), and the remaining sum is bounded by a convergent integer-energy geometric series.

## 2. The one-copy ordered energy is not slowly varying

Let n_j=N_h(2*4^j). There are no energies strictly between 2*4^j and 4^(j+1). Consequently

    lambda_(n_j)=2*4^j,
    lambda_(n_j+1)=4*4^j.

Since 2 n_j>=n_j+1,

    lambda_(2 n_j)/lambda_(n_j)>=2.

Thus the one-copy condition lambda_(2n)/lambda_n->1 fails. In particular no energy-controlled rank matching C^2 tensor H to H with asymptotically unit relative gain exists. This is a spectral, not a coordinate, obstruction.

## 3. Two copies do have slowly varying ordered energies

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

## 4. Transport consequence and exact resource boundary

Apply the cut-absorption necessity and two-group cancellation construction in the standalone spectral-criterion proof. Grouping four existing auxiliary sites into two groups of two supplies B1,B2 with Hamiltonian h^[2]. Rank matching C^r tensor B to B is admissible for any finite r. Matched counterflow of data+B1 against B2, followed by the reverse ordinary counterflow of B1 against B2, implements a data shift and returns ALL original auxiliary operators. Finite-data GNVW corrections recover the specified original-site data shift from the blocked representative. Hence all finite-data indices can be implemented in the asymptotically unit-gain gate class on the ORIGINAL one-auxiliary-per-site lattice.

A criterion examining only one-site slow variation would incorrectly forbid this example. The actual finite-block criterion permits it. This is not a claim that extra physical auxiliaries were added, or that a data shift with initialized-only auxiliary return suffices. Spatial finite-range composition itself supplies the necessary spectral completion.

Every positive-temperature Gibbs trace is finite, so the separate bounded-additive-kick theorem forbids the SAME endpoint in that stricter class. The constructed gain-one gates must have unbounded high-energy kicks. No efficient implementation, ordinary metal/oscillator realization, minimum block size for arbitrary circuits, or laboratory prediction is asserted. The example isolates a mathematical information-flow capability under an explicit operation class.

## 5. Falsifiers and remaining questions

Check the band-gap quantifiers and integer endpoints, the uniform upper/lower counting estimates, inversion of (A2), and the actual full-auxiliary cancellation. Finite exact convolution counts test endpoints and constants but cannot prove the asymptotic. Whether this particular activation construction or the resulting energetic-QCA criterion has an exact prior reduction remains open. The initial one-copy obstruction was real for local rank absorption; it did not survive the larger admissible spatial composition. This is a concrete reason to retain the compositional closure of a representation rather than a single-system boolean property.
