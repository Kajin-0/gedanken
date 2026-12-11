# Irrational Kerr: exact Gaussian sandwich limits and a total-occupation mechanism

Revision G, 2026-12-11 UTC. SAME ninth campaign; A–F and their hashes preserved. Candidate informal proof, not independently verified or priority-cleared. This is a substantive restricted mixed-word result, NOT a trace on the full Kerr–Gaussian algebra, a slice theorem, or a router. No S6 claim.

## 1. Statements and scope

One oscillator, [a,a*]=I, N=a*a, rho_beta=(1-q)q^N, q=exp(-beta). All Gaussian unitaries below are CENTERED one-mode metaplectic unitaries, including scalar phases and number rotations R_phi=exp(i phi N), but no displacement. F=exp(i theta N²), theta/(2pi) irrational. A,B,G are fixed, beta-independent such unitaries, k a fixed nonzero integer.

**G1 (one Kerr, arbitrary centered Gaussian sandwiches).**

    lim_(beta->0) Tr(rho_beta A F^k B)=0.         (G1)

This improves the previously established unsandwiched overlap. Moving A through the thermal state was not a valid shortcut; the proof below includes its changed covariance.

**G2 (two opposite Kerr powers, arbitrary outer sandwiches).** If G is not a scalar number rotation, then

    lim_(beta->0) Tr(rho_beta A F^k G F^(-k) B)=0. (G2)

If G is a scalar number rotation, it commutes with F, so the word is exactly AGB and its thermal limit is its scalar value when AGB is scalar, zero otherwise. No statement here covers arbitrary longer words, unequal nonzero Kerr powers, multimode Kerr/squeezing, displacements, or the slice closure needed for transport.

An important special case is the squeeze echo, r!=0:

    lim Tr(rho_beta F G_r F* G_r*)=0.            (G3)

The proof gives no rate uniform over irrational theta, over small r, or over control words. Taking r->0 or approaching rational theta cannot be interchanged with beta->0. F is a well-defined unitary by the spectral theorem on N²; there is no Trotter inference.

## 2. Gaussian kernels and a uniform thermal gap

