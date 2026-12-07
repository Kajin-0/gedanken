# Exact first-order lattice witness and low-temperature indistinguishability

2026-12-07 UTC. Separate order-disorder analogue, NOT continuum melting. No new spending. No phase-switch simulation. Existing continuum results, original frozen inter-shell bump and negative numerical gates unchanged.

## 1. Model and exact information equality

Square lattice with q>4 visible spins s_i in {1,...,q}. Each nearest-neighbor edge has g+1 independent internal states: one with n_e=0, g with n_e=1. With J,E>0 and lambda>=0 define

 H_lambda = sum_e [J(1-delta_e)+E n_e+lambda n_e(1-delta_e)],
 delta_e=1_{s_i=s_j}.

All local state spaces, interaction range, J,E,g and q fixed within a comparison. No temperature-dependent microscopic Hamiltonian. Nonnegative finite-range perturbation bounded per edge by lambda. All q ground states (uniform spins, every n=0) have identical zero energy. In fact H_lambda=H_0 on every configuration with n_e(1-delta_e)=0 for all e, including all uniformly aligned spin configurations with arbitrary internal excitations and all spin configurations with all n=0. The global sublevel sets and multiplicities below J+E coincide exactly because any affected configuration already costs at least J+E, and energies can only increase. This is a fixed total energy cutoff, not an extensive energy-density cutoff. All edge local levels below J+E coincide too. Spins are discrete; no claim of a phonon spectrum or matching classical displacement jets. Independent identical harmonic modes could be added, but would not establish a continuum material model and are unnecessary here.

## 2. Exact reduction and first-order transition

Let beta=1/(kBT). Conditional edge weights A=1+g exp(-beta E) for equal spins, B=exp(-beta J)[1+g exp(-beta(E+lambda))] for unequal. Then for any finite graph with M edges,

 Z_lambda=B^M Z_Potts(K),
 K=log(A/B)=beta J+log(1+g exp(-beta E))-log(1+g exp(-beta(E+lambda))).

On square lattice M/N->2; the regular B factor cannot remove a singularity at a transverse crossing of K_c=log(1+sqrt(q)). Discontinuity of square-lattice Potts q>4 is established by Duminil-Copin et al., arXiv https://arxiv.org/abs/1611.09877; Ann. Sci. ENS publication https://smf.emath.fr/publications/discontinuite-de-la-transition-de-phase-pour-la-percolation-fk-et-le-modele-de-potts. Use known nonzero discontinuity of bond-equality expectation at K_c. Energy per site equals -2 partial_beta log B -2 K' <delta_e> in each phase. If K' nonzero, energy discontinuity magnitude is 2|K'| times the Potts bond-order jump. Thus first-order temperature transitions, not just equal restricted free energies. No numerical estimate of latent heat magnitude needed.

Write p_a=g exp(-beta a)/(1+g exp(-beta a)). K'=J-E p_E+(E+lambda)p_(E+lambda). For 0<E<J, K'>=J-E>0, K(0)=0, K(infinity)=infinity. Unique transverse crossing. For lambda>0 K>beta J at beta>0, so beta_c(lambda)<beta_0=K_c/J, T_c(lambda)>T0. K_lambda=beta p_(E+lambda)>0 at beta>0, so Tc strictly increasing. Bound 0<=log(A/B without exp beta J)<=beta lambda by comparing each excited-state term, giving T0<=Tc<=(J+lambda)/(kB Kc). At fixed lambda,E,J, g->infinity gives K->beta(J+lambda) locally uniformly at finite beta, so the bound is sharp as a supremum over varying g (not at fixed g).

## 3. Arbitrarily large exact transition shift at fixed finite local state space

Fix q>4, J>E>0 and integer g>sqrt(q). As lambda->infinity, for beta=c/lambda with c in compact positive range,

 K(c/lambda,lambda)-> L(c)=log[(1+g)/(1+g exp(-c))],

with local C1 convergence in c. L(0)=0, L(infinity)=log(1+g)>K_c, and L'>0. Its unique root at K_c is

 c_* = log[g exp(K_c)/(1+g-exp(K_c))]>0.

Uniform convergence and monotonicity give lambda beta_c->c_*, hence kB Tc/lambda->1/c_*. Tc unbounded with fixed q,g,J,E and interaction range, despite exact information equality in section 1. No estimator based only on those identical data can have a finite uniform absolute Tc error over lambda>=0: its prediction is constant, while Tc is unbounded. For a finite parameter interval [0,Lambda] the two-point minimax lower bound is (Tc(Lambda)-Tc(0))/2. Relative-error conclusions not asserted. Large lambda changes the microscopic high-energy scale; this is NOT a small-norm perturbation or fixed upper bound on all energies. The additional internal variables are physical-model assumptions, not derived from chemistry. This is an exact first-order order-disorder witness, not actual melting.

