# Unequal Kerr powers: finite-spin transport and short-block quadratic cancellation

Revision I, 2026-12-11 UTC. SAME ninth campaign. A–H preserved. Candidate informal proof extending G's CENTERED one-mode mixed-word result. No independent review or priority clearance; no full Kerr–Gaussian algebra trace or transport theorem. No S6 claim.

## 1. Exact new statement

N is one oscillator number operator, rho_beta=(1-exp(-beta))exp(-beta N), F=exp(i theta N²), theta/(2pi) irrational. A,B,G are fixed centered Gaussian unitaries, including scalar phases/number rotations but excluding displacement. Let p,q be nonzero integers with p+q!=0. Then the proposed theorem is

    lim_(beta->0) Tr(rho_beta A F^p G F^q B)=0.  (I1)

Together with G, this specifies the thermal limit for centered Gaussian words with at most TWO separated Kerr occurrences, including arbitrary outer Gaussian sandwiches. It is not a theorem for three occurrences, arbitrary products, general multimode controls or the required noncentered slice class. Positivity of state limits on their self-adjoint linear span does not make that span an algebra.

The new mechanism is an exact Schwinger finite-spin representation at each total occupation. An unequal pair leaves a quadratic magnetic-index phase. Short-block Weyl cancellation handles it without a Diophantine rate. A moment argument discards the turning regions, rather than applying a nonuniform WKB formula there.

## 2. Gaussian vectors as spin-ell states

