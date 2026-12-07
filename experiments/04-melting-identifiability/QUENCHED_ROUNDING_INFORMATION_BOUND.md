# Quenched rounding with quadratic free-energy error: a microscopic obstruction

2026-12-07 UTC. Separate two-dimensional order–disorder lattice track; not continuum melting. Builds on EXACT_LATTICE_IDENTIFIABILITY.md and RESOLUTION_AWARE_TRANSITION_THEOREM.md. Earlier continuum proofs and failed numerical gates unchanged. No new spending or particle simulations.

## 1. Fixed resource comparison and exact static information

Square-lattice q=10 Potts spins; independent bond internal variables with one state n_e=0 and g=8 states n_e=1. J>0, E=J/2, lambda0=J. Set lambda_e=lambda0+epsilon xi_e, with xi_e independent Uniform[-1,1], quenched, 0<epsilon<=J/2. H=sum_e[J(1-delta_e)+E n_e+lambda_e n_e(1-delta_e)], delta_e=1 for equal visible spins. All models retain the same state spaces, nearest-neighbor range, bounded bond energies [0,3J], all q ground states, identical all-aligned and all-unexcited sectors, and the same global energy sublevels strictly below 1.5J (any affected configuration has energy at least J+E, since lambda_e>=0). This cutoff is total energy, not extensive. Sup local interaction difference from clean model <=epsilon. Each realization is spatially inhomogeneous: distribution is translation invariant and ergodic, not the individual Hamiltonian. This extends the previous homogeneous model class.

At fixed beta, exact bond trace gives A=1+g exp(-beta E), B_e=exp(-beta J)(1+g exp[-beta(E+lambda_e)]), K_e=log(A/B_e). Z=prod B_e Z_Potts({K_e}). Clean K is strictly increasing in beta since K_beta>=J-E>0, crosses Kc=log(1+sqrt(q)) once, and gives a genuine first-order thermal energy jump from the known q>4 Potts theorem (Duminil-Copin et al., arXiv:1611.09877). For each positive beta, epsilon>0, K_e are iid positive, bounded, absolutely continuously distributed: partial K_e/partial lambda_e=beta g exp[-beta(E+lambda_e)]/(1+g exp[-beta(E+lambda_e)])>0. Dependence on beta is smooth and monotone for every edge. The microscopic H itself is temperature independent.

## 2. Rounding: account explicitly for temperature-dependent effective disorder

