# Autonomous energy budget for approximate memoryless probability laws

Provisional complete scoped derivation, 2026-12-10. Units hbar=1; energy is measured above the lower spectral edge of the **total** autonomous Hamiltonian. Full trace/diamond norms are used. No independent audit, originality clearance or foundational breakthrough is claimed. The known exact short-time no-go is not new; the candidate residual is the finite-accuracy resource statement below.

## 1. A time-integrated leakage bound

**Theorem1.** Let H be a nonnegative self-adjoint Hamiltonian, sigma a density operator with finite E=Tr(H sigma), and P any orthogonal projector supporting the initial state: P sigma=sigma. For U(t)=exp(-itH), define leakage

    ell(t)=Tr[(I-P) U(t) sigma U(t)^dagger].

Then

    integral_0^infinity ell(t) dt/t^2 <= pi E.        (1)

This does not require a finite variance, bounded H, finite bath, stationary bath, Markov approximation or differentiable initial vector in dom(H). Finite mean energy is the form-domain condition.

**Proof.** Purify sigma by a reference on which H acts trivially; write its vector Psi. Since (I-P)Psi=0,

    ell(t) = ||(I-P)(U(t)-I)Psi||^2
            <= ||(U(t)-I)Psi||^2
            = 2 integral_[0,infinity) (1-cos(xt)) dmu_Psi(x).

Tonelli applies to the nonnegative integrand. The elementary integral integral_0^infinity(1-cos(xt))dt/t^2=pi x/2, x>=0, gives (1). The same proof directly sums any spectral decomposition of sigma. For a Hamiltonian bounded below by h0, replace H by H-h0 I; the dynamics differs only by a global phase. If the lower bound is not the true spectral edge the resulting bound is weaker, never stronger.

The weight dt/t^2 and its frequency identity are standard fractional/Sobolev Fourier mathematics. No new speed-limit framework is claimed. Dominated convergence also gives ell(t)=o(t) at zero, a known qualitative constraint, but the integrated inequality will be used instead.

## 2. A finite-accuracy certificate for every autonomous dilation

Let a target channel family T_t act on a finite system. Choose a pure input psi and write

    g(t)=1-<psi| T_t(|psi><psi|) |psi>.

Suppose a fixed environment state eta and one time-independent total H>=0 generate the reduced family Phi_t. For this input set sigma=|psi><psi| tensor eta and P=|psi><psi| tensor I. Let E_psi=Tr(H sigma). If

    sup_(0<=t<=T) ||Phi_t - T_t||_diamond <= epsilon,

then an event probability differs by at most epsilon/2, giving from (1)

    E_psi >= (1/pi) integral_0^T [g(t)-epsilon/2]_+ dt/t^2.  (2)

Only this input's trace-norm guarantee is actually needed. Ancillary inputs in the diamond norm make the hypothesis stronger; they are not needed in the proof.

If g(t)>=a t for 0<=t<=T, a>0, and 0<epsilon<2aT, exact integration yields

    E_psi >= (a/pi) [ log(2aT/epsilon)-1
                                    +epsilon/(2aT) ].    (3)

The right side comes from integrating a/t-epsilon/(2t^2) from epsilon/(2a) to T. It is positive on the stated interval, vanishes at epsilon=2aT, and diverges logarithmically as epsilon decreases to zero for fixed a,T. Energy dimensions are correct: a and E have units inverse time. The bound covers every bath dimension and spectrum and every autonomous interaction meeting the hypotheses. It is not a claim about driven/reset collision models with unaccounted controllers.

For any finite-dimensional genuinely dissipative GKLS generator, some pure state has

    g(t)=alpha t+O(t^2),
    alpha=sum_k ( <L_k^dagger L_k> - |<L_k>|^2 ) >0,

