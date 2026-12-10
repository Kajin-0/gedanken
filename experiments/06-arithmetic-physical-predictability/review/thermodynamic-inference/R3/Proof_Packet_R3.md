# Sharp dimension-dependent limits on active inference of hidden entropy production
## Standalone mathematical proof packet — R3

This is a provisional proof packet for adversarial review, not a final manuscript or a claim of experimental validation. The problem is inference of a baseline stationary entropy production rate from a continuously observed binary aggregate of a finite Markov chain, with calibrated common barrier controls. The main mathematical claim is an exact minimax observation-time exponent that grows linearly with microscopic dimension. No project history or external computational evidence is required to check the proof.

## 1. Model and statements

Let m>=3, n=m+1. The visible label A consists of a singleton state, while B consists of m hidden states. Use dimensionless rates, all states even under physical time reversal. Write 1 for the m-vector of ones, r=2, 0<delta<=1/8, d=(d_1,...,d_m) with distinct centered slopes in [-1,1], D=diag(d), and v=r1+delta d. K is a real row generator on B with strictly positive offdiagonal entries and both row and column sums zero. The baseline generator is

    Q_K = [ -mr, v^T ; v, K-diag(v) ].

The stationary law is uniform on n states. The baseline entropy production in units of k_B per unit time is

    Sigma(K)=(1/n) sum_{i<j in B} (K_ij-K_ji) log(K_ij/K_ji).

Gateway edges contribute zero. The observations consist only of the binary label and its exact switching times, not microscopic jump channels. A common positive barrier multiplier c(t) applies to all A--B edges in both directions, and another b(t) to all internal B edges. Both are bounded by a given C>0. Controls may be piecewise continuous, chosen by a common observation-history policy at almost surely finitely many policy decision times, including parameter-independent randomization. Independent resets to the same uniform microscopic distribution are available, with almost surely finitely many resets under either hypothesis on the hard time budget; only observed physical time is charged, with hard total budget T. Decisions to truncate, reset or stop may depend on previously observed data. No microscopic preparation, calorimetry or independently addressable hidden edges. We do not claim a law for other observation maps or other interventions.

For two fixed known internal generators K,L with the same slopes and different Sigma, define p as the smallest h for which the ordered scalar moment

    W_h(K;t_1,...,t_{h-1})=(1/m)1^T D exp(K t_1) D ... exp(K t_{h-1}) D 1

differs for K and L at some nonnegative t_j. W_0=1, W_1=0.

Theorem 1 (pairwise classification). Such p exists and 2<=p<=2m-3. At fixed average discrimination error e in (0,1/2), optimal observed time for these known binary hypotheses is Theta(delta^(-2p)) as delta->0, with constants and a small-delta threshold allowed to depend on K,L,d,m,C,e. The lower bound holds against all stated adaptive controls and resets. There are fixed pairs with p=2m-3, one reversible and the other irreversible, rates in [1/2,3/2], same trace, and fixed positive entropy gap.

Theorem 2 (uniform estimation). Let H be any nonempty compact parameter class of (d,K), with d sorted, centered, in [-1,1], adjacent gaps >=s>0 and all offdiagonal K_ij in a fixed interval [a,b], 0<a<b<infinity. The designer knows H, delta, m, C, but not d or K. For any fixed absolute tolerance eps>0 there is a finite family of fixed-duration positive-control protocol templates independent of delta and e, and an estimator based on repetitions of those protocols, with

    sup_{theta in H} Pr_theta(|Sigmahat-Sigma(theta)|>=eps)<=e

using T=O(delta^(-(4m-6)) log(1/e)) for e in (0,1/4], as delta->0. The constants and small-delta threshold depend on the class, m, eps, C, not e. If H contains a saturating pair from Theorem 1 with gap>2eps, then every admissible adaptive control/reset policy and estimator attaining the stated accuracy requires T=Omega(delta^(-(4m-6)) log(1/e)) for e in (0,1/4]. In particular the full class with [a,b]=[1/2,3/2] and s<=2/(m-1) contains such a pair for eps<3/(256n). Thus the sharp minimax exponent is 4m-6=4n-10 in that case. Arbitrary compact subclasses or large tolerances need not attain the lower bound. Unknown dimension, unknown delta, nonuniform stationary distributions, and joint small-eps or small-s asymptotics are excluded.

