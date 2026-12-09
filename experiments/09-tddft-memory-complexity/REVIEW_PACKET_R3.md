# Observable realization complexity of a strongly interacting fermion ring

**Revised standalone proof packet R3 — for adversarial review, not publication.**

The central result is a joint, fixed-accuracy observable realization-degree law, with no positivity requirement on the physical-frequency lower bound. All proofs below concern a finite ring and explicitly specify which constants are uniform. The semicircle line shape and the realization algebra are established ingredients; the claimed contribution is their microscopic uniform full-spectrum transfer and matching relative-error degree law. Priority remains subject to the literature-access limitations in Section 4.

## 1. Model, conventions and positive reciprocal candidate theorem
Question: what observable linear-response complexity is intrinsic when auxiliary reference design can relocate dynamical memory? In a half-filled periodic spinless nearest-neighbor fermion ring H=VU-K, hopping t=1, U=sum_i n_i n_(i+1), K=sum_i(c_i^dag c_(i+1)+h.c.), L=4j+2 and d=L-1, remove uniform density gauge and normalize by ring Laplacian G. Let chi(z) be zero-temperature retarded equilibrium density response in these normalized coordinates. The exact response is reciprocal and diagonal in Fourier channels, with common positive f-sum mass c=<K>/L. Indices are modulo L, B_i=c_i^dag c_(i+1)+c_(i+1)^dag c_i, and all states are in the N=L/2 sector. The complement F acts on occupation bitstrings by F|x>=|1-x>; it is not the unstaggered fermionic particle-hole transformation. Translation T and reflection act as occupation permutations in this odd-N sector. Use a real L-by-d matrix W with orthonormal columns spanning the orthogonal complement of the constant vector, with positive gauge-free Laplacian W^T G W; the density coordinates are W^T n followed by its inverse square root. Equivalently use the unitary Fourier transform with q=2pi m/L, 1<=m<=L-1, and the phase exp(iqi) as below. Residue matrices are real symmetric PSD in the real W coordinates, not merely Hermitian matrices in the Fourier representation. For q=2pi m/L nonzero, D_q=sum_i exp(iqi)n_i/sqrt(L G(q)), G(q)=4 sin²(q/2), and chi(z,q)=sum_n 2 Omega_n |<n|D_q|g>|²/(z²-Omega_n²), Omega_n=E_n-E_g>0. The probability measure on lambda=Omega_n² is obtained by dividing these residues by c. M_j are matrix coefficients of the large-x expansion chi=cI/x+M1/x²+M2/x³+..., with M0=cI. For x=z², admissible responses Hhat(x)=sum_l R_l/(x-lambda_l), lambda_l>0, R_l real symmetric PSD, arbitrary spatial mixing, with exact moment matrices M_j=sum R_l lambda_l^j for j=0,1,2 as prescribed by chi. Define n_min to be the minimum sum of residue ranks at distinct poles, i.e. observable McMillan degree in x, with sup_(Im z>=gamma) ||(Hhat(z²)-chi(z)) chi(z)^-1||_2 <= eps. gamma>0 fixed.

Candidate theorem: there exist positive constants a_gamma,b_gamma and eps_gamma such that for every FIXED eps in (0,eps_gamma), there exist SEPARATE finite V0(eps,gamma), L0(eps,gamma), and for every V>=V0 and physical L>=L0,
a_gamma d log(1/eps) <= n_min(V,L,eps) <= b_gamma d log(1/eps).
Here V0>0, and L is restricted to the specified physical subsequence; constants depend on gamma only. The lower does not require M1,M2 constraints (indeed Gram proof does not require approximant mass), and permits arbitrary channel mixing. The upper satisfies exact M0,M1,M2 and positivity. At gamma=1, eps=.05, joint asymptotic lower state density >=5/3 and explicit sufficient upper <=506d. Physical frequency degree n_z=2 n_x in this class. Not an optimal numerical coefficient, a simultaneous arbitrary eps(V,L)->0 law, an orbital lower bound, storage or algorithmic runtime bound, continuum DFT theorem, or universal bound on additional XC memory. The positive-class lower bound applies to feedback outputs only if they remain in that class. The broader architectural implication for arbitrary proper rational feedback follows instead from Section 5, with both degrees measured in physical z; no lower bound on correction memory alone is asserted.

## 2. Candidate proof
### Lemma A. Physical scale and uniform local classical expectations

In the fixed odd-N occupation basis the periodic seam sign is (-1)^(N-1)=+1. Every allowed hop therefore has matrix element +1 in K. The connected configuration graph at 0<N<L and the Perron–Frobenius theorem for the shifted stoquastic matrix give a unique strictly positive normalized ground vector g. Translation, inversion and complement commute with H in the half-filled sector and preserve positivity, so g is invariant. Here FUF=U+L-2N on the full occupation space and FKF=K in the spin occupation representation. The real occupation Hamiltonian and real density coordinates give real symmetric PSD Lehmann residues. In Fourier coordinates the response is diagonal by translation invariance, with equal q and -q scalar measures by reflection (or conjugation). The double commutator [n(-q),[H,n(q)]]=G(q)K for n(q)=sum_i exp(iqi)n_i, since U commutes with density and a hop contributes the squared phase difference. Dividing by L G(q) and taking the ground expectation gives the common f-sum c=<K>/L>0. On the upper half-plane each scalar Stieltjes response at x=z² is nonzero: if Re z is nonzero its imaginary part has strict sign opposite Im x; if Re z=0 the response is strictly negative. The positive pole realization in x has degree equal to the sum of distinct residue ranks, and each positive x pole splits into two distinct simple z poles with the same residue rank.

Let u=<U>/L. A classical alternating trial state gives E_g<=0 and hence u<=c/V. Half filling implies N00=N11=U on each configuration: counting occupied ends of bonds gives 2N=L+N11-N00. In particular each bond has equal-pair probability 2u by translation. Let P project onto configurations for which the two exterior bonds (i-1,i) and (i+1,i+2) of a central hop are alternating, Q=I-P. A nonzero central hop changes both exterior bonds into equal pairs, so P B_i P=0. The exact decomposition B_i=B_i Q+Q B_i P gives |<B_i>|<=2||Qg||, and the union bound gives <Q><=4u. Thus c<=4 sqrt(u), c<=16/V and u<=16/V².