Use G's kernel notation K=c_K exp((a z²+2bzw+c'w²)/2), S_K=[[a,b],[b,c']]. Define the total-degree vector v_ell(S) by

    v_(ell,j)(S)=sqrt((ell+j)!(ell-j)!)/(2^ell ell!)
                   [z^(ell+j)w^(ell-j)](a z²+2bzw+c'w²)^ell,
    -ell<=j<=ell.                              (I2)

Thus K_(ell+j,ell-j)=c_K v_(ell,j)(S_K). The degree-2ell Fock subspace of TWO modes is the spin-ell representation, with J_z|j>=j|j> and J_+|j>=sqrt((ell-j)(ell+j+1))|j+1>. For a determinant-one 2x2 matrix U,

    v_ell(U S U^T)=pi_ell(U)v_ell(S),           (I3)

because both sides apply the same linear substitution to a homogeneous polynomial. At J_0=[[0,1],[1,0]], v_ell(J_0)=|j=0>. For a symmetric unitary S, (I3) gives a rotated m=0 state, up to scalar and diagonal phases. With sin alpha=tanh r, cos alpha=sech r, 0<=alpha<pi/2,

    S_alpha=[[-sin alpha,cos alpha],[cos alpha,sin alpha]]
       =U_alpha J_0 U_alpha^T,
    U_alpha=[[cos(alpha/2),-sin(alpha/2)],
             [sin(alpha/2), cos(alpha/2)]].

Consequently v_ell(S_alpha)=exp(-i alpha J_y)|0>. When H_(mn) occurs in a trace, its vector uses -j in place of j; this reverses the appropriate linear/saddle phases and preserves every norm and allowed-region estimate below. General one-mode centered Gaussian phases contribute exp(i ell chi+i j eta), which can be absorbed into the linear j phase in the sums below. In particular ||v_ell(S_K)||=1 for a Gaussian unitary. This recovers G's exact antidiagonal norm and identifies its actual compact-group representation; it is not an analogy between SU(1,1) and SU(2).

Put H_beta=B exp(-beta N) A and H_0=BA. G's explicit Siegel identity proves

    S_(H_beta)=S_(H_0)+O(beta),
    ||S_(H_beta)||<=exp(-c beta), c>0.          (I4)

Its scalar kernel coefficient is uniformly bounded. The same total-degree Cauchy–Schwarz estimate as G gives

    sum_(n+m=2ell)|G_(nm)H_(mn)|<=C exp(-c beta ell). (I5)

All finite-beta sums are therefore absolute. The normalized tail ell>R/beta is O(exp(-cR)).

## 3. Small complex Gaussian perturbations do not create a new turning support

For beta small there exist an analytic scalar d_beta=1+O(beta) and an analytic U_beta=I+O(beta) in SL(2,C) such that

    S_(H_beta)=d_beta U_beta S_(H_0) U_beta^T.   (I6)

This is elementary local linear algebra for NONDEGENERATE symmetric 2x2 forms. Choose d_beta²=det(S_Hbeta)/det(S_H0) with root one at zero. The differential X->X S_0+S_0 X^T from traceless 2x2 matrices surjects onto the two-dimensional tangent space of symmetric forms with this fixed determinant. A local analytic section, or diagonalizing the fixed nonsingular form and its analytic square root near I, proves (I6). The nonunique choice of U_beta is an analysis coordinate, not an extra physical control.

Writing U_beta=exp(beta X_beta), X_beta bounded, (I3) shows

    v_ell(S_Hbeta)=d_beta^ell exp(beta d pi_ell(X_beta)) v_ell(S_H0),
    ||d pi_ell(X_beta)||<=C ell.                (I7)

Hence all these perturbations are bounded by C_R when beta ell<=R.

For the unitary state v_ell(S_alpha), the distribution of j/ell tends weakly to the arcsine law on [-sin alpha,sin alpha] when alpha>0. Here is a moment proof. Rotate J_z to cos alpha J_z+sin alpha J_x and evaluate its kth power in |0>. At fixed k, every intermediate magnetic index has magnitude at most k. Any term containing J_z, after division by ell^k, tends to zero, because its J_z eigenvalues stay O(k); raising/lowering matrix elements divided by ell tend to one. The surviving balanced walks give zero odd moments and

    binom(2h,h)(sin alpha/2)^(2h)

for the 2hth moment, the moments of that arcsine law. Compact support in [-1,1] makes the moment limit determine weak convergence. At alpha=0 it is the point mass at zero.

The beta perturbation (I7) does not move the limiting support on the j/ell scale, uniformly for beta ell<=R. For any fixed polynomial f,

    ||[f(J_z/ell),d pi_ell(X_beta)]||<=C_f.

This follows by the polynomial commutator identity and the su(2) commutators: [J_z/ell,J_x] and [J_z/ell,J_y] are uniformly bounded. Duhamel gives

    ||[f(J_z/ell),exp(beta d pi_ell(X_beta))]||
                   <=C_(f,R) beta.

Combine with (I7), then use uniform polynomial approximation to continuous cutoffs. The limsup mass of the perturbed state outside its classical interval or in delta-neighborhoods of its two endpoints is at most C_R times the unperturbed arcsine mass in slightly enlarged neighborhoods. This tends to zero as delta->0. This argument does not assert the perturbed distribution IS the arcsine law or use a fixed-order asymptotic at a turning point.

## 4. Interior two-saddle formula, with the uniformity actually needed

Suppose alpha>0. On a compact interval |x|<=sin alpha-delta, x=j/ell, (I2) is the normalized coefficient integral of

    P_alpha(z)=-(sin alpha/2) z²+cos alpha z+sin alpha/2.

Replacing z by -z or changing harmless basis signs gives the equivalent polynomial p_alpha(z)=(sin alpha/2)z²+cos alpha z-(sin alpha/2). These changes add only a linear j phase. We describe the latter. Set a=sin alpha, b=cos alpha. Its saddle equation for coefficient ell+j is

    (a/2)(1-x)z²-b x z+(a/2)(1+x)=0.

The two roots are

    z_+/-=[b x +/- i sqrt(a²-x²)]/[a(1-x)],
    |z_+/-|=r(x)=sqrt((1+x)/(1-x)).             (I8)

Use the circular coefficient contour z=r(x)exp(i phi). On this contour the squared modulus of p(z)/z is a concave quadratic in cos phi, with exactly the two maxima (I8). Its maximum is 1/(1-x²). The second derivatives of the real logarithmic modulus at the two maxima are negative and bounded away from zero uniformly on the specified compact interval. Their complex stationary derivatives also vanish. Stirling's formula in (I2) cancels the real exponential maximum exactly: |p(z_+/-)|=1/(1-x), and

    sqrt((ell+j)!(ell-j)!)/ell!
      = (1-x²)^(1/4) exp[(ell/2)((1+x)log(1+x)
                                  +(1-x)log(1-x))](1+O(1/ell)).

It follows by the elementary two-saddle complex Laplace calculation that

    v_(ell,j)(S_alpha)
       =ell^(-1/2) sum_(sigma=+,-)
             a_sigma(x) exp(i ell psi_sigma(x))+O_delta(ell^(-3/2)), (I9)

up to the already specified scalar/linear phases. The amplitudes are smooth, the real phases have bounded first two derivatives on each such compact interval; choosing local argument branches requires only a finite partition.

To spell out the error premise rather than hide it in a formal WKB notation: cut off two fixed neighborhoods of the maxima. On their complement the normalized modulus is <=1-epsilon. Near each maximum Taylor expand its complex phase to quadratic order and rescale phi-phi_sigma=ell^(-1/2)y; the Hessian has strictly negative real part. Integrating the next Taylor terms against that complex Gaussian gives the stated uniform remainder. All derivatives are bounded on the compact x interval. This is the ordinary nondegenerate Laplace proof, without a caustic formula.

The SAME real phases work for S_Hbeta in (I6) when its unperturbed alpha_H>0 and beta ell<=R. Near the two unperturbed saddles, the polynomial ratio p_beta/p_0 is nonzero and equals 1+O(beta). Its ellth power is a smooth amplitude exp(ell log(p_beta/p_0)) with bounded derivatives, uniformly in beta ell<=R. Away from the maxima the modulus gap persists. Thus

    v_(ell,j)(S_Hbeta)
       =ell^(-1/2) sum_sigma a_sigma(x,beta,ell beta)
                   exp(i ell psi_sigma(x)) +O_(delta,R)(ell^(-3/2)), (I10)

where amplitudes and their first x derivatives are bounded uniformly. Any scalar factor d_beta^ell has bounded size and may be absorbed into these amplitudes. No large-imaginary-order Legendre theorem is imported to justify this small COMPLEX perturbation.

## 5. Uniform short-block quadratic cancellation

For irrational lambda/(2pi), fixed compact intervals I, real C² phases psi and C¹ amplitudes a with fixed uniform derivative bounds, one has

    (1/ell) sum_(j/ell in I)
       a(j/ell) exp(i lambda j²+i mu_ell j+i ell psi(j/ell)) ->0, (I11)

uniformly in the arbitrary linear phase mu_ell and bounded amplitude families. Partition j into blocks of length M=floor(ell^(1/3)). On one block the last phase equals a constant plus psi'(x_0)(j-j_0)+O(M²/ell); the amplitude changes by O(M/ell). The uniform-in-linear-phase quadratic Weyl bound used in G is o(M). Summing the blocks and dividing by ell gives o(1)+O(M²/ell)+O(M/ell); the incomplete block contributes O(M/ell). All terms vanish. This uses only irrationality, not a quantitative Diophantine condition. The bound is not uniform as lambda approaches a rational multiple of 2pi.

For G and H_0 both nonrotations, discard their turning/forbidden regions using Section3 and Cauchy–Schwarz. On the common compact allowed regions multiply (I9) and (I10). The product is a sum of four terms ell^(-1) times a bounded smooth amplitude and exp(i ell psi(x)), with total summed remainder O(1/ell). At n=ell+j, m=ell-j,

    p n²+q m²=(p+q)(ell²+j²)+2(p-q)ell j.      (I12)

Apply (I11) with lambda=(p+q)theta, irrational modulo 2pi, and mu_ell=2(p-q)theta ell plus the Gaussian linear phases. The scalar ell² phase is irrelevant in absolute value. Therefore the entire fixed-total-degree coefficient sum tends to zero, uniformly for beta ell<=R, after turning regions are sent to zero.

If H_0 is a rotation but G is not, the perturbed H state instead stays narrow in the UNscaled j variable. In (I7), v_ell(S_H0)=|0> up to phase. Commuting J_z through exp(beta d pi(X_beta)) gives

    ||J_z v_ell(S_Hbeta)||<=C_R, beta ell<=R,

since the spin Lie-algebra adjoint action changes J_z by O(beta ell), and J_z|0>=0. Its norm is also <=C_R. Weighted Cauchy–Schwarz with sum_j(1+j²)^(-1)<infinity gives sum_j|v_(ell,j)(S_Hbeta)|<=C_R. For |j|<=delta ell, G's interior estimate is O(ell^(-1/2)); outside that interval the H-state l² mass is O_R(1/ell²). Its product with the unit-norm G state is negligible. The absolute coefficient sum tends to zero even without using the Kerr phase.

If G itself is a rotation, it commutes with F and the full word reduces to A G F^(p+q) B; G1 directly gives zero. These cases exhaust all centered Gaussian choices.

## 6. From degree cancellation back to the physical thermal trace

Cyclicity with the trace-class factor puts the word in the form

    (1-exp(-beta)) Tr(F^p G F^q H_beta).

Its degree-2ell expansion is the sum just controlled, multiplied by bounded scalar kernel factors. For each fixed R, the degree contributions tend uniformly to zero when ell->infinity and beta ell<=R. The finitely many small ell contribute O(beta). There are O(R/beta) remaining terms, normalized by O(beta), so their sum tends to zero. The tail is O(exp(-cR)) by (I5). Send R->infinity. This proves the proposed statement (I1).

The proof depends on the elementary uniform two-saddle estimate with the explicit contours and on the small-complex-parameter cutoff estimates, not on a numerical large-spin plot. Those are the most important independent-review obligations. No overall convergence rate is claimed.

## 7. Counterexamples, boundaries and the next missing mechanism

If p+q=0 and G is a rotation, the word can be the identity, so zero is false; G's opposite-pair theorem separately handles that case. If theta is rational, (I11) can fail by fractional revival. If a squeeze strength approaches zero with ell, the fixed compact allowed regions collapse; the proof assumes FIXED controls and makes no uniform claim there. Noncentered kernels have linear terms, so their total-degree vectors are not simply rotated magnetic-zero states. No displacement or multimode-slice extension is assumed.

The finite-spin identities, arcsine support, stationary phase and uniform Weyl sum mechanisms are established mathematics; their exact application here requires comparison against primary work on Gaussian photon statistics, angular momentum and dispersive revivals. No claim of originality for them. A surfaced WKB article about imaginary Legendre degree does NOT meet the real-spin/small-complex-perturbation hypotheses and is not imported.

The first remaining sector is three genuinely separated Kerr occurrences, for example F G_1 F G_2 F^(-2) G_3, with arbitrary outer sandwiches. It is not determined by the two-occurrence limits. The total-degree representation there has a higher-dimensional quadratic phase and correlated Gaussian contractions; applying the present one-dimensional estimate independently can lose the normalization powers. A compatible positive normalized trace on ALL words and ALL required slices is still not proved, nor is a counterexample to every such trace. No exact physical router follows.

This is an enabling step on the same parent, not its achieved significance. The credible next lever is a controlled multivariable coefficient estimate retaining those correlations, or a hostile three-occurrence counterexample; a generic free-product assertion and an unjustified product closure would both overreach the result.
