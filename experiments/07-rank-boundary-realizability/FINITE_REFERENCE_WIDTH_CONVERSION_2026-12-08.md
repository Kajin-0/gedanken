# Finite quantum reference width: polynomial conversion obstruction
2026-12-08 (session date; exact execution timestamp not captured). GPT-6.2, one agent, zero added expenditure. Parent dc45e5499326c3dfd212f680e01fb0e48a2b507f, main observed 9ed4d5007539abb0a8fc4e70fa00d955d432d0b9. Read live branch index, prior phase obstruction and universal coherent rate. Cross-campaign exploration with finite-reference-detection, no changes to that branch or frozen work.

## Claim and assumptions
Fixed finite real controls d, finite mark dimension m, radius R>0, PSD homogeneous Hermitian quadratic F(u), ordered marked Poisson Pi_F. Source is the joint U(1) twirl of |sqrt(r)u><...| tensor a parameter-independent reference state supported in integer number sectors k0,...,k0+W, W>=0 integer, arbitrary sector degeneracy and arbitrary coherences. Reference may be chosen anew for each r,W, no return requirement, no other phase reference. Target marks neutral. Allow arbitrary normal CPTP processing of the joint twirled input (includes all invariant processing with arbitrary invariant auxiliaries). Equivalent to invariant neutral-output channels on pre-twirl input. Reference independent of u essential. Define uniform half-trace deficiency epsilon_*(r,W) optimized over reference and channel. For every non-SOS F there is c_F>0 such that for all r>=max(1,4/R²) and W>=0,
epsilon_*(r,W)>=c_F/[r(W+1)^2].
The preceding known-phase non-SOS lower also applies by data processing. Thus fixed W cannot recover the sharp logarithmic advantage; to reach C/(r log r) necessarily W+1>=sqrt(c_F log r/C). Not an energy mean or variance bound; absolute offset k0 and degeneracy arbitrary. For SOS exact at sufficiently large r using reference-free thinning. Achieved significance unknown.

## Proof: small-signal sector decomposition
Purify any mixed reference into a neutral ancillary degeneracy space and grant receiver access; proving bound for all pure references with arbitrary degeneracy is sufficient. Write pure reference sum_k f_k, orthogonal charge components, sum||f_k||²=1. For real unit w set u=tw/sqrt(r), |t|<=2. Total number l input vector after removing common exp(-t²/2) is sum_n t^n |w^tensor n> tensor f_(l-n)/sqrt(n!). Terms only for n>=0 and k0<=l-n<=k0+W. Given converter with error eps, take its Stinespring contraction V to one-mark output tensor environment by projecting output count 1. Restrict V to sector l and define vectors y_(l,n)(w)=sqrt(r) V(|w^tensor n> tensor f_(l-n))/sqrt(n!). Use a separate orthogonal environment flag l, so a(t)=direct_sum_l sum_n t^n y_(l,n) has partial-trace Gram exactly r exp(t²) times actual one-mark block. This is true because the input total charge is twirled, not because source photon number is measured. No relational coherence discarded within l.
Let delta=r eps, assume delta<=1 (otherwise bound trivial). Positivity and uniform half trace error imply ||a(t)||²<=e^4(Lambda t²+delta), Lambda=max_unit Tr F(w), for |t|<=2. Projection event at t=0 gives ||a(0)||<=sqrt(delta). Define A1=direct_sum_l y_(l,1); its partial-trace Gram equals T(ww^T) for CP map T from single-photon control space, because f_(l-1) fixed and each y_(l,1) linear in w. No phase-dependent map. Need show this CP intensity approximates F if delta too small.

## Polynomial bound (central new step)
Put n_l=max(0,l-k0-W) for nonempty sectors. Split into low sectors n_l<=W+1, high n_l>=W+2. Low vector P(t) has degree at most D=2W+1 (finite number of charge sectors, even with infinite degeneracy), contains all n=0,1 coefficients. High vector components a_l(t)=t^n_l q_l(t), deg q_l<=W. On [1,2], ||direct_sum q_l(t)||<=||a(t)||<=C_F. This high vector polynomial is well-defined in Hilbert direct sum: evaluate at W+1 distinct positive points in [1,2], then invert finite Vandermonde to recover its Hilbert-vector coefficients. By scalar Chebyshev extrapolation applied to any real norm-one linear functional (complex Hilbert regarded as real),
||direct_sum q_l(t)||<=C_F |T_W(2t-3)|<=C_F 6^W for 0<=t<=1/6.
Thus ||a_high(t)||<=C_F t^(W+2) 6^W<=C_F t². Constants independent of W and channel.