For an R-site interval with R<L, let P_R project onto configurations alternating on that interval. Its bad probability p<=2(R-1)u. If a local even observable O has support inside the interval with at least one buffer site not acted on, the two alternating patterns cannot be connected by O; the conditional projected state has equal probabilities for the two patterns by complement symmetry. Therefore its expectation of O equals the classical equal Néel mixture. For p<1 the trace norm distance between the pure state g and its normalized projection is 2 sqrt(p), so the expectation error is <=2||O|| sqrt(p); for p=1 the same inequality follows from the trivial bound. Consequently the error is <=8 sqrt(2)||O|| sqrt(R-1)/V, uniformly in L. This argument applies to even fermionic local observables (or the equivalent local spin occupation operators).

Stationarity of [U,B_i] gives V<[U,[U,B_i]]>=<[K,[U,B_i]]>. Directly [U,[U,B_i]]=(n_(i-1)-n_(i+2))² B_i. The difference from B_i is B_i times the projector onto equal exterior occupations. It annihilates the above P on both sides: on an alternating four-site pattern with nonzero central hop the two exterior occupations are opposite, whereas when they are equal the central occupations coincide. Hence the difference is Q times that operator times Q, with norm <=1 and expectation magnitude <=4u. Multiplying by V costs at most 64/V. The right commutator is supported in at most six sites, has norm <=10 (five overlapping hopping terms, each commutator norm <=2), and has expectation 2 in either classical Néel state: [U,B_i] creates the one-hop defect and the only hop returning it to the original configuration is B_i. With a seventh buffer site, available on physical rings L=4j+2>=10, the mixture estimate bounds the right error by 80 sqrt(12)/V. In particular |Vc-2| <= (64+80 sqrt(12))/V <480/V. No small global many-body gap or global ground-state mixture approximation is assumed.

### Lemma B. Joint uniform resonance transform

Define the Hermitian current j_r=i(c_r^dag c_(r+1)-c_(r+1)^dag c_r) and J_q=L^(-1/2) sum_r exp(iqr)j_r. With 0<q<2pi, [H,D_q]=-exp(iq/2)J_q by the continuity equation. Thus |<n|J_q|g>|²=Omega_n² |<n|D_q|g>|². Conjugation of the real occupation basis gives equal q and -q current weights after summation over each eigenspace. The current susceptibility chi_J(z,q)=-i integral_0^infinity exp(izt)<g|[J_(-q)(t),J_q]|g> dt consequently obeys z² chi(z,q)=c+chi_J(z,q). Translation invariance rewrites its integrand as sum_r exp(iqr)<g|[j_0(t),j_r]|g>, eliminating small-q denominators.

Put U_I(t)=exp(iVUt)exp(-iHt), A(t)=-K_I(t)=-exp(iVUt)K exp(-iVUt). Each rotated hopping term is exp(iVt(n_(r-1)-n_(r+2)))c_r^dag c_(r+1)+h.c.; the rotated current has the analogous signed expression. Both have support <=4, norm <=1, even parity and period 2pi/V. The average K0 keeps precisely hops with equal exterior occupations and commutes with U. For every time the interaction norm in the time-dependent fermionic Lieb–Robinson estimate is bounded by a constant depending only on range and term norms, not on time derivatives. In particular Theorem 3.1(i), Eq. (3.9) of Nachtergaele–Sims–Young (arXiv:1705.08553, manuscript p.5) uses the integral of that norm; an exponential times summable polynomial distance kernel has uniformly bounded convolution constant and shell counts on cycles. Disjoint even local terms commute. Apply this bound to the rotated current as a fixed local operator for each evaluation time. It gives ||[j_0(t),j_r]||<=C min(1,exp(v|t|-a0 dist_L(r,0))) and sum_r ||[j_0(t),j_r]||<=C'(1+|t|), with constants uniform in V,L; the same bound holds for the averaged evolution. This is integrable against exp(-gamma0 t) for any gamma0>0.

Fix a compact K in Im w>=gamma0>0 and error tolerance eta. First choose a time cutoff T using the integrable bound, then a spatial cutoff R1 for the retained commutator sum, then an interval [-R,R] containing its supports and a sufficiently large buffer for the local evolution. Localizing the rotating evolution has arbitrarily small error by the same LR bound and a boundary Duhamel estimate (distance from the retained operator support to the omitted interactions tends to infinity). These choices precede V,L. In that fixed interval ||A(t)||,||A0||<=C R, and the zero-mean primitive P(t)=integral_0^t(A(s)-A0)ds has norm <=C R/V by periodicity. Integration by parts in U_I(t)-exp(-iA0 t)=-i integral_0^t exp(-iA0(t-s)) P'(s) U_I(s)ds bounds the difference by ||P(t)||+integral_0^t 2CR||P(s)||ds=O(R(1+TR)/V) for 0<=t<=T. The conjugated rotated current remains unit norm. Reserve at least one extra site outside this interval when using Lemma A to compare the averaged localized commutator with the classical mixture, giving O(sqrt(R)/V) for each retained term. Undo truncations in the mixture by the same uniform LR estimates. Fourier phases and exp(iVt) are unit modulus. This proves that the difference between the exact and classical averaged current transforms at V+w tends to zero jointly and uniformly in all q,w in K, with separate V,L thresholds.

For either classical state A or B, U|A>=K0|A>=0 and j_r|A> lies in U=1. The averaged susceptibility on A (with the mixture understood if translation is needed) is the sum of the positive-frequency resolvent <A|J_(-q)(w+K0)^(-1)J_q|A> and the negative of <A|J_q(2V+w-K0)^(-1)J_(-q)|A>. To bound these and compute the first, write I(r,m) for the configuration reversing the 2m-site interval starting at r relative to A. The odd-N seam sign is +1 as in Lemma A. On the alternating reference the current hop amplitude is i times an alternating sign; choose the origin of A so it is i(-1)^r. Define v_m(q)=L^(-1/2) sum_r i(-1)^r exp(iq(r+m-1)) |I(r,m)>. For bounded m and sufficiently large L the configurations are distinct and the vectors orthonormal, with v_1=J_q|A>. U-preserving hops expand the interval at the left or right by two sites, or contract it at either end when m>=2. The candidate bonds are r-2 and r+2m for expansion, r and r+2m-2 for contraction. At m=1 the contraction would enter U=0 and is forbidden. Each move preserves start parity and shifts the center by one. Reindexing the sums yields -K0 v_1=-2 cos(q) v_2 and -K0 v_m=-2 cos(q)(v_(m-1)+v_(m+1)) away from the wrap boundary. For a k-step return path choose L>4(k+2), so no wrap/complement collision can enter the calculation. The return moments are exactly zero for odd k and Catalan_(k/2)(2 cos q)^k for even k. Complement gives the same moments on B.

