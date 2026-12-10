# Directional quantum identity transport with oscillator workspace

Standalone provisional proof packet R1, 2026-12-10. No independent validation or originality clearance. The parent question is whether a closed local world can move every unknown quantum identity in the same direction. This packet tests which resource assumptions give that question a definite answer. It is not a hardware proposal or a foundational breakthrough claim.

## 1. Three precise statements

At each site j of a one-dimensional infinite lattice put one data qubit A_j and one oscillator B_j with number operator N_j. Set hbar=1, choose the common gap as energy unit, and define the reference energy

\[
 K=\sum_j(n_{A_j}+N_j),\qquad n_A=|1\rangle\langle1|.
\]

Work first in the vacuum incomplete tensor-product representation: computational basis states have finitely many occupied data/oscillator binary digits. Their span is dense. Finite-mean-energy states and arbitrary external reference systems are allowed. Local gates also define automorphisms of the quasi-local algebra with local factors B(C^2 tensor ell^2(N_0)).

**C1, construction.** There is an eight-microlayer circuit of one-site and nearest-neighbor gates whose exact endpoint is the right shift S_A of all data qubits and the identity on every oscillator. Every gate is a vacuum-preserving self-adjoint unitary P. It admits a bounded local generator with norm at most 4 over a microlayer duration delta=pi/4. At every partial gate/microlayer, the reference energy is at most 40 times its input value. The endpoint preserves K exactly. These are bounds on energy and local generator norm, not on bandwidth or implementation complexity.

**C2, finite truncations.** There are corresponding finite-digit circuits U_M with the same depth, local norm and energy bounds, whose endpoint is S_A together with an opposite shift of one high-energy oscillator bit per site. This bit has gap

\[
 \Lambda_M=2^{2M-(M\bmod2)}.
\]

For channels on the entire vacuum Hilbert space, with input mean K at most E and any reference, the full trace-norm energy-constrained diamond distance satisfies

\[
 \|\mathcal U_M-\mathcal S_A\|_{\diamond,E}
 \leq\min\{2,4\sqrt{E/\Lambda_M}\}. \tag{1}
\]

The square-root order is attained up to constants for E/Λ_M small. Thus finite-dimensional, index-cancelled circuits approximate the data shift in this operational topology even with uniform intermediate energy control. The finite-dimensional GNVW index is not being assigned to an infinite local factor.

**C3, conservation obstruction.** In contrast, no finite-depth circuit whose local gates conserve K at every step can have endpoint S_A tensor I_B. The same obstruction applies to finite-time, uniformly bounded, finite-range local driving terms with K conserved throughout, subject to the stated one-excitation restriction below. Only the K=1 sector is needed for the proof. Endpoint energy conservation is weaker and holds in C1; conservation throughout does not.

The background oscillator is a genuine nondegenerate equally spaced ladder, not an infinite zero-energy degeneracy: the one-site partition function of n_A+N is (1+exp(-beta))/(1-exp(-beta)), finite for beta>0. No initialized-ancilla restriction is used for the exact endpoint in C1.

## 2. An explicit map from a half-plane to oscillator digits

Use an auxiliary square half-plane of qubits at vertices (x,y) in Z times N_0. A vertex is of type a when x+y is even and type b otherwise. Physical site j contains columns x=2j and x=2j+1. Identify

- (2j,0) with the data qubit A_j;
- (2j+1,0) with oscillator bit k=0;
- (2j,y), y>=1, with oscillator bit k=2y-1;
- (2j+1,y), y>=1, with oscillator bit k=2y.

The oscillator basis map is exactly n=sum_{k>=0}2^k b_k. Every integer has finitely many nonzero bits. This is a unitary identification with the vacuum incomplete product of countably many qubits; it is not an identification of all infinite binary strings with normalizable number states. Under this identification, the single-excitation reference weights are

\[
 w(x,0)=1,\quad w(2j,y)=2^{2y-1},\quad
 w(2j+1,y)=2^{2y}\quad(y\geq1). \tag{2}
\]

This is a transported synthetic geometry, not a claim that a real oscillator is spatially two-dimensional. Its control operations will be explicit but highly structured functions of its number-state digits.

## 3. Four swap steps and their exact trajectories

For d=(1,0),(0,1),(-1,0),(0,-1), in that order, swap each a vertex r with the b vertex r+d if both lie in y>=0. In each step these are disjoint pairs. Missing boundary swaps act as identity.

The trajectory of an initial a vertex (x,y), y>=1, is

\[
 (x,y)\to(x+1,y)\to(x+1,y-1)\to(x,y-1)\to(x,y).
\]

For a boundary a vertex (x,0), necessarily x even, it is

\[
 (x,0)\to(x+1,0)\to(x+1,0)\to(x+2,0)\to(x+2,0).
\]