For low polynomial define Q(t)=(P(t)-P(0))/t with removable value Q(0)=A1; degree<=D-1. From norm bound above, for |t|>=h=1/[8(D+1)] on [-1,1], ||Q(t)||<=C_F(1+sqrt(delta)/h). Assume delta<=h², so this is uniformly bounded. Let S=max_{[-1,1]}||Q||. Scalar Bernstein inequality |q'(t)|<=degree*sup|q|/sqrt(1-t²), extended by norm-one real linear functional, gives ||Q'(t)||<=2D S on |t|<=1/2. For |t|<h choose nearest endpoint ±h and integrate over length<=h, giving ||Q(t)||<=C_F+2Dh S<=C_F+S/4. Hence S<=4C_F/3 (if max outside also trivial), in particular ||A1||<=C_F. For 0<=t<=h,
||P(t)-P(0)-t A1||<=C_F D t².
Combining high bound, vacuum bound, ||a(t)-t A1||<=sqrt(delta)+C_F(D+1)t². Constants independent of W,r,k0, degeneracy, chosen reference/channel/w.

## CP cone contradiction
For PSD rank-one Gram, ||aa* - bb*||_1 <=(||a||+||b||)||a-b||. Take b=t A1; partial trace contractive on Hermitian. If delta<=t², norm bound gives ||a||+||b||<=C_F t. The scaled target block equals exp(t²-t² Tr F(w)/r) t² F(w) after multiplying by r exp(t²). Block trace error <=2 e^4 delta. Divide by t², absorb target exponential O(t²), get
sup_unit ||T(ww^T)-F(w)||_1 <= C_F [sqrt(delta)/t + (D+1)t + delta/t² + t²].
The distance gamma_F from F to CP Gram cone in this sup norm is strictly positive for non-SOS: bounded approximating Choi traces from tests w=e_i, compact subsequence in fixed finite input/output dimensions, exact limit would be SOS. Pick fixed kappa in (0,1/8] small enough so terms (D+1)t and t² at t=kappa/(D+1) give <gamma_F/2; then choose fixed a>0 sufficiently small so delta<=a/(D+1)^2 implies delta<=t²<=h² and remaining terms <gamma_F/2. Contradiction. Since D+1=2(W+1), epsilon>=c_F/[r(W+1)^2] (adjust constants). Uniform over all refs and channels, and over r in stated domain. Known-phase lower transfers since adding fixed ref and joint twirl is a parameter-independent channel from known-phase source. Reference-free invariant EB upper O(1/r) from prior proof yields fixed W sharp Theta(1/r). This does not assume a classical phase estimate or substitute random phase for joint access.