## 2. Conditional hazard and adaptive lower bound

Every entrance from A to B has hidden distribution v_i/(mr)=(1+delta d_i/r)/m, since the common gateway factor cancels. At an initial reset conditional on label B the hidden law is uniform. Represent all policy randomization by an upfront independent seed U_seed with the same law under either hypothesis. The KL chain rule bounds the observed KL by the joint KL including the seed, which equals the average of the conditional KL divergences for deterministic policies; thus it suffices to bound the latter. By Fubini, almost-sure finiteness under both hypotheses holds for almost every deterministic policy indexed by the common seed; intersect the two full-measure seed sets. Condition on the entry history and the seed. Along the hypothetical branch with no further observed switch, the policy determines b,c until the next truncation or deadline. Put u(t)=integral_0^t c(s)ds. Introduce an auxiliary internal chain X on B starting uniform with time-dependent generator b(t)K; its marginals remain uniform. Killing at rate c(t)(r+delta d(X_t)) gives conditional B-survival exp(-r u) Z_K, where

    Z_K=E_K[(1+alpha delta d(X_0)) exp(-delta integral_0^t c(s)d(X_s)ds)],
    N_K=E_K[(1+alpha delta d(X_0)) exp(-delta integral_0^t c(s)d(X_s)ds) d(X_t)],

with alpha=1/r after entrance or 0 at reset. This follows by conditioning on the internal trajectory and multiplying the no-killing probability; the initial factor accounts for the entrance law. The observed B-to-A hazard is lambda_K=c(t)(r+delta N_K/Z_K). In A the hazard is mr c(t) in both models. For all histories these expressions use the same control policy under each hypothesis. Time-dependent internal propagators are exp(K integral b); ordered moments are precisely W_h with those integrated times.

Suppose W_h agrees for h<p. Expand the exponential in Z and N, using |integral c d|<=u and absolute convergence. Entry and terminal factors count as additional D insertions, including coincident times by continuity. Hence Z_K-Z_L has no terms of degrees below p, and N_K-N_L none below p-1. For j>=1 put A_j(u)=u^j/j!+u^(j-1)/(r(j-1)!). The elementary exponential-tail inequality sum_{h>=j} x^h/h!<=e^x x^j/j! gives

    |Z_K-Z_L|<=2 delta^p e^(delta u) A_p(u),
    |N_K-N_L|<=2 delta^(p-1)e^(delta u) A_(p-1)(u).

Also Z_K,Z_L >= (1-delta/r)e^(-delta u)>=e^(-delta u)/2, and |N_i|<=Z_i. Subtract ratios using these facts. For p>=2 and r=2 one obtains the deliberately loose bound

    |lambda_K-lambda_L| <= 16 c delta^p (1+u)^p e^(2delta u).

The denominator hazard lambda_L>=c. Conditional point-process likelihood (jump log intensity ratio minus integrated intensity difference) yields KL density under K, lambda_K log(lambda_K/lambda_L)-lambda_K+lambda_L. Since log x<=x-1 this is <= (lambda_K-lambda_L)^2/lambda_L, zero in A and in B at most

    256 c delta^(2p) (1+u)^(2p) e^(4delta u).

Here the initial/reset visible label has the same distribution, and independent random seeds add no KL. The likelihood identity applies on each trial and through observation-dependent decisions by conditioning on the history and summing likelihood increments; all jump rates bounded and both intensities positive on the same histories. Decision and reset counts are almost surely finite under both hypotheses. For physical B->A jumps the log hazard ratio has absolute value at most log(17/15); A->B jump log ratios and reset-label likelihood ratios are zero. Absolute integrated hazard difference is at most 2 delta C T. The count of all physical observed switches (excluding resets) is stochastically dominated by Poisson(mr C T), by the bounded conditional intensity or thinning construction; in particular it has finite expectation. These integrable bounds justify passage from finitely truncated segment likelihood sums to the full stopped likelihood by dominated convergence. Zero-time reset labels add zero likelihood ratio regardless of their finite count. One can equivalently stop the likelihood at the common bounded physical-time budget.

