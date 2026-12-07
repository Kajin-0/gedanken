# Bounded-resource instability of first-order transition sets

2026-12-07 UTC. Extends EXACT_LATTICE_IDENTIFIABILITY.md; discrete order-disorder model, NOT continuum melting. No new spending, no new particle simulation. Original continuum perturbations and failed numerical validation gates unchanged.

## 1. Fixed resources and exact equality

Set energy unit J=1, reduced inverse temperature b=beta J and coupling l=lambda/J. Use q=10 spin states, g=8 excited bond states (9 total), E/J=20, square lattice, 0<=l<=100. All comparisons have identical finite local state spaces, lattice coordination and nearest-neighbor range. Maximum local bond energy is 121 J. Each model H_l has identical ground states and exact global sublevel sets and multiplicities strictly below 21 J: any affected configuration already has a mismatched excited bond costing at least 21 J and increasing l only raises energy. This is a fixed total-energy cutoff, not an extensive cutoff, and no phonon equivalence is asserted. All uniformly aligned states and states with all bonds unexcited have exactly equal energies. For any l1,l2, local interaction sup norm difference is J|l1-l2| and total difference <=M J|l1-l2|, M=2N on periodic square lattice. The exact partial trace from the earlier note gives

 K(b,l)=b+log(1+8 exp(-20b))-log(1+8 exp(-(20+l)b)),
 Kc=log(1+sqrt(10)).

Use established square-lattice ferromagnetic Potts transition (q>4), nonzero bond-order jump D_q= <delta>_ordered - <delta>_disordered>0. See Duminil-Copin et al. https://arxiv.org/abs/1611.09877. Away from Kc the ferromagnetic Potts model has no other thermal first-order energy singularity (standard ordered/disordered pressure behavior; cite appropriate Potts analyticity result before manuscript if asserting full analyticity). All b>0 have K>0. A transverse crossing produces a first-order thermal transition, with latent heat magnitude per site L=2 J D_q |K_b|. We count first-order thermal transitions, not all possible singularities of arbitrary observables at tangencies.

## 2. Rigorous threshold and exact root counts

K_l=b P_(20+l)>0 for b>0, where P_a=8 exp(-ab)/(1+8 exp(-ab)). K(0,l)=0. Uniformly in l>=0, K(.5,l)<=.5+log(1+8 exp(-10))<.501<Kc, while for b>=.5,

 K_b=1-20 P_20+(20+l)P_(20+l) >=1-20 P_20(.5)>.992>0.

Since K diverges with b, exactly one simple root exists above .5 at every l. Define M(l)=max_[0,.5] K(b,l), continuous by compactness; M(0)=.5<Kc. At l=100, K(.035,100)>1.525>Kc (the bound follows directly from exp(-.7), exp(-4.2), and log; e.g. 0.496<exp(-.7)<.497, .0149<exp(-4.2)<.0151 imply K>.035+log((1+8*.496)/(1+8*.0151))>1.525; Kc<1.427). M is strictly increasing wherever its maximizing b>0, because pointwise K_l>0 there; every maximizer is positive since K(.5,l)>=.5. Thus unique l* in (0,100) with M(l*)=Kc, attained in interior b*.

To bound root multiplicity globally, K=Kc is equivalent to the exponential polynomial

 f(b)= exp(b)+8 exp(-19b)-R-8R exp(-(20+l)b)=0,
 R=1+sqrt(10).

For l>=0 the four exponents are distinct. A nonzero linear combination of m distinct real exponentials has at most m-1 real zeros counting multiplicity: divide by smallest-exponent exponential, differentiate, apply Rolle's theorem counting multiplicities, induct from a single constant term. Works on any finite interval and hence entire real line. At l*, the interior maximum root has multiplicity >=2, and the low-temperature simple root above .5 accounts for one more. Thus b* is unique and has exactly multiplicity 2; K_bb(b*,l*)<0 because analytic function has an interior local maximum and its zero order is exactly two. For l<l*, no root on [0,.5]; for l>l*, the maximum exceeds threshold, both endpoints are below, hence at least two distinct crossing roots; root-count bound makes both simple and precludes further roots. Consequently the exact number of first-order thermal transitions is one below threshold and three above. At l* the tangency is not a first-order thermal energy jump: composition of Lipschitz Potts pressure with K(b)-Kc=O((b-b*)^2) has no first-derivative jump there. Do not assert full analytic continuation across this point or absence of other observables' singularity. The low-temperature root remains simple.

## 3. No uniform continuity of highest first-order transition or transition-set topology

