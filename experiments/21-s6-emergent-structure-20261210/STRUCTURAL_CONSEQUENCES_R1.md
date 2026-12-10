# Geometry, short intervals, and retained metadata — revision R1

2026-12-10 UTC. Provisional, same-session derivations. Model: arbitrary finite labeled continuous-time Markov generator Q, known independent iid positive intervals T, observed sampled states, discarded realized durations. Write G(s)=E exp(-sT) on Re s>0. CLOCK_PROOF_R1.md proves universal exact recovery iff G is univalent there. The proofs below do not claim novelty of Koebe's theorem, multirate identification, or resolvent powers.

## A scale-dependent necessary inequality

If G is univalent, then for every real x>0,

    x E[T exp(-xT)] / E[exp(-xT)] <= 2.                (1)

The fraction is the mean interval under exponential tilting toward short intervals. This condition is necessary, not asserted sufficient.

Proof: G has no zero in the right half-plane. A nonreal zero would be paired with its conjugate and violate injectivity, while G(x)>0 on the positive real axis. Also G(x)->0 as x->infinity by dominated convergence since T>0. Thus zero is a boundary point of the image domain. For fixed x>0 compose G with the disk-to-half-plane map s=x(1+w)/(1-w). The composition is univalent and its derivative at w=0 is 2x G'(x). Koebe's one-quarter theorem says that its image contains the disk centered at G(x) of radius x|G'(x)|/2. Since zero is not in that image, G(x)>=x|G'(x)|/2. Differentiation under the expectation gives (1). Koebe's theorem is a standard imported complex-analysis theorem, not formally verified here.

Integrating -G'/G<=2/x shows that for every x>=x0>0,

    G(x) >= G(x0) (x0/x)^2.                            (2)

The exponent two cannot be improved uniformly: for a shape-two Gamma clock, G(x)=(1+a x)^(-2), and the left side of (1) tends to two as x increases.

## Direct mechanisms excluded by this necessary condition

1. Any strict dead time T>=d>0 is incompatible with universal recovery: the tilted mean in (1) is at least d, so x d<=2 would have to hold for all x. This does not prohibit identification on a specified finite dimension, finite-rate range, or known bandwidth. Minimum-spacing limitations already have a classical sampling literature; no priority claim is made for the broad no-go.
2. If the clock's small-interval distribution satisfies P(T<=t)<=C t^alpha for 0<t<t0 with alpha>2, integration by parts gives G(x)=x integral_0^infinity exp(-xt)P(T<=t)dt=O(x^(-alpha))+O(exp(-x t0)). This contradicts (2). A bound only on the density must be converted to a distribution bound with the correct extra power.
3. In particular, the sum of n>2 independent exponential stages with any fixed positive rates has G(x)=product_j rate_j/(rate_j+x)=O(x^(-n)). Such a serial clock cannot be universally identifying with interval durations discarded. Heterogeneous stage rates do not repair the high-frequency obstruction. This conclusion concerns unrestricted microscopic dynamics and exact inverse information, not the clock's thermodynamic performance.

The representation change matters: an attractive many-stage clock may make intervals regular precisely by suppressing access to short times, but the universal inverse experiment needs that part of the interval distribution. A finite observed-rate bound could change the answer and must be imposed explicitly. Equation (2) does not by itself justify a pointwise lower bound P(T<=t)>=c t^2.

## A small amount of metadata changes the experiment

Choose iid labels L in {k,k+1} with equal probabilities, k>=1, independently of the state process. Conditional on L, draw an Erlang-L interval with common scale a=tau/(k+1/2). Retain the label for each transition, discard the duration. The conditional kernels are

    R_k=(I-aQ)^(-k),       R_(k+1)=(I-aQ)^(-(k+1)).

Every such matrix is invertible, and the exact identity

    Q = [I-R_k R_(k+1)^(-1)]/a                       (3)

recovers every finite generator, regardless of k. The aggregate clock has mean tau and

    Var(T)/tau^2 = (k+3/4)/(k+1/2)^2 -> 0.

Indeed E Var(T|L)=a^2(k+1/2) and Var E(T|L)=a^2/4. Thus the positive variability bound in CLOCK_PROOF_R1.md does not apply once the observation includes the label. For k>=3, erasing that label yields a clock whose Laplace transform decays as x^(-k); the short-time criterion above proves that this UNLABELED experiment is not universally identifying. Exactly the same physical interval law changes identification status when one binary stage-count record per interval is retained. No real-valued elapsed-time record is required for (3).

This is an algebraic sufficient statistic/design witness. Minimal metadata, a universal optimal coding rate, entropy production, clock hardware cost and statistical efficiency have not been proved. In particular a binary alphabet should not be confused with a proof that one full Shannon bit is necessary. Coprime resolvent powers and multirate system identification are known mathematical ingredients; this identity has not cleared a priority audit.

## Exact recovery is singular near the deterministic limit

For fixed finite Q and fixed tau, a=tau/(k+1/2) and k->infinity give R_k,R_(k+1)->exp(tau Q). Identity (3) divides a difference of order a by a. There is therefore no inference here of uniform noise tolerance as the clock becomes regular. A deterministic-time alias Q0!=Q1 can become arbitrarily hard to distinguish even though each finite-k labeled pair is exactly identifiable. A rigorous minimax sample-complexity statement would require explicit observation noise, initial-state access and norm bounds; none is claimed.

## Emergent target and present boundary

The question is no longer whether “randomness defeats aliasing” in general. The specific target is the information tradeoff among short-interval access, retained clock metadata, unrestricted microscopic rates, and stable recovery. The present exact theorems isolate which primitive the clock-disorder obstruction actually belongs to. They do not resolve the optimal unlabeled variance, a stability frontier, or a foundational theory of physical time. Achieved original significance remains unknown pending priority and adversarial review.
