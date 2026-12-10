# Intrinsic structure of physical quantities — exploratory checkpoint IQ01
Date: 2026-12-09 (America/New_York). Role: campaign exploration. Base main: 6ef114058e8f912014881f25e2f0649c6e6830fe. Model: GPT-6.2. No new spend, independent reviewer, or manuscript. Branch-local discovery note; central registry not changed.

## Question and decision
Can intrinsic physical quantity types be reconstructed from operational structure, uniquely and stably beyond dimensional scaling? Parent ambition S5/S6 conditional on a consequential theorem with physical closure, not achieved. Competing probes: (1) universal additive grading from equation relations: established algebra, high priority collision; (2) angular group rigidity: known Aut(S^1)=Z2, versus Aut(R,+)=R^×, useful baseline but not novelty; (3) inverse operational topology from local spectral data: selected bounded discriminator. No claim that radians are uniquely permissible units. Degrees and radians are coordinate choices. The physical phase group, its primitive period and character lattice differ from a scalar line.

## IQ01 — exact finite-moment obstruction to determining recurrence topology
For each d>=3, choose angular-frequency nodes x_i=i (i=1,...,d) in a fixed reference frequency unit. Set y_i=x_i+epsilon*c_i+epsilon^2*sqrt(p_i), where p_i are distinct primes, epsilon>0 rational sufficiently small, c_i=1/product_{j != i}(x_i-x_j)^2. Thus x_1<y_1<...<x_d<y_d. Write z=(x_1,y_1,...,x_d,y_d), P(X)=product_j(X-z_j), b_j=1/P'(z_j). Lagrange interpolation, taking the coefficient of X^(2d-1), gives sum_j b_j*z_j^k=0 for k=0,...,2d-2, and 1 for k=2d-1. Odd-index weights negative, even-index weights positive (1-based). With Z=sum positive b_j=-sum negative b_j>0, define mu and nu respectively on x and y with weights -b_odd/Z and b_even/Z. Both are positive probability measures, exactly d atoms, match all moments 0...2d-2, and differ at 2d-1 by 1/Z. Realize as diagonal H=hbar*diag(nodes) and states with amplitudes sqrt(weights) (nodes in physical frequency units). A(t)=<psi|exp(-iHt/hbar)|psi> has equal derivatives through 2d-2 at t=0.

As epsilon decreases, each pair has |b| asymptotic to 1/(epsilon*c_i*product differences^2)=1/epsilon, so both weight vectors tend to uniform. Both Hamiltonians are bounded by a fixed cutoff d+1 in the chosen units. For any finite observation window [-T,T], survival amplitudes converge uniformly to one another: triangle bound ||p-q||_1+T*max|x-y|. Also moment matching gives |A_mu-A_nu|<=2*((d+1)*|t|)^(2d-1)/(2d-1)! via Taylor remainder. Periodic model has projective orbit closure S^1 and survival probability 1 at 2pi*n. The numbers 1,y_2-y_1,...,y_d-y_1 are Q-linearly independent by independence of 1 and distinct prime square roots (epsilon rational). Hence the second projective orbit closure is T^(d-1) and at times 2pi*n its relative phases are dense in T^(d-1) by Kronecker. For d>=3 sufficiently small epsilon gives max weight<1/2; the polygon inequality permits phase cancellation, so inf_n |A_nu(2pi*n)|^2=0. Thus arbitrarily close short-window data and identical near-maximal exact jets coexist with maximal late-time return contrast.

Sharpness of exact moment threshold within this model: two probability measures with at most d atoms and matching moments 0...2d-1 have signed difference on at most 2d distinct nodes. Vandermonde invertibility forces all signed coefficients zero. This is classical finite moment uniqueness, not a new reconstruction theorem. Exact data at this threshold determine the support and relative-gap rational rank, but no uniform finite-precision guarantee follows. Scope: spectral measure/survival amplitude with energy reference, not all measurements, not all dynamical observables, not a claim about physical space topology; the projective orbit closure is the torus. A time unit change preserves rational rank. No actual experimental tests.

## Checks actually executed
Local deterministic Python fractions.Fraction calculations: d=2,...,8; rational interlaced nodes x_i=i, y_i=i+1/(1000+i-1), exactly zero signed moments through 2d-2 and exactly 1 at next degree, 7/7 pass. Reproducible core:
```python
from fractions import Fraction as F
for d in range(2,9):
    x=[F(i+1) for i in range(d)]
    y=[a+F(1,1000+i) for i,a in enumerate(x)]
    z=[v for pair in zip(x,y) for v in pair]
    b=[]
    for i,a in enumerate(z):
        p=F(1)
        for j,c in enumerate(z):
            if i!=j: p*=a-c
        b.append(1/p)
    assert all(sum(w*a**k for w,a in zip(b,z))==0 for k in range(2*d-1))
    assert sum(w*a**(2*d-1) for w,a in zip(b,z))==1
```
These verify the algebra, not irrational topology. Float d=3 epsilon=.01 example: y=(1.00264142,2.01017321,3.00272361); p=(.32863235,.34522679,.32614086), q=(.33124033,.34527941,.32348026). Max absolute moment mismatch through k=4 about 7.11e-15; k=5 difference about .0035123263. Sampled amplitude difference over t in [0,20] (10001 points) .09915044. Long-time contrast follows analytically, not from this grid.

## Prior art and scoring
Search-result/abstract-level only: Jonsson, On Augmented Dimensional Analysis, https://doi.org/10.1007/s10440-024-00673-y ; Raposo, Algebraic Structure of Quantity Calculus, https://doi.org/10.1515/msr-2017-0021 ; Zapata-Carratala, https://arxiv.org/abs/2108.08703 ; Mohr et al., https://arxiv.org/abs/2203.12392 ; Muntz, https://arxiv.org/abs/2607.21695 ; Siano 1985 orientational analysis https://doi.org/10.1016/0016-0032(85)90031-6 ; known truncated Hamburger moment problem and interlacing (Schmudgen, The Moment Problem, theorem 9.7 search excerpt); quantum recurrence and arithmetic https://doi.org/10.22331/q-2026-04-20-2074 ; 2026 recurrence-framework public repo search excerpt explicitly addresses finite-horizon indistinguishability. Universal grading and torsion also known, including https://arxiv.org/abs/1706.04233 and recent speculative dimensional-analysis paper https://www.mdpi.com/1099-4300/28/10/1122. No full proof-level priority clearance. Strong chance that IQ01 is a composition of established moment and recurrence results; must not be presented as landmark. IQ01 potential S2–S3, achieved unknown, M3, N1, T3, L2, F3; confidence medium; next milestone likelihood unknown. No independently checked theorem or CI. Cost estimates unknown. Parent remains exploratory, not manuscript-ready.

## Next decisive investigation
Find operationally minimal sufficient structure for phase/quantity types, not merely new labels. Test whether finite-resource noisy multi-observable protocols can robustly reconstruct compact symmetry/character lattices under explicit bounded integer-relation promise, and derive sharp necessary/sufficient resource bounds; first reduce IQ01 against exact truncated moment and recurrence results and distinguish known Prony threshold. Compare (a) continuous scaling/phase character lattice and global lift, (b) operational indistinguishability versus exact reconstructibility with physically justified arithmetic separation, (c) stronger nonabelian charge/representation reconstruction (Tannaka-type prior art). Stop/pivot if all consequences reduce to standard algebra, quadrature, recurrence or tomography without meaningful new operational constraint. Preserve this as dependency, not a standalone publication target.