For the full half-filled U=1 sector, N11=N00=1, so every configuration has two domain walls including wrapped configurations. A conserving nonzero hop must be adjacent to one of these walls: a hop in a completely alternating neighborhood creates two equal bonds. There are at most four such hopping bonds. The symmetric graph matrix has maximum absolute row sum <=4, hence ||K0|_(U=1)||<=4. The negative-frequency resolvent above is therefore O(1/V) uniformly on K. The semicircle of variance h²=4 cos²q has the same moments and support [-2h,2h] within [-4,4], including the point mass at h=0. Uniform polynomial approximation of (w-lambda)^(-1) on [-4,4] for w in K follows from compactness of this continuous family in the uniform norm and a finite polynomial approximation net. Its degree is fixed before L. The moment identity then proves uniform convergence of the positive-frequency resolvent to g_q(w), with g_q^(-1)=w-4 cos²q g_q. The two backgrounds have the same result. This is a rigorous transfer of the known leading Ising-limit line shape, not a claim of discovering it.

The Ward identity and c=O(1/V) imply V² chi(V+w,q)->g_q(w). Exactly, for y=(lambda-V²)/(2V), the normalized oscillator-strength probability has transform G_V,L,q(w)=(2V/c)chi(sqrt(V²+2Vw),q). The upper-half-plane square root differs from V+w by O_K(1/V), and 2/(Vc)->1, so the detuning transform converges uniformly on K as well. Tightness follows from -A Im G(iA)=E[A²/(A²+y²)]: limsup_joint sup_q Pr(|y|>=A)<=8/A² because the limiting semicircle second moment is <=4. Let A tend to infinity after the joint limit. For uniform weak convergence, if a sequence of errors in the bounded-Lipschitz metric stayed positive, choose a subsequence h=2|cos q|->h_* in [0,2] and a weakly convergent subsequence of the tight microscopic measures. Its Stieltjes transform is g_(h_*), hence its law equals that semicircle by uniqueness. The target semicircles converge weakly by scaling, contradicting the assumed error. No global gap is used.

### Lemma C. Uniform second moment without spectral-gap assumption

Put s=1/V and Z=U+sA with A=-K. Fourier project each local Hermitian term F0 under the U rotation onto energy changes (F0)_m with [U,(F0)_m]=m(F0)_m; denote the zero projection P(F0) and I(F0)=sum_(m!=0)(F0)_m/m. Then I is anti-Hermitian and [I(F0),U]=-(F0-P(F0)). The projections extend support by at most one site on each side, since the commuting bonds of U outside the original interval and its two boundaries cancel, and have bounded local norm for fixed support. Decompose into translated anchored local terms, preserving particle number; symmetrize each anchored term under occupation complement when needed (this preserves local support and commutes with the U projection on number-preserving operators because FUF=U+L-2N). The same symmetry and translation preservation hold in the equivalent spin occupation chain used for coefficient computation.

For S=sS1+s²S2+s³S3, choose F1=A, F2=[S1,A]+[S1,[S1,U]]/2, F3=[S2,A]+([S1,[S2,U]]+[S2,[S1,U]]+[S1,[S1,A]])/2+[S1,[S1,[S1,U]]]/6. Set S_j=I(F_j), D_j=P(F_j), applied termwise to their local decomposition. Expanding e^S Z e^-S through cubic cancels the nonzero-U-change pieces at each order, leaving U+sD1+s²D2+s³D3+R. The supports of S_j,D_j are bounded by 4,10,16: in estimating nested commutators use [S_j,U]=-(F_j-D_j) and that overlapping intervals of lengths a,b have union length <=a+b-1. All individual D_j terms commute with U, preserve number, and can be chosen complement-even. Their anchored norm sums are finite uniformly in L.

To justify the exact rather than formal expansion, write Z=sum_x z_x with support 2 and bounded norm, and S as an anchored sum with maximum support 16 and sum of norms at each anchor <=C|s|. Each nonzero elementary n-fold commutator enlarges the nominal interval by at most 15 per step; if it wraps, retain the nominal length. The number of possible overlapping anchors, counted with multiplicity absorbed in C, is <=C'(k+2) at step k, even on a wrapped ring (at most L anchors when nominal length exceeds L). The factor 2 per commutator and division by n! therefore bound the anchored sums by C(C''|s|)^n (2)_n/n!. Weighting by sqrt(1+nominal length)<=sqrt(3+15n) leaves a convergent geometric series for sufficiently small |s| independently of L. All n>=4 terms contribute O(s^4) to this weighted anchored norm. The finitely many n<=3 terms of total degree >=4 do likewise. Thus sum_nu ||R_(x,nu)|| sqrt(1+ell_(x,nu))<=C|s|^4 uniformly. For each finite L the convergent BCH series equals the exact conjugation; no bound on the smallness of the extensive S is required.

Let psi=e^S g, u'=<psi|U|psi>/L and phi=(|A>+|B>)/sqrt(2). Since psi is the transformed ground state, its energy under the conjugated operator is no larger than phi's. For each anchored D term of support sites 1,...,r, use both buffer sites 0,r+1, possible on all sufficiently large rings. For a configuration alternating on this buffered interval, a nonzero matrix element leaves the exterior fixed and preserves the particle number on the support. The local bond identity n_0+n_(r+1)+2 sum_(i=1)^r n_i=(r+1)+N11_loc-N00_loc fixes N11_loc-N00_loc. Commutation with U fixes N11_loc at zero, hence N00_loc is zero too. The new configuration is strictly alternating with the same endpoint and equals the initial one. On the good projection P the term acts as a scalar d_j: the two pattern values agree by complement symmetry. Hermiticity implies D-d_j I=Q(D-d_j I)Q. Translation and the equal-pair union bound now give an O(u') per-site expectation error, not O(sqrt(u')). This bounds the combined D-term energy difference by C s L u'.

