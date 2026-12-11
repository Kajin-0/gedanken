# Beyond J: physical localization, pulse regularity and the unresolved Kerr sector

2026-12-11 UTC, same ninth campaign. This is a continuation/negative-results note, not an additional discovery count or a replacement for immutable packets I/J at 060ee8056d03c35ee54c22c993f6902d765a3f52. Exact J remains a specified stable NONPOLYNOMIAL ideal-control result. No independent/priority validation, no S6.

## A local-coordinate representation does not remove the physical premise

A tempting replacement for J's square-root coefficient is to fold an ordinary full-line oscillator into a qubit and a half-line particle. The unitary

    F(psi_0,psi_1)(x)
       =[psi_0(|x|)+sgn(x)psi_1(|x|)]/sqrt(2)

maps C² tensor L²(R_+) onto L²(R). Formally, in that representation,

    F* Q F=x sigma_x, F* P F=-i sigma_x d/dx,
    F* a F=sigma_x(x+d/dx)/sqrt(2).

This looks polynomial/local. It does NOT provide a microscopic polynomial realization on the original physical tensor factors. The domains are load-bearing: the full-line first-derivative form domain requires psi_1(0)=0; the oscillator operator domain has odd Dirichlet and even Neumann conditions. The finite data label determines the boundary condition and the auxiliary basis/energy meaning has changed.

Concrete countermodel: take a common data-independent NEUMANN (or ordinary finite-Robin-form) half-line oscillator reference. The function phi(x)=C exp(-x²/2), x>0, has finite reference mean energy. The state |1> tensor phi maps to sgn(x)phi(|x|)/sqrt(2), which jumps at zero. Its distributional derivative has a delta contribution; it is not H¹(R) and has infinite full-line kinetic energy. Thus the folding map is not energy regular on the full data-auxiliary product space.

Taking a common DIRICHLET half-line reference does not silently fix both directions. An even extension of phi(x)=C x exp(-x²/2) initially has zero boundary value and finite energy. A full-line quarter-period oscillator rotation is a Fourier transform; its value at zero is proportional to integral_R |x| exp(-x²/2) dx, nonzero. Folding back gives an even component outside the Dirichlet form domain. One cannot preserve the same auxiliary energy/form domain for arbitrary data by merely naming parity a local qubit.

This refutes THIS shortcut, not every physical local-coordinate realization. Reopening condition: specify the actual physical auxiliary algebra and a common data-independent energy form, then prove the proposed encoding, gates and inverses preserve them for every data state. An extra field or a positive-energy/adiabatic projection must also be returned on its FULL algebra; a prepared boundary sector would change the question. J's explicit Fock model avoids this domain ambiguity but retains its stated nonpolynomial ideal coefficient.

## Smooth time control is available, with its exact scope

J's finite sequence need not rely on a sudden kick. For one local gate choose a nonnegative C-infinity envelope h(t), flat at its finite-window endpoints, with integral h(t)dt=1. The Hamiltonian h(t)H_enc has the explicit propagator exp(-i H_enc integral_0^t h(s)ds), and exactly the same endpoint P_W. The conserved shell M gives the same energy bound for every intermediate time. Apply such disjoint envelopes to the finitely many circuit layers. There are no infinitely rapid pulses or occupation-dependent timing schedules.

At positive envelope values the generator has J's domain and compact resolvent; at a zero-envelope instant it is the zero bounded generator. Thus this elementary reparametrization is not a claim of a UNIFORMLY coercive Hamiltonian at every instant or a microscopic total free-plus-drive derivation. It establishes a smooth ideal-control version of the same endpoint/energy theorem, with the same exact square-root resource. No new theorem about generic unbounded spatial evolution is imported.

## Hostile three-Kerr tests did not close the algebra

The actual new diagnostic is

    W=F G_1 F G_2 F^(-2) G_3,
    G_1=R_.19 S_.22 R_(-.10),
    G_2=R_(-.13) S_(-.17), G_3=S_.28 R_.23.

It is outside G/I's two-occurrence theorem. The recorded script uses finite squeeze-generator cutoffs 512,1024,1536, not exact invariant shells. At cutoff1536 and beta=.02 the absolute Gaussian cyclicity defects were .0004475 (sqrt2 phase), .0056608 (golden phase) and .00191095 (irrational near 1/7). Trace differences between cutoffs1024 and1536 were below6.8e-8 for these cases. These are finite diagnostics only; no rigorous cutoff bound or beta->0 conclusion follows. The defects decrease over the displayed beta range but neither positivity/tracial closure nor a nonzero limiting defect is established.

Why the obvious extension of I is insufficient: a closed three-index Gaussian contraction has entries

    (G_1)_(n1,n2) (G_2)_(n2,n3) (G_3)_(n3,n1)

and Kerr phase theta(n1²+n2²-2n3²). In a generic bulk shell of occupation scale L, three Gaussian amplitudes have size L^(-3/2) while there are L³ lattice points and the thermal normalization is L^(-1). An absolute estimate therefore loses a factor L^(1/2). Merely repeating the qualitative o(1) short-block cancellation from I gives no rate to overcome that factor, especially uniformly across irrational numbers with long rational preasymptotics. Treating each index independently also discards their Gaussian correlations. This is a specific missing estimate, not a proof that all traces fail.

Next distinct lever: retain the closed Gaussian contraction as a multivariable determinant/tensor network and control its correlated oscillations, or find an exact resonant counterexample. A trace on an unsliced smaller algebra, a free-product guess from pairwise mixing, or a strong rational limit would not discharge it. Displacement and multimode slices remain additional obligations even if the centered three-word sector is settled.

## Assessment and scientific stopping boundary

J gives an actual exact stable finite-band router only after an explicit nonlinear-control premise is granted. Its abstract Hilbert-space possibility, Bose residue structure and perfect-transfer mechanism are known; originality/achieved significance of the concrete transport remain unresolved. A dedicated bounded external challenge is scientifically appropriate and prepared for MANUAL owner relay, never dispatched. This gate alone is not treated as a solution or as a reason to abandon the polynomial parent.

The remaining narrow questions require a different controller/invariant or the correlated higher-word estimate just identified. The folding shortcut fails by a domain/energy counterexample, and J's radix polynomial-factorization obstruction excludes only that direct replacement. Neither is a blanket polynomial impossibility. Preserve these constraints for a future owner-authorized continuation instead of repeating an exhausted formulation or manufacturing S6.
