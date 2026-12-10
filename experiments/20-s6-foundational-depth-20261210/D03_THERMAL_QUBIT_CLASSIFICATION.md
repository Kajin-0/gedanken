# Stable autonomous realizability of phase-covariant qubit semigroups

Provisional complete derivation D03, 2026-12-10. Same exposed author and no independent review or priority clearance. This is a classification of a specified entire family, not of every finite-dimensional GKLS generator. It concerns one-time channels only. Infinite initial mean energy and potentially enormous finite auxiliary dimensions are permitted and counted explicitly.

## 1. Exact family and proposed classification

Fix gamma>0, p in [0,1], q=1-p, delta>=gamma/2, and real omega. The channel acts on arbitrary matrices as

    (T_t rho)_00=p Tr rho+exp(-gamma t)(rho_00-p Tr rho),
    (T_t rho)_11=q Tr rho+exp(-gamma t)(rho_11-q Tr rho),
    (T_t rho)_01=exp[-(delta+i omega)t]rho_01,
    (T_t rho)_10=exp[-(delta-i omega)t]rho_10.                  (1)

These are the usual phase-covariant qubit semigroups, with population relaxation gamma, equilibrium ground population p, and total coherence decay delta. The inequality delta>=gamma/2 is the standard complete-positivity generator condition. The coefficient delta-gamma/2 is the extra coherence-decay rate, avoiding a factor-of-two ambiguity in conventions for a Z jump.

**Theorem D03 (conditional on the full D01 proof).** A fixed normal product-environment autonomous dilation with a self-adjoint Hamiltonian bounded below exists exactly in these cases:

1. 0<p<1 and delta>gamma/2;
2. p=1/2 and delta=gamma/2.

It does not exist for p=0 or1, or for 0<p<1, p!=1/2, delta=gamma/2. Arbitrary finite omega does not change the classification. When gamma=0, the separate population-preserving dephasing/unitary family has the known positive-H dilation.

The endpoint exclusion p=0,1 is the known long-time positive-population theorem (Facchi--Lonigro2309.03625). The biased boundary delta=gamma/2 is excluded by D01 with X=diag(1,-1), jumps sqrt(gamma p)|0><1| and sqrt(gamma q)|1><0|. Adding a coherent diagonal drift does not alter that obstruction. The rest of this file proves sufficiency and does not infer it from absence of an obstruction.

## 2. A finite Boolean channel lift

Let m be a positive integer, G=(Z2)^m, and {Psi_g:g in G} any finite list of CPTP maps on S with Psi_0=Id. Choose finite Kraus isometries V_g:S->S+B implementing Psi_g, with mutually orthogonal environment flags; V_0 psi=psi tensor |0>. This uses dim B<=1+d^2(2^m-1). On C=direct sum range(V_g), define

    R_i V_g psi=V_(g+e_i) psi, i=1,...,m.

Put R_i=I on C^perp. The R_i are commuting self-adjoint unitaries (the regular bit-shift representation on the code). For independent real Cauchy variables x_i with scale lambda>0 define

    H(x)=sum_i [x_i R_i+|x_i|I]>=0.                           (2)

It is a positive self-adjoint direct-integral multiplication operator on S+B+L2(R^m), with initial environment |0> tensor the normalized square root of the product Cauchy density. Compact-x-support vectors give a dense domain. On conjugation, |x_i| is a scalar phase. Averaging each variable gives exactly the global channel

    exp[lambda t(Ad_(R_i)-Id)], t>=0,

because coherences between its +/- eigenspaces acquire exp(-2lambda t). Independence and commutation therefore yield

    Phi_t=sum_g w_g(t) Psi_g,
    w_g(t)=[(1+r)/2]^(m-|g|)[(1-r)/2]^|g|,
    r=exp(-2lambda t).                                      (3)

This is one Hamiltonian and one initial normal state, not a sequence of interventions. For every input, <R_i> initially vanishes (V_0 and V_ei have orthogonal ranges), so the initial mean of (2) is at least E|x_i|=infinity. The theorem supplies no finite-energy realization.

## 3. Completely positive vertices from sampling without replacement

For a bit string g, let z_i=(-1)^g_i and r_g=m^-1 sum_i z_i. Define normalized elementary symmetric means

    s_j(g)=binom(m,j)^-1 sum_(|A|=j) product_(i in A) z_i,
    s_0=1.

They depend only on Hamming weight w=|g|. Their exact recurrence is

    s_1=r_g,
    s_(j+1)=[m r_g s_j-j s_(j-1)]/(m-j).                     (4)

Their interpretation as averages of products gives |s_j|<=1. Moreover, for independent bits of mean r, E_w s_j=r^j exactly.

Choose an even integer k>=2 and an integer l>k/2. For each g put beta_g=s_k(g), c_g=s_l(g) and define the trace-preserving phase-covariant map

    (Psi_g rho)_00=p Tr rho+beta_g(rho_00-p Tr rho),
    (Psi_g rho)_11=q Tr rho+beta_g(rho_11-q Tr rho),
    (Psi_g rho)_01=c_g rho_01,  (Psi_g rho)_10=c_g rho_10.     (5)

At g=0 it is Id. Its Choi matrix is positive exactly when 1-beta_g>=0,

    a_g=p+q beta_g>=0,  d_g=q+p beta_g>=0,
    a_g d_g-c_g^2=beta_g+pq(1-beta_g)^2-c_g^2>=0.             (6)

For 0<p<1, all these conditions hold for sufficiently large finite m. Here is an explicit uniform proof, rather than relying on a sampled search.

