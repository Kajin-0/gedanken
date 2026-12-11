# Thermal entropy flow under local energy constraints — working revision R1

2026-12-11 UTC. Complete proposed scoped derivation, not independently validated or priority-cleared. Natural logarithms, k_B=hbar=1. The energy used below is an explicitly specified local reference Hamiltonian; no bound on total experimental/controller work is inferred. Time is not used in the finite-depth theorem.

## 1. Systems, gate class, and target

Sites j in Z carry finite data C^d and a fixed finite number s of ordinary oscillators. The reference on a finite interval X is

    K_X=sum_(j in X,a=1..s) omega_a N_(j,a),   omega_a>0,

with zero energy on data. Bounded data splittings do not change the gate condition below. The Gibbs state is the maximally mixed data state times oscillator Gibbs states. Every finite-X Gibbs state has finite energy and entropy. Frequencies are calibrated physical parameters; changing all energy units rescales beta and frequencies inversely, without changing the ratio conditions later.

A local unitary G on X is allowed if, for every eta>0, there are finite c_(eta,G),c_(eta,G^-1) such that as quadratic forms

    G^dag K_X G <= (1+eta)K_X+c_(eta,G) I,
    G K_X G^dag <= (1+eta)K_X+c_(eta,G^-1) I.       (1)

This is asymptotically unit relative energy gain, with no uniform additive bound as eta goes to zero. It is stronger than a fixed multiplicative energy-growth bound kappa>1. It allows bounded additive energy changes and sublinear changes. It imposes no exact symmetry, Gaussianity, finite description complexity, or polynomial degree. A finite-depth spatial circuit consists of finitely many layers of disjoint finite-interval gates with uniformly bounded interval length. Constants need only be finite for gates in the finite causal region of the cut; translation invariance is unnecessary.

The main obstruction concerns an endpoint alpha tensor Id_aux, where alpha is a finite-dimensional 1d QCA on the data. The full auxiliary operator algebra is returned, not merely one prepared auxiliary state. The proposed result is

    Such a circuit exists iff ind_GNVW(alpha)=1.     (2)

Only the embedded finite-dimensional QCA class is classified in (2). The finite-dimensional GNVW classification and its chiral mutual-information formula are imported standard theorems. The derivation below gives the additional unbounded-site gate obstruction. For the right shift of d-level data, the logarithmic index is log d.

## 2. The gate condition closes under finite words

Tensoring a gate with an identity preserves (1), since K is additive and nonnegative. If two gates satisfy (1) on a common finite interval, then for a chosen small delta>0,

    (G H)^dag K(G H)
       <=(1+delta)H^dag K H+c_G
       <=(1+delta)^2 K+(1+delta)c_H+c_G.

Choose delta so that (1+delta)^2<=1+eta. The same reasoning applies to inverses. Induction proves closure under every finite product and conjugation within a fixed finite interval. This proof uses no operator monotonicity of a nonlinear energy function.

For example, a form bound on the magnitude of energy change by C(K+1)^a with 0<=a<1 implies (1), because x^a<=eta x+c_eta for x>=0. A resonant number-conserving linear-optical gate, a Kerr phase gate, and a Jaynes--Cummings exchange preserve total excitation up to bounded data excitation and satisfy this class. A finite Weyl displacement has energy change linear in quadratures and hence an O(sqrt(E+1)) expectation bound, which also gives (1). A nonzero fixed squeezing operation on an ordinary oscillator has relative gain greater than one in one quadrature direction and is outside this class. No statement about every physically implementable optical operation is made.

## 3. A uniform entropy bound for finite oscillator collections

Let I be a finite collection of m oscillator modes and any finite data spaces. Put rho_beta=exp(-beta K_I)/Z, with data maximally mixed. For a unitary V satisfying (1), set sigma_beta=V rho_beta V^dag. All entropies and energies below are finite. Write

    D_beta=D(sigma_beta || rho_beta)
          = beta [Tr K_I sigma_beta - Tr K_I rho_beta] >=0. (3)

The equality follows from unitary preservation of total entropy and the logarithm of the Gibbs state; positivity is standard quantum relative entropy. Each oscillator has beta omega/(exp(beta omega)-1)<=1, so beta Tr K_I rho_beta<=m. For every eta>0, (1) gives

    0<=D_beta<=eta m+beta c_eta.

Consequently D_beta->0 as beta decreases to zero. This is a limit at a fixed finite-support V; the additive constants are not made uniform over different circuits.

For any subset J of k modes, trace out its complement, including finite data as appropriate. Data processing gives D(sigma_J||rho_J)<=D_beta. Define the centered Gibbs logarithmic moment-generating function

    phi_J(t)=log Tr rho_J exp[t beta(K_J-E_beta K_J)].

For |t|<=1/2, its second derivative is

    phi_J''(t)=sum_(a in J) [beta omega_a /
                            (2 sinh((1-t)beta omega_a/2))]^2 <=4k.

Here phi(0)=phi'(0)=0. Thus phi(t)<=2k t^2. The Gibbs variational inequality, also for negative t, yields

    |beta(Tr K_J sigma_J-Tr K_J rho_J)|
          <=2 sqrt(2k D_beta)+2D_beta.               (4)

Indeed choose |t|=min(1/2,sqrt(D_beta/(2k))) in |t| times the energy difference <=D_beta+2k t^2. The stated bound is conservative in the second case. If k=0, the energy difference vanishes and the following entropy bound still holds.

