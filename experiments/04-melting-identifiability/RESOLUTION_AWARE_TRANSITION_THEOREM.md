# Resolution-aware thermodynamic transition detection and stability

2026-12-07 UTC. Extends BOUNDED_RESOURCE_TRANSITION_INSTABILITY.md and the separate continuum pressure track. No new spending, physical simulation, or experimental validation. Distinguish exact mathematical sharpness in a free-energy function class from sharpness in a realizable bounded microscopic Hamiltonian class.

## 1. Setup and local curvature observable

At fixed external pressure, let f,g be finite concave equilibrium Gibbs free energies per particle (or consistently per mole) on a positive-temperature interval I. At fixed volume use Helmholtz instead and C_V instead of C_P. Use physical free energy, not beta times free energy; all units consistent. Entropy s=-g' is nondecreasing, and the nonnegative locally finite distributional measure mu_g=-g'' is the entropy-increment measure. At a first-order thermal kink t, atom S=mu_g({t})=s(t+)-s(t-)=L/t>0 (latent enthalpy per particle divided by temperature). This concerns thermal energy/entropy jumps, not all structural changes or first-order transitions in other control variables. At smooth points the density is C_P/T. A concave finite function is locally Lipschitz, but its curvature measure can have atoms and singular continuous components.

For t+-h in I define D_h g(t)=2g(t)-g(t-h)-g(t+h). Twice integrating the distributional second derivative, or testing mu_g against the compact tent function, gives

 D_h g(t)=integral (h-|u-t|)_+ d mu_g(u).

Endpoint atoms contribute zero. In particular a kink of mass S at t contributes S h. If ||f-g||_infty<=delta on the three points (or I), |D_h f-D_h g|<=4 delta. The factor 4 is exact for arbitrary pointwise errors. If 0<=g-f<=delta everywhere, the difference is <=2 delta instead. Unknown affine offsets cancel in D_h; alternatively uniform discrepancy may be measured after a common consistent affine alignment, if justified by the observation model. No derivatives of noisy measurements are required.

Unconditionally, a reference atom S at t implies

 mu_g((t-h,t+h)) >= S-4 delta/h.

Indeed D_h g>=S h-4delta and D_h g<=h times the open-interval mass. This is a lower bound on integrated entropy increase, not on latent heat or existence of another atom. It remains valid when a kink rounds into a continuous anomaly.

## 2. Exact detection threshold with independently bounded smooth background

Assume for the comparison g that on the interval in question its curvature has decomposition

 mu_g=c_g(T)dT + sum_j S_j delta_(t_j), 0<=c_g<=M a.e., S_j>0,

with no singular continuous part. M has units energy/(particle K^2) (or molar analogue), e.g. M=Cmax/Tmin from a certified upper bound on regular heat capacity and a positive temperature floor. This is a substantial additional prior, not implied by bounded local microscopic energy, finite interaction range or thermodynamic stability. If no kink in (t-h,t+h), D_h g(t)<=M h^2. Therefore

 S h>4delta+M h^2  =>  at least one g kink in (t-h,t+h).

More generally weighted kink mass sum_j S_j (1-|t_j-t|/h)_+ >= S-4delta/h-M h. It implies unweighted sum of atom strengths in the open interval at least this number (or zero if RHS negative). One cannot conclude that an atom of strength exactly S persists, or that an individual atom attains the summed lower bound without a count/separation prior.

For M>0 choose h_opt=S/(2M) provided window is interior. Maximum of S h-M h^2=S^2/(4M), so if delta<S^2/(16M), detection is guaranteed. If M=0 any h>4delta/S within I suffices. If the window is restricted, optimize over allowed h; if S^2/(16M) fails or the optimal window is unavailable, this criterion gives no guarantee, not proof of absence.

For M>0 and 0<delta<S^2/(16M) the allowed interval is (h_-,h_+), with

 h_-=(S-sqrt(S^2-16M delta))/(2M)=8delta/(S+sqrt(S^2-16M delta)),
 h_+=(S+sqrt(S^2-16M delta))/(2M).

If the closed window of any h just above h_- fits in I, a comparison atom lies at distance <=h_- (limit of h down to h_-, locally finite measure with possible accumulating atoms requires care: if infinitely many atoms accumulate at distance h_-, only infimum distance is guaranteed; state as inf distance, or actual distance when locally finite atom set). For delta=0 identical curves, measures coincide. h_-=4delta/S+O(M delta^2/S^3) as delta->0 with fixed S,M. No assumption of phase-restricted branches, structural equivalence, or phase persistence beyond the background prior.

