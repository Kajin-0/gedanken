# Resumed thread: Kerr separation and what replaces traces

2026-12-11 UTC. New records on the SAME ninth branch. A/B unchanged. C reports a complete scoped trace-break/norm-gap derivation, not a router. No independent validation or novelty clearance. This file preserves live next-lever reasoning; its speculative parts are not theorems.

## 1. Irrational Kerr is a genuinely new algebra generator: candidate sharp lemma

Let D(X)=integral R_t X R_t* dt/(2pi), the number-diagonal conditional expectation. B's completion contains this integral. For a single bounded Gaussian kernel K, claim:

* if K is a scalar centered rotation, its diagonal is c exp(i phi n);
* otherwise lim_(beta->0) Tr rho_beta D(K)*D(K)=0.

Proof route: expand D(K)*D(K) as a double rotation integral and use B's scalar selector on each Gaussian product. A boundedly invertible Gaussian kernel must be a scalar Gaussian unitary: K*K has a positive Gaussian coherent diagonal bounded above AND below, hence constant, and B's equal-mode inverse lemma then supplies surjectivity. For a Gaussian unitary G not a centered rotation, G*R_t G R_-t can be scalar only for a measure-zero set of t. A one-mode affine symplectic transformation commuting with a nontrivial rotation other than pi must have zero displacement and be a centered rotation. Thus the double integral's scalar component vanishes.

For irrational theta/(2pi), Weyl differencing kills the thermal mean of exp(-i theta n²) times every centered rotation. For the other Gaussian kernels use the preceding L2-null diagonal and Cauchy–Schwarz. Dominated convergence then handles all integrable Gaussian mixtures, and norm closure handles B's C_1. This would prove

    lim Tr rho_beta F_theta* A=0 for EVERY A in C_1,
    dist(F_theta,C_1)=1.

The witness has norm at most one and takes value one on F_theta. This does not prove a trace on C*(C_1,F_theta), nor failure of all such traces. It is a sharp separation and a useful degree-one asymptotic character, not the requested full mixed-word theorem. Formalize in a new D packet after hostile checking; preserve C and B unchanged.

## 2. The exact number-phase representation link

For T|n>=|n+2>, Kerr satisfies

    F_theta T F_theta*=exp(i4theta) T R_(4theta).

Thus in the Toeplitz number-phase coordinates Kerr is a shear/free-rotor-type operation. The unilateral boundary and canonical quadrature squeezing are essential additional structures; representation analogy alone does not establish a control theorem. This exact identity may help formulate the enlarged algebra more appropriately than Gaussian/non-Gaussian labels.

## 3. Parent route after C: K0, not an inference from no trace

C produces a Toeplitz coordinate on each oscillator parity sector. Gaussian symplectic maps act on its boundary by Möbius transformations. Jury's composition-operator primary proof (math/0509614, author PDF 9 Aug 2006) has been recovered. Its integer kernel exponents do not directly include oscillator kappa=1/2,3/2, but the kernel covariance is explicit in C.

Promising cocycle repair: once the Toeplitz coordinate is present, multiply weighted metaplectic composition operators by their nonvanishing analytic weight inverses to obtain ordinary composition operators. Their polar symbols may give an UNTWiSTED boundary crossed-product representation even when the physical metaplectic representation has a projective scalar cocycle. This needs a proof, including concrete quotient and amenability/simplicity hypotheses; not merely an abstract crossed-product analogy.

For a torsion-free cocompact genus-two Fuchsian group, Emerson–Meyer math/0505050 state that the boundary crossed-product unit has torsion order |Euler characteristic|=2 under their Baum–Connes assumptions. A purely infinite simple quotient with that unit class would admit a 3:1 rectangular unitary. A unilateral shift in the concrete extension can adjust Fredholm index and makes the compact K0 class vanish. These are proposed dependencies, not yet transported proofs. A naive extension to triangle groups using the numerator of orbifold Euler characteristic is UNSUPPORTED and must not be asserted; torsion, cocycles and actual primary formulas matter. Pure infiniteness alone does not imply a 2:1 router.

## 4. Critical physical-control caveat

A rectangle in the norm C*-completion is not automatically a finite polynomial pulse sequence or a finite-mean-energy operation. Functional calculus can hide a resource: for a squeeze G_r and e^(-r)<c<1, the bounded resolvent (I-c G_r)^(-1) can send vacuum outside D(N^(1/2)). Its Neumann series has squeezed-vacuum coefficients of common sign in each even-number slot; the diagonal contribution sum c^(2j)sinh²(jr) diverges. A bounded unitary dilation can carry this pathology into a finite data matrix. This candidate counterexample needs an explicit proof/receipt before being used as a theorem.

Therefore even a K-theoretic rectangle would require a separate physical regularity/synthesis gate. A finite Fourier-integral construction with compact smoothing defects, an energy-stable inverse, or another actual mechanism could close that gap. Do not declare parent resolution from an abstract C*-classification result. Conversely the caveat does not refute finite-energy smooth routers; the number router |b,n> -> |3n+b> itself preserves polynomial energy scales, though its realization by these primitives is not established.

## 5. Actual computations so far

check_resume_phase_kerr.py uses existing NumPy only, cutoffs 256,512,1024, no installs. It checks the JC pulse's phase-shift weights (minimum .9639025328498774), and finite mixed Kerr/squeeze traces at several beta. The ordinary phase-shift/squeeze witness approaches tanh(.35)~.3363755; at beta=.02, cutoff1024 gives .3362640. Mixed Kerr cyclicity defects are finite and phase dependent. Cutoff comparisons are not rigorous tails and do not prove or refute a full Kerr trace.

Next: close the degree-one Kerr lemma, archive C/D and primary receipts, then pursue the strongest actual quotient/K0 or constructive mechanism. No automatic stop at these local results while a distinct feasible parent lever remains.
