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
