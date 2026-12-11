# Counterpropagating channel criterion — working revision R1

2026-12-11 UTC. Provisional exact mathematical classification within the gate model of THERMAL_FLOW_PROOF_R1.md. No independent validation or cleared priority. Natural logarithms and a fixed energy unit; frequency ratios and the equalities below are independent of that unit.

## 1. Target and proposed sharp criterion

Every site has two designated channels

    H_R=C^(d_R) tensor Fock^(m_R),
    H_L=C^(d_L) tensor Fock^(m_L),

with reference energies K_R=sum_a omega_(R,a) N_a and K_L=sum_b omega_(L,b) N_b, and zero energy on the finite factors. All frequencies are strictly positive and the numbers of modes are finite. The desired automorphism shifts the entire R channel one site right and entire L channel one site left. It returns no omitted auxiliary channel. Gates obey the two-direction relative-form condition (1) in the companion proof, on their actual finite spatial supports.

**Criterion.** A finite-depth circuit of these gates implements this target if and only if

    m_R=m_L=m,       d_R/product_a omega_(R,a)
                        = d_L/product_b omega_(L,b).       (11)

For m=0 this reduces to d_R=d_L. No fixed gate count or allowed Gaussian hardware class is built into the necessity statement. The construction uses three spatially disjoint microlayers, possibly highly nonlinear spectral permutations.

## 2. Necessity: transported thermal information

Purify the product Gibbs state on both channel types as in the companion proof. The shift crosses one R input-reference pair to the right and one L pair to the left. Thus

    chi_beta = log(d_R/d_L)
       +sum_a s(beta omega_(R,a))-sum_b s(beta omega_(L,b)), (12)
    s(u)=u/(exp u-1)-log(1-exp(-u)).

The oscillator entropy obeys s(u)=1-log u+O(u^2) as u->0. The companion proof shows that every allowed finite-depth circuit has chi_beta->0. If m_R!=m_L, (12) diverges logarithmically and cannot tend to zero. If the mode counts match, its limit is

    log[ (d_R/product omega_R)/(d_L/product omega_L) ],

which must vanish. This proves (11). It is not enough to compare only Hilbert-space cardinalities: both channels may be infinite-dimensional and abstractly isomorphic even when this condition fails.

## 3. Counting spectra supplies a constructive converse

For m>0 the counting function, including multiplicities, of K_R is

    N_R(E)=d_R #{n in N_0^m: sum_a omega_(R,a)n_a<=E}
          ~ d_R E^m/(m! product_a omega_(R,a)).      (13)

One direct proof places unit cubes at the lattice points in the simplex. Write S_R=sum omega_(R,a), and c=d_R/(m! product omega_R). The union contains the positive-orthant simplex of energy E, because the integer floor of each point is admitted, and is contained in the simplex of energy E+S_R. Thus the stronger inequalities

    c E^m <= N_R(E) <= c(E+S_R)^m                  (13a)

hold for every E>=0; similarly on L. This proof allows arbitrary incommensurate frequencies; no rational approximation is substituted.

List an orthonormal eigenbasis of each channel in nondecreasing energy, resolving ties by a fixed deterministic order. Write its nth energy as E_R(n),E_L(n), with n starting at one, and q_n=(n/c)^(1/m). Equation (13a) proves

    q_n-S_R <= E_R(n) <= q_n,
    q_n-S_L <= E_L(n) <= q_n.

In particular -S_L<=E_L(n)-E_R(n)<=S_R UNIFORMLY in n, a stronger statement than ratio convergence. Define the unitary W:H_R->H_L by matching these eigenvectors by rank. Its spectral discrepancy is a bounded self-adjoint operator. In particular, for every eta>0, the diagonal inequalities

    W^dag K_L W <= (1+eta)K_R+c_eta,
    W K_R W^dag <= (1+eta)K_L+c'_eta               (14)

follow after enlarging constants to cover the finitely many low-energy exceptions. Degeneracy and zero ground energy cause only finitely many exceptions. Consequently W preserves the energy form domains in both directions with arbitrarily small relative excess. This is a spectral construction, not a smooth canonical transformation or a claim of finite control complexity.

Define the matched swap on H_R tensor H_L by

    S_W(a tensor b)=W^dag b tensor W a.

