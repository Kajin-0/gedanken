# Analytical information certificate for melting

Date 2026-12-07 UTC. Exploratory conditional theorem. No priority or publication claim. Companion to earlier smooth-potential nonidentifiability results. No new spending.

## 1. Question and scope

How much exact microscopic information suffices to control the equilibrium melting point? The all-orders smooth shell-invisibility construction does not extend to real-analytic differences: identity theorem. Seek a finite-data quantitative counterpart rather than a further long-range model.

Assume identical classical particles with common hard core b>0, common kinetic degrees of freedom, stable tempered pair potentials v0,v1, difference w outside hard core. Assume w has a holomorphic continuation to the full strip |Im z|<a, a>0, with F(z)=exp(kappa z)w(z)/M bounded by 1 throughout, M>0 energy and kappa>0 inverse length. Only the difference need extend through the excluded core; no analyticity of an infinite hard-core barrier is assumed. This is a strong *independently certified* prior, not a consequence of real analyticity, finite force data, DFT, or Coulomb quantum mechanics. No strict finite-support analytic perturbation exists on a connected strip; the class has exponentially decaying tails. Matching raw pair-potential values and derivatives at selected distances is assumed; matching aggregate cohesive energy and arbitrary measured macroscopic elastic constants does NOT imply these data. For pair additivity individual mixed displacement derivatives can encode radial derivatives, but shell-specific potential values are extra data and not assumed recoverable from an ordinary phonon measurement.

Let d be FCC nearest-neighbor distance, b<d. The FCC reference has shell distances nd, n=1,2,... because a nearest-neighbor lattice vector can be multiplied by each integer. No assertion of ground-state FCC stability is needed for the upper certificate. Suppose w^(k)(d_j)=0 for k=0,...,m-1 at selected distinct shell distances, m>=1. This makes F have a zero of multiplicity at least m there.

## 2. Exact sharp pointwise uncertainty envelope

Map strip onto disk by zeta=tanh[pi(z-d_j)/(4a)] for real d_j. The generalized Schwarz lemma for a zero of multiplicity m gives
    |w(r)| <= M exp(-kappa r) |tanh[c(r-d_j)]|^m, c=pi/(4a).

For any finite set D of measured shells, repeated finite Blaschke factorization in one common disk coordinate (each factor has unit boundary modulus; removable zeros; quotient remains bounded by 1 by the maximum principle, taking circles tending to the boundary) gives
    |w(r)| <= M exp(-kappa r) prod_{s in D}|tanh[c(r-s)]|^m.
The individual strip factors are disk automorphism factors up to a unit phase. The envelope is exactly pointwise sharp, simultaneously, because F(z)=prod_{s in D} tanh[c(z-s)]^m attains it on the real axis and is bounded by 1 in the strip. For even m this extremizer is nonnegative on the real line, so an existing reference ground state is preserved if all its pair distances lie in the zero set (a finite D does not cover all shells). For all FCC shells, use the convergent infinite product with factors signed to tend to +1 as s->infinity, e.g. tanh[c(s-z)], and m even. Convergence follows from O(exp(-2cs)) deviations on compact subsets and O(s^2) shell counts up to s in units d. Every factor is bounded by 1, the product converges locally uniformly to a nonzero analytic function with the required zeros, and attains the corresponding infinite-product envelope. At each r not a shell the product is nonzero. Nonnegative additions preserve a global reference minimizer if all shells are covered. Thus finite-order analytic data are still not exactly identifying in general; all-order data at one point are. The infinite product does not prove a nonzero melting change if signed phase contrasts cancel, and no phase existence is proved. Classical stability/tempering are preserved for nonnegative additions.

Pointwise sharpness is not sharpness of the total free energy or melting error bound: packing and entropy inequalities below introduce conservatism.

## 3. Finite number of crystalline distances yields a uniform certificate

Take D={d,2d,...,Nd}, N>=2. For d<=r<=Nd use two adjacent integer multiples: writing x=r-nd in [0,d], their product is tanh(cx)tanh(c(d-x)) <= tanh(cd/2)^2 by strict concavity of log tanh(t) for t>0 (second derivative -4 cosh(2t)/sinh(2t)^2). Endpoints follow by continuity. For b<=r<d use d and 2d; product <= tanh(c(d-b))tanh(c(2d-b)). Define
    Q=max{tanh(cd/2)^2, tanh(c(d-b))tanh(c(2d-b))}<1.
