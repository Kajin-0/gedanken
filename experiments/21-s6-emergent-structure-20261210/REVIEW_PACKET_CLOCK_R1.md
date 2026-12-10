# Clock transforms and finite Markov identification — review revision R1

Standalone provisional proof packet. No repository access is required. No independent validation or priority clearance is represented. Part I gives the core proofs; Part II gives scope-changing consequences; Part III supplies optional exact executable evidence.

## Part I

# Clock transforms and recovery of finite Markov dynamics — revision R1

Written 2026-12-10 UTC. Provisional mathematical evidence; no independent review or novelty certification. This file is standalone. Time is measured in a fixed arbitrary unit; a scale parameter carries that unit. Row-generator convention is used throughout.

## Model and quantifiers

Let Q be any finite real continuous-time Markov generator: Q 1=0 and Q_ij>=0 for i!=j. The labeled state is fully observed at successive times separated by independent identically distributed positive random intervals T, independent of the process. The law of T is known; the realized durations are discarded. The complete observed discrete skeleton has transition matrix

    R = F(Q),       F(z)=E exp(z T).

We assume E exp(eta T)<infinity for some eta>0. In particular the positive mean tau and variance v exist, and F is holomorphic on Re z<eta. A clock is called universally identifying here if, for each finite dimension and all generators in that dimension, F(Q1)=F(Q2) implies Q1=Q2. There is no bound on dimension, generator norm, bandwidth or escape rate. This is exact identifiability, not a finite-noise stability assertion. If durations are retained, the experiment and identification problem change. Reversible generators form a substantially smaller class.

## Theorem 1: the finite Markov cone detects every scalar collision

The clock is universally identifying if and only if F is one-to-one on the open left half-plane H={Re z<0}. If F fails this condition, there exist distinct strictly positive off-diagonal generators Q,Q' with uniform stationary distribution, equal mean stationary jump activity, and F(Q)=F(Q').

### Sufficiency, including nonnormal and reducible generators

Every nonzero eigenvalue of a finite Markov generator has strictly negative real part. For completeness, an imaginary eigenvalue i b with eigenvector x can be tested at an index attaining maximal |x_i|>0. Taking the real part of conjugate(x_i) times the generator eigenvalue equation forces x_j=x_i at every outgoing positive-rate neighbor; the same row equation then gives b=0. Eigenvalues have nonpositive real parts because exp(tQ) is stochastic and bounded. Zero is semisimple because a nontrivial Jordan block at zero would make exp(tQ) unbounded.

Univalence of F on H implies F'(z)!=0 there. For z in H, |F(z)|<=E exp(T Re z)<1, whereas F(0)=1 and F'(0)=tau>0. For the finite union of spectra of two proposed generators, the inverse of F on F(H), together with a separate local inverse at 1, is holomorphic on neighborhoods of all image eigenvalues. These neighborhoods can be chosen disjoint from 1 for the nonzero eigenvalues. Holomorphic matrix calculus therefore gives h(F(Q))=Q, including all Jordan derivatives. Applying the same h to equal image matrices proves equality. No simultaneous diagonalization assumption was used.

### Necessity and an explicit cone-embedding argument

Suppose F(lambda1)=F(lambda2) for distinct lambda_i in H. First, any lambda=-gamma+i omega in H can be made an eigenvalue of a normal real generator with uniform stationary distribution. For omega!=0 choose N sufficiently large, theta=2 pi/N, and the orientation of a cyclic permutation C so that its first Fourier eigenvalue has the desired sign of imaginary part. Set

    r=|omega|/sin(theta),
    delta=gamma-|omega| tan(pi/N)>0,
    B=r(C-I)+delta(J-I),     J=11^T/N.

Its first Fourier eigenvalue is lambda, every off-diagonal entry is positive, and B is normal. For a negative real lambda a symmetric two-state generator suffices.

Choose 0<epsilon<min(-Re lambda1,-Re lambda2). Construct such normal generators B1,B2 with eigenvalues lambda1+epsilon and lambda2+epsilon, respectively. Their independent-product generator plus global resetting is

    Q=B1 tensor I + I tensor B2 + epsilon(J-I).