## 4. Arbitrarily small low-temperature free-energy discrepancy can hide extra transitions

For all beta>0 and lambda>=0, H_lambda>=H0, and the subset with all internal variables in their ground states gives the undecorated Potts reference Z_base. Since Z0=(1+g exp(-beta E))^M Z_base, at any volume

 0<= (log Z0-log Z_lambda)/N <= (M/N) log(1+g exp(-beta E)).

For periodic square lattice M/N=2. Thus uniformly for beta>=beta_min>0, the dimensionless free-energy difference per site is <=2 log(1+g exp(-beta_min E)), and physical free-energy difference <= that bound/beta_min. Can make arbitrarily small by increasing E, without changing J,q,g or local state dimension. Also sublevel equality below J+E extends to arbitrarily large prescribed finite cutoff. This does NOT bound all low-temperature derivatives, all observables, or the entropy/energy difference at phase coexistence; free-energy closeness alone does not preserve singularities.

Fix J,q,g>sqrt(q) as above, now allow E large (drop E<J), with lambda/E->infinity as E->infinity. Three separated root scales of K=Kc:
 (i) beta=c/lambda, K->L(c) above, C1 on compact c intervals, simple positive slope at c_*.
 (ii) beta=u/E, u>0, K->log(1+g exp(-u)), with C1 on compact strictly positive u intervals because ((E+lambda)/E)exp[-u(E+lambda)/E]->0. Root u_* = log(g/sqrt(q))>0, slope strictly negative.
 (iii) beta fixed near beta0=Kc/J, K->beta J in C1 because E exp(-beta E) and (E+lambda)exp[-beta(E+lambda)] vanish. Root near beta0, slope positive.

On disjoint small intervals around the three limiting roots, uniform C1 convergence gives a unique simple crossing within EACH interval for sufficiently large E and lambda/E. Ordered/disordered behavior locally alternates. At least three genuine first-order transitions for such parameters; no proof of absence of additional roots elsewhere. Baseline lambda=0 has exactly one. Hence arbitrarily small low-temperature free-energy discrepancy plus exact low-energy spectral equality cannot certify number of thermal transitions at higher temperatures in this class. Extra high-T transitions occur at energy scales of order lambda and E; not hidden below beta_min necessarily. No inference that such phases occur in compounds. Known reentrant and decorated spin models are strong collisions; the specific fixed-state-space information obstruction is the candidate contribution, not reentrance itself.

## 5. Executed numerical checks

Units J=kB=1. q=10,g=8,Kc=1.4260624389053682,T0=.7012315679302166,c_*=1.929059961563213. Scalar roots, E=.5:

|lambda|beta_c|Tc/T0|K'(beta_c)|lambda beta_c|
|---:|---:|---:|---:|---:|
|0|1.42606243890537|1|1|0|
|.1|1.32109812367647|1.0794523233|1.0675789079|.1321098124|
|.5|1.02344930864066|1.3933884432|1.3281949667|.5117246543|
|1|.801350729789173|1.7795733951|1.6380589864|.8013507298|
|2|.561372844437044|2.5403124733|2.2281199917|1.1227456889|
|5|.297888954040919|4.7872283264|3.9101513722|1.4894447702|
|10|.167759290228173|8.5006465929|6.6375414507|1.6775929023|
|100|.019000026692837|75.0558123923|55.0654943511|1.9000026693|
|1000|.00192610702160341|740.3858783082|538.8439497747|1.9261070216|

Three sign-crossing roots found by log-grid scan, E=20,lambda=1000: beta .00195168313761456,.0497050293209009,1.42606243890208; temperatures 512.378254814,20.118688464,.701231567932; slopes 515.910482799,-13.9500675651,.999999999934. E=50,lambda=10000: beta .00019350727789784,.0190664240043443,1.42606243890537; temperatures 5167.76428703,52.4482199584,.701231567930; slopes 5319.50996710,-36.7561105696,1.0. For latter, dimensionless free-energy discrepancy <=2.22207101827e-10 at beta>=.5. Root scan is not proof of no additional roots; theorem proves existence asymptotically, numerical roots not interval certified. Parameter grid exploratory, not preregistered.