To bound the exposure-age term despite feedback and resets, condition on the history at a B entrance (or initial B at reset). Let L be the deterministic no-exit exposure at the next truncation given this history and seed. Conditional survival as a function of exposure satisfies S(u+w)<=e^(-w)S(u) because hazard per exposure is at least r-delta>=1. For integral I=integral_0^L S(u)du>0, the probability density S(u)/I on [0,L] has tail at v>=0 at most e^(-v), by shifting the numerator integral and using the survival inequality. Thus it is stochastically dominated by an exponential random variable of rate 1. For the increasing f(u)=(1+u)^(2p)e^(u/2), its expectation is at most

    M_p=integral_0^infinity (1+u)^(2p)e^(-u/2)du < infinity.

Since 4delta<=1/2, the conditional expected exposure integral of (1+u)^(2p)e^(4delta u) over this B segment is at most M_p times its conditional expected exposure length. The zero-I case contributes zero. This is a relative bound, so even many independent resets incur no additive per-trial information cost. Sum over all B segments by conditional expectation and Tonelli; total exposure <=CT. Therefore

    KL(P_K^obs || P_L^obs) <= 256 M_p C T delta^(2p).                 (1)

Pinsker and the optimal equal-prior binary testing formula give T >= (1-2e)^2/(128 M_p C delta^(2p)) for average error <=e. For tests with each error <=e, binary data processing gives the stronger lower bound

    T >= (1-2e)log((1-e)/e)/(256 M_p C delta^(2p)).                 (2)

Indeed the decision probabilities under the two hypotheses satisfy P_K(decide K)>=1-e and P_L(decide K)<=e; the binary KL is minimized at those boundary probabilities by monotonicity. Thus for e in (0,1/4] the necessary time is Omega(delta^(-2p) log(1/e)).

## 3. Recovering a distinguishing moment with positive controls

Consider the event that a reset initially has label B and does not leave B until a prescribed time. Conditional on B, choose an ideal sequence alternating pure gateway exposure x_j>0 and pure internal evolution t_j>=0. Its normalized survival, after dividing by the common exp(-r sum x_j), is

    (1/m)1^T exp(-delta D x_1) exp(K t_1) ... exp(-delta D x_h) 1.

The coefficient of the monomial x_1...x_h in the coefficient of delta^h is (-1)^h W_h. Thus if the scalar words differ, a choice of positive exposure durations has a nonzero coefficient difference. Nonnegative internal times may be replaced by positive times by continuity. Pure controls use zeros only as a mathematical limiting device: replace each zero by a sufficiently small fixed positive control, keeping the other controls and durations fixed. Analytic matrix-exponential coefficients are continuous in these multipliers, so the nonzero coefficient persists. Actual experiments obey 0<b,c<=C by scaling physical durations as necessary.

The extraction of a nonzero coefficient of order h requires neither common slopes nor equality of lower-order words; those additional conditions matter only for asserting that h is the first nonzero order. For the least distinguishing order p, lower coefficients vanish under all such experiments by the moment expansion. A single fixed protocol thus gives raw Bernoulli probability difference Theta(delta^p), including the known common probability m/n of initial B. Independent stationary reset trials, midpoint threshold between the known pair probabilities and Hoeffding imply T=O(delta^(-2p) log(1/e)). With (1) this proves the fixed-pair time exponent. There is no statistical derivative estimation in this construction.

## 4. Entropy-specific dimension ceiling

Let e_j, j=0,...,m-1 be an orthonormal polynomial basis obtained from 1,d,...,d^(m-1), with e_0=1/sqrt(m), positive leading coefficients. Distinct slopes give full Vandermonde rank. The representation of D is symmetric tridiagonal: multiplication by d raises polynomial degree by at most one, and symmetry gives the other band. Each adjacent element is nonzero by comparison of leading coefficients. K and L annihilate e_0 both on the left and right.

If any element e_i^T(L-K)e_j is nonzero other than i=j=m-1, then i+j<=2m-3. Express e_i,e_j as polynomials in D acting on 1 and use the derivative in t at zero of exp(Kt). Some scalar ordered word of <=i+j D insertions must differ, since otherwise that derivative contrast is zero. Hence p<=2m-3.

