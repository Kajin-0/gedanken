# Probe 03 — finite mean energy is not a generic exponential light cone

2026-12-10. Bounded falsification of an overly broad foundational route. This is an engineered unbounded lattice model, **not** the Bose--Hubbard model or relativistic matter. Its mechanism composes established state-transfer and rare-sector constructions; no foundational novelty claim.

## Question and leverage

Does positivity/stability of a nearest-neighbor Hamiltonian together with fixed finite total mean energy force exponentially small operational signaling outside a linear light cone, independently of local Hilbert-space dimension? A positive answer in sufficiently physical generality would help explain emergent causal speed limits. The decisive missing assumption is how the allowed local interaction strength grows in high-energy sectors. Test it rather than assume it.

## Exact counterexample

Use hbar=1 and a fixed energy/time reference. Site j has a conserved classical integer register N_j with values n=0,1,... and a qubit. Let P_j,n project onto register value n, and let

\[
 T_j=\sigma_j^+\sigma_{j+1}^-+\sigma_j^-\sigma_{j+1}^+,
 \qquad c_j=\frac{\sqrt{j(L-j)}}{2L}\leq\frac14.
\]

For any fixed integer p>=1 and L>=2 sites, define

\[
 H_L=\sum_{j=1}^L N_j^p
 +\sum_{j=1}^{L-1}c_j\sum_{n\geq1}n P_{j,n}P_{j+1,n}(I+T_j). \tag{1}
\]

T_j has eigenvalues -1,0,+1, so every term in (1) is positive. For finite L define H_L as the self-adjoint direct sum over joint register sectors of finite-dimensional positive qubit matrices. It is time-independent, nearest-neighbor, nonnegative and thermodynamically stable with ground energy zero. The intersite interaction is unbounded, growing linearly in n. No bounded-interaction Lieb--Robinson hypothesis is met or claimed.

In the uniform register sector n, restriction to one spin excitation gives

\[
 H_L=K_{L,n}I+(n/L)J_x,
 \quad K_{L,n}=L n^p+n\sum_j c_j,
\]

where J_x is the spin-(L-1)/2 matrix in its J_z basis: its off-diagonal entries are sqrt[j(L-j)]/2. A rotation by pi around x swaps its extreme J_z states, so at time t=pi L/n an excitation at site1 is exactly at siteL, up to a phase. This is the established engineered XX-chain perfect-transfer mechanism.

Take n=L, so transfer time is the **same fixed time pi** for every distance L-1. Initially all qubits are zero. The registers are in the separable, classically correlated mixture: all n=L with probability

\[
 w_L=1/K_{L,L},
\]

and all n=0 otherwise. To encode bit1 apply only X at the first qubit; encode bit0 by doing nothing. Either computational input has zero expectation of every T_j. Thus both encoded states have exactly the same total mean energy 1. There is no postselection and no message-dependent change of the register distribution.

At time pi the receiver's excitation probability is w_L for bit1 and zero for bit0. In the n=0 branch the excitation stays at site1; in the n=L branch it transfers exactly. Hence a bounded local receiver measurement has signaling contrast w_L. For p>=1,

\[
 L^{p+1}\leq K_{L,L}\leq L^{p+1}+L^2/4
 \leq(5/4)L^{p+1},
\]

and therefore

\[
 (4/5)L^{-(p+1)}\leq w_L\leq L^{-(p+1)}. \tag{2}
\]

This polynomial tail excludes any uniform contrast bound C exp[-mu(L-1-v t)] with finite C,v and mu>0 at the fixed energy and time, across this class of Hamiltonians. Even local p-th register moments are bounded: E[N_j^p]=w_L L^p<=1/L. Higher moments are not uniformly bounded. Initial classical correlations are not a signaling channel: the message is a local qubit operation independent of the shared register label, and the receiver's initial state is identical for both messages.

If a single Hamiltonian instead of a family is desired, place disjoint finite chains of increasing lengths on a line, each with the indicated bounded c_j profile, and take the positive sum of their Hamiltonians. Finite-energy inputs activate only one block. This gives the same contradiction to any uniform exponential light cone in that fixed inhomogeneous model. No translation-invariance claim, infinite-volume Gibbs claim, or fixed-density Bose--Hubbard reduction is made.

## What the falsification does and does not settle

Positivity, spatial locality and a mean-energy cap alone leave rare sectors with large interaction rates. Polynomial energy penalties suppress their probability only polynomially. This simple mechanism is insufficient leverage for a breakthrough: generic unbounded-interaction difficulties and energy-cutoff methods are established. The counterexample says nothing against state-dependent polynomial light cones, stationary-state theorems, or sharp particle-transport bounds. It does not imply finite-probability instantaneous signaling at arbitrary distance, and it does not violate relativistic causality since no relativistic theory was assumed.

A genuinely consequential next theorem would need a physically fixed microscopic Hamiltonian class, such as ordinary repulsive Bose--Hubbard hopping, and an operational norm plus precise state/encoding constraints. Replacing that class by (1) silently would be invalid. A high-density Bogoliubov sound-speed intuition alone does not prove a uniform microscopic counterexample: coherence lifetimes, approximation error and jointly growing distance/density must be controlled. No such proof was obtained here. Do not repeat a generic high-sector example as progress on the Bose--Hubbard problem.

## Primary sources and disposition

Christandl et al., *Perfect State Transfer in Quantum Spin Networks*, PRL92,187902(2004), arXiv:quant-ph/0309131; and *Perfect Transfer of Arbitrary States in Quantum Spin Networks*, arXiv:quant-ph/0411020. Primary abstract and indexed paper excerpts accessed: https://arxiv.org/abs/quant-ph/0309131 , https://arxiv.org/abs/quant-ph/0411020 . This is direct prior art for the transfer mechanism; the SU(2) calculation above is independently explicit, not a claim of source-proof inspection.

Kuwahara, Vu & Saito, *Effective light cone and digital quantum simulation of interacting bosons*, Nat Commun15,2520(2024), https://doi.org/10.1038/s41467-024-46501-7 . Primary HTML introduction accessed. It explicitly separates particle transport and information propagation and the generic unbounded-occupation obstruction. No new discovery claimed for that distinction.

*Symmetry-enhanced Lieb--Robinson bounds for a class of Bose--Hubbard type Hamiltonians*, arXiv:2405.04672 and 2026 journal version https://doi.org/10.1007/s00023-026-01733-9 ; and *A compellingly simple proof of the speed of sound for interacting bosons*, arXiv:2601.00111v1, https://arxiv.org/html/2601.00111 . Primary abstracts/introduction accessed. Their symmetry, stationary-state or transport restrictions are material. No theorem-level originality or microscopic proof comparison claimed.

Disposition: STOP the broad route; exact falsifier preserved, useful assumptions clarified. Generic result potential S0--S1, achieved original significance unknown/S0 for established ingredients, M3 reported derivation, N0 for the transfer engine/N1 at most for the packaging. It does not earn its parent foundational tier. No manuscript or separate review packet warranted. Reopen only with genuine leverage on a physically fixed model and a uniform approximation/control proof.