Independent full enumeration on open 2x2 square q=5,g=2 (different parameters), 625 spin states times 81 bond states =50625 per case, beta=.1,1,3 and lambda=0,.3,5, nine tests. Direct vs exact reduced partition function maximum relative error 6.304168984107506e-16. No particle simulation, finite-size extrapolation or continuum material validation.

Executed replay:
```python
import numpy as np
from scipy.optimize import brentq
from scipy.special import expit
q=10;g=8;J=1;Kc=np.log1p(np.sqrt(q));b0=Kc/J
L=lambda b,E:np.logaddexp(0,np.log(g)-b*E)
def K(b,E,l):return b*J+L(b,E)-L(b,E+l)
def kp(b,E,l):return J-E*expit(np.log(g)-b*E)+(E+l)*expit(np.log(g)-b*(E+l))
print('Kc',Kc,'T0',1/b0,'c',np.log(g*np.exp(Kc)/(1+g-np.exp(Kc))))
for lam in [0,.1,.5,1,2,5,10,100,1000]:
 b=brentq(lambda b:K(b,.5,lam)-Kc,0,b0,xtol=1e-15)
 print(lam,b,1/b,b0/b,kp(b,.5,lam),lam*b)
for E,lam in [(20,1000),(50,10000)]:
 grid=np.geomspace(1e-8,10,20001);r=[]
 for a,b in zip(grid[:-1],grid[1:]):
  if (K(a,E,lam)-Kc)*(K(b,E,lam)-Kc)<0:
   z=brentq(lambda b:K(b,E,lam)-Kc,a,b,xtol=1e-15);r.append((z,1/z,kp(z,E,lam)))
 print('reentrant',E,lam,r,'bound at beta .5',2*L(.5,E))

import itertools,math
q=5;g=2;J=1;E=.5;edges=[(0,1),(0,2),(1,3),(2,3)]
spins=list(itertools.product(range(q),repeat=4));aux=list(itertools.product(range(g+1),repeat=4));cases=[]
for b in [.1,1,3]:
 for l in [0,.3,5]:
  A=1+g*math.exp(-b*E);B=math.exp(-b*J)*(1+g*math.exp(-b*(E+l)));K=math.log(A/B)
  z=math.fsum(math.exp(-b*sum(J*(s[i]!=s[j])+E*(n>0)+l*(n>0)*(s[i]!=s[j]) for (i,j),n in zip(edges,d))) for s in spins for d in aux)
  zmap=B**4*math.fsum(math.exp(K*sum(s[i]==s[j] for i,j in edges)) for s in spins)
  cases.append(abs(z-zmap)/z);print(b,l,cases[-1])
print('max relative',max(cases))
```

## 6. Adversarial prior-art audit and decision

Direct collisions: decoration iteration/temperature dependent couplings and reentrance are established (https://pmc.ncbi.nlm.nih.gov/articles/PMC3066537/); decorated square-lattice Potts partial trace and reentrance have prior literature (search result "Partial Order in Potts Models on the Generalized Decorated Square Lattice"; full publication not independently retrieved). Invisible-state Potts models already preserve ground energy/degeneracy while altering transitions through entropy (Tamura, Tanaka, Kawashima, https://arxiv.org/abs/1005.1523; rigorous results https://academic.oup.com/ptp/article/126/5/983/2938852; review https://arxiv.org/abs/2301.07523). Do not claim novelty for decoration, invisible excitations, entropy-induced first-order transitions, reentrant phases, or ground-state-only ambiguity as generic concepts. Specific model comparison at fixed local state count and exact finite total-energy cutoff, arbitrary transition shift and uniform low-T free-energy control are explicit consequences derived here; originality and scientific significance not cleared. Prior art on continuum: primary AWC paper https://doi.org/10.1103/PhysRevA.4.1597 confirms cavity-weighted blip expansion and effective diameter; searched rigorous pressure bounds but did not establish priority or rule out exact previous inequality. No claim that comparison bound is new; audit incomplete.

GO for an exact lattice-model witness of the information obstruction; NO-GO for extrapolating to continuum melting or manuscript. This closes transition existence/persistence only in the specified lattice class. The major goal remains a significant physically relevant predictive theorem. Next: examine whether a continuum model with rigorously established coexistence (e.g. liquid-vapor or multicomponent demixing, not falsely called melting) can carry the static-equivalence mechanism, or prove a strong experimentally falsifiable bound under realistically bounded local interaction/entropy resources. Distinguish finite total energy cutoff from extensive low-energy equivalence; arbitrary shift relies on unbounded lambda. Avoid more routine exact-model examples without a novel resource bound. No CI certification, no new spending.