All other factors <=1. Then
    |w(r)| <= M exp(-kappa r) Q^m, b<=r<=Nd,
    |w(r)| <= M exp(-kappa r), r>Nd.
For all integer multiples N=infinity, Q bound holds everywhere. For other lattice geometries any known relative-density set of shell constraints can provide analogous constants.

## 4. Translate potential envelope to uniform microscopic energy error

In any allowed configuration, for each particle i the balls of radius b/2 centered at all other particles j are disjoint and outside the central ball of radius b/2. On ball j, exp(-kappa |x-r_i|)>=exp(-kappa r_ij)exp(-kappa b/2). Thus summing/integrating in R^3,
    (1/2) sum_{j!=i} exp(-kappa r_ij) <= C(b,kappa)
    C=12/b^3 [ (b/2)^2/kappa + b/kappa^2 + 2/kappa^3 ].
For the tail r_ij>=L>b, all those balls are outside radius L-b/2, giving
    C_tail(L)=12/b^3 exp[kappa(b-L)] [(L-b/2)^2/kappa+2(L-b/2)/kappa^2+2/kappa^3].
Factor 1/2 prevents double counting. Units: both C and C_tail dimensionless. For finite boxes use Euclidean separations/free boundaries; thermodynamic equivalence where appropriate. For finite N_shell, use L=N_shell d. Define E=M[C Q^m+C_tail(L)] (tail 0 for infinite shell coverage). Then every allowed N_particle configuration obeys |U1-U0|<=N_particle E. This is independent of temperature, system volume and ensemble; overcounts the tail and is conservative. If w>=0 globally, 0<=U1-U0<=N_particle E. Can optimize using additional shell factors or tighter packing, but not needed for theorem.

For each solid/liquid phase-restricted canonical or NPT partition sum using identical restrictions for both potentials, the Boltzmann factors differ by at most exp(+-beta N_particle E). Hence |g1_alpha-g0_alpha|<=E (0<=g1_alpha-g0_alpha<=E for nonnegative w). Same result holds for any thermodynamic limits of these restricted free energies. Do not equate arbitrary restrictions with equilibrium phases without establishing phase selection. Full equilibrium free energies satisfy the bound too, but that alone cannot locate a structural transition.

## 5. Finite-amplitude melting-temperature certificate

At fixed pressure suppose the baseline phase difference Delta g0(T)=g0_l-g0_s has a zero T0 in an interval I and -Delta g0'(T)>=s_min>0 throughout I. Suppose target phase branches exist, are continuous, and their crossing corresponds to actual equilibrium melting (no competing phase). Then for all T in I,
    |Delta g1(T)-Delta g0(T)| <= B, B=2E (signed), B=E (nonnegative).
For any target crossing T1 in I,
    |T1-T0|<=B/s_min.
If the interval contains [T0-B/s_min-eps,T0+B/s_min+eps] for eps>0, the opposite signs at endpoints imply a crossing by continuity; if the target phase difference is strictly decreasing, it is unique. Global equilibrium status and slope assumptions cannot be inferred from static information; they must be supplied/verified. If B large relative to the established phase window, certificate is uninformative. This finite-amplitude result needs no perturbed free-energy calculation, liquid RDF, or uniform variance assumption, but does need a known reference melting point (e.g. analytically solved reference model) and latent-entropy lower bound. It does not give an absolute first-principles melting point for an arbitrary compound.

## 6. Measurement-noise barrier

For one shell s put F(z(zeta))=sum c_k zeta^k where z(zeta)=s+(4a/pi)artanh(zeta). With normalized coefficients |c_k|<=delta for 0<=k<m (bounded analytic prior and known measurement accuracy in these coefficients, not arbitrary raw force constants), subtract the polynomial P. Since ||F-P||_infty<=1+m delta and F-P has a zero of order m, at q=|tanh(c(r-s))|:
    |F(r)| <= min(1, delta (1-q^m)/(1-q)+(1+m delta) q^m).
For fixed q<1 this gives an error floor delta/(1-q) as m->infty; the expression is a conservative upper bound, not a minimax lower bound on noisy recovery. Exact multi-shell product cannot simply be reused with noisy derivatives, since zeros no longer exact. For measured derivatives propagate their errors through the conformal-coordinate and exponential transforms; correlated/noisy multi-shell optimization (Nevanlinna-Pick/Schur interpolation) is an open route. No claim of practical stability for high-order force constants.

## 7. Numerical illustrative certificates (executed Python)