Using the exact marginal identity

    Delta S_J=beta Delta E_J-D(sigma_J||rho_J)

gives the uniform, dimension-independent estimate

    |Delta S_J|<=2 sqrt(2k D_beta)+3D_beta.          (5)

Finite data dimensions enter neither the moment-generating function nor this constant, because their reference state is maximally mixed. No generic entropy continuity in trace norm on an unbounded Hilbert space has been assumed. Equation (5) is precisely the thermal regularity mechanism that substitutes for a finite local dimension.

## 4. Cutting a circuit and defining the finite information flow

Choose a spatial cut. Each layer can be written L_t R_t C_t, with L_t and R_t products of gates wholly on the two sides, and C_t the finitely many gates crossing the cut. By successively moving all half-chain factors to the left, a depth-D circuit has the form

    U=(U_L tensor U_R) V,                           (6)

where V has finite support in the causal neighborhood of the cut. Explicitly, writing W_t=(L_t R_t)...(L_1 R_1), the factors of V are W_(t-1)^dag C_t W_(t-1), in descending t order. Only gates in the finite causal cone contribute to each conjugation. V is therefore a finite word in original local gates and their inverses on a finite interval. By Section 2, it satisfies (1). This factorization is an elementary circuit identity, not a new locality theorem.

Purify each one-site rho_beta with a local reference and take their product over the chain. Let R_L,R_R denote references on the two sides, P_L,P_R the physical outputs. Define

    chi_beta(U)=1/2 [ I(R_L:P_R)-I(R_R:P_L) ].        (7)

For the circuits here this is finite: the cross correlations arise from finite-support V acting on finite-energy/finite-entropy modes, then spread only a finite distance by the half circuits. Equivalently use the supremum of finite-window mutual informations; half-chain automorphisms preserve mutual information, so (6) gives chi_beta(U)=chi_beta(V). This also follows by truncating each half circuit beyond its finite causal neighborhood before computing the cross quantities. No subtraction of divergent half-chain entropies is used.

For V, discard all untouched site pairs and work on its finite support, divided into I_L,I_R. The combined reference/output state is pure. Complementary entropies S(R_L P_R)=S(R_R P_L) cancel. Reference entropies retain their input values. Therefore

    chi_beta(V)=1/2 [Delta S_(P_R)-Delta S_(P_L)].   (8)

If V's support has m oscillator modes in total, (5) and sqrt(m_L)+sqrt(m_R)<=sqrt(2m) imply

    |chi_beta(U)|<=2 sqrt(m D_beta)+3D_beta.         (9)

If m=0 the finite data reference is exactly tracial, V leaves the physical state maximally mixed, and chi_beta=0 directly. In all cases (3) gives chi_beta(U)->0 at high temperature.

The supporting finite-window/half-chain mutual-information identity is load bearing. Its extension from finite to infinite local factors is justified here by the finite causal support and finite entropy at each fixed beta, not by an infinite-temperature trace on B(ell^2).

## 5. Data shift and the GNVW consequence

For alpha acting on finite data and identity on oscillators, the purified state factors into data Choi state and untouched thermal oscillator pairs. Equation (7) is then the finite-data chiral mutual information. The established GNVW entropic formula gives

    chi_beta(alpha tensor Id)=log ind_GNVW(alpha),

independent of beta. For a right data shift there is exactly one d-level reference crossing right, contributing mutual information 2 log d, and none crossing left; hence chi_beta=log d directly without that general import. Equation (9) forces the logarithmic index to vanish if an allowed circuit exists. Conversely, a finite-data QCA with index one is a finite-depth data circuit by the finite-dimensional GNVW theorem; its gates do not change oscillator energy, so are allowed. This proves the proposed exact scoped statement (2).

This does not contradict unrestricted infinite-dimensional circuit trivializations. Those permit local gates with finite relative gain strictly greater than one, or allow different high-energy density of states. It does not certify stability in the energy-constrained channel topology: nonuniform sequences with diverging additive constants can approach a forbidden endpoint. Approximate channels, finite-time Hamiltonian drives without a strict circuit factorization, and every possible bosonic QCA are not covered by this proof.

## 6. A quantitative finite-temperature consequence

Rearranging (9), a measured/derived chiral information value x=|chi_beta| requires

    beta W_beta(V) = D_beta
       >= [ (sqrt(m+3x)-sqrt(m))/3 ]^2.             (10)

This is the fresh-Gibbs work of the finite residual V in (6), not the net work of the full infinite drive or a thermodynamic erasure cost. For x=log d and fixed finite m it is bounded away from zero; hence W_beta(V) must grow at least linearly in temperature. Each finite-beta purification and finite residual is a normal finite-energy model. No actual laboratory uncertainty or measured numerical value is inserted. Robustness of an experimentally estimated x requires explicit entropy-estimation errors.

## 7. Priority, physical boundary, and open obligations

Known imports: finite-dimensional GNVW index/classification; its Choi mutual-information formula; circuit factorization; Gibbs relative-entropy identities, data processing and variational principle. Energy-limited channel theory and symmetry-protected indices are close prior art. None is renamed a discovery. The candidate residual is the energy-gain restriction and thermal-regularity transport into unbounded-site circuit equivalence. Closest-proof priority and a separate adversarial correctness check remain open. Achieved original significance is unknown. This theorem does not solve the full parent question or justify an S6 label.
