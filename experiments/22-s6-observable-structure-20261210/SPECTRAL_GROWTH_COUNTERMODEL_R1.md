# Finite Gibbs trace and sublinear kicks are insufficient — revision R1

2026-12-11 UTC. Exact countermodel within a different local reference spectrum. This reuses the pinned known chiral half-plane SWAP permutation as an input, not as a claimed discovery or a re-audit of an earlier packet. Its purpose is to test the independent state-counting assumption in THERMAL_FLOW_PROOF_R1.md. The auxiliary is not an ordinary evenly spaced oscillator.

## 1. The local spectrum and its thermodynamics

Represent ell^2(N_0) by finite binary strings b_k(n), n=sum_k 2^k b_k. Give it the diagonal reference Hamiltonian

    H_B|n>= [sum_(k>=0)(k+1)b_k(n)] |n>.

The vacuum incomplete product of countably many qubits is a unitary realization of this Hilbert space. Infinite nonvacuum bit strings are not extra normalizable basis vectors. Every bounded sublevel has finite dimension, and for every beta>0

    Z_B(beta)=product_(k>=1)(1+exp(-beta k))<infinity,
    E_beta H_B=sum_(k>=1) k/(exp(beta k)+1).

Finiteness follows from sum exp(-beta k)<infinity. Riemann sums, dominated by an integrable exponential tail, give

    beta^2 E_beta H_B -> integral_0^infinity x/(exp x+1)dx
                      = pi^2/12,

so beta E_beta H_B diverges. Similarly beta^2 Var_beta(H_B) is asymptotic to pi^2/(6 beta), and diverges. No uniform high-temperature entropy bound of the ordinary finite-mode form follows merely from a finite partition function. Degeneracies are finite, not an infinite zero-energy reservoir.

## 2. The known geometric permutation, restated exactly

Put an additional data qubit A_j at every physical site j, with bounded (or zero) reference energy. Fold a square half-plane of qubits (x,y) in Z times N_0 into the chain:

- (2j,0) is A_j;
- (2j+1,0) is B_j bit k=0;
- (2j,y), y>=1, is B_j bit k=2y-1;
- (2j+1,y), y>=1, is B_j bit k=2y.

For displacement directions (1,0),(0,1),(-1,0),(0,-1), in that order, swap every even-parity vertex with the indicated odd-parity neighbor if it remains in the half-plane. Each step is a product of disjoint bit swaps. A bulk even vertex follows right,down,left,up and returns; a boundary even vertex follows right,stays,right,stays and moves from (2j,0) to (2j+2,0); an odd vertex follows left,up,right,down and returns. Thus the endpoint shifts A_j to A_(j+1) and is identity on every B bit, for all input states.

Horizontal steps split into within-cell, even-bond and odd-bond physical layers; each vertical step is within-cell. Total physical depth is eight, range one. A local block gate P is a self-adjoint involution permuting finitely occupied configurations, including an infinite product of disjoint internal bit swaps. It fixes the vacuum. The circuit defines both a quasi-local automorphism and a unitary in the vacuum incomplete tensor-product representation. The half-plane drive is known from Po et al.1609.00006; its oscillator-digit fold and exact trajectories were pinned in the second campaign at 3b5109a. Nothing about that geometric mechanism is claimed new here.

## 3. Every local gate has sublinear energy change

Internal binary weights k+1 differ by at most two across the swapped vertices; the boundary data weight may be set to zero, changing this bound by at most one. Let a block have r<=2 physical sites, K_X=sum_(j in X)H_(B,j), and M_B the total occupied B bits. If m_j bits are occupied at site j, then H_(B,j)>=m_j(m_j+1)/2. Consequently

    M_B<=sqrt(2r K_X),
    M_total<=r+sqrt(2r K_X),

where the extra r accounts for occupied data bits of zero energy. For any configuration, the permutation changes energy in magnitude by at most twice its occupied-bit count. Hence, as diagonal forms,

    |P^dag K_X P-K_X|<=2r+2sqrt(2r K_X).             (16)

P is its own inverse. The scalar inequality sqrt(x)<=eta x+c_eta proves asymptotically unit relative energy gain in BOTH directions. Thus every gate belongs to the broad relative-gain class despite the exact data shift and auxiliary identity return.

For a continuous interpolation U_theta=cos(theta)I+i sin(theta)P, write D=P K_X P-K_X. Then

    U_theta^dag K_X U_theta-K_X
        =sin^2(theta)D+i sin(theta)cos(theta)[K_X,P].

Since [K_X,P]=P D and D^2<=C_r(K_X+1) on the energy basis, Cauchy--Schwarz bounds the change of expected energy by C'_r sqrt(E+1) for every input of mean energy E. The generator proportional to I-P is bounded. All partial gates preserve the energy form domain. No bounded absolute energy-transition band is claimed for this countermodel; changes can grow as sqrt(E).

## 4. Meaning and limits

This refutes the exact proposed generalization “finite local Gibbs trace at all positive temperatures plus sublinear local energy changes preserves the finite-dimensional chiral obstruction.” The ordinary-oscillator theorem additionally uses a uniform thermal state-counting bound; this countermodel violates it. Merely naming both local Hilbert spaces ell^2 does not identify their energy geometry.

At any finite internal-height cutoff M, the same permutation has an opposite high-level bit shift. For fixed beta its entropy tends to zero as M increases; at fixed M its entropy tends to log2 as beta decreases to zero. The ultraviolet and high-temperature limits do not commute. This is a diagnostic explanation, not a proof by exchanging those limits.

The fixed spectrum is not a microscopic bosonic mode with Hamiltonian omega N. No physical implementation, bounded control description or thermodynamic experimental claim is made. Optional small independent perturbations of the binary weights can remove degeneracies while retaining the same estimates, but that variant is not required for this counterexample and is not separately advertised.