Let s=max(k,l), v=1-r_g^2, C_j=3^j. For m>=2s, recurrence (4) gives by induction

    |s_j-r_g^j|<=C_j v/m, 1<=j<=s.                         (7)

Indeed, subtract the recurrence for r_g^j. With error coefficients A_j, the next error is bounded by [2 A_j+A_(j-1)+2j]v/m. The choice A_j=3^j dominates this recurrence; at j=1 use s_1-r_g=0 and s_0-1=0. The forcing is -j r_g^(j-1)(1-r_g^2)/(m-j). Thus the factor v is retained even near the endpoint vertices.

For the ideal values beta_0=r_g^k and c_0=r_g^l, k even and l>k/2 imply

    beta_0+pq(1-beta_0)^2-c_0^2>=b v,
    b=min(pq/4,2^(-k/2))>0.                                (8)

To verify this, write u=r_g^2. For u<=1/2, 1-u^(k/2)>=1/2, so the pq term is at least pq/4>=pq v/4. For u>=1/2, u^(k/2)(1-u^(l-k/2))>=2^(-k/2)(1-u). These cover all u, including the limiting endpoints.

The function h(beta)=beta+pq(1-beta)^2 is 1-Lipschitz on [-1,1], since 0<=h'(beta)<=1. Also |c_g^2-c_0^2|<=2|c_g-c_0|. Equations (7)--(8) therefore make the determinant nonnegative when

    m>=2(C_k+2C_l)/b.

The diagonal inequalities hold if m>=2 C_k/min(p,q), using beta_g>=-C_k/m; the endpoint v=0 has beta_g=1 and c_g=(+/-1)^l. Together with m>=2s these explicit finite bounds prove complete positivity for every g. They are deliberately loose and imply no efficient physical implementation.

## 4. Exact rates and all real parameter values

Apply the Boolean lift with lambda=gamma/(2k). From (3)--(5),

    E beta_g=r^k=exp(-gamma t),
    E c_g=r^l=exp[-gamma(l/k)t].                            (9)

Thus every rational ratio delta_0/gamma=l/k>1/2 with even k has a positive autonomous dilation. Any real delta/gamma>1/2 admits a rational l/k strictly between 1/2 and delta/gamma; multiplying numerator/denominator makes k even. It remains to add arbitrary extra dephasing Delta=delta-delta_0 and diagonal drift omega **within one autonomous positive Hamiltonian**, not by an assumed system-level Trotter limit.

Each vertex (5) has a Kraus list of diagonal matrices and multiples of |0><1| or |1><0|: diagonalize the 00/11 Choi block and take the other two Choi eigenvectors. Assign bath parity +1 to diagonal Kraus flags and -1 to off-diagonal flags, and parity +1 to the initial flag. Then Z_S tensor Z_B intertwines every V_g with Z_S, and commutes with every R_i. Its conjugation reduces to Ad_ZS after tracing B for any joint state. Adding an independent term

    x_Z (Z_S tensor Z_B)+|x_Z|I

with Cauchy scale Delta/2 supplies the extra coherence factor exp(-Delta t), commutes with (2), and is positive.

For the drift, take H_S=diag(omega,0), whose commutator gives the stated exp(-i omega t) on rho_01. Give each bath Kraus flag the energy equal to the negative of its system energy change:0 for diagonal Kraus, -omega for |0><1|, +omega for |1><0|. Initial flag energy0. Then K_tot=H_S tensor I+I tensor H_B obeys K_tot V_g=V_g H_S for every g. Hence it commutes with each R_i, with the parity lift, and with their Hamiltonians. It is bounded. Add K_tot-min spec(K_tot) I to the total H. This remains positive and self-adjoint, and its global unitary factors into system and bath rotations, yielding the exact desired drift after tracing. No hidden driven operation was appended.

For p=q=1/2 and delta=gamma/2, take m=2,k=2,l=1 directly. The four vertices have (beta,c)=(1,1),(-1,0),(-1,0),(1,-1) and are CPTP: Id, the equal X/Y flip mixture, the same mixture, and Ad_Z. Equations (3) and (9) then give the balanced boundary. This also has a familiar Pauli-noise construction.

## 5. An exact adverse test at the excluded boundary

The claim that “large m fixes every CP vertex” would be false without the strict l>k/2 assumption. For k=2,l=1 and Hamming weight1, beta=1-4/m and c=1-2/m. The Choi determinant is exactly

    beta+pq(1-beta)^2-c^2=-4(2p-1)^2/m^2.

It is negative for every finite m when p!=1/2. The failed small lifts and this all-m falsifier are retained; they are not hidden by reporting only later successful parameter choices. D01 excludes every positive-H realization at that boundary, not just the Boolean technique.

## 6. Consequence and unresolved parent

Within this family, arbitrarily weak additional dephasing changes exact stable realizability: the biased quantum-limited boundary is impossible even with infinite mean energy, whereas every strictly interior coherence rate has an explicit normal positive-H realization. The available construction can require enormous auxiliary spaces and always infinite initial mean energy. This is a mathematical possibility boundary, not a practical simulator or a robust finite-noise experimental test. It does not make a finite-temperature equilibrium bath exact, and it does not prove multitime Markovianity.

The Boolean channel lift is a reusable sufficiency mechanism rather than a new label for the earlier Cauchy example. Its elementary group/Krawtchouk/Choi ingredients are established mathematics. Closest-proof originality and independent reconstruction are open. The full parent classification for general generators, noncommuting drifts, complex/Jordan spectral structure and merely singular Choi interiors remains unresolved; no S5/S6 conclusion follows automatically from this family.