It remains to consider L-K=eta P_z, eta nonzero, z=e_(m-1), P_z=zz^T. If K is diagonal in this real orthonormal basis, L is too, both real symmetric, so both entropy values vanish. This contradicts the assumption of unequal Sigma. Otherwise, transposing both matrices if needed, choose row i with an upper-triangular nonzero entry and let j>i be the largest such column. Transposition reverses scalar word order and preserves entropy. Put h=m-1-j. In this basis D^h z has no component below j and its j-component is a nonzero product of adjacent entries. All entries K_i,k for k>j vanish. Thus e_i^T K D^h z !=0. Because e_i^T P_z=0, P_z z=z,

    e_i^T (L D^h L - K D^h K) z = eta e_i^T K D^h z !=0.

This contrast is a linear combination of two internal-time derivatives of words with at most i+h+m-1=2m-2+i-j<=2m-3 D insertions. Some such word differs. Zero internal intervals or repeated times may be obtained as limits of positive intervals. Consequently p exists and is at most 2m-3 for every entropy-distinct fixed pair. For h=0 the consecutive K factors give K²; each surviving endpoint term 1^T D^a K² D^b 1/m is the second right-hand derivative at zero of the single exponential slot of W_(a+b), with a-1 and b-1 remaining intervals zero. There is no need to introduce a second adjacent slot. The upper bound is entropy-specific: equal-entropy generators may differ only in the highest diagonal and require 2m-2 insertions.

Remark (exact data only). For known delta>0 the entire fixed-dimensional generator is identifiable up to relabeling of B, uniquely with sorted slopes. Mixed short-time derivatives of controlled survival propagators isolate the letters K and M_0=rI+delta D by differences of positive settings. Scalar moments of M_0 determine its nodes and uniform weights; Lagrange projectors yield each K entry. Equivalently the exact analytic function of gateway scaling alpha in (0,1] determines its Taylor coefficients at alpha=0, and the pulse monomial extraction through order 2m-2 separates distinct parameters. Finite-amplitude interpolation in Section 6 only approximates these coefficients with a remainder, not exact recovery. No stable full-generator reconstruction claim is needed for the entropy theorem.

## 5. Saturating construction and quantitative entropy gap

Set a_*=e_(m-2), z=e_(m-1), R=I+zz^T, gamma=1/8, and

    K=11^T-mI+gamma(a_* z^T+z a_*^T),
    L=R^-1 K R.

Then R^-1=I-zz^T/2; in the top two-mode block the offdiagonal elements of L are 2gamma and gamma/2. Both K,L annihilate 1 on both sides. The perturbations to offdiagonal rate 1 are at most (5/2)gamma=5/16<1/2, since each coordinate of the orthonormal vectors has magnitude <=1. Thus rates are in [1/2,3/2], trace is equal, and affinity is bounded by log 3. K is symmetric, L is not, and Sigma(K)=0<Sigma(L). Moreover

    L-L^T=(3gamma/2)(a_* z^T-z a_*^T),
    sum_{i<j}(L_ij-L_ji)^2=9gamma^2/4.

For x,y>0, (x-y)log(x/y)>=2(x-y)^2/(x+y); this follows from log t>=2(t-1)/(t+1) for t>=1 and exchange symmetry. Since x+y<=3 here,

    Sigma(L)>= (2/(3n)) (9gamma^2/4)=3/(128n).                     (3)

The full generators have identical stationary law and mean activity (trace), both independent of delta; no equality of full spectra at positive delta is claimed.

Conjugate an entire L word by R. The internal propagators become K, endpoint vectors are unchanged and each D becomes D'=R D R^-1. D'-D is supported on the top adjacent pair only, because D is tridiagonal and R scales only z. Both D,D' raise polynomial degree by at most one. The internal K and K^T preserve all degree spaces through m-3. Starting from either endpoint e_0, fewer than m-2 D or D' insertions cannot reach the top pair, regardless of the intervening internal times. Telescope the replacements of D by D'. In a word with <=2m-4 insertions, at least one side of every D'-D factor has fewer than m-2 insertions, so its scalar contribution vanishes. Hence p>=2m-3. The element a_*^T(L-K)z=gamma !=0 gives the opposite bound by the polynomial derivative argument. This proves saturation for every m>=3. Equation (3) ensures the lower-bound pair fits any sufficiently fine fixed entropy tolerance in Theorem 2.