It is a unitary involution. Its energy pullback is

    S_W^dag(K_R tensor I+I tensor K_L)S_W
       =W^dag K_L W tensor I+I tensor W K_R W^dag.

Equation (14) proves that S_W is an allowed gate. More strongly, on a pair of rank-labeled eigenstates the total energy change is delta(n_R)-delta(n_L), where delta(n)=E_L(n)-E_R(n) belongs to [-S_L,S_R]. Thus

    ||S_W^dag(K_R+K_L)S_W-(K_R+K_L)|| <= S_L+S_R. (15)

This is an operator-norm bound on an unbounded Hamiltonian difference, obtained on the common eigenbasis and extended as a bounded operator. First apply S_W within every site. Next apply the same matched swap to L_j and R_(j+1). These pairs are disjoint as channel factors and commute, but their spatial supports overlap; split them into even/odd bonds to obtain two disjoint spatial layers. Following the factors gives

    R_(j+1),final = R_(j),initial,
    L_(j),final   = L_(j+1),initial.

The W and W^dag cancel exactly on every transported quantum state, including arbitrary entanglement. Hence three physical microlayers implement the target exactly, not only on energy eigenvectors. For m=0 and d_R=d_L an ordinary swap gives the same construction. Therefore the criterion is also sharp in the SMALLER class of gates with bounded additive energy change.

Each matched swap is an involution, so it can be generated in a duration tau by H=(pi/(2tau))(I-S_W), of norm at most pi/tau. Its only off-diagonal transitions in the reference-energy basis change energy by at most S_L+S_R. The interpolation exp(-itH) has energy-change norm at most 2(S_L+S_R), because both S_W^dag K S_W-K and [K,S_W] have norm at most S_L+S_R. This supplies bounded local generators and bounded reference transition energies; it does not bound control description complexity, matrix sparsity or hardware realization. This completes the proposed sharp subclass criterion with an explicit stronger resource guarantee.

## 4. A completely explicit digit conversion

Take d_R=d>=2, one R oscillator of frequency d omega, d_L=1, and one L oscillator of frequency omega. Then

    W|a,n>_R=|d n+a>_L,     a=0,...,d-1.

The energy discrepancy is exactly a omega. For a matched swap on two such channels, the change of K_R+K_L is omega(a_R-a_L), in magnitude at most (d-1)omega. The gate and its inverse therefore have bounded additive energy changes, stronger than the asymptotic condition. The three-layer circuit moves the data qudit and fast oscillator right and the slow oscillator left. Their thermal information currents satisfy

    log d+s(beta d omega)-s(beta omega)->0.

If a qudit energy a omega is included, the two channel spectra match exactly and the matched swaps conserve that total reference energy exactly. That variant uses a different data Hamiltonian; it is not identity return of an auxiliary and does not evade an earlier one-excitation no-go. The compensating left-moving oscillator remains an explicit operational output.

## 5. Boundaries that must not be erased

- Equal leading spectral coefficients do not mean exact equality of thermal partition functions at finite beta. The permitted gate condition is asymptotic, not exact energy conservation.
- Equal volume is not a Gaussian/symplectic equivalence theorem. W may reorder arbitrarily complicated occupation patterns. No physical implementation time, controller bandwidth, experimental energy efficiency or polynomial gate synthesis is claimed.
- The explicit interpolation bounds reference transition energies and abstract generator duration/norm. It does not establish a calibrated laboratory controller, a finite gate description or a few-body polynomial Hamiltonian. Those are distinct resources.
- No minimum auxiliary-mode claim follows for arbitrary encoded operations. A single ordinary oscillator contains a low binary digit: shifting that digit opposite to a data qudit can compensate information flow without shifting a whole oscillator mode. Criterion (11) concerns the prescribed complete-channel shifts. Auxiliary identity return is a different target and remains obstructed.
- This is a prescribed two-channel flow classification. Necessity applies to arbitrary finite-depth circuits in the gate class; sufficiency is an explicit construction. General non-product bosonic QCAs, generic continuous-time drives and a norm-closed topological classification remain open.
- The finite-dimensional index and symmetry-protected character-flow literature must be compared at exact hypotheses. The old digit dictionary and matched-swap routing are not novelty claims. The candidate residual is the sharp energetic equivalence criterion for unbounded product channels and its proof via thermal regularity plus spectral counting.