## 3. Matching all transitions under explicit separation and strength assumptions

Suppose BOTH curves have finite atom sets, each atom strength >=S_min>0, regular density <=M and no singular continuous component. Every atom is at least h from I boundaries, and pairwise separation within each curve is >2h. If S_min h>4delta+Mh^2, apply local detection in each direction. Each reference atom has at least one target atom within h and at most one by target separation; the reciprocal assertion makes this a bijection (two reference atoms cannot map to same target because of reference separation). Counts identical, matched locations differ by <h. Without separation, clusters may split/merge; without a minimum strength for ALL atoms, weak unmatched extras may exist. A hard threshold on strength alone is not stable if a strength crosses the threshold by an arbitrarily small amount. For a reference strong atom S and a known at-most-one target atom in the window, its target strength is >= S-4delta/h-Mh. This permits a margin/gray zone rather than pretending that thresholded sets match exactly. For two matched atoms S_f,S_g whose centers differ by a<h and no others within the reference tent, evaluating the tent gives |S_f-S_g(1-a/h)|<=4delta/h+Mh, since each smooth term lies in [0,Mh^2]. This is a weighted strength estimate, not a guaranteed relative error.

## 4. Sharpness in the concave-function class

Translate temperature origin to t=0 locally (physical temperatures remain positive by choosing t0 sufficiently large). For fixed S,M>0 and interval containing [-a,a], a=S/(2M), reference kink f(x)=-S|x|/2. A no-atom concave C^{1,1} competitor is

 g(x)= {-M x^2/2-S^2/(8M), |x|<=a; f(x), |x|>=a} + S^2/(16M).

Slopes match at +/-a, curvature density M inside and zero outside. Uniform error exactly S^2/(16M): unshifted difference is -S^2/(8M) at center and 0 outside, and the vertical shift centers this range. The lower bound from D_a f=S a and D_a g<=M a^2 proves optimality against every such smooth competitor, with no need for a numerical optimization. This also proves exact minimum distance between the class of concave curves with an atom >=S in the interior (window fits) and no-atom class with curvature <=M, as the lower bound holds uniformly over the class and this pair attains it. If strict C-infinity regularity demanded, smoothing the competitor by mollification preserves concavity and bound and approaches the same infimum; not necessarily attained within C-infinity. Common affine entropy offset can enforce nonnegative entropy and common energy offset, without affecting error. These are local thermodynamically admissible functions, not demonstrated as equilibrium curves of a particular finite-range Hamiltonian. Do not extend them to T=0 with a third-law claim.

For deterministic measurement noise ||y-f||<=eta, comparing two hypotheses consistent with observations gives delta=2eta. With adequate windows, atom-vs-smooth uniformly distinguishable if eta<S^2/(32M); at or above this threshold the midpoint of extremal curves is consistent with both, so no algorithm can guarantee correct classification. This is sharp for the specified function classes and continuous coverage, not a statistical confidence bound. If M unbounded, sharp lower distance goes to zero; finite entropy jumps alone cannot guarantee atom detection versus arbitrarily narrow continuous anomalies. One-sided known model error instead of two-sided observation noise improves constants as in section 1.

Pure atom location lower example: f=-S|x|/2, g=-S max(|x|,h)/2+S h/4. Both concave, g has two atoms S/2 at +/-h, f one atom S at 0, ||f-g||=S h/4; nearest-atom distance h exactly. Thus constant 4 in the M=0 unseparated nearest-atom bound cannot improve. This example splits the strength and does not prove sharpness in the same-minimum-strength separated class. For a single shifted kink with identical jump strength, f=-S|x|/2, g=-S|x-a|/2, distance S|a|/2 (when interval contains both sides). Provides an order-delta/S minimax location lower bound for two models under bounded observation error, not the optimal constant in separated class.

## 5. Finite measurement grid and operational threshold

Uniform grid spacing DeltaT with centered sample t_i within r<=DeltaT/2 of a true kink t0, halfwidth h=k DeltaT>r and all three sample points available. Data y_i=g(T_i)+e_i, |e_i|<=eta. If window has no atom and regular curvature <=M, D_h y_i<=M h^2+4eta. If atom strength S at t0, D_h y_i>= S(h-r)-4eta. Therefore a strict deterministic detection margin exists if

 S(h-r)>M h^2+8eta.