## 6. Uniform separation including unknown escape slopes

Put P=2m-3. If two parameter choices have identical W_h for every h<=P and internal times, setting all internal times to zero gives their normalized power sums of slopes. Since P>=m, Newton's identities recover the common monic root polynomial and hence the same sorted slopes. The dimension-ceiling result then forces entropy equality. Therefore every pair with entropy gap >=eps differs in some word of h<=P, even if slopes were not known initially.

For each fixed base positive-control protocol ell, let U_ell=integral c dt. Its raw survival-event probability is (m/n)e^(-r U_ell) G_ell(theta,delta), where G_ell(theta,z)=E_theta exp(-z A_ell), A_ell=integral c(t)d(X_t)dt and |A_ell|<=U_ell. The auxiliary chain starts uniform. Write G_ell=1+sum_{h>=1} g_ell,h(theta) z^h. Coefficients are continuous on H by the finite-dimensional matrix-exponential representation. The set of pairs in H² with entropy difference >=eps is compact. If empty, any fixed parameter entropy gives error <eps. Otherwise the positive-control monomial argument supplies, for each pair, one protocol and one coefficient of order <=P that differs. Open neighborhoods where this difference exceeds half its magnitude give a finite subcover. Consequently there are finitely many protocols ell=1,...,J and eta>0 such that max_{ell,h<=P}|g_ell,h(theta)-g_ell,h(theta')|>=eta on the compact separated pair set.

One cannot simply infer uniform raw probability separation from fixed-pair Taylor orders: lower coefficients can cancel higher coefficients for pairs varying with delta. Instead for each base protocol retain b and multiply the entire gateway control c by alpha_j=j/P, j=1,...,P. These remain strictly positive and admissible. After dividing by the known common baseline factor (m/n)e^(-r alpha_j U_ell), the normalized probability is exactly G_ell(theta,alpha_j delta) because the auxiliary internal chain is unchanged.

For a pair let y_j be the normalized probability difference and v_h=delta^h(g_ell,h(theta)-g_ell,h(theta')). The matrix V_{jh}=alpha_j^h is invertible by Vandermonde. Uniformly on the compact class,

    y=Vv+Remainder, ||Remainder||_infty<=B_ell delta^(P+1),

by the bounded exponential-series tail (one may take B_ell=2 e^(U_ell/8) U_ell^(P+1)/(P+1)!). Choose ell with one coefficient contrast >=eta. Since delta<=1, ||v||_infty>=eta delta^P. For all sufficiently small delta independent of the pair, multiplying by V^-1 gives ||V^-1 y||_infty>=eta delta^P/2. Hence ||y||_infty>=eta delta^P/(2||V^-1||_infty). Restoring the known positive baseline factors gives a single kappa>0 with

    max_{ell,j}|p_ellj(theta,delta)-p_ellj(theta',delta)|>=kappa delta^P

for ALL entropy-separated pairs. This is uniform even over delta-dependent parameters.

## 7. Estimation and sharp minimax rate

Repeat each of the q=JP survival experiments N times independently with stationary resets. Hoeffding and union bound give probability at most 2q exp[-2N(kappa delta^P/8)^2] that any estimated mean differs from its true value by >=kappa delta^P/8. Choose N=ceil[32 log(2q/e)/(kappa² delta^(2P))]. For each fixed known delta, compactness and continuity provide a finite parameter net whose raw mean vectors approximate the full image to kappa delta^P/8. Select a net point minimizing the sup residual to the measured means, breaking ties deterministically. On the good event its raw mean vector differs from the true one by at most 3kappa delta^P/8. The uniform separation result forces entropy error <eps. The number of trials is deterministically NJP, and realized time is at most the hard cap T=N P sum_ell t_ell even if a trial stops immediately on initial A or on early exit from B. Since log(2q/e)<= (1+log(2q)/log 4) log(1/e) for e in (0,1/4], and the ceiling increment 1 is absorbed by delta^(-2P) log(1/e), this gives T=O(delta^(-2P) log(1/e)), uniformly in e in (0,1/4], with all protocol durations independent of delta and e. This is an information-theoretic existence proof, not an efficient algorithm or a practical condition-number guarantee.

If H contains the fixed saturating pair with gap>2eps, any estimator meeting the stated uniform accuracy induces a test with each error <=e by threshold at the entropy midpoint. Apply (2) with p=P. Since (1-2e)log((1-e)/e) is bounded below by a positive constant times log(1/e) for e in (0,1/4], this gives the matching lower bound, including confidence dependence. Equations (1)-(3) also show that finite affinity, strictly positive rates and bounded control do not remove the singular scaling.

## 8. Passive nonidentifiability at positive separation

The construction in Section 5 also gives an exact passive ambiguity at each fixed positive delta. This observation is a direct application of established block-similarity equivalence in aggregated Markov models, not a claim that passive nonidentifiability is new. Put t_*=a_*^T D z, which satisfies 0<t_*<=1 by the Jacobi structure and ||D||<=1. Define

    M=R^-1 D R-D=t_*(a_* z^T-z a_*^T/2),
    H_delta=L-delta M,    S=diag(1,R).

As z is orthogonal to 1 and d (m>=3), R1=1, Rd=d, 1^T R=1^T and v^T R=v^T. M has zero row and column sums. For 0<delta<=1/16 the offdiagonal rate perturbation of H_delta relative to 1 is at most 5gamma/2+3delta/2<=13/32<1/2. Thus H_delta is an admissible doubly stochastic generator in the rate interval [1/2,3/2]. Its antisymmetric part is

    H_delta-H_delta^T=(3/2)(gamma-delta t_*)(a_* z^T-z a_*^T).

Here gamma-delta t_*>=1/16=gamma/2, so the same affinity inequality as in (3) gives Sigma(H_delta)>=3/(512n)>0=Sigma(K). Direct block multiplication yields Q_(H_delta)=S^-1 Q_K S under passive b=c=1. S commutes with both observed label projections and preserves the common uniform initial law and 1. Inserting the similarity into every finite-dimensional observed word cancels all S factors, hence the entire passive observed path laws coincide; uniform independent resets and observation-dependent truncation do not distinguish them. The same equivalence holds under a common overall clock b=c. Therefore any estimator with tolerance eps<3/(1024n) has worst-case error at least 1/2 on this passive pair regardless of total time.

Moreover, stationary passive binary trajectories here are alternating renewal processes: each A sojourn is exponential and the singleton A regenerates; each B sojourn starts from the same entrance law and is independent of preceding/following A sojourns. The stationary version is reversible: conditional on the label containing time zero, its interval is length-biased with uniform location in that interval, and independent alternating sequences of complete sojourns extend to both sides. Reflection exchanges the two identically distributed sequences and the position with its complement. Thus observed path-reversal relative entropy is zero. This does not imply that all possible passive thermodynamic bounds under additional model constraints vanish.

Independent barrier controls are different: the hidden block of S^-1 Q_K(b,c) S differs from that of Q_(H_delta)(b,c) by delta(b-c)M. This breaks the displayed simultaneous similarity when b!=c; it does not imply that every individual constant ratio or experiment distinguishes the models. For a compact class containing this pair family and eps<3/(1024n), Theorem 2 provides uniform active separation via a finite family of control scales for all 0<delta<=min(delta_0,1/16), where delta_0 is its class-dependent small-delta threshold. Exact-data controlled identification holds at every fixed delta>0 in the model of Section 1 by the Section 4 remark. No specific cancellation coefficient at m=3 is needed. The passive pair is not the fixed pair used in the sharp minimax lower bound.

## 9. Boundaries and prior research

The result concerns a singleton gateway, uniform stationary distributions, symmetric gateway edges, calibrated common barrier controls, known perturbation scale, fixed dimension, positive separation of normalized slopes, finite decision/reset schedules and fixed absolute entropy accuracy. Rate bounds and affinity bounds alone do not imply this exponent for arbitrary networks. No uniform constant in dimension is established; a large exponent is not itself an absolute experimental duration. Passive observation without the intervention family is a different experiment. No reset-cost law is proved. These are model-conditional mathematical claims.

Established ingredients include aggregated-chain block similarity and phase-type representations; moment reconstruction and minimax near-nonidentifiability in hidden Markov models; waiting-time bounds on entropy production; and conventional likelihood, concentration, and testing tools. The candidate residual is the exact entropy-specific word-order ceiling, its saturating finite-affinity pair, and the bounded-adaptive lower/uniform positive-control upper law with unknown slopes.

Relevant primary references for adversarial comparison:

- P. Kienker, Equivalence of aggregated Markov models of ion-channel gating, Proc. R. Soc. Lond. B 236 (1989), 269–309. DOI: 10.1098/rspb.1989.0024.
- M. Wagner and J. Timmer, The effects of non-identifiability on testing for detailed balance in aggregated Markov models for ion-channel gating, Biophys. J. 79 (2000), 2918–2924. DOI: 10.1016/S0006-3495(00)76529-5.
- I. Siekmann, Modelling ion channels with a view towards identifiability, Bull. Math. Biol. (2025). DOI: 10.1007/s11538-025-01558-3.
- K. Abraham, E. Gassiat and Z. Naulet, Frontiers to the learning of nonparametric hidden Markov models, JMLR 26(155) (2025), 1–75. Theorems 2 and 5, Proposition 11 and Section B.1. https://www.jmlr.org/papers/v26/24-2230.html
- J. van der Meer, B. Ertel and U. Seifert, Thermodynamic Inference in Partially Accessible Markov Networks, Phys. Rev. X 12, 031025 (2022). DOI: 10.1103/PhysRevX.12.031025.
- J. H. Fritz, B. Ertel and U. Seifert, Entropy estimation for partially accessible Markov networks based on imperfect observations: Role of finite resolution and finite statistics, Phys. Rev. E 111, 044106 (2025). DOI: 10.1103/PhysRevE.111.044106; arXiv:2412.04102v2.

Priority is not cleared. Kienker's abstract already anticipates restrictions from varying experimental parameters. Wagner–Timmer directly addresses similarity and loss of detailed-balance test power near equal dwell times; an accessible preprint text confirms its equal-dwell-time analysis and simulated likelihood-ratio power study, but complete proof-level comparison remains incomplete. Siekmann's Section 3.5 (equations 63–89) compares transformed ligand dependencies and concludes practical discriminability remains to be tested. Abraham–Gassiat–Naulet (2025), Theorems 2 and 5 and Proposition 11/Section B.1, give sharp singular rates and a KL pseudodistance for passive two-state HMMs with sample count as resource, not a variable-hidden-dimension controlled CTMC entropy exponent. The passive mechanism in Section 8 is within the established similarity framework. No source inspected establishes the particular entropy-specific active dimension exponent by direct reduction; related general realization and statistical results still require comparison. No claim is made that high-order singularities, similarity, moment methods, or entropy inference are new. Review should actively seek a direct reduction or counterexample rather than accept search absence as evidence of originality.

Additional comparison with adjacent statistical and realization theory. Heinrich and Kahn, Strong identifiability and optimal minimax rates for finite mixture estimation, Ann. Stat. 46 (2018), 2844–2870, DOI:10.1214/17-AOS1641 (author preprint arXiv:1507.04313v1, Theorems 3.2–3.3 and p. 10), derive dimension-dependent singular local minimax rates for independent observations of finite mixtures in Wasserstein loss, using moment matching. Ho and Nguyen, Convergence rates of parameter estimation for some weakly identifiable finite mixtures, Ann. Stat. 44 (2016), 2726–2755, DOI:10.1214/16-AOS1444 (author PDF pp. 4–5, equation (1) and Theorem 1.1), relate weak identifiability to polynomial cancellation and mixture-parameter rates. These establish strong precedents for algebraic cancellation as a statistical complexity mechanism. They address independent mixture observations and parameter error, not the present controlled continuous-time observation law and fixed entropy gap. In the ideal pure-exposure limit our survival law is indeed a finite exponential mixture with equal weights, but it contains no K dependence and cannot identify entropy production; internal evolution and calibrated barrier variation supply the distinguishing words. Sussmann, Minimal realizations and canonical forms for bilinear systems, J. Franklin Inst. 301 (1976), DOI:10.1016/0016-0032(76)90080-6, establishes a neighboring realization framework. Our survival equation is of bilinear type, but general word-length bounds count system letters, not specifically escape-diagonal insertions with arbitrary internal evolution; the entropy-specific reduction and statistical lower bound need separate arguments. These comparisons are not proof-level clearance of all adjacent results. 