Established prior art: Aizenman–Wehr, PRL 62,2503 (1989), DOI 10.1103/PhysRevLett.62.2503; CMP 130,489–528 (1990), DOI 10.1007/BF02096933. The latter explicitly discusses random-bond Potts in section 2(ii), Theorem 4.1 and Corollary 4.2. The publisher DOI open attempt failed in web retrieval; full-text HTML transcription (https://www.academia.edu/22069452/Rounding_effects_of_quenched_randomness_on_first-order_phase_transitions) was inspected for these statements, and institutional abstracts confirm elimination of latent heat. Do not claim novelty for disorder rounding. For our nonlinear effective K_e(beta), do NOT simply equate differentiability under a uniform shift of K with differentiability along beta.

At any fixed beta>0, the effective iid ferromagnetic couplings have a continuous law. Applying AW at this fixed beta to a uniform additive shift of the couplings yields equality of disorder-averaged edge agreement in free and uniformly ordered boundary conditions in the infinite-volume limit (the theorem applies to independent coupling classes, e.g. horizontal and vertical edges). Edwards–Sokal coupling relates expected edge occupation to agreement by p_e<delta_e>, p_e=1-exp(-K_e)>0. For a fixed disorder realization, wired random-cluster measure stochastically dominates free, so each wired-minus-free edge occupation gap is nonnegative and each agreement gap is nonnegative. Equality after disorder averaging forces equality almost surely for each edge. For the countable edge set, monotone coupling therefore gives equality of free and wired random-cluster measures almost surely at the fixed beta. This does not imply equality of color-selected ordered spin measures or a lack of symmetry breaking.

To transfer to the physical temperature path, for any given edge and beta_n->beta, its finite-box free/wired expectations are continuous in beta_n and bound the corresponding infinite-volume edge occupation probabilities from below/above. At beta with equality, taking the box large makes their bounds coincide. This yields continuity of the infinite-volume edge agreement at beta (for a sequence use the countable intersection of full-measure sets, or use only continuity at the limit beta and bounding free/wired expectations for each beta_n). Derivative of log Z in beta is sum of (log B_e)' + K_e' <delta_e>. The coefficients are smooth and bounded on compact positive-beta intervals; equality of agreement expectations eliminates the energy-density ambiguity, even for edge-dependent K_e'. Under standard finite-range ergodic pressure limits, expected finite free-boundary derivative per site converges at every beta to a continuous value: local edge expectations squeeze between free and wired boxes in the bulk, boundary fraction vanishes, bounded terms allow dominated convergence in disorder and beta. Integrating the finite-volume derivatives and passing to limit gives differentiability of quenched pressure along the actual beta path. Thus quenched physical f_epsilon(T) is C^1 for T>0, no entropy atoms/latent heat, for every epsilon>0. The statement is about deterministic infinite-volume quenched free energy, not a simultaneous all-beta samplewise assertion about every Gibbs state. A magnetic transition or other continuous nonanalyticity may persist; no proof that all thermodynamic phase transitions disappear, no claimed heat-capacity analyticity.

## 3. Independent-disorder quadratic bound

In a finite periodic graph of N sites and M=2N bonds, f_epsilon=-(beta N)^-1 E log Z(lambda0+epsilon xi), and f0 analogous with all couplings lambda0. For fixed other couplings, derivative of log Z wrt lambda_e is -beta <X_e>, X_e=n_e(1-delta_e) in {0,1}; second derivative beta^2 Var(X_e) in [0,beta^2/4]. Taylor with uniform remainder gives 0<=E_xi log Z(...,lambda0+epsilon xi,...)-log Z(...,lambda0,...)<= beta^2 epsilon^2 Var(xi)/8, by Jensen or convexity and mean zero. Independence lets one condition on previously randomized coordinates and replace the M couplings one at a time. Since Var(xi)=1/3,

  0 <= f0(T)-f_epsilon(T) <= (M/N) beta epsilon^2/24
       = epsilon^2/(12 kB T)  (periodic square lattice).

Open boundaries M/N<=2 satisfy same bound. This is uniform in volume, valid at arbitrary positive T, and persists in quenched thermodynamic limit (standard ergodicity and boundary-independent free energy). It is not a deterministic samplewise quadratic bound, not an annealed average, and not an equality or exact asymptotic coefficient in infinite volume. Per-realization deterministic sup norm bound remains 2epsilon per site. Independence and zero mean essential for this proof. General independent mean-zero bounded local perturbations with observable oscillation R_e use beta epsilon^2 sum Var(xi_e) R_e^2/(8N).

## 4. Entropy concentration and impossibility of a uniform microscopic curvature cap

Let clean transition at T_c have entropy atom S=L/T_c>0. Let mu_epsilon=-f_epsilon'' (distributional nonnegative entropy measure); no atoms by section 2. Write d(T)=f0(T)-f_epsilon(T)>=0 and d_c<=delta_c=epsilon^2/(12 kB T_c). Exact centered tent D_h f=2f(T_c)-f(T_c-h)-f(T_c+h). Then D_h f_epsilon=D_h f0-2d(T_c)+d(T_c-h)+d(T_c+h)>=S h-2delta_c, for 0<h<T_c. No uniform-in-window bound needed, just the center discrepancy and one-sided sign. Consequently

 mu_epsilon((T_c-h,T_c+h)) >= S-2delta_c/h.

Choose h=4delta_c/S sufficiently small to be interior. Then at least S/2 of entropy rise occurs in the interval of radius h=epsilon^2/(3 kB T_c S)=O(epsilon^2). More strongly, if mu_epsilon is absolutely continuous there with density bounded by M_epsilon (or if entropy is Lipschitz with this constant), D_h f_epsilon<=M_epsilon h^2 and hence

 M_epsilon >= S^2/(8delta_c) = (3/2) kB T_c S^2 / epsilon^2.

If the curvature has singular continuous components the density bound is not inferred; the interval mass inequality still holds, and no uniform Lipschitz bound on entropy can hold. Can state as lower bound on the minimal constant of measure domination mu<=M dT, infinity if none. For continuous entropy s_epsilon the average rise across the interval is >=S/(4h)=S^2/(16delta_c) (weaker factor than tent). If regular heat capacity exists as a bounded density, sup C_V/T meets the sharper bound. This establishes a physically specified bounded microscopic lattice Hamiltonian class with a fixed nonzero reference latent heat and arbitrarily accurate quenched free energy, for which no common finite background curvature cap is possible. The cap is a genuine additional thermodynamic regularity prior. Uniform local energy bounds and state dimension do not suffice. The lower bound is not an equality, not a determination of a universal crossover width, and not a claim that all rounded entropy lies in this window. The window is sufficient for a guaranteed fraction; concentration may be much narrower or additional anomalies may exist. No assertion of sharp disorder exponent, correlation length, or finite-size observability. Thermodynamic limit first, then epsilon->0.

## 5. Executed numerical checks and illustrative certified lower bounds

Units J=kB=1. Solve clean K=Kc: beta_c=.8013507297891079, T_c=1.2478930421179883, K_beta=1.6380589863708213. Use Baxter pure Potts latent heat formula (Baxter J Phys C 6 L445, DOI 10.1088/0022-3719/6/23/005; formula also reported in https://arxiv.org/abs/hep-lat/9407004 and tabulated q=10 value .6960494): L_Potts/J=2(1+1/sqrt(q)) tanh(theta/2) prod_(n>=1) tanh(n theta)^2 with cosh(theta)=sqrt(q)/2. Product truncated at n=100 in double precision; no interval certification. L_Potts/J=.6960494315219099; decorated L/J=K_beta * L_Potts/J=1.140170026262766, S/kB=.913676082629334. The rigorous positive S follows from established first-order theorem independent of numerical product.

delta_c/J=.06677922748242567 (epsilon/J)^2, h/(J/kB)=.2923540574259164 (epsilon/J)^2, required M/(kB^2/J)>=1.5626191246907235 (J/epsilon)^2 if measure dominated. Numerical illustrations:
|epsilon/J|delta_c/J|h/(J/kB)|M lower bound in kB^2/J|
|---:|---:|---:|---:|
|.1|.0006677922748242568|.0029235405742591646|156.2619124690723|
|.03|.0000601013047341831|.0002631186516833248|1736.2434718785817|
|.01|.00000667792274824257|.0000292354057425916|15626.191246907234|

Independent finite open 2x2 lattice check: N=4,M=4, count 10000 visible configurations grouped into 12 nonzero bond mismatch patterns, internal states exactly traced. Integrate quenched log Z over four uniform independent bond variables via tensor 6- and 10-node Gauss–Legendre per dimension. 16 exploratory cases beta J=.2,.8,1.4,3; epsilon/J=.001,.01,.1,.5. Compare against finite open-graph bound (M/N) beta epsilon^2/24, not periodic coefficient. All 16 gaps nonnegative and within bound; max gap/bound .9945646293392388; max quadrature difference 1.0921038379185788e-13 (absolute free energy in J units). The finite-volume second-order Taylor coefficient beta/(6N) sum Var_0(X_e) also checked: at epsilon=.001 normalized gaps match coefficients (absolute deviations <2e-9 J^-1). No physical rounding measured: finite graph is analytic in all couplings; AW is the infinite-volume input. No preregistration or interval arithmetic.

|beta J|epsilon/J|gap/J|ratio to finite-volume bound|
|---:|---:|---:|---:|
|.2|.001|6.46695305326e-9|.776034366392|
|.2|.01|6.46695393743e-7|.776034472492|
|.2|.1|6.46693310252e-5|.776031972302|
|.2|.5|.00161660688469|.775971304653|
|.8|.001|3.31521543113e-8|.994564629339|
|.8|.01|3.31521020282e-6|.994563060847|
|.8|.1|.000331468708266|.994406124799|
|.8|.5|.00825525182175|.99063021861|
|1.4|.001|2.81431895937e-8|.482454678749|
|1.4|.01|2.81433622961e-6|.482457639362|
|1.4|.1|.000281606054851|.482753236887|
|1.4|.5|.0071405509696|.489637780772|
|3|.001|4.75113471858e-10|.00380090777486|
|3|.01|4.75137731796e-8|.00380110185437|
|3|.1|4.77569636534e-6|.00382055709227|
|3|.5|.000135306280233|.00432980096747|

Replay (executed):
```python
import itertools
import numpy as np
from scipy.special import logsumexp, roots_legendre, expit
from scipy.optimize import brentq
q,g,J,E,l0=10,8,1.,.5,1.
N=4; edges=[(0,1),(0,2),(1,3),(2,3)]; M=len(edges)
patterns=np.array(list(itertools.product([0,1],repeat=M)))
counts=np.zeros(2**M,dtype=int)
for s in itertools.product(range(q),repeat=N):
    idx=sum((s[i]!=s[j])*2**(M-1-k) for k,(i,j) in enumerate(edges)); counts[idx]+=1
mask=counts>0; patterns=patterns[mask]; lc=np.log(counts[mask])
def logz(b,l):
    A=np.logaddexp(0,np.log(g)-b*E)
    B=-b*J+np.logaddexp(0,np.log(g)-b*(E+l))
    return logsumexp(lc+M*A+(B-A)@patterns.T,axis=-1)
def integrate(n):
    t,w=roots_legendre(n); w=w/2
    grid=np.array(list(itertools.product(t,repeat=M))); weights=np.prod(np.array(list(itertools.product(w,repeat=M))),axis=1)
    out=[]
    for b in [.2,.8,1.4,3.]:
        A=np.logaddexp(0,np.log(g)-b*E); B=-b*J+np.logaddexp(0,np.log(g)-b*(E+l0))
        probs=np.exp(lc+M*A+(B-A)*patterns.sum(1)-logz(b,np.full(M,l0)))
        occ=(probs@patterns)*expit(np.log(g)-b*(E+l0)); c=b/(6*N)*sum(occ*(1-occ))
        for e in [.001,.01,.1,.5]:
            d=weights@(logz(b,l0+e*grid)-logz(b,np.full(M,l0)))/(N*b)
            bound=M/N*b*e*e/24
            out.append((b,e,d,bound,d/bound,d/(e*e),c))
    return np.array(out)
a=integrate(6); z=integrate(10)
print('microstates spin',counts.sum(),'positive masks',mask.sum(),'quadrature max absolute discrepancy',np.max(abs(a[:,2]-z[:,2])))
print('beta eps gap bound ratio gap/eps2 Taylor coeff')
for row in z:print(' '.join(f'{v:.12g}' for v in row))
assert np.all(z[:,2]>=0) and np.all(z[:,2]<=z[:,3]); print('max ratio',max(z[:,4]))
K=lambda b:b+np.logaddexp(0,np.log(g)-b*E)-np.logaddexp(0,np.log(g)-b*(E+l0))
b=brentq(lambda b:K(b)-np.log1p(np.sqrt(q)),0,2)
kp=1-E*expit(np.log(g)-b*E)+(E+l0)*expit(np.log(g)-b*(E+l0))
th=np.arccosh(np.sqrt(q)/2); Lpotts=2*(1+1/np.sqrt(q))*np.tanh(th/2)*np.prod(np.tanh(np.arange(1,101)*th)**2)
L=kp*Lpotts; S=b*L; delta_coeff=b/12; hcoeff=4*delta_coeff/S; Mcoeff=S*S/(8*delta_coeff)
print('bulk',b,1/b,kp,Lpotts,L,S,delta_coeff,hcoeff,Mcoeff)
for e in [.1,.03,.01]: print('certificate',e,delta_coeff*e**2,hcoeff*e**2,Mcoeff/e**2)
```

## 6. Novelty and research decision

AW already proves rounding of random-bond Potts latent heat; Hui–Berker and Cardy review (DOI 10.1016/S0378-4371(98)00489-0) are direct collisions. Baxter exact pure latent heat, decoration trace, FK monotonicity, bounded-variable variance and independent coordinate replacement are established tools. The candidate contribution is the explicit resource-constrained combination: exactly preserved low-energy sublevels, O(epsilon^2) quenched free-energy closeness, a fixed latent-heat atom rounded, and a rigorous entropy-concentration/curvature lower certificate with constants. Not a new rounding theorem or disorder critical exponent; no exhaustive originality search. Earlier approximation-theory prior art remains. We have resolved the proposed resource-only uniform curvature certificate negatively on the enlarged inhomogeneous 2D class. No conclusion for strictly homogeneous models alone or actual 3D materials, no microscopic proof of attainment of the sharp smooth-vs-kink threshold, no actual melting computation, no CI. No new spending. GO for consolidating the obstruction and quantitative inequality; NO-GO for claiming manuscript-level novelty. Next prioritize a targeted literature collision audit and a physically relevant sufficient certificate with independently verifiable correlation bounds (or return to continuum track). Stop adding routine lattice examples if no distinct result emerges.