For a grid, maximize S(h-r)-M h^2 over allowed integer h; the continuum optimum h=S/(2M) is only an ideal guide. A flagged center D_h y_i>Mh^2+4eta guarantees some atom within its open window under background assumptions; no guarantee of exact atom location or count from overlapping windows. For bounded grid error no interpolation guarantee needed. One cannot treat random measurement errors as bounded unless the stated confidence/coverage assumptions justify it.

## 6. Microscopic perturbation corollary and connection to fold

If two equilibrium Hamiltonians at fixed pressure share common state space, masses, thermodynamic conventions and satisfy |H_1-H_0|<=N u in classical configuration energy or common-domain quadratic-form order, then finite-volume Gibbs variational/partition-sum monotonicity gives |f_1-f_0|<=u; passes to equilibrium thermodynamic limit. Common NPT volume integration and same PV term assumed; phase identities not required. Thus use delta=u; for nonnegative 0<=H1-H0<=N u use 2u instead of 4u in the tent error. For periodic square lattice local per-bond bound eps gives u<=2eps. This turns model uncertainty into a sufficient thermodynamic localization bound when both regular heat capacities, strengths and separation are independently certified. Bounded local interaction norm does NOT imply finite M independent of system size, particularly near criticality; finite-volume heat capacity grows with N around a first-order transition. No circular use of unknown transition heat capacities as independent input.

For previous exact fold, S=L/T with L=O(sqrt(d)) and T approaching finite positive T*, so S^2=O(d); new pair separation is also O(sqrt(d)). The free-energy norm upper bound is O(d). Thus the scale delta~S^2/M and spacing ~S/M is consistent with the fold. This is a scaling consistency observation only: no independent finite M uniform in d for the decorated Potts model has been proved, and the upper norm bound is not an exact difference. Cannot assert it attains sharp constant. No physical melting branch extrapolation.

Illustrative molar numbers, not measured: S=10 J/(mol K), independently stipulated M=.03 J/(mol K^2) across full comparison window. Exact distance threshold S^2/(16M)=208.333333 J/mol; continuous measurement noise threshold eta=104.166667 J/mol. At pairwise free-energy discrepancy delta=20 J/mol the h_- bound is approximately 8.20 K, assuming adequate boundary distance and atom/background prior. h_opt=166.666667 K; for full sharp detection threshold the window must extend this far on both sides. If M or S not independently justified, no numerical material prediction.

## 7. Executed checks (not a preregistered experiment)

Python NumPy/SciPy HiGHS linear programs on 401 equally spaced points x in [-2a,2a] for S=.25,1,4 and M=.1,1,10. Independent discrete optimization variables g_i and error delta; minimize delta subject to |g_i-f_i|<=delta and 0<=2g_i-g_(i-1)-g_(i+1)<=M step^2. Scaling by S^2/M avoids poor conditioning. This feasible discrete class relaxes continuous problem, but aligned grid contains the three tent points and exact smooth competitor is feasible. All nine LPs returned optimal objective matching S^2/(16M), maximum relative difference 3.2529534621517087e-14. This is floating-point optimization not interval certification.

|S|M|computed optimum|analytic optimum|
|---:|---:|---:|---:|
|.25|.1|.03906249999999873|.0390625|
|.25|1|.003906249999999976|.00390625|
|.25|10|.00039062499999999753|.000390625|
|1|.1|.6249999999999797|.625|
|1|1|.06249999999999962|.0625|
|1|10|.0062499999999999604|.00625|
|4|.1|9.999999999999675|10|
|4|1|.9999999999999939|1|
|4|10|.09999999999999937|.1|

Executed 1000 random synthetic concave piecewise-quadratic curves (seed 20261207; eight random positive atoms and nonnegative quadratic background each). Direct tent vs finite difference maximum absolute discrepancy 2.1316282072803006e-14, random bounded noise max observed ratio to 4delta=.9294805102209005. Exact extremal smooth example sampled supremum .0625 vs .0625; split-atom examples h=.01,.1,.5 errors .0025000000000000022,.025000000000000022,.125 vs S h/4. Random tests not proof; proofs above. No actual material measurement, particle simulation or calibration.

