# Full endpoint criterion for energy-continuous circuits and drives — R2

2026-12-11 UTC. Proposed complete scoped theorem, not independent validation or originality clearance. It extends the energy-continuity obstruction without using finite Gibbs traces. The earlier Gibbs-limit trace input is known and remains a useful corollary; it is not essential for the stronger statement here. Normal type-I spatiality, smoothing under a C*-action and polar functional calculus are standard tools.

## 1. Statement

Let h>=0 be any infinite-dimensional compact-resolvent onsite reference, with zero ground energy, on the uniform bosonic data/auxiliary lattice. No partition-function assumption is imposed. Use A_(K_I), the standard norm-energy-continuous algebra on a finite interval, and E, its spatially quasilocal norm closure, as defined in ENERGY_CONTINUITY_OBSTRUCTION_R1.md.

The condition is

    For some finite k>=1,
    sup_n [lambda_(2n)^[k]-lambda_n^[k]]<infinity.  (C1)

Then the following are equivalent:

1. At least one nontrivial finite-data QCA index can be implemented with full auxiliary return by finite-depth local energy-continuous gates.
2. Every finite-data QCA can be so implemented.
3. At least one nontrivial finite-data QCA index can be implemented with full auxiliary return by a finite-time drive of the bounded finite-range, norm-time-continuous, locally energy-continuous interactions specified in the previous proof.
4. Every finite-data QCA can be so implemented in finite time.
5. Condition (C1) holds.

If (C1) fails for every finite k, only index-one data QCAs are implementable in either operation class. The norm-distance-one cut obstruction also holds in this general protective case. This is not a classification of every infinite-dimensional QCA or unbounded intersite Hamiltonian.

## 2. Energy-continuous rectangular unitaries can be smoothed without losing invertibility

Let K_s=I_p tensor b and K_t=I_q tensor b for a finite-block Hamiltonian b. Suppose U:C^p tensor B->C^q tensor B is a rectangular Hilbert-space unitary with norm-continuous energy orbit exp(itK_t)U exp(-itK_s). Smooth that orbit using an L1 approximate identity with L1 derivative. The resulting T_epsilon converges to U in norm and its energy intertwining commutator

    D=K_t T_epsilon-T_epsilon K_s

is bounded. The adjoint has the corresponding bounded reverse commutator. For small epsilon, T_epsilon is invertible and A=T_epsilon^dag T_epsilon>=a I for some a>0.

The polar unitary P=T_epsilon A^(-1/2) has a bounded energy intertwining commutator too. Here is an explicit estimate, avoiding an unproved inverse-closure assertion. With T=T_epsilon,

    [K_s,A]=T^dag D-D^dag T,
    ||[K_s,A]||<=2||T||||D||.

Use

    A^(-1/2)=(1/pi) integral_0^infinity t^(-1/2)(A+t)^(-1)dt.

The resolvent commutator identity and the integral give

    ||[K_s,A^(-1/2)]||
       <=||[K_s,A]||/(2 a^(3/2)).

Consequently

    ||K_t P-P K_s||
       <=||D||/sqrt(a)+||T||^2||D||/a^(3/2)<infinity. (C2)

These identities first hold on the reference domains; bounded commutators and resolvent calculus extend them, preserving the domains. Thus P has bounded absolute additive energy difference between its source and target. Norm approximation need not preserve this bound uniformly; finiteness for ONE sufficiently close smoothed polar unitary is enough.

More generally an invertible rectangular energy-continuous T has an energy-continuous polar unitary by C*-functional calculus, and then the preceding smoothing applies. Therefore existence of an invertible energy-continuous rectangle implies existence of a bounded-kick rectangular UNITARY on the same finite prefix.

## 3. Necessity for both strict circuits and finite-time cut limits

For a canonical p/q data countershift, the exact cut algebra factors the cut unitary as W_L tensor W_R in the regrouped left/right factors. For a strict circuit the cut word is finite support and energy continuous. For the stated finite-time drive its cut unitary lies in E by the norm Lieb--Robinson boundary approximation.