with rate factors included in L_k. If every variance vanished for every pure vector, every L_k would be scalar and the dissipator would vanish. For a state with alpha>0, take a=alpha/2 and sufficiently small fixed T. Equations(2)--(3) therefore apply to any such dissipative semigroup. This standard variance argument and the qualitative exact impossibility are direct prior art, notably Nakabayashi2606.19510v1 Sec.II and AppendixA.

The observational promise includes times approaching zero as epsilon improves. A fixed positive dead time removes this logarithmic conclusion. It also requires known autonomous energy and channel error, not an estimate inferred from a semigroup fit alone. Thus (3) is a resource certificate under explicit experimental/model promises, not an unconditional empirical falsification of stochastic laws.

## 3. Matching logarithmic order in a known positive dephasing mechanism

Consider the qubit dephasing semigroup whose off-diagonal multiplier is exp(-gamma t), gamma>0, t>=0. Use an environment L^2([-Lambda,Lambda],dx), coordinate x, and the normalized truncated Cauchy density

    p_Lambda(x)=gamma/[pi m_Lambda(x^2+gamma^2)],
    m_Lambda=(2/pi) arctan(Lambda/gamma).

Prepare the pure environmental wavefunction sqrt(p_Lambda). The total autonomous Hamiltonian is the bounded positive multiplication operator

    H = |0><0| tensor max(x,0)
        + |1><1| tensor max(-x,0).                   (4)

Its lower spectral edge is zero. The difference of the two conditional energies is x. Reduced evolution preserves populations and multiplies the coherence by

    f_Lambda(t)=integral p_Lambda(x) exp(-ixt) dx,

which is real by symmetry. The untruncated Cauchy Fourier transform is exp(-gamma|t|). With tail probability q=1-m_Lambda, conditioning changes the probability density in L1 by exactly2q. Therefore, uniformly for every real t,

    |f_Lambda(t)-exp(-gamma|t|)| <= 2q.             (5)

For real multipliers the full diamond distance of the two qubit dephasing channels is exactly the multiplier difference: their channel difference is (delta/2)(Id-Ad_Z), with diamond norm|delta|, attained on |+>. Thus (5) controls arbitrary references as well as qubit states.

The initial mean total energy, for **every** system state, is

    E_Lambda = gamma/[2 pi m_Lambda]
                         log[1+(Lambda/gamma)^2].   (6)

Indeed each conditional expectation equals half of the mean |x| by symmetry. As epsilon goes to zero, choose Lambda=4gamma/(pi epsilon). Since q=(2/pi)arctan(gamma/Lambda)<=2gamma/(pi Lambda), the diamond error in (5) is at most epsilon, while

    E_Lambda = O(gamma log(1/epsilon)).             (7)

For the input |+>, g(t)=(1-exp(-gamma t))/2. On T=1/gamma concavity gives g(t)>=a t with a=gamma(1-exp(-1))/2. Equation(3) supplies an Omega(gamma log(1/epsilon)) lower bound for every autonomous positive-energy dilation, so logarithmic order is attained. No optimal leading constant or universal upper construction for all GKLS generators is claimed.

The untruncated positive-Hamiltonian Cauchy construction is known from Burgarth/Facchi1705.01878v2; it has infinite initial mean total energy. We explicitly count its divergent resource rather than claim a new exact dilation. The finite cutoff has a continuous environment and a chosen nonstationary initial wavefunction; no finite-dimensional bath, finite control description, local lattice realization, thermal equilibrium or laboratory preparation has been proved. Its Hamiltonian norm grows as Lambda even while its initial mean energy grows only logarithmically. Do not confuse those resources.

Equivalently, define E_*(epsilon,gamma) as the infimum of sup_rho Tr[H(rho tensor eta)] over all such fixed-environment autonomous dilations, with H nonnegative and shifted to its lower spectral edge, satisfying full diamond error<=epsilon for all t in[0,1/gamma]. Equations(3)--(7) prove E_*=Theta(gamma log(1/epsilon)) as epsilon goes to zero for this dephasing target. The constants are not optimized. This is a scoped minimax resource statement, not a general upper bound for arbitrary dissipative generators.