Take l_-=l*-d and l_+=l*+d with 0<d<min(l*,100-l*). The resource bounds are fixed and the microscopic interaction difference is at most 2d J per bond. Reduced free energy per site a_l=-log Z_l/N obeys

 0<=a_(l+)(b)-a_(l-)(b)<=4 b d,

and physical free energy per site difference <=4d J at every positive temperature, uniformly in volume. Proof: 0<=H_+-H_-<=4Nd J, compare Boltzmann weights. Classical Gibbs KL in either direction per site <=4 b d, from log probability ratios and the free-energy inequality; not a bound on global state distinguishability in the thermodynamic limit. Uniform physical free-energy closeness holds on all temperatures, not only low temperatures; reduced closeness holds on each compact b interval. No bound on all derivatives or all order parameters follows.

The low-temperature simple root depends continuously on l. The new roots at l+ converge to b* as d->0 by compactness and uniqueness of interior critical root at l*. The highest first-order transition temperature T_max jumps in the limit:

 lim_d->0 [kB T_max(l+)/J-kB T_max(l-)/J]
 =1/b* - 1/b_low(l*) >0.

The Hausdorff distance of the finite sets of first-order transition temperatures has the same positive limit, while local Hamiltonian distance and uniform free-energy distance tend to zero. Thus no uniform modulus of continuity of the highest first-order temperature or transition set exists on this bounded class. For a deterministic predictor supplied only identical ground/sublevel data, and/or noisy free-energy curves with sup error <=2d J per site (midpoint of the two curves is consistent with both), the two-point worst-case absolute temperature error is at least half the highest-transition separation. Transition count cannot be certified either: counts differ by two. This is an information lower bound for explicitly limited observations, not a failure of full microscopic Hamiltonian identification. It concerns the HIGHEST first-order transition; the original low-T transition remains continuous. The two new transitions become weak as d->0, so fixed latent-heat resolution or a transversality lower bound is a crucial missing physical resource. No claim of discontinuous melting point of a real compound.

## 4. Fold scaling and falsifiable signatures

Define A=K_l(b*,l*)>0, B=K_bb(b*,l*)<0. Taylor expansion at fold gives

 K-Kc=A d + (B/2)(b-b*)^2 + O(d^2+|d||b-b*|+|b-b*|^3).
 b_high/medium=b* -/+ c sqrt(d)+O(d), c=sqrt(-2A/B).

To justify expansion, set h=sqrt(d), b=b*+h y, divide analytic expansion by h^2; at h=0 two simple roots y=+-c. Implicit function theorem yields y=+-c+O(h), no nonuniform division. Reduced temperatures split:

 kB T_high/medium/J=1/b* +/- (c/b*^2) sqrt(d)+O(d).

At both new transitions L/J=2 D_q |B| c sqrt(d)+O(d), so the separation and latent heat vanish with the same square-root scaling, while the distance from the original low-temperature transition remains finite. The ordinary fold scaling is established bifurcation mathematics; novelty only potentially in explicit statistical mechanics resource/observational non-identifiability combination. A branch guaranteed transverse has local sensitivity db_c/dl=-K_l/K_b; for E<J in earlier model and bounded l, K_b>=1-E/J>0, b>=Kc/(1+l), P_a<=g/(1+g), hence |d(kBT/J)/dl| <= [g/(1+g)](1+l_max)/(Kc(1-E/J)). This is a contrasting sufficient condition in the monotone family only, not a general bound for melting.

## 5. Executed numerical sanity check

Python SciPy double precision, exploratory grid (not preregistered). Solve K-Kc=K_b=0, residuals -4.44e-16 and 8.88e-15. Numerical b*=.038513000543380936, l*=79.35237228541654, T*=25.965258117803696 J/kB, A=.005716736894511997, B=-1180.7460043845588, c=.0031117941351350045; temperature coefficient 2.0979548928481138, latent heat multiplier L/(J D_q sqrt(d)) ->7.348476983055921. Low-T crossing .7012315679318316 J/kB; separation limit 25.264026549871865, minimax half 12.632013274935932. K(.035,100)=1.5256623282539812. Numeric results not interval-certified; existence and count are established independently above. All rows:
| d | high T | intermediate T | (b_medium-b_high)/sqrt(d) | high L/(J D_q sqrt(d)) | medium L/(J D_q sqrt(d)) |
|---:|---:|---:|---:|---:|---:|
|1|28.3572002512|24.1327992802|.00617296881450|7.92189918020|6.78549345209|
|.1|26.6571289773|25.3293629000|.00621847552354|7.52850946116|7.16946434355|
|.01|26.1778668055|25.7582472686|.00622307648206|7.40529274320|7.29176296418|
|.001|26.0318816216|25.8991944006|.00622353708618|7.36643254037|7.33053159713|
|.0001|25.9862656703|25.9443065439|.00622358315006|7.35415392197|7.34280105712|
|.00001|25.9718952331|25.9586266004|.00622358774346|7.35027206011|7.34668197238|