For a residual anchored term with nominal length ell<L, reserve one buffer site. The local mixture/projection argument of Lemma A with psi in place of g yields expectation difference from phi bounded by 2||R_term|| sqrt(2 ell u'). For nominal length ell>=L, use Pfull=|A><A|+|B><B|. Translation invariance of psi gives Pfull psi proportional to phi (T exchanges A,B with sign +1). Since U>=I-Pfull in the half-filled sector, the pure-state projection estimate bounds the expectation error by 2||R_term|| sqrt(L u')<=2||R_term|| sqrt(ell u'); this also covers a vanishing projection by the trivial bound. Summing weighted anchored norms gives O(L s^4 sqrt(u')). Since <phi|U|phi>=0, the variational inequality is (1-Cs)u'<=C's^4 sqrt(u'), hence u'=O(s^8) uniformly. The same local conjugation expansion for any fixed even observable, followed by the local mixture estimate for psi, proves that its expectation through cubic in g is the expansion of its conjugation in phi, with a uniform O(s^4) error. For coefficients of the observable itself that depend polynomially on s, expand by total degree; this also proves the corresponding lower-order expansions.

For the moment calculation let E be the eigenvalue of Z on g. In the normalized Fourier convention a0=c/s, a1=M1/V, a2=M2/V³. The current identity gives
a1=sum_r exp(iqr)<[j_0,[Z,j_r]]>,
a2=sum_r exp(iqr)<[[j_0,Z],[Z,[Z,j_r]]]>.
Indeed inserting the ground eigenvalue on the left and right in these commutators and using q/-q equality yields respectively 2<J_(-q)(Z-E)J_q> and 2<J_(-q)(Z-E)^3 J_q>. The first commutator is supported in bounded intervals and vanishes outside |r|<=4; for the second, [Z,j_0] and [Z,[Z,j_r]] have supports [-1,2] and [r-2,r+3], so disjoint intervals commute and |r|<=4 suffices. The resulting bare interval has length <=9. Dressing through quadratic adds at most 9 sites using S2 (or at most 6 via two S1 terms), so length <=18. Dressing B_0 through cubic has length <=17. All coefficients thus depend only on fixed local intervals, the classical mixture there, and the same translation-invariant local normal-form algebra. On any sufficiently large physical odd-N ring these are identical to those on an auxiliary L=64 periodic spin occupation ring with positive seam; no physical even-N fermion seam or extrapolation is used. The finite auxiliary translation-zero cat is isolated at s=0, and its analytic perturbation coefficients agree with the local expansion just derived because both compute the exact small-s expectation at that fixed auxiliary size. The variational and local-support argument applies to the auxiliary spin ring too (with T the ordinary permutation and no fermionic seam). At finite L64 there is no need for a uniform perturbation radius.

Appendix A evaluates the coefficients exactly using integer arithmetic:
a0=2-4s²+O(s³);
a1=2-(8 cos q+12 cos 2q)s²+O(s³);
a2=2+(20-16 cos q-8 cos 2q)s²+O(s³).
The remainders are uniform in physical L,q by the bounded support and finite Fourier sums. Hence E[y²]=(a2-2a1+a0)/(4s² a0)=4 cos²q+O(s). This covers q=pi as well. The joint weak convergence from Lemma B and convergence of second moments imply joint uniform W2 convergence by the subsequence argument used in B, now invoking the characterization of W2 by weak and second-moment convergence. In particular E[y² 1_(|y|>5)]=o(1) uniformly: every limit is supported in [-4,4], and W2 convergence gives uniform integrability of squared detuning. For V>11, lambda<V²/16 implies |y|>15V/32>5, so p_low<= (32/15)² V^(-2) E[y² 1_(|y|>5)]=o(V^-2). No claim about the number of low excitations is needed.

### Lemma D. Approximation lower bound with arbitrary spatial mixing
Fix a=gamma+1 and k>=2; choose w_i=-1+2(i-1)/(k-1)+ia for i=1,...,k. At these fixed sample points use physical z_i=sqrt(V²+2Vw_i). Let scaled response G_i=(2V/c)chi(z_i). Block matrix K_ij=(G_i-G_j^*)/(bar w_j-w_i) of positive rational approximation is Gram of stacked residue square roots divided by (w_i-y_l), hence rank <=n_x. Relative error implies each perturbation block <=eps/a², total norm <=k eps/a². By Lemma B true block tends uniformly in q to scalar blocks with entries g_i conj(g_j)/(1-h²g_i conj(g_j)), h=2|cos q|. On h in [1,2], let t_i=h g_i; |t_i|<1, |g_i|>=m=1/(sqrt(1+a²)+4/a) and |t_i-t_j|>=b|w_i-w_j| with b=1/(m^-2+4), by the semicircle identity. Geometric expansion bounds K below by Vandermonde Gram times diag(g). Lagrange coefficient norms and equispaced nodes imply ||V_k^-1||<=sqrt(k)(2e/b)^(k-1); indeed product of spacings >=(2b/(k-1))^(k-1)(i-1)!(k-i)! >=(b/e)^(k-1). Thus lambda_min>=m²/[k(2e/b)^(2(k-1))]. For eps strictly below a²m²/[k²(2e/b)^(2(k-1))], all k eigenvalues on this momentum region survive the full block perturbation. Its asymptotic fraction is 2/3, giving n_x/d>= (2/3-o(1))k. Choose k of order log(1/eps), fixed before V,L, to get lower. Two-sample special case w=±1.5+1.1i gives >=5/3 at 5%: second eigenvalue on h∈[1,2] >.09067, perturbation <.06576, first eigenvalue all channels >=1/7.46. The exact interval formula and executable rational certificate are given in Appendix B. No channelwise assumption on approximant.

### Lemma E. Positive exact-moment upper
Take V>11 so low lambda<V²/16 implies y<-15V/32<-5. Split each physical probability into low lambda<V²/16, central detuning bins partitioning [-5,5] with width<=gamma/10, and two signed high tails. Choose disjoint bins with a deterministic endpoint convention. Equal exact measures at q and -q are compressed by identical quadrature rules, so inverse Fourier transformation in the real gauge-free basis produces real symmetric PSD residue matrices at each pole (combine coincident poles). Compress low and each tail by <=2 positive Gaussian nodes, central bins by k>=2 Gaussian nodes, retaining original atoms if fewer. All nodes in corresponding convex hull, exact moments 0,1,2 of y and hence lambda. B=ceil(100/gamma), k=max(2,ceil(log2(20/eps)/2)), total degree <=(Bk+6)d. In near region |Re z|>=V/5 the detuning argument w=(z²-V²)/(2V) has |Im w|>=delta=gamma/5. Expand each central resolvent about its bin mean m_b through degree 2k-1. Equal moments cancel. For bin width H, r=|w-m_b|>=delta and t=H/delta<=1/2, the remainder magnitude is <=(H/r)^(2k)/|w-y|. For the original measure use |w-y|<=r+H to bound its integral by (H/r)^(2k)(r+H)|Im G_b|/|Im w|<=t^(2k)(1+t)|Im G_b|. For the compressed measure the same bound holds with its imaginary part; an equal-mass coupling of the two bin measures gives |w-y|/|w-yhat|<=1+t and hence |Im Ghat_b|<=(1+t)^2|Im G_b|. Summing errors over bins, all original imaginary parts have the same sign, and |G|>=|Im G|. The central relative error is <=t^(2k)(1+t)[1+(1+t)^2]<=5*2^-2k<=eps/4. Signed tail differences relative to G are o(1): tail mass and abs first moment vanish by B,C, and the following Schur bound controls relative error for all w. For the finite spectral probability, let T be multiplication by y on its L² space and e the unit constant vector. In the splitting along e and its orthogonal complement write T=[[m,b*],[b,T_perp]], where m=E[y] and ||b||²=Var(y). Schur complementation of w-T yields 1/G(w)=w-m-b*(w-T_perp)^(-1)b. Since E[y²]<=5 eventually, this gives |1/G|<=|w|+sqrt(5)+5/delta on either half-plane |Im w|>=delta. More explicitly bound w(Ghat-G) by the combined tail absolute first moments/delta, and Ghat-G by combined tail mass/delta. No frequency truncation.

Far region |Re z|<V/5, R=|z|: put z=u+iv and x=z². For lambda>=V²/16, lambda-Re x=lambda-u²+v² >=(V²+R²)/50, because u²<V²/25 and 1/16-1/50-(51/50)/25>0. Each high term has negative real part. On the central interval lambda=V²+O(V), also |x-lambda|<=C(V²+R²); central mass tends to 1, hence -Re g_high>=C0/(V²+R²), where g denotes the physical x transform of the probability (mass 1). High coupling mean displacement <=4 sqrt(5)V by bounded y second moment, so high compression difference <=10000 sqrt(5)V/(V²+R²)^2. Low transform original and compressed is o(1)/(V²+R²) because V²p_low=o(1) for R<=V using distance>=gamma², and distance>=15R²/16 for R>V. No large cancellation of high baseline, and relative far error o(1). Exact spectral positivity and M0,M1,M2. Together with Lemma D, the asserted theorem holds on joint rectangles beyond eps-dependent thresholds. This core deliberately has no uniform interacting-gap theorem, spectral flow or high-order spectral-moment interpolation.


## 3. Failure modes and limits

Weak convergence and conservation of M0 and M1 alone do not control broadband relative error. For a centered semicircle Y of variance h², take base lambda=V²+2VY. Replace fraction p=alpha/V² by an oscillator at fixed ell>0, shifting all remaining lambda by b=p(V²-ell)/(1-p). Total mass and mean lambda remain exact; weak detuning limit is unchanged. But at z=i gamma, V² times the normalized base response tends to -1, while the altered response tends to -1-alpha/(gamma²+ell). Relative error tends to alpha/(gamma²+ell), and the altered second detuning moment tends to h²+alpha/4. This abstract positive spectral counterexample is not a spectrum of the physical chain. It demonstrates why weak convergence alone is insufficient for the stated upper proof, not necessity of W2 for every possible method.

Do not extrapolate to fixed tiny rings: coherent and mixed Néel-state responses can differ substantially there, and the six-site second detuning moment need not remain bounded. The theorem is joint V,L convergence at fixed epsilon and gamma. The proof does not establish quantitative onset thresholds, arbitrary simultaneous epsilon decay, computational runtime, a bound on number of physical reference orbitals, or a bound on additional correction memory independent of reference.

## 4. Prior-art boundaries and unresolved checks

- N. Ishimura and H. Shiba, Prog. Theor. Phys. 63 (1980), 743–758, DOI 10.1143/PTP.63.743, Eqs. (14),(21): leading Ising-limit longitudinal spectral line shape and domain-wall boundary Green function. This is prior art, not the claimed discovery.
- I. Pérez Castillo, arXiv:2005.10729v1 (2020), https://pdfs.assets.alphaxiv.org/2005.10729v1.pdf, rendered pp. 2–3, Eqs. (7)–(15): exact infinite-chain two-spinon contribution, continuum bounds and comparison to integrated intensity and first-frequency sum rules. This does not explicitly establish joint finite-volume full-spectrum second-detuning-moment convergence (which requires first, third and fifth frequency moments with cancellations).
- D. Abanin et al., arXiv:1509.05386, and D. Else, P. Fendley, J. Kemp, C. Nayak, arXiv:1704.08703, Appendix A: prethermal block diagonalization, including commuting integer-spectrum terms. S. Bravyi, D. DiVincenzo, D. Loss, arXiv:1105.0675, section 4.4: local Schrieffer–Wolff expansions. These mathematical ingredients are prior art.
- A. Mayo and A. Antoulas, DOI 10.1016/j.laa.2007.03.008: Loewner realization framework; Gaussian quadrature and positive Stieltjes approximation are classical.
- B. Beckermann, A. Bisch, R. Luce, arXiv:2106.05098: scalar relative Markov-function rational approximation, including matrix function evaluation. Scalar approximation degree cannot simply be summed over channels since a rank-one matrix residue can affect every diagonal entry. The matrix Gram rank argument is required.
- L. Baratchart and M. Olivi, Constructive Approximation 14 (1998), 273–300, DOI 10.1007/s003659900075: fixed McMillan degree matrix H2 approximation; compared only at accessible statement/partial-report level. Integrated Frobenius H2 error differs from the uniform relative operator error here. L. Baratchart, On the H2 Rational Approximation of Markov Matrix-Valued Functions, MTNS Kyoto 2006, pp. 180–182, has not been retrieved in full. Precise comparison remains open.

The intended residual contribution is the uniform physical full-spectrum transfer and its application to the matching multichannel degree law, not the semicircle, local normal forms, Gaussian quadrature or Loewner matrices individually. Originality remains unqualified. The Baratchart–Olivi author preprint INRIA RR-2970 (1996), introduction Eq. (1), was inspected in extracted text; it specifies integrated Frobenius L² approximation of fixed degree. The full published text and the 2006 MTNS paper were not visually audited. Bibliographic existence of the latter is confirmed by INRIA institutional bibliographies, but its precise results remain an open comparison. Ball–Ran was examined at statement/abstract level, not a full proof audit. No priority clearance is inferred from absence of retrieved results.

## Appendix A. Exact auxiliary coefficient certificate

The half-filled spin occupation basis is represented by bitstrings. In the translation-zero sector at s=0 the symmetric cat is isolated in that finite sector. Use ordinary analytic perturbation at fixed auxiliary size, not a uniform radius. Take both cat amplitudes equal to 6, norm squared 72. E1=E3=0,E2=-L. Let g1=U^-1 K g0 on U>0; g2=U^-1(K g1-L g0) on U>0 minus (L/2)g0; g3=U^-1(K g2-L g1) on U>0. The coefficient recursion and normalization can be checked directly. Stationarity gives real-space current coefficients 2<J_0 g,(Z-E)^(2j-1)J_r g>/72 through degree two; r outside [-4,4] vanishes by the local commutator identity. The degree-two arrays at r=0,+/-1,+/-2 are (0,-4,-6) and (20,-8,-4). The unnormalized kinetic coefficient array through degree three is normalized by 72. Support transfer is by bounded connected intervals as proved in Lemma C: dressed kinetic observable through cubic has length <=17 and current moments through quadratic <=18 (bare current commutator length <=9). The real antisymmetric operator implemented by current(...,sign=True) is -i j_r in the Hermitian convention of Lemma B. The same factor on both vectors in the real inner product gives the Hermitian-current expectation with positive sign. An auxiliary L=64 ring therefore suffices to compute the local coefficients exactly. This is not finite-size extrapolation.

Reproducible integer certificate (Python 3, no dependencies):

```python
from collections import defaultdict

def sparse_certificate(L):
    mask=(1<<L)-1;A=sum(1<<i for i in range(0,L,2));B=mask^A
    def energy(x):return (x&(((x<<1)&mask)|(x>>(L-1)))).bit_count()
    def hops(v):
        out=defaultdict(int)
        for x,c in v.items():
            diff=x^((x>>1)|((x&1)<<(L-1)))
            while diff:
                bit=diff&-diff;diff-=bit
                other=((bit<<1)&mask)|(bit>>(L-1))
                out[x^bit^other]+=c
        return {x:c for x,c in out.items() if c}
    def add(*terms):
        out=defaultdict(int)
        for scale,v in terms:
            for x,c in v.items():out[x]+=scale*c
        return {x:c for x,c in out.items() if c}
    def U(v):return {x:energy(x)*c for x,c in v.items() if energy(x)}
    def divU(v):
        out={}
        for x,c in v.items():
            d=energy(x)
            if d:
                assert c%d==0
                out[x]=c//d
            else:assert c==0
        return out
    def dot(a,b):return sum(c*b.get(x,0) for x,c in a.items())
    def current(v,i,sign=True):
        j=(i+1)%L;out={}
        for x,c in v.items():
            t=((x>>j)&1)-((x>>i)&1)
            if t:out[x^(1<<i)^(1<<j)]=c*(t if sign else 1)
        return out
    g0={A:6,B:6};g1=divU(hops(g0))
    g2=add((1,divU(add((1,hops(g1)),(-L,g0)))),(-L//2,g0))
    g3=divU(add((1,hops(g2)),(-L,g1)))
    g=[g0,g1,g2,g3];den=72
    for k in range(4):
        assert sum(dot(g[i],g[k-i]) for i in range(k+1))==(den if k==0 else 0)
        terms=[(1,U(g[k]))]
        if k>=1:terms.append((-1,hops(g[k-1])))
        if k>=2:terms.append((L,g[k-2]))
        assert not add(*terms)
    cnum=[sum(dot(g[i],current(g[k-i],0,False)) for i in range(k+1)) for k in range(4)]
    assert all(x%den==0 for x in cnum)
    c=[x//den for x in cnum]
    assert c==[0,2,0,-4],c
    left=[current(x,0) for x in g[:3]]
    ans=[]
    for r in range(-4,5):
        v=[current(x,r%L) for x in g[:3]];coeff=[]
        for power in range(1,4):
            v=[U(v[0]),add((1,U(v[1])),(-1,hops(v[0]))),add((1,U(v[2])),(-1,hops(v[1])),(L,v[0]))]
            if power in (1,3):
                num=[2*sum(dot(left[i],v[k-i]) for i in range(k+1)) for k in range(3)]
                assert all(x%den==0 for x in num)
                coeff.append([x//den for x in num])
        expected1=[2 if r==0 else 0,0,{-2:-6,-1:-4,1:-4,2:-6}.get(r,0)]
        expected2=[2 if r==0 else 0,0,{-2:-4,-1:-8,0:20,1:-8,2:-4}.get(r,0)]
        assert coeff==[expected1,expected2],(r,coeff)
        ans.append((r,coeff))
    print('sparse L',L,'support sizes',[len(x) for x in g],'c',c,'current coefficients',ans,flush=True)

if __name__=='__main__':
    sparse_certificate(64)

```

## Appendix B. Numerical special-case lower bound

For gamma=1 choose w_±=±x+ia, x=3/2,a=11/10. At h in [1,2] put A=x²-a²-4h², B=2xa, R=sqrt(A²+B²), p=sqrt((R+A)/2), q0=sqrt((R-A)/2), D=(x+p)²+(a+q0)². The smaller eigenvalue of the two-sample Gram block is 2(a+q0)/(aD)-2/(sqrt(D)sqrt(x²+a²)). Direct rational interval arithmetic on 200 subintervals of width 1/200 of [1,2], using integer-square-root enclosing endpoints at precision 10^-30, bounds it below by 0.09. Error budget .05[1/a²+1/(a sqrt(x²+a²))]<0.066. Jensen gives the larger eigenvalue >=1/7.46 for h∈[0,2]. The interval check is a finite arithmetic certificate for the limiting Gram matrix, not for the microscopic resonance convergence. This special coefficient is optional; the logarithmic order theorem does not depend on it. To reproduce the interval estimate, note that A<0, sqrt(A²+B²)+A increases with A, and sqrt(A²+B²)-A decreases with A. Bound each monotone expression at its appropriate endpoint, then enclose the square roots by integer arithmetic. Lower-bound the positive term using the lower q0 and upper D, and upper-bound the subtracted term using the lower D. The following standalone script checks all 200 subintervals; displayed decimals are only for reporting.

```python
from fractions import Fraction as F
from math import isqrt
SCALE=10**30
def lo(x):
    assert x>=0
    return F(isqrt(x.numerator*SCALE**2//x.denominator),SCALE)
def hi(x):
    return lo(x)+F(1,SCALE)
x,a=F(3,2),F(11,10)
B,S=2*x*a,x*x+a*a
bounds=[]
for i in range(200):
    hl,hu=1+F(i,200),1+F(i+1,200)
    Al,Au=x*x-a*a-4*hu*hu,x*x-a*a-4*hl*hl
    Rl,Ru=lo(Au*Au+B*B),hi(Al*Al+B*B)
    pl=lo((lo(Al*Al+B*B)+Al)/2)
    pu=hi((hi(Au*Au+B*B)+Au)/2)
    ql,qu=lo((Rl-Au)/2),hi((Ru-Al)/2)
    Dl,Du=(x+pl)**2+(a+ql)**2,(x+pu)**2+(a+qu)**2
    bounds.append(2*(a+ql)/(a*Du)-2/(lo(Dl)*lo(S)))
err=F(1,20)*(1/a**2+1/(a*lo(S)))
assert min(bounds)>F(9067,100000)
assert err<F(6576,100000)
assert min(bounds)>err
print(float(min(bounds)),float(err),float(min(bounds)-err))
```



## 5. Broader candidate theorem: arbitrary rational output in physical frequency

The preceding positive reciprocal theorem and its special numerical coefficient concern the realization degree in x=z². A stronger candidate concerns the minimum McMillan degree r_z of arbitrary complex matrix rational approximants Q(z), with the same global right-relative operator error on Im z>=gamma. The approximant need not be reciprocal, passive, real, even, or moment-matched. For each sufficiently small fixed epsilon and fixed gamma>0, there exist separate V0(epsilon,gamma), L0(epsilon,gamma) and constants a_gamma,b_gamma>0 independent of epsilon,V,L such that on the rectangle V>=V0,L>=L0,
a_gamma (L-1) log(1/epsilon) <= min r_z <= b_gamma (L-1) log(1/epsilon).
The lower bound requires only the microscopic resonance convergence in Lemma B. The upper bound uses Lemmas C and E and actually satisfies positivity, reciprocity and exact three moments. The older 5% numerical coefficient is NOT claimed for this larger arbitrary-rational class. The theorem is about observable degree, not orbital count, memory bytes, runtime, or nonrational models.

### 5.1 Rank factorization

At fixed V,L, the relative bound forces Q(it)=O(t^-2) as t tends to positive infinity because the exact response has that decay. Thus Q is strictly proper rational. Moreover ||Q(z)||<=(1+eps)||chi(z)|| on the domain, so Q has no nonremovable poles there. A minimal realization Q(z)=C(zI-A)^-1B has r_z states; all nonremovable poles lie outside the sampled domain. For any disjoint sets of left and right samples z_i,zeta_j in Im z>=gamma, form the full-block divided-difference matrix
L_ij=[Q(z_i)-Q(zeta_j)]/(z_i-zeta_j).
By the resolvent identity,
L_ij=-C(z_i I-A)^-1(zeta_j I-A)^-1 B.
The stacked left and right factors have inner dimension r_z. Consequently rank L<=r_z without Hermiticity or positivity. Constant feedthrough, if present, cancels. This is classical Loewner realization algebra.

### 5.2 Uniform Cauchy-block singular-value estimate

Let a=gamma+1, k>=2 fixed, alpha_i=a+(i-1)/(k-1), beta_j=a+2+(j-1)/(k-1), i,j=1,...,k. The two sets are disjoint with separation at least 1. For h=2|cos q| in [1,2], define
f_h(t)=2/(t+sqrt(t²+4h²)).
The semicircle transform has g_h(it)=-i f_h(t) and inverse equation w=1/g_h+h²g_h. Put f_i=f_h(alpha_i), t_j=f_h(beta_j), u_j=1/(h²t_j). The limiting same-sign divided differences are
L_h,ij=[g_h(i alpha_i)-g_h(i beta_j)]/[i(alpha_i-beta_j)]
=(f_i-t_j)/(beta_j-alpha_i)
=f_i t_j/(1+h² f_i t_j)
=f_i/[h²(f_i+u_j)].
Set
m=2/(a+1+sqrt((a+1)²+16)),
b=m/sqrt((a+1)²+16),
m0=m+(a+2)/4,
D=max(1,1/a+(a+3+sqrt((a+3)²+16))/2),
Q0=32 e² D²/b.
Here e is the base of natural logarithms, not epsilon.
Uniformly in h∈[1,2], m<=f_i<=1/a, m0<=f_i+u_j<=D, |f_h'(alpha)|>=b on the left interval, and u'(beta)>=1/8 on the right interval. These bounds follow from f'=-f/sqrt(alpha²+4h²) and u=(beta+sqrt(beta²+4h²))/(2h²). Thus pairwise spacings in f and u are at least b|i-l|/(k-1) and |j-l|/[8(k-1)] respectively. Write C_ij=1/(f_i+u_j), so L_h=diag(f_i/h²)C. The Cauchy inverse formula gives
|(C^-1)_ji|=prod_l(f_i+u_l) prod_l(f_l+u_j) /
[(f_i+u_j) prod_(l!=i)|f_i-f_l| prod_(l!=j)|u_j-u_l|].
The spacing products are at least (b/(2e))^(k-1) and (1/(16e))^(k-1): use (k-1)! >= ((k-1)/e)^(k-1) and binomial coefficients <=2^(k-1). Therefore ||C^-1||_2<=k D² Q0^(k-1)/m0, and
sigma_min(L_h)>=B_k=m m0/[4k D² Q0^(k-1)].
The constant is deliberately conservative and does not assert optimal rational approximation asymptotics.

### 5.3 Two physical resonances and arbitrary spatial mixing

Use both left sets z_i^±=±V+i alpha_i and both right sets zeta_j^±=±V+i beta_j. All samples are in the physical approximation domain. Apply the block construction to the scaled target V² chi and scaled Q. By Lemma B, V² chi(V+i alpha,q)->g_h(i alpha). The target (not the approximant) has real reciprocal oscillator residues, so V² chi(-V+i alpha,q) is the conjugate of its positive-resonance value and tends to -g_h(i alpha). Cross-resonance divided differences tend to zero because denominators have modulus at least 2V and numerators remain bounded. After a unitary Fourier transform and reordering, the target's limiting per-channel matrix is diag(L_h,-L_h). The convergence is uniform in momentum and hence in operator norm on the full spatial block matrix for fixed k. Every such block for h∈[1,2] has 2k singular values >=B_k. The asymptotic fraction of these momenta is 2/3.

The relative error controls each same-sign divided-difference perturbation by (2 epsilon/a)+epsilon o(1) because the target scaled norms tend to at most 1/a, and denominators have modulus at least one. Cross-sign perturbations are O(epsilon/V). Block row and column norm sums bound the entire perturbation by 2k epsilon/a+epsilon o(1) for fixed k; a safe eventual bound is 4k epsilon/a. This estimate is dimension independent and does not diagonalize the approximant. For fixed k and strict epsilon<a B_k/(8k), sufficiently large V,L retain all 2k singular values per active channel, by singular-value perturbation and the microscopic limit. The approximant's rank is at least that count. Therefore joint liminf r_z/(L-1)>=4k/3. For c0=a m m0/(32D²), the survival threshold a B_k/(8k) is >=c0(4Q0)^(-(k-1)) using k²<=4^(k-1) for k>=2. For sufficiently small eps choose k=1+floor(log(c0/(2 eps))/log(4Q0))>=2, fixed before taking V,L large. This satisfies strict survival and proves the stated logarithmic lower order. No quantitative microscopic rate or simultaneous arbitrary epsilon(V,L) is inferred.

For arbitrary rational functions in x=z², Q_x(-t²)=O(t^-2) forces strict properness in x. The same single block argument uses w=i alpha_i,i beta_j and z=sqrt(V²+2Vw). For alpha>=a=gamma+1 the condition Im z>gamma is equivalent to V²(alpha²-gamma²)>gamma^4, so V>gamma²/sqrt(2gamma+1) suffices. This gives the logarithmic lower in x without requiring positive residues. For the physical-frequency upper use the positive exact-moment compression in Lemma E. Every positive squared-frequency pole of residue rank r contributes 2r to physical-z McMillan degree, since its two simple poles ±sqrt(lambda) each have residue rank r. Thus r_z<=2(B k_upper+6)(L-1), with B and k_upper from Lemma E. This proves the candidate matching order for the broader class, conditional on the microscopic lemmas. It neither proves an optimal factor of two nor extends the fixed-accuracy numerical coefficient of Appendix B to arbitrary rational approximants.

Architectural corollary: let R(z) be a strictly proper reference and F(z) a proper rational feedback, with finite McMillan degrees r_R,r_F in the same physical z coordinate. For the well-posed interconnection y=R(u+Fy), a joint realization is obtained by stacking the two state vectors, with no algebraic loop from feedthrough because R is strictly proper. Its observable degree is at most r_R+r_F. If its output meets the prescribed relative-error criterion, Section 5 implies r_R+r_F>=a_gamma d log(1/eps). Arbitrary feedback need not preserve the positive reciprocal class, which is why this corollary uses the general rational theorem. The result does not constrain correction memory independently of the reference degree.

## 6. Additional classical model-reduction comparison

J. A. Ball and A. C. M. Ran, Optimal Hankel Norm Model Reductions and Wiener–Hopf Factorization I: The Canonical Case, SIAM J. Control Optim. 25 (1987), 362–382, DOI 10.1137/0325022, introduction Eqs. (1.1),(1.1') and continuous-time Sec. 3, is a directly relevant classical multichannel comparator. Statement-level extracted text was examined; no full visual proof inspection is claimed. The general principle that a stable degree-r approximation has H-infinity error at least the (r+1)-st target Hankel singular value follows from the rank-r Hankel operator of the approximant and the singular-value variational principle. No novelty is claimed for this principle or the Loewner factorization.

For the positive moment-matched class one can explicitly reduce the physical relative norm to an absolute shifted-line H-infinity bound. Put G(w)=(2V/c)chi(sqrt(V²+2Vw)); the PSD matrix measure of G has mass I and second moment <=5I eventually, and so does that of a moment-matched approximant. On w=u+ia with a>gamma write the upper root z=x0+iy0; x0=Va/y0 and V²a²/y0²-y0²=V²+2Vu, decreasing strictly in y0. Thus Im z>=gamma exactly for u<=U_V=[V²(a²/gamma²-1)-gamma²]/(2V). The physical bound gives ||Ghat-G||<=epsilon/a there. On the remaining line, eventually u>U_V>0; splitting at |y|=u/2 bounds each Stieltjes transform by 2/u+20/(a u²), using the second-moment tail mass and the resolvent bound 1/a. This estimate also holds for noncommuting PSD matrix measures: for any unit vectors v1,v2 apply Cauchy–Schwarz for the positive matrix measure on a set E to obtain ||integral_E f dmu||<=sup_E |f| ||mu(E)||. On |y|>u/2 the measure is bounded above in PSD order by 4/u² times the second moment, hence by 20 I/u². Hence the full-line absolute difference is bounded by max(epsilon/a,4/U_V+40/(a U_V²)). At fixed epsilon the latter term is eventually <=epsilon/a. Under F(s)=G(i(s+a)), the line becomes the imaginary axis of a stable transfer function; its poles are at -a-iy. Classical Hankel theory implies the count of Hankel singular values exceeding epsilon/a as a lower bound on degree. This does not itself establish the logarithmic singular-value count or positive exact-moment upper. The finite-sample Loewner proof in Section 5 also applies without matched moments or stable shifted-line control. The squared-frequency full-line reduction need not hold for unrestricted Q(z), because the remaining ray maps outside its approximation domain. This is not an obstruction to every Hankel approach. In physical frequency directly set F(s)=V² chi(i(s+gamma)) and Fhat(s)=V² Q(i(s+gamma)), stable proper rational matrices at each finite V,L. Lemma B's uniform current commutator integral gives ||chi_J(z)||<=C_gamma throughout Im z>=gamma. For |z|>=V/5 the Ward identity bounds V²||chi(z)||<=25(c+C_gamma). For |z|<V/5 split the spectral probability into lambda>=V²/16 (distance from z² at least (1/16-1/25)V²) and low poles (distance >=gamma² and mass o(V^-2) by C); multiplying the transform by c gives V²||chi|| bounded there too. Hence ||F-Fhat||_H-infinity<=C'_gamma eps uniformly for large V,L. Classical Hankel rank theory applies directly to the unrestricted physical-z approximants. This observation does not by itself provide the required uniform logarithmic Hankel singular-value count; the finite-sample Loewner proof supplies the lower bound here. Neither comparator supplies the microscopic uniform full-spectrum transfer. Originality of the combined result remains open, including the inaccessible 2006 matrix-valued Markov approximation paper.

## 7. Bounded revision-specific reviewer task

Act as a rigorous adversarial mathematical physics and realization-theory referee. This is the revised standalone proof R3. Attempt to falsify its central joint fixed-accuracy degree theorem for arbitrary complex rational output in physical z and its positive exact-three-moment upper construction. In a prior standalone six-phase review no fatal defects were identified, but the final decision was MAJOR REVISION for scope, proof completeness, certificate reproducibility and originality. Assess the actual revised text independently rather than assuming prior conclusions. Check the new explicit proof bridges in Lemmas A–C and E, especially projection scalarity and wrap estimates, locality and finite-support transfer, symmetry of quadrature, the reciprocal Schur estimate, and the feedback corollary in Section 5. Check Appendix A and B scripts by execution if possible, reporting actual execution versus inspection. Check all quantifiers, signs, constants, rank factorizations and the revised direct physical-frequency Hankel comparison. Try to reduce the theorem to primary literature, particularly the matrix-valued Markov approximation literature. Give exact source locators and access levels; never treat an inaccessible source as checked. Return PASS / MAJOR REVISION / REJECT with fatal/material/editorial objections, exact evidence, required repairs, checked/unchecked obligations, prior exposure and model identity if known. No repository access, new discovery campaign or publication authorization is requested. Stop after the bounded report.