An initial b vertex has trajectory

\[
 (x,y)\to(x-1,y)\to(x-1,y+1)\to(x,y+1)\to(x,y).
\]

Hence exactly the data qubits shift j to j+1; every oscillator bit returns to its original vertex. A qubit permutation determines its action on arbitrary entangled quantum states, not only single excitations. Each step permutes finite-excitation basis states bijectively and fixes the vacuum, so the infinite products are well-defined unitaries on the stated Hilbert space. Equality extends from the dense finite-excitation span. No limit of sampled finite strips is the proof.

To make this a one-dimensional finite-depth circuit, split each horizontal step into (i) within-cell swaps, (ii) swaps across even physical bonds, (iii) swaps across odd physical bonds. Each group consists of disjoint physical blocks. The groups commute because their auxiliary qubit pairs are disjoint. Each vertical step acts within cells. The total is 3+1+3+1=8 microlayers, all of physical range at most one. A local block gate P is the product of all its indicated digit swaps, generally infinitely many. P is a self-adjoint involution and fixes its local vacuum.

## 4. Energy domains and continuous interpolation

A horizontal swap exchanges weights with ratio at most 2. A vertical swap exchanges weights with ratio at most 4. Therefore a local block gate obeys P^dagger K_X P <= kappa K_X as quadratic forms, with kappa<=4, and preserves the finite-mean-energy domain.

For 0<=t<=delta use

\[
 V_P(t)=\exp[-it\pi(I-P)/(2\delta)]
 =e^{-i\theta}(\cos\theta I+i\sin\theta P),
 \quad\theta=\pi t/(2\delta). \tag{3}
\]

Its generator is positive, vacuum-annihilating, and has norm pi/delta=4 for delta=pi/4. For a finite-energy vector, the triangle inequality applied to K_X^{1/2} gives

\[
 \langle V_P^\dagger K_X V_P\rangle
 \leq(\cos\theta+\sqrt\kappa\sin\theta)^2\langle K_X\rangle
 \leq(1+\kappa)\langle K_X\rangle\leq5\langle K_X\rangle. \tag{4}
\]

The same inequality holds for mixed states and states entangled with other blocks by linearity. Within a microlayer the blocks are disjoint, so summing (4) gives the same factor 5 for total K, with no volume-dependent factor.

At completed swap-step prefixes the greatest weight ratios in (2) are at most 2,8,4,1 respectively. These bounds follow by substituting the three trajectories above, splitting y=0, y=1 and y>=2 and the two column parities. A prefix of a split horizontal step leaves each vertex either before or after its one swap in that step, so the bound 8 also holds after every completed microlayer. For any pattern of occupied bits, energies add and the same bound follows; for arbitrary states the completed prefix is a permutation in the K basis, yielding a quadratic-form bound. Combining a completed-prefix bound of 8 with the current partial microlayer bound 5 proves the uniform constant 40 in C1. No optimality of this constant is claimed.

All partial unitary groups are well defined by the disjoint-block product fixing the vacuum. They are strongly continuous; estimates (4) extend to the K form domain by closure. This explicitly controls states for which a generic infinite-dimensional factorization might instead turn finite mean energy into infinite mean energy.

K is the reference free Hamiltonian. If the physical free term K must remain on, use the interaction-picture driving term e^{-iKt} H_I(t) e^{iKt}, where H_I is the piecewise microlayer generator in (3). Each conjugated local term is still bounded, positive and of the same physical support/norm. The total duration 8delta=2pi gives e^{-i2pi K}=I in the vacuum representation, so the Schrödinger-picture endpoint is again exactly S_A tensor I_B. Free rotations do not change the K expectation, so the energy estimate survives. This construction allows strong time dependence with arbitrarily high spectral frequencies; no norm-smooth or bounded-bandwidth controller is asserted. Equivalently, the circuit claim can be used without this implementation discussion.

## 5. The remote boundary, approximation and its falsifier

Restrict the synthetic plane to 0<=y<=M, and leave all higher digits untouched. The lower boundary data still shifts right. Directly following the missing upper swaps shows that the top b track shifts left by two x coordinates when M is even; for M odd the top a track shifts left by two. All other tracks return. The corresponding bit index is 2M when M is even and 2M-1 when M is odd, proving Λ_M. In physical units the endpoint is

\[
 U_M=S_A\otimes S_{\mathrm{top},M}^{-1}\otimes I_{\mathrm{other}}. \tag{5}
\]

The same local energy-ratio estimates hold for the upper missing swaps (omitting them introduces no larger ratio). The finite strip has 2M+1 oscillator bits plus one data bit per cell, hence dimension 2^{2M+2}. Its right and left qubit shifts have GNVW factors 2 and 1/2. Their cancellation is an essential countermodel; omitting the top edge would be a false finite-dimensional construction.