## Constructive (loose) growing-width upper
Choose one-mode sine reference f_k=sqrt(2/(W+2)) sin(pi(k+1)/(W+2)), k=0..W. In each total charge sector l, isometrically decode |n>_signal tensor |l-n>_ref to signal |n> (all n-mode degeneracy retained) and discard l. On support, resulting signal density is coherent state with its n,n' matrix blocks multiplied by sum_k f_k f_(k+n-n'), with out-of-support coefficients zero. Equivalently phase convolution with even density p_W(phi)=|sum_k f_k e^{ik phi}|²/(2pi). This mathematical decoding followed by arbitrary known-phase converter to neutral target is an invariant composite on the original joint input. No claim intermediate absolute-phase output is itself physically invariant. Reference consumed; number-conserving laboratory implementation not specified.
E cos phi=sum_k f_k f_(k+1)=cos(pi/(W+2)), by sine eigenvector of path adjacency. On [-pi,pi], phi²<=(pi²/2)(1-cos phi), so E phi²<=C/(W+2)^2. For coherent rho, mu=r||u||², H=N-mu, centered moments E H²=mu, E H⁴=mu+3mu². Trace-norm second derivative of e^{i phi N}rho e^{-i phi N} bounded by 2 sqrt(mu+3mu²)+2mu (rank-one expansion H²rho-2Hrho H+rho H²); differentiability in trace norm follows from finite number moments. Symmetric phase averaging cancels first derivative, trace error O((mu+sqrt(mu))/(W+2)^2), uniformly O_R(r/(W+2)^2) for r>=1. Compose with known-phase candidate upper, or ignore reference:
epsilon_*(r,W)<=min(C_F/r, C'_F/(r log r)+C_R r/(W+2)^2).
Thus W=O(r sqrt(log r)) chosen with sufficiently large constant is sufficient conditional on known-phase upper, not optimal. Major gap between necessary sqrt(log r) and sufficient r sqrt(log r). Do not imply sharp joint width dependence or catalytic reference result.

## Diagnostics (actual Python sandbox run, no VPS)
Seed 20261208, 500 random 4-component Chebyshev polynomials degrees 0..24 (20 each), 51 extrapolation points in [0,1/6], total 25500 comparisons, max ratio 1.0 to analytic coefficient-sum envelope times |T_W|. This tests an upper envelope, not exact extremal bound or theorem. Nine sine widths W=0,1,2,4,8,16,32,64,128 with 32768-point FFT phase quadrature; all overlaps matched cos(pi/(W+2)) to <1e-14 and second moments below bound. At W=128, moment .0005866547046650563, bound .0014408927595919343. No full minimax/channel simulation, no independent audit, no exact timestamp of run. Analytic argument load-bearing.
Reproduction (Python numpy):
```python
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
theta=np.linspace(-np.pi,np.pi,32768,endpoint=False)
for W in [0,1,2,4,8,16,32,64,128]:
    k=np.arange(W+1)
    v=np.sqrt(2/(W+2))*np.sin(np.pi*(k+1)/(W+2))
    p=np.abs(np.fft.fftshift(np.fft.fft(v,n=len(theta))))**2
    p/=p.sum()
    m2=(theta**2*p).sum()
    overlap=np.dot(v[:-1],v[1:])
    bound=np.pi**2/2*(1-np.cos(np.pi/(W+2)))
    assert abs(overlap-np.cos(np.pi/(W+2)))<1e-14
    assert m2<=bound+1e-12
    print(W,overlap,m2,bound)
rng=np.random.default_rng(20261208)
ncheck=0; worst=0.
for W in range(25):
    t=np.linspace(0,1/6,51)
    for trial in range(20):
        coeff=rng.normal(size=(W+1,4))
        B=np.sum(np.linalg.norm(coeff,axis=1))
        vals=np.stack([Chebyshev(coeff[:,i])(2*t-3) for i in range(4)],axis=-1)
        denom=B*np.abs(Chebyshev.basis(W)(2*t-3))
        ratio=np.max(np.linalg.norm(vals,axis=1)/denom)
        worst=max(worst,ratio)
        assert ratio<=1+1e-12
        ncheck+=len(t)
print(ncheck,worst)
```

## Prior art, decision, next
Search reviewed indexed/abstract results for Marvian/Spekkens WAY theorem New J Phys 15 013057 DOI10.1088/1367-2630/15/1/013057; reference alignment arXiv:1202.3163; reference-frame change arXiv:1307.6597 (search snippet only); Tsang Quantum 5 527 DOI10.22331/q-2021-08-19-527. Reference twirling, sine phase states, Bernstein/Chebyshev and phase decoding are known; specific non-SOS minimax width obstruction needs proof-level novelty audit. No priority clearance. Compared direct fixed-width compactness (weaker), polynomial rate (chosen), full constructive joint converter (hard). Provisional scoped S4 potential, achieved unknown, M3 N1. Stronger sharp W crossover could reach S5 conditional. Next decisive: hostile reconstruct polynomial sector lower then seek sharper upper by conditional relational truncated coherent processing near u=0, without demanding global source reconstruction. Specifically test whether degree-W polynomial signal filters can realize rare-event localized residual synthesis with W~sqrt(log r) while treating large displacements via signal self-reference and controlling unconditional errors. If impossible, strengthen lower using contraction/factorials and width-dependent CP approximation. No manuscript or spend. Prior phase and known-phase science preserved.