Take a finite-support energy-continuous approximation A to that cut unitary with error less than one. Choose finite-excitation left vectors u,v with c=<u,W_L v> larger in modulus than that error. The same slice proof gives

    T=<u|A|v>=t_I tensor Id_tail,
    ||T-c W_R||<|c|.

It is invertible, and its finite prefix t_I is an invertible energy-continuous rectangle C^p tensor B_I->C^q tensor B_I. The continuity proof uses the total energy orbit of A between strongly evolved left vectors; no finite-dimensional entropy or global Gibbs trace is introduced.

By Section2 there is a bounded-kick rectangular unitary on that prefix. Min--max therefore gives

    |E_ceil(n/q)-E_ceil(n/p)|<=B0<infinity

for the ordered energies of K_BI. For p!=q, take ranks p n or q n and iterate the resulting fixed-factor rank bound until it dominates rank doubling. This yields E_(2n)-E_n<=l B0. Removing the fixed zero-energy data multiplicity proves (C1) for a finite additive tensor power of the original h.

The general finite-data QCA reduces to this canonical p/q case by its established GNVW data circuit correction; these corrections are exactly energy continuous. Thus both operation classes force (C1). If (C1) fails for all k, the identical slice argument forbids ANY approximant to the exact canonical cut unitary within norm distance below one, so its distance to E is exactly one (zero attains one).

## 4. Sufficiency and actual resources

Condition (C1) is the bounded-kick case of the spectral rank-increment criterion. Rank matching C^r tensor B to B, for B with Hamiltonian h^[k], then has a bounded absolute energy excess, for every finite r. The two-group matched counterflow followed by ordinary reverse auxiliary counterflow implements a data shift with full auxiliary identity in six microlayers. Spatial blocking supplies the groups from existing sites. Original-site rotation and GNVW corrections give all finite-data QCAs.

Every matched swap P has bounded [K,P], since P^dag K P-K is bounded and P is unitary. The bounded generator proportional to I-P is therefore energy continuous. A smooth external-time ramp of that generator implements each layer in finite time while preserving its local support; data corrections have zero reference-energy commutator. Thus the same construction belongs to the specified finite-time class. This proves all equivalences.

In particular energy-continuous control and uniformly bounded-kick control have the SAME exact finite-data routing capability, despite being different operation classes. Finite Gibbs traces at all positive beta force failure of (C1) for every k, so the earlier trace obstruction follows. A Hagedorn threshold alone does not decide (C1); the ordered rank increments do.

## 5. Closest coarse-operator literature and significance boundary

Energy-continuous operators are norm limits of bounded energy-transition-band operators, by smooth averaging with compact Fourier support. This is closely related to established band-dominated/uniform Roe operator algebras; no new algebra or paradoxical-compression principle is being named as a discovery.

Ara, Li, Lledo and Wu, *Amenability and uniform Roe algebras*, arXiv:1706.04875v2, Theorems2.6 and4.9, proves equivalences among amenability, traces, absence of proper infiniteness and absence of unital Leavitt subalgebras for metric spaces with BOUNDED GEOMETRY. The primary statement and definition were inspected. The natural energy-rank metric |E_n-E_m| (or a boundedly equivalent genuine metric separating degeneracies) need not have bounded geometry: an energy window of fixed width can contain arbitrarily many states. Our high-density examples do violate that premise. Therefore one cannot silently apply that exact theorem here; failure of its premise is NOT evidence of novelty. More general coarse/inverse-semigroup operator-algebra results may still subsume parts of the classification and require exact comparison.

The candidate remaining contribution is the explicit spectral/rank criterion transported through spatial cut factorization and auxiliary cancellation into the stated QCA/finite-time capability. It may be a synthesis/corollary of established structures rather than a foundational new theorem. The fine-gap and finite-composition countermodels remain precise deductions to test against that literature. Priority and independent correctness gates are open; no S6 or universal physical-control claim is made.