Let Q_M count top-track excitations and P_M project onto their joint vacuum. Then K>=Λ_M Q_M and S_top fixes the range of P_M. For any purified input psi with mean K<=E,

\[
 \|(S_{\mathrm{top}}^{-1}-I)\psi\|
 \leq2\|(I-P_M)\psi\|\leq2\sqrt{E/\Lambda_M}.
\]

The trace norm of the two pure output density matrices is at most twice the vector difference, proving (1); purification and partial trace cover mixed inputs and arbitrary references. This is a bound for a total-energy cap in the specified vacuum sector, not an unproved finite-energy-density infinite-volume norm.

For 0<p<=1 take sqrt(1-p)|vac>+sqrt(p)|one top excitation at j>. The opposite shift changes that excitation to an orthogonal location; output overlap with the unchanged state is 1-p. Its mean energy is pΛ_M and the full trace distance is

\[
 2\sqrt{2p-p^2}. \tag{6}
\]

This proves the square-root order for p=E/Λ_M<=1. The same channel can have large unrestricted diamond distance: energy-constrained convergence must not be promoted to uniform operator/channel norm convergence. Information is compensated in the ultraviolet track at every finite cutoff.

## 6. What exact energy conservation changes

The K=1 subspace is a one-particle Hilbert space with precisely two modes per physical site: a data excitation and oscillator number1. Vacuum energy is unique. A local K-conserving unitary, with its vacuum phase removed, acts on this sector as a finite block unitary. A finite-depth K-conserving circuit restricts to a finite-depth finite-internal-dimension quantum walk.

Let P be the projection onto one-particle sites j>=0. For a finite-propagation walk U define

\[
 F(U)=\operatorname{Tr}(U^\dagger P U-P). \tag{7}
\]

The difference is finite rank. A block unitary has F=0 by ordinary finite-dimensional trace cyclicity. In a layer only finitely many blocks cross the cut. Additivity F(UV)=F(U)+F(V) follows by conjugating trace-class differences. Thus every such finite-depth circuit has F=0. The target data shift crosses one mode from j=-1 to j=0 with no reverse mode, so F(S_A tensor I_B)=1. This proves C3 for circuits. This is a direct application of established quantum-walk flow/index mathematics, not a new index theorem.

For the Hamiltonian version, suppose the drive conserves K for all times and its restriction, after subtracting vacuum phase, is a uniformly bounded, finite-range one-particle Hamiltonian h(t), with piecewise continuous time dependence. Bounded finite-range physical interactions with a uniform interaction bound give this restriction. The unitary u(t) has

\[
 u(t)^\dagger P u(t)-P
 =\int_0^t u(s)^\dagger i[h(s),P]u(s)\,ds.
\]

The integrand is trace class: [h,P] has support within a fixed finite neighborhood of the cut. Its trace is zero, since the diagonal entries of the commutator with P vanish. Unitary conjugation preserves that trace. Consequently F(u(t))=0 for every finite t and cannot equal the target flow1. This proof does not assume translation invariance or rely on a sampled dispersion relation. No conservation at intermediate times is supplied by conservation at the endpoint.

## 7. Established ingredients, residual and limitations

GNVW, arXiv:0910.3675v2, Sec.6 Eq.(18)/Theorem3 and Sec.7/Theorem9, supplies the finite-dimensional flow obstruction. Po et al., arXiv:1609.00006v3, Sec.II.1, Fig.1 and AppendixA, supplies the chiral half-plane SWAP mechanism. Jones/Sopenko/Thorngren, arXiv:2608.26456v1, Proposition4.17 and Remark4.18, already proves unrestricted infinite-dimensional shift trivialization. These are direct prior art; no new shift gate, finite-dimensional contradiction or general QCA classification is claimed.

The possible residual is the fixed ordinary-oscillator realization with controlled energy domain and continuous local generator norms, its explicit energy-constrained cutoff convergence, and the elementary contrast with conservation throughout the drive. Closest-proof originality comparison remains incomplete. The energy-constrained distance estimate is itself standard truncation/gentle-measurement reasoning. This may be a useful synthesis rather than an original theorem.

No finite spectral bandwidth, finite polynomial degree in oscillator creation/annihilation operators, autonomous controller, noise robustness, fixed control description length, or laboratory realizability has been proved. The gates manipulate arbitrarily many binary digits; that is an essential exposed resource. Finite energy and bounded generator norm alone do not constrain such complexity. The construction has bounded physical propagation speed; it is not a superluminal signaling example.

A full foundational classification of physically admissible directional transport remains open. The exact proved statements here must be assessed separately from that ambition. No S6 result, empirical law, independent review, manuscript readiness or priority claim follows from this packet.