Write a centered bounded Gaussian kernel as

    K(z,bar w)=c_K exp((a_K z²+2b_K z bar w+c'_K bar w²)/2),
    S_K=[[a_K,b_K],[b_K,c'_K]].

For a centered Gaussian UNITARY, S_K is a symmetric unitary 2x2 matrix, c_K!=0, and |c_K|²=sech(r_K), r_K>=0 its squeeze strength. These facts follow either from the inverse kernel Gaussian integral or the usual single-mode Bogoliubov relations. A useful parametrization is

    a_K=e^(i alpha) tanh r, b_K=e^(i phi) sech r,
    c'_K=-e^(i(2phi-alpha)) tanh r,
    det S_K=-e^(2i phi).                        (G4)

The scalar lift phase is in c_K and does not affect S_K.

Put H_beta=B q^N A. Its kernel parameters are analytic near beta=0, and converge to those of the UNITARY H_0=BA. More importantly, for some c>0 and all sufficiently small positive beta,

    ||S_(H_beta)|| <= exp(-c beta).             (G5)

Here is an explicit reason for the strict, LINEAR gap, rather than a supposition about exponential operator monotonicity. Vectorizing an operator in the Fock basis turns the formal kernel into the two-mode Gaussian vector exp(z^T S z/2). Vectorization of q^N has S=q J_0, J_0=[[0,1],[1,0]]. Left multiplication by B and right multiplication by A act on this vector by the fixed two-mode centered Gaussian unitary B tensor A^T; transpose is in the fixed Fock basis and is again Gaussian. Its Bogoliubov transformation acts on the symmetric Siegel disk by

    S -> (u S+v)(bar v S+bar u)^(-1),

up to reversing the harmless Bogoliubov convention. If D=bar v S+bar u, the pseudo-unitary Bogoliubov identities give directly

    I-S_new* S_new = D^(-*) (I-S* S) D^(-1).    (G6)

This is obtained by expanding D*D-(uS+v)*(uS+v)=I-S*S. Invertibility of D in the open disk is part of the same identities (or follows from ||bar u^(-1)bar v||<1). Moreover ||D||<=||u||+||v|| for ||S||<=1. With S=qJ_0, (G6) implies

    I-S_new* S_new >= (1-q²)/(||u||+||v||)² I.

This proves (G5). Kernel analyticity at beta=0 can also be checked without a boundary formula: in composing the one-mode kernels the only denominator is 1-q² a_A c'_B, nonzero even at q=1 since |a_A c'_B|<1. No claim that exp is operator monotone is used.

## 3. Diagonal moment representation proves G1

For H_beta with entries (a,b,c'), Gaussian integration, or direct power series contraction, gives

    sum_n (H_beta)_(nn) z^n
       = c_H / sqrt((1-bz)²-a c' z²).

Let u_beta=b+sqrt(a c'), v_beta=b-sqrt(a c'), using either root. They are eigenvalues of S_H J_0, so (G5) gives |u_beta|,|v_beta|<=exp(-c beta). Expanding the two square-root factors and using the beta integral proves the EXACT coefficient identity

    (H_beta)_(nn)
      = c_H integral_0^1 [t u_beta+(1-t)v_beta]^n
                         dt/(pi sqrt(t(1-t))).  (G7)

The mixing measure has total mass one; it is not an assumed positive spectral measure for H_beta. Its nodes may be complex.

The elementary uniform quadratic Weyl estimate is

    sup_phi |sum_(n<M) exp(i k theta n²+i phi n)|=o(M).

Proof: fixed-lag van der Corput differencing reduces each nonzero lag h to a geometric sum with slope 2k theta h, irrational modulo 2pi. Its normalized magnitude tends to zero independently of phi; then send the number of differencing lags to infinity. Abel summation yields, for every fixed c>0,

    beta sup_(|z|<=exp(-c beta))
      |sum_(n>=0) exp(i k theta n²) z^n| ->0.    (G8)

For completeness, bound partial sums by epsilon M+C_epsilon uniformly in the linear phase. Abel summation gives epsilon/(1-|z|)+C_epsilon. Multiplying by beta and using 1-|z|>=c beta/2 gives an arbitrarily small upper limit. The scalar c_H remains bounded since |c_H|=|<0|H_beta|0>|<=1.

Cyclicity of the ordinary trace with its trace-class factor gives

    Tr(rho_beta A F^k B)
      =(1-q) sum_n exp(i k theta n²)(H_beta)_(nn).

Equations (G7)-(G8) prove G1. All sums converge absolutely before the estimate because the nodes have the gap (G5). This includes actual outer squeezing and not just a fixed Gaussian on one side of Kerr.

## 4. Fixed total occupation linearizes the opposite Kerr phases

For fixed G with kernel (c_G,a,b,c') and H_beta with kernel (c_H,alpha,eta,gamma), contraction of two Gaussian vectors gives

    Z_beta(x,y)=sum_(n,m>=0) G_(nm) H_(mn) x^n y^m
      =c_G c_H / sqrt(1-a gamma x²-2b eta xy-c' alpha y²
                         +(a c'-b²)(alpha gamma-eta²)x²y²). (G9)

This is the two-variable Gaussian determinant identity, not new Gaussian photon statistics. It can be verified first for small x,y by expanding exp(z^T S z/2), where the overlap is det(I-D S_G D S_(H^T))^(-1/2), D=diag(x,y) and S_(H^T)=[[gamma,eta],[eta,alpha]].

Only even n+m occur. Put n+m=2ell. The decisive arithmetic identity is

    n²-m²=2ell(n-m).                            (G10)

Choose d_beta²=(a c'-b²)(alpha gamma-eta²), with a continuous root nonzero near beta=0, and define

    X_beta(phi)=[a gamma e^(2i phi)+2b eta+c' alpha e^(-2i phi)]/(2d_beta).

Setting x=t exp(i phi), y=t exp(-i phi) in (G9) and applying the Legendre generating function gives exactly

    sum_(n+m=2ell) G_(nm)H_(mn) exp(i phi(n-m))
       =c_G c_H d_beta^ell P_ell(X_beta(phi)).   (G11)

Consequently

    Tr(rho_beta A F^k G F^(-k) B)
      =(1-q)c_G c_H sum_(ell>=0)
             d_beta^ell P_ell(X_beta(2k theta ell)). (G12)

There is no irrational-time distribution paired informally with a pointwise Gaussian limit: (G12) is an absolutely convergent finite-beta identity with the estimates below.

## 5. Absolute tail bound and Legendre decay

The squared norm of the total-degree 2ell part of a centered Gaussian vector has generating function

    |c_K|² det(I-t² S_K* S_K)^(-1/2).

For unitary G, S_G*S_G=I, and this norm is exactly |c_G|² at EVERY ell. For H_beta it is at most |c_H|² rho_beta^(2ell), where here rho_beta=||S_H||<=exp(-c beta) is a scalar (not the Gibbs density operator). Cauchy–Schwarz within each finite total-degree sector therefore proves

    sum_(n+m=2ell) |G_(nm)H_(mn)|
       <= |c_G c_H| exp(-c beta ell).           (G13)

In particular the normalized tail ell>R/beta in (G12) is O(exp(-cR)), uniformly for small beta. The bound also controls exceptional angles, without a possibly invalid oscillatory asymptotic near a caustic.

At beta=0 use (G4) for G and H_0=BA. Choose d_0=e^(i(phi_G+phi_H)). For a fixed angle zeta,

    X_0(phi)=sech r_G sech r_H
                -tanh r_G tanh r_H cos(2phi+zeta). (G14)

It is REAL, and belongs to (-1,1]. If r_G>0, then either its entire range is a compact subinterval of (-1,1), or r_G=r_H>0 and X_0=1 at only finitely many angles modulo 2pi. The minimum is strictly greater than -1 for finite r_G,r_H. Changing the root sign changes neither the argument nor the conclusion.

Away from fixed delta-neighborhoods of these finite resonances, |X_0|<=1-epsilon_delta. Uniformly there, X_beta=X_0+O(beta) and |d_beta|<=exp(C beta). The elementary integral

    P_ell(x)=(1/pi) integral_0^pi
                       (x+sqrt(x²-1)cos t)^ell dt

implies for ell<=R/beta

    |d_beta^ell P_ell(X_beta(phi))|
         <= C_(delta,R)/sqrt(ell+1).            (G15)

Indeed at real |x|<=1-epsilon the squared modulus of the integrand base is 1-(1-x²)sin²t. A complex O(beta) perturbation changes it by at most C beta. Raising to ell/2 costs at most exp(C beta ell), and the remaining integral of exp(-c ell sin²t) is O((ell+1)^(-1/2)). All constants may depend on delta,R and the fixed controls.

Because theta/(2pi) is irrational, phi_ell=2k theta ell is equidistributed modulo 2pi. The number of ell<=R/beta in delta-neighborhoods of the finite resonances is O(delta R/beta)+o(1/beta), for fixed delta,R. On their complement, (G15) gives a normalized sum O_(delta,R)(sqrt(beta)). On the exceptional set use (G13), giving O(delta R)+o(1). Finally the tail is O(exp(-cR)). Send beta->0, then delta->0, then R->infinity. This proves G2 whenever G is not a rotation. The rotation case was removed by exact commutation at the outset.

This order of limits does NOT require a Diophantine bound or permit a rate uniform over irrational theta. The finite total occupation, rather than non-Gaussianity by itself, supplies the replacement mechanism.

## 6. Explicit echo formula and limiting-case falsifiers

For G_r=exp(r(a²-a*²)/2), r real, the special case (G3) has

    Tr(rho_beta F G_r F* G_r*)
      =(1-q)sech r sum_(ell>=0)q^ell
        P_ell(sech²r+tanh²r cos(4theta ell+i beta)). (G16)

Changing the convention F<->F* conjugates this formula. It agrees at theta=0 with 1, and at r=0 with 1 for EVERY theta and beta. At theta=pi, F=(-1)^N commutes with squeezing, and the answer is again exactly 1. These are direct hostile checks: irrationality and nonzero squeeze cannot be dropped, and convergence cannot be uniform as r approaches zero. Near rational theta a very long preasymptotic plateau is allowed.

At rational theta the rotation orbit in (G14) can repeatedly hit resonances; the equidistribution proof fails for a mathematical reason. Rational revival expansions remain governed by packet B, not by an irrational limit. No strong convergence of rational approximants is used.

## 7. What this does and does not establish

For distinct integers j,k, the centered Gaussian algebras conjugated by F^j and F^k have the mixed thermal pairings given by G2 after moving powers of F through the Gibbs state (they commute exactly). Nonrotation Gaussian generators are asymptotically orthogonal across distinct conjugates; common number rotations must be retained. This is PAIRWISE information, not freeness or amalgamated freeness. F and number rotations commute, immediately falsifying a naive free-product assertion.

The normalized positive states Tr(rho_beta .) thus have fixed limits on the self-adjoint linear span of the CENTERED Gaussian algebra, the one-Kerr sandwiches and the opposite-Kerr sandwiches above, and on its norm closure. Positivity and normalization on this operator system follow from the actual state limits. It is not shown closed under multiplication. A positive functional on this system is not a compatible trace on the full generated algebra.

The next exact obstruction is a word with unequal Kerr powers or three genuinely separated Kerr occurrences, e.g. F G_1 F G_2 F^(-2) G_3, with arbitrary outer sandwiches. Fixed total occupation no longer linearizes every quadratic phase; the remaining form contains another square. One must control its Gaussian coefficient arrays or find a counterexample. Even all centered one-mode words would still leave multimode mixing and noncentered slices. Failure at one of those stages could invalidate this trace but would not prove failure of ALL traces, let alone give a full-return router.

This packet makes no change to E/F's restricted exact/approximate control conclusions. The physical exact parent remains open. Closest source comparisons, actual finite checks and provenance are in the G ledger/receipts. No claim that Legendre Gaussian statistics, Weyl equidistribution or the Siegel disk is new; the candidate residual is their exact transport into these specified mixed Kerr thermal limits. No independent or formal validation, no priority clearance, no S6 attribution.