All low roots for l+ and l- agree to displayed precision (.7012315679318316); this is not exact invariance. At d=1e-5, interaction norm difference 2e-5 J/bond, physical free-energy gap bounded by 4e-5 J/site, highest-transition difference ~25.27066 J/kB. No physical experiments or particle simulations. Replay:

```python
import numpy as np
from scipy.optimize import root,brentq
from scipy.special import expit
E=20.;g=8.;kc=np.log1p(np.sqrt(10));lg=np.log(g)
def p(b,a): return expit(lg-b*a)
def K(b,l): return b+np.logaddexp(0,lg-b*E)-np.logaddexp(0,lg-b*(E+l))
def kb(b,l): return 1-E*p(b,E)+(E+l)*p(b,E+l)
def kbb(b,l): return E*E*p(b,E)*(1-p(b,E))-(E+l)**2*p(b,E+l)*(1-p(b,E+l))
r=root(lambda a:[K(*a)-kc,kb(*a)],[.0385,79.35],tol=1e-12)
b,l=r.x
print('fold',b,l,'res',r.fun,'K.035,100',K(.035,100))
A=b*p(b,E+l);B=kbb(b,l);c=np.sqrt(-2*A/B)
print(A,B,c,1/b,c/b**2,2*abs(B)*c)
lo=brentq(lambda t:K(t,l)-kc,.5,2,xtol=1e-15)
print('low',1/lo,'gap',1/b-1/lo)
for d in [1,.1,.01,.001,.0001,.00001]:
 ll=l+d
 a=brentq(lambda t:K(t,ll)-kc,0,b,xtol=1e-15)
 bb=brentq(lambda t:K(t,ll)-kc,b,.5,xtol=1e-15)
 low=brentq(lambda t:K(t,ll)-kc,.5,2,xtol=1e-15)
 lminus=brentq(lambda t:K(t,l-d)-kc,.5,2,xtol=1e-15)
 print(d,1/a,1/bb,1/low,1/lminus,(bb-a)/np.sqrt(d),
       2*abs(kb(a,ll))/np.sqrt(d),2*abs(kb(bb,ll))/np.sqrt(d))
```

## 6. Prior art, negative results and decision

Known Potts first-order theorem as above; exact decorated Ising reentrance with multiple transitions is established (https://www.sciencedirect.com/science/article/abs/pii/S0378437107005213; https://www.sciencedirect.com/science/article/abs/pii/S0304885315307897); earlier invisible-state/decoration literature in EXACT_LATTICE_IDENTIFIABILITY.md. Pair creation of roots and square-root fold exponents are standard, as are energy-norm free-energy comparison and exponential Chebyshev system zero count. Targeted literature search did not establish originality for combination with bounded microscopic resources and minimax information limits; no priority clearance. This result is stronger than previous unbounded coupling construction in one dimension of the question (uniform continuity of highest first-order temperature and transition count), not a universal uncertainty bound or a proof of instability of an isolated melting branch. Fixed positive latent heat/temperature resolution excludes arbitrarily weak new transitions; quantifying this tradeoff is next significant target. No claims of continuum melting, realistic microscopic energies, phonons, experimental validation, CI or manuscript readiness. GO for bounded-resource information theorem, NO-GO for publication pending novelty and relevance. Next: derive a resolution-aware transition-set theorem with latent heat lower bound and separation, and investigate whether its exponent is sharp under bounded microscopic resources; keep continuum pressure comparison as separate track. Avoid additional generic reentrant examples.

## Dated proof-audit addendum — 2026-12-07 UTC

The coarse exponential enclosures in section 2 yield .035+log[(1+8*.496)/(1+8*.0151)] = 1.5239746285905174, not >1.525 as stated in the parenthetical justification. Replace that lower-bound comparison by >1.523>Kc. The actual numerical K(.035,100)=1.5256623282539812 is unchanged. The strict sign, threshold proof and all conclusions remain valid. This is a correction to the displayed sufficient inequality, not a failed existence proof.