## 4. Countermodels to broader interpretations

**Observation resolution.** If accuracy is required only at a discrete time step or after a fixed dead time, the lower integration limit no longer scales with epsilon; (3)'s logarithmic divergence is not established. No resource-independent detectable Zeno-time width follows from finite mean energy alone.

**Time-dependent dynamics.** A fresh unitary chosen for each time can dilate each channel, and a driven/reset bath can realize Markov approximations. They do not meet the single autonomous-generator hypothesis without accounting for a clock/controller. No hidden-work bound or universal thermodynamic law is supplied here.

**Classical Hamiltonian energy.** The same inference is false for ordinary classical dynamics. Let q be a unit circle, p in[1,2], classical H_cl=p^2/2, and initially take uniform q in[0,1/2] and uniform p in[1,2], independently. The mean energy is7/6, yet for 0<t<1/4 the probability leaving q in[0,1/2] is exactly 2t E[p]=3t. Its leakage integral at zero diverges. The initial classical distribution has a sharp spatial edge but finite Hamiltonian energy. The Koopman generator of translations is not a nonnegative operator equal to H_cl: it has both frequency signs. Thus positivity of physical energy cannot be transported across classical and quantum theories merely by relabeling generators. This exposes the precise failure of the tempting cross-theory analogy.

**Parent question.** The broad exact no-go is already known. Equations(1)--(7) may offer a finite-precision synthesis/resource consequence; closest quantitative-priority comparison remains incomplete. Even if all are correct and original in this combination, they do not derive the arrow of time, solve emergence of irreversibility, or settle fundamental probability. The exact scoped contribution must be assessed separately from that ambition.

## 5. Primary-source comparison and unresolved gates

H. Nakabayashi, [Exact Markovian Dissipation Requires Singular Energy Resources, arXiv:2606.19510v1](https://arxiv.org/abs/2606.19510v1), Sec.II.1 Eqs.(25)--(41), gives exactly the projection-contraction and spectral estimate used at the start of Theorem1, then takes a dominated-convergence limit to prove o(t). AppendixA gives the pure-state Lindblad variance. These passages were inspected directly in retained full HTML. Our (1) integrates that known estimate with a standard Fourier identity; (2)--(3) turn it into finite-accuracy bounds. That distinction is a precise comparison, not evidence of exhaustive originality.

D. Burgarth and P. Facchi, [Positive Hamiltonians can give purely exponential decay, arXiv:1705.01878v2](https://arxiv.org/abs/1705.01878v2), Eqs.(9)--(20), gives the Cauchy spectral density and the identical positive ramp Hamiltonian underlying (4). These equations and subsequent discussion were inspected in retained full HTML. The gamma convention differs: our coherence multiplier is exp(-gamma t). Only its truncation/error/mean-energy resource comparison is a candidate residual. Neither positive exact dephasing nor its Hamiltonian is new.

P. Facchi and D. Lonigro, [Positive Hamiltonians cannot give exponential decay of positive observables, arXiv:2309.03625](https://arxiv.org/abs/2309.03625), was accessed at primary-abstract/statement level only. It concerns convergence to spectral extrema at long times. No full proof audit, finite-time reduction or general semigroup classification is claimed from it. In particular, a lower-bound-only resource theorem for arbitrary GKLS laws is not a universal construction.

The integrated Fourier identity, event-probability trace-distance bound, Cauchy tail conditioning and qubit dephasing diamond norm are standard imports or elementary derivations displayed here. Relevant quantitative speed-limit/approximate-dilation lineages have not undergone a broad closest-proof adversarial priority audit. No independent reviewer, formal certificate or experiment supports this revision. A bounded review should check the actual domain, infinite-time integral, finite-error quantifiers and possible known reduction rather than the prestige of the parent question.