Replay (executed):
```python
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
for S in [.25,1.,4.]:
 for M in [.1,1.,10.]:
  a=S/(2*M); x=np.linspace(-2*a,2*a,401); h=x[1]-x[0]; f=-S/2*np.abs(x); n=len(x)
  scale=S*S/M; f=f/scale
  A=lil_matrix((4*n-4,n+1)); b=np.zeros(4*n-4); r=0
  for i in range(n):
   A[r,i]=1;A[r,n]=-1;b[r]=f[i];r+=1
   A[r,i]=-1;A[r,n]=-1;b[r]=-f[i];r+=1
  for i in range(1,n-1):
   A[r,i-1]=1;A[r,i]=-2;A[r,i+1]=1;r+=1
   A[r,i-1]=-1;A[r,i]=2;A[r,i+1]=-1;b[r]=M*h*h/scale;r+=1
  c=np.zeros(n+1);c[-1]=1
  sol=linprog(c,A_ub=A.tocsr(),b_ub=b,bounds=[(None,None)]*n+[(0,None)],method='highs')
  assert sol.success,sol.message
  exact=S*S/(16*M); found=sol.fun*scale
  print('LP',S,M,found,exact,abs(found/exact-1))
rng=np.random.default_rng(20261207); worst=0.; worstnoise=0.; ntest=1000
for i in range(ntest):
 S=rng.uniform(.01,4,8); t=rng.uniform(-2,2,8); M=rng.uniform(0,4); c=rng.uniform(-1,1); h=rng.uniform(.01,1); delta=rng.uniform(0,.1)
 f=lambda x:-M*x*x/2-np.sum(S*np.maximum(x-t,0))
 d=2*f(c)-f(c-h)-f(c+h)
 truth=M*h*h+np.sum(S*np.maximum(h-np.abs(t-c),0))
 worst=max(worst,abs(d-truth))
 n=rng.uniform(-delta,delta,3); error=abs(2*n[1]-n[0]-n[2]);worstnoise=max(worstnoise,error/(4*delta))
 assert abs(d-truth)<1e-12 and error<=4*delta+1e-12
print('tent',ntest,'max error',worst,'max noise ratio',worstnoise)
S=1.;M=1.;a=S/(2*M);x=np.linspace(-2,2,40001);f=-S/2*np.abs(x)
g=np.where(np.abs(x)<=a,-M*x*x/2-S*S/(8*M),f)+S*S/(16*M)
print('smooth supremum',np.max(abs(g-f)),S*S/(16*M))
for h in [.01,.1,.5]:
 g=-S/2*np.maximum(np.abs(x),h)+S*h/4
 print('split',h,np.max(abs(g-f)),S*h/4)
```

## 8. Novelty boundary and decision

Thermodynamic entropy/latent heat identity is standard (https://doi.org/10.3390/e24010031, https://www.damtp.cam.ac.uk/user/tong/statphys/statmechhtml/S5.html). Strong direct mathematical prior art: Mironenko, approximation by functions with bounded second derivative (2008), https://doi.org/10.4213/mzm4103, and earlier uniform deviation paper https://m.mathnet.ru/php/archive.phtml?jrnid=smj&option_lang=eng&paperid=899&wshow=paper. Their abstracts explicitly connect uniform approximation distance to second modulus of continuity; full theorem not audited here, so do not claim novelty of exact approximation constant before reading. Kink detection and noisy piecewise-smooth approximation prior art https://doi.org/10.1016/j.jco.2015.09.002, https://doi.org/10.1111/jtsa.70035 (different statistical noise setting). Tent identities, sup-norm bounds, quadratic smoothing and optimal recovery are elementary ingredients. Candidate research value is integration with microscopic energy error and thermodynamic atom/phase-set stability; significance/priority not established. No publication or CI certification. No new spending.

GO for resolution-aware function-class theorem as an explicit necessary/sufficient information statement, NO-GO for manuscript based solely on these elementary inequalities. Next decisive target: determine whether a physically realizable finite-range Hamiltonian family can attain the smooth-vs-kink threshold or a distinct sharper resource-limited bound, or independently derive a uniform noncritical background heat-capacity certificate from microscopic data. If no substantial novelty beyond approximation theory, consolidate and stop this spin-off rather than manufacture significance. Preserve continuum pressure theorem and original failed numerical gates.