Set d as length unit, b/d=0.8, kappa*d=2, M=0.1 eV, s_min=1 k_B/particle, k_B=8.617333262e-5 eV/K, a/d=0.5. Then Q=0.4300660362066226, C=12.421875. These are stipulated mathematical inputs, NOT estimated material parameters, and the large intervals can exceed the assumed phase window. For signed w and all integer multiples, bound 2MCQ^m/s_min (K):

| m | exact-data derivative orders | upper bound K |
|---:|---|---:|
| 2 | 0..1 | 5332.299736425422 |
| 4 | 0..3 | 986.2450718866144 |
| 8 | 0..7 | 33.738473642389785 |
| 12 | 0..11 | 1.154159991431719 |
| 16 | 0..15 | 0.039482677845508816 |
| 24 | 0..23 | 0.000046204871814165836 |
| 32 | 0..31 | 0.00000005407156494595114 |

Finite coverage at m=16, signed case:

| N_shell | tail contribution K | total bound K |
|---:|---:|---:|
| 4 | 770.9615849201216 | 771.0010675979671 |
| 6 | 31.005843982043274 | 31.045326659888783 |
| 8 | 0.9984345088620195 | 1.037917186707528 |
| 10 | 0.028393943741455378 | 0.0678766215869642 |
| 12 | 0.0007458537578122092 | 0.04022853160332102 |
| 16 | 0.0000004426460162938083 | 0.0394831204915251 |

All integer multiples, minimum m from this bound to reach 1 K for different strip widths: a/d=.1 -> 6614; .25 -> 60; .5 -> 13; 1 -> 6. Exact high-order data and large strip width are powerful assumptions. No finite shell value or analytic norm independently certified for real material.

Replay (standard-library Python 3; prints same scalar outputs):
```python
import math
b,k,M,s=.8,2.,.1,8.617333262e-5
C=12/b**3*((b/2)**2/k+b/k**2+2/k**3)
def Q(a):
    c=math.pi/(4*a)
    return max(math.tanh(c/2)**2,math.tanh(c*(1-b))*math.tanh(c*(2-b)))
q=Q(.5)
print(q,C)
for m in [2,4,8,12,16,24,32]:
    print(m,2*M*C*q**m/s)
for N in [4,6,8,10,12,16]:
    l=N-b/2
    ct=12/b**3*math.exp(k*(b/2-l))*(l*l/k+2*l/k**2+2/k**3)
    print(N,2*M*ct/s,2*M*(C*q**16+ct)/s)
for a in [.1,.25,.5,1.]:
    print(a,Q(a),math.ceil(math.log(s/(2*M*C))/math.log(Q(a))))
```
Arithmetic replay is not physical validation. Need adversarial checks of packing, dimensional scaling, near-shell product, real-material analytic regularity, and phase selection before upgrading.

## 8. Literature and research decision

Known mathematics: Schwarz lemma, finite/infinite Blaschke products, identity theorem, analytic continuation ill-conditioning (Trefethen, https://doi.org/10.1007/s10543-020-00802-7; bounded analytic function theory). Known thermodynamic free-energy bounds: Gibbs-Bogoliubov, Bennett (1976), https://doi.org/10.1016/0021-9991(76)90078-4. No novelty claimed for these tools. Prior-art comparison for combined sharp crystalline-shell interpolation and thermodynamic certificate remains open. Relevant potential UQ: https://doi.org/10.1063/5.0214590 (silicon potential ensembles), https://doi.org/10.1038/s41524-025-01758-4 (misspecified potentials), Sturgeon-Laird https://doi.org/10.1103/PhysRevB.62.14720 (melting adjustment). Targeted search found high-precision LJ EOS/coexistence data https://pubmed.ncbi.nlm.nih.gov/30501268/ and phase-switch MC https://pubmed.ncbi.nlm.nih.gov/15268465/; no matched solid/liquid RDF files identified or consumed. LJ is not literally the hard-core class and no actual melting witness simulated.

GO for analytical information sufficiency/obstruction and robust finite-data extension. NO-GO for claiming material-specific predictions, priority, or manuscript. Next priority: determine if the assumed analytic strip/decay prior is certifiable or physically overly restrictive; develop a more useful finite-data certificate for realistic soft-core potentials via uniform correlation/packing estimates, robust noisy interpolation, and actual finite-range witness. Independent alternative: use exactly soluble first-order model for controlled test without labeling it continuum melting. Preserve distinction between potential identification, thermodynamics and phase selection. No CI certification.