Here J is the uniform projection on the product state space. Q is real and normal, has uniform stationary distribution, and every off-diagonal entry is strictly positive because of global resetting. The modes x1 tensor 1 and 1 tensor x2 have eigenvalues exactly lambda1 and lambda2. They and their conjugates are orthogonal to the constant vector.

On the complex eigenspaces with the equal image eigenvalue F(lambda1)=F(lambda2), choose a linear mixing which does not commute with Q, and include its conjugate mixing. If the common image is real, work instead directly on its real invariant subspace; F(Q) is scalar there and Q is not scalar. Thus in either case there is a real A with A1=0, 1^T A=0, [A,F(Q)]=0 and [A,Q]!=0. This also covers conjugate collision points. For sufficiently small nonzero t, S=I+t A is invertible and

    Q'=S Q S^{-1}

remains strictly positive off diagonal by continuity. It has zero row and column sums, differs from Q, and F(Q')=S F(Q) S^{-1}=F(Q). Similarity preserves trace. With uniform stationary distribution, activity is -Tr Q/N, so it is unchanged. This is a physical finite-generator ambiguity, not merely a collision on an unrestricted complex matrix class. Q and Q' need not have equal thermodynamic entropy production; no quantitative entropy claim is needed here.

## Theorem 2: a sharp identification boundary for one clock family

Let T be an Erlang-two interval with probability p and an Erlang-three interval with probability q=1-p, with common positive scale a. Thus

    F_p(z)=p/(1-a z)^2 + q/(1-a z)^3,
    tau=a(3-p),    v=a^2(3-p^2).

The clock is universally identifying exactly when p>=1/3.

### Proof of injectivity when p>=1/3

Put u=1-a z, so Re u>1, and f(u)=p/u^2+q/u^3. For p>0 define holomorphically on Re u>0

    h(u)=u/(p+q/u)^(1/2),    h(u)^2=1/f(u),
    h'(u)=(p+3q/(2u))/(p+q/u)^(3/2),

using the analytic square root positive on the positive real axis. With w=q/(p u), the phase of h' equals arg(1+3w/2)-(3/2)arg(1+w). If Im w>0 and Re w>=0, theta(t)=arg(1+t w) is increasing and concave, with theta(0)=0. Therefore theta(1)<=theta(3/2)<=(3/2)theta(1), so the phase lies between -theta(1)/2 and 0. For negative imaginary part use conjugation. Consequently Re h'>0 on the right half-plane. Integrating h' along a straight line segment proves h is one-to-one there: (h(u2)-h(u1))/(u2-u1) has positive real part.

For u=x+i y, direct real algebra gives

    Im f(u) = -y [x^2(2p x+3q)+(2p x-q)y^2]/|u|^6.

When p>=1/3 and x>1 the bracket is strictly positive. Thus f maps the upper half of this domain into the lower half-plane, maps the lower half into the upper half-plane, and is positive on its real axis. In particular f avoids the nonpositive real axis. The analytic h above therefore agrees with the principal f^(-1/2), by agreement on the real axis, and Re h>0. If f(u1)=f(u2), then h(u1)=+/-h(u2); positive real parts exclude the minus sign and injectivity of h gives u1=u2. The endpoint p=1 is immediate and is also covered by this argument.

### Proof of failure when p<1/3

For 0<p<1/3 choose 1<x<q/(2p) and set

    y^2=x^2(2p x+3q)/(q-2p x)>0.

The preceding identity makes f(x+i y)=f(x-i y) real. These are distinct points in Re u>1, and the common value is negative; explicitly it is -p/(y^2-3x^2). For p=0 take y=sqrt(3)x. Theorem 1 then supplies strictly positive finite Markov ambiguities. At p=1/4, a=1 one exact pair is lambda=-1/4 +/- i 5 sqrt(23)/4.

### What the boundary implies, and does not imply

At fixed mean, the squared coefficient of variation is

    CV^2=(3-p^2)/(3-p)^2,
    d(CV^2)/dp=6(1-p)/(3-p)^3>=0.

The smallest variance within the identifying part of THIS family is therefore CV^2=13/32 at p=1/3. This is not asserted to be optimal over all clock laws. In particular a mixture can preserve universal identification while being more regular than a shape-two Gamma clock, whose CV^2=1/2. More regular sampling is consequently not an identification ordering.

## Theorem 3: a necessary nonzero temporal-disorder bound

Every universally identifying clock in this model satisfies

    Var(T)/(E T)^2 >= 8/(9 pi^2).

### Proof

If z is in H with Im z>0, then F(z) cannot be real: otherwise F(z)=F(conjugate z) is a collision. The upper-left quadrant is connected, and F'(x)=E[T exp(xT)]>0 for real x<0 shows Im F(x+i y)>0 for small y>0. Thus Im F(z)>0 throughout that quadrant. Taking Re z up to zero by dominated convergence gives E sin(omega T)>=0 for every omega>0.

Set omega=3 pi/(2 tau), tau=E T. Then

    0 <= E sin(omega T)
       = -E cos(omega(T-tau))
       <= -1 + omega^2 Var(T)/2,

where cos x>=1-x^2/2 holds for all real x. Rearrangement gives the bound. The sine-transform condition is necessary only; it has not been proved sufficient. This variance bound is deliberately nonoptimal and does not certify a sharp constant. It is a time-resolution/identifiability obstruction with discarded interval records, not a dissipation cost or an energy-time uncertainty principle.

## Exact finite counterexample used in the reproducible check

For p=0, a=1 (Erlang-three clock, mean 3), take N=12, theta=pi/6,

    Q0=4 sqrt(3) C + (7-4 sqrt(3))J - 7 I.

Its first Fourier plane has eigenvalues -1 +/- i 2 sqrt(3). Let c_i=sqrt(1/6)cos(pi i/6), s_i=sqrt(1/6)sin(pi i/6), A=cc^T-ss^T, P=cc^T+ss^T, t=1/1000. Entries of A and P belong to Q(sqrt(3)); equivalently A_ij=cos(pi(i+j)/6)/6 and P_ij=cos(pi(i-j)/6)/6. A^2=P, A^3=A, and

    S=I+t A,
    S^{-1}=I-t A/(1-t^2)+t^2 P/(1-t^2),
    Q1=S Q0 S^{-1}.

On that Fourier plane, (I-Q0)^3=-64 I; outside it A vanishes. Thus [(I-Q0)^3,A]=0 while [Q0,A]!=0. Exact arithmetic checks zero row/column sums, strict positivity of every off-diagonal entry of both Q0 and Q1, unequal generators, equal traces and (I-Q0)^3=(I-Q1)^3. Consequently F_0(Q0)=F_0(Q1) exactly. At the SAME mean 3 an Erlang-two clock has scale 3/2; the check also verifies that (I-(3/2)Q0)^2 differs from the corresponding expression for Q1, so this clock distinguishes them. This is a finite witness, not numerical proof of the general theorems.

## Priority and remaining scientific scope

Poisson sampling as a resolvent, random sampling removing aliasing, and the Gamma shape-at-most-two threshold are established prior art; none is claimed here as a discovery. Deterministic-time Markov embedding degeneracy is also established, explicitly discussed in Bauer, Seifert and van der Meer, arXiv:2412.15642v2 (2025), including a reversible/irreversible three-state example. The candidate residuals are the exact universal finite-Markov necessity bridge, this particular mixture boundary, and its connection to a clock-disorder optimization problem. Their priority remains unresolved. Reduction to classical alias-free sampling and univalent Laplace-transform theory must be checked before any originality claim. Neither the exact mixture result nor the nonsharp variance bound resolves a foundational parent question. Sharp minimal disorder, finite-noise conditioning, experimental usefulness and thermodynamic consequences remain open.


## Part II

# Geometry, short intervals, and retained metadata — revision R1

2026-12-10 UTC. Provisional, same-session derivations. Model: arbitrary finite labeled continuous-time Markov generator Q, known independent iid positive intervals T, observed sampled states, discarded realized durations. Write G(s)=E exp(-sT) on Re s>0. Part I proves universal exact recovery iff G is univalent there. The proofs below do not claim novelty of Koebe's theorem, multirate identification, or resolvent powers.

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

Indeed E Var(T|L)=a^2(k+1/2) and Var E(T|L)=a^2/4. Thus the positive variability bound in Part I does not apply once the observation includes the label. For k>=3, erasing that label yields a clock whose Laplace transform decays as x^(-k); the short-time criterion above proves that this UNLABELED experiment is not universally identifying. Exactly the same physical interval law changes identification status when one binary stage-count record per interval is retained. No real-valued elapsed-time record is required for (3).

This is an algebraic sufficient statistic/design witness. Minimal metadata, a universal optimal coding rate, entropy production, clock hardware cost and statistical efficiency have not been proved. In particular a binary alphabet should not be confused with a proof that one full Shannon bit is necessary. Coprime resolvent powers and multirate system identification are known mathematical ingredients; this identity has not cleared a priority audit.

## Exact recovery is singular near the deterministic limit

For fixed finite Q and fixed tau, a=tau/(k+1/2) and k->infinity give R_k,R_(k+1)->exp(tau Q). Identity (3) divides a difference of order a by a. There is therefore no inference here of uniform noise tolerance as the clock becomes regular. A deterministic-time alias Q0!=Q1 can become arbitrarily hard to distinguish even though each finite-k labeled pair is exactly identifiable. A rigorous minimax sample-complexity statement would require explicit observation noise, initial-state access and norm bounds; none is claimed.

## Emergent target and present boundary

The question is no longer whether “randomness defeats aliasing” in general. The specific target is the information tradeoff among short-interval access, retained clock metadata, unrestricted microscopic rates, and stable recovery. The present exact theorems isolate which primitive the clock-disorder obstruction actually belongs to. They do not resolve the optimal unlabeled variance, a stability frontier, or a foundational theory of physical time. Achieved original significance remains unknown pending priority and adversarial review.


## Part III: optional standard-library Python witness

Save the following as check_exact.py and run python3 check_exact.py. The code checks a finite example only.

```python
#!/usr/bin/env python3
"""Finite clock-alias witness over Q(sqrt(3)); standard library only.

No simulation, floating-point comparison, symbolic package, or inference call.
Run: python3 check_exact.py
The general theorems are in Part I; this checks a finite witness.
"""
from fractions import Fraction as R
from datetime import datetime, timezone
import hashlib
import json


class K:
    __slots__ = ('a', 'b')

    def __init__(self, a=0, b=0):
        self.a, self.b = R(a), R(b)

    def __add__(self, other):
        if not isinstance(other, K):
            other = K(other)
        return K(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other if isinstance(other, K) else -K(other))

    def __rsub__(self, other):
        return K(other) + -self

    def __mul__(self, other):
        if not isinstance(other, K):
            other = K(other)
        return K(self.a * other.a + 3 * self.b * other.b,
                 self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __eq__(self, other):
        if not isinstance(other, K):
            other = K(other)
        return self.a == other.a and self.b == other.b

    def sign(self):
        a, b = self.a, self.b
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0:
            return (b > 0) - (b < 0)
        if a > 0 and b > 0:
            return 1
        if a < 0 and b < 0:
            return -1
        # sqrt(3) is irrational, so equality is impossible here.
        assert a*a != 3*b*b
        return ((a*a > 3*b*b) - (a*a < 3*b*b)) * ((a > 0) - (a < 0))

    def record(self):
        return [str(self.a), str(self.b)]


N = 12


def add(a, b):
    return [[a[i][j]+b[i][j] for j in range(N)] for i in range(N)]


def scale(x, a):
    return [[x*a[i][j] for j in range(N)] for i in range(N)]


def mul(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(N)), K())
             for j in range(N)] for i in range(N)]


def comm(a, b):
    return add(mul(a, b), scale(-1, mul(b, a)))


def zero(a):
    return all(x == 0 for row in a for x in row)


def equal(a, b):
    return zero(add(a, scale(-1, b)))


def digest(a):
    return hashlib.sha256(json.dumps([[x.record() for x in row] for row in a],
                                    separators=(',', ':')).encode()).hexdigest()


def trace(a):
    return sum((a[i][i] for i in range(N)), K())


def generator_check(a):
    assert all(sum(row, K()) == 0 for row in a)
    assert all(sum((a[i][j] for i in range(N)), K()) == 0 for j in range(N))
    entries = [a[i][j] for i in range(N) for j in range(N) if i != j]
    assert all(x.sign() == 1 for x in entries)
    smallest = entries[0]
    for x in entries[1:]:
        if (x-smallest).sign() < 0:
            smallest = x
    return smallest.record()


I = [[K(i == j) for j in range(N)] for i in range(N)]
J = [[K(R(1, N)) for j in range(N)] for i in range(N)]
C = [[K(j == (i+1) % N) for j in range(N)] for i in range(N)]
cosines = [K(1), K(0, R(1, 2)), K(R(1, 2)), K(), K(-R(1, 2)),
           K(0, -R(1, 2)), K(-1), K(0, -R(1, 2)), K(-R(1, 2)),
           K(), K(R(1, 2)), K(0, R(1, 2))]
A = [[R(1, 6)*cosines[(i+j) % N] for j in range(N)] for i in range(N)]
P = [[R(1, 6)*cosines[(i-j) % N] for j in range(N)] for i in range(N)]
assert equal(mul(A, A), P)
assert equal(mul(P, A), A)
assert equal(mul(P, P), P)
assert all(sum(row, K()) == 0 for row in A)

t = R(1, 1000)
S = add(I, scale(t, A))
Sinv = add(add(I, scale(-t/(1-t*t), A)), scale(t*t/(1-t*t), P))
assert equal(mul(S, Sinv), I)
Q0 = add(add(scale(K(0, 4), C), scale(K(7, -4), J)), scale(-7, I))
Q1 = mul(mul(S, Q0), Sinv)
minimum0, minimum1 = generator_check(Q0), generator_check(Q1)
assert not equal(Q0, Q1)
assert trace(Q0) == trace(Q1)
assert trace(Q0)*R(-1, N) == K(R(77, 12), R(1, 3))
assert not zero(comm(Q0, A))

M0, M1 = add(I, scale(-1, Q0)), add(I, scale(-1, Q1))
cube0, cube1 = mul(mul(M0, M0), M0), mul(mul(M1, M1), M1)
assert equal(cube0, cube1)
assert zero(comm(cube0, A))
assert equal(mul(cube0, P), scale(-64, P))

# Equal MEAN, not equal scale: Erlang-three scale=1 and Erlang-two scale=3/2.
L0, L1 = add(I, scale(-R(3, 2), Q0)), add(I, scale(-R(3, 2), Q1))
assert not equal(mul(L0, L0), mul(L1, L1))

# Rational scalar checks for the p=1/4 mixture collision, avoiding sqrt(23).
p, q, x, y2 = R(1, 4), R(3, 4), R(5, 4), R(575, 16)
assert x > 1 and x < q/(2*p)
assert x*x*(2*p*x+3*q)+(2*p*x-q)*y2 == 0
assert -p/(y2-3*x*x) == -R(1, 125)
assert (3-R(1, 3)**2)/(3-R(1, 3))**2 == R(13, 32)

print(json.dumps({
    'utc': datetime.now(timezone.utc).isoformat(),
    'arithmetic': 'Exact Q(sqrt(3)), rational pairs and squared sign comparisons',
    'dimension': N, 'similarity_parameter': str(t),
    'strict_off_diagonal_entries_per_generator': N*(N-1),
    'minimum_Q0_entry_a_plus_b_sqrt3': minimum0,
    'minimum_Q1_entry_a_plus_b_sqrt3': minimum1,
    'activity_a_plus_b_sqrt3': (trace(Q0)*R(-1, N)).record(),
    'Q0_sha256': digest(Q0), 'Q1_sha256': digest(Q1),
    'equal_Erlang3_inverse_kernels_cube_sha256': digest(cube0),
    'equal_mean_Erlang2_distinguishes': True,
    'p_quarter_collision_value': '-1/125',
    'mixture_boundary_CV_squared': '13/32',
    'status': 'PASS; finite witness only, not general theorem verification'
}, indent=2))

```
