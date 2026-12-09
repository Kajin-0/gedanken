# Observable realization complexity of a strongly interacting fermion ring

**Provisional proof packet R2 — for adversarial review, not publication.**

## 1. Model, conventions and positive reciprocal candidate theorem
Question: what observable linear-response complexity is intrinsic when auxiliary reference design can relocate dynamical memory? In a half-filled periodic spinless nearest-neighbor fermion ring H=VU-K, hopping t=1, U=sum_i n_i n_(i+1), K=sum_i(c_i^dag c_(i+1)+h.c.), L=4j+2 and d=L-1, remove uniform density gauge and normalize by ring Laplacian G. Let chi(z) be zero-temperature retarded equilibrium density response in these normalized coordinates. The exact response is reciprocal and diagonal in Fourier channels, with common positive f-sum mass c=<K>/L. For q=2pi m/L nonzero, D_q=sum_i exp(iqi)n_i/sqrt(L G(q)), G(q)=4 sin²(q/2), and chi(z,q)=sum_n 2 Omega_n |<n|D_q|g>|²/(z²-Omega_n²), Omega_n=E_n-E_g>0. The probability measure on lambda=Omega_n² is obtained by dividing these residues by c. M_j are matrix coefficients of the large-x expansion chi=cI/x+M1/x²+M2/x³+..., with M0=cI. For x=z², admissible responses Hhat(x)=sum_l R_l/(x-lambda_l), lambda_l>0, R_l real symmetric PSD, arbitrary spatial mixing, with exact moment matrices M_j=sum R_l lambda_l^j for j=0,1,2 as prescribed by chi. Define n_min to be the minimum sum of residue ranks at distinct poles, i.e. observable McMillan degree in x, with sup_(Im z>=gamma) ||(Hhat(z²)-chi(z)) chi(z)^-1||_2 <= eps. gamma>0 fixed.

Candidate theorem: there exist positive constants a_gamma,b_gamma and eps_gamma such that for every FIXED eps in (0,eps_gamma), there exist SEPARATE finite V0(eps,gamma), L0(eps,gamma), and for every V>=V0 and physical L>=L0,
a_gamma d log(1/eps) <= n_min(V,L,eps) <= b_gamma d log(1/eps).
The lower does not require M1,M2 constraints (indeed Gram proof does not require approximant mass), and permits arbitrary channel mixing. The upper satisfies exact M0,M1,M2 and positivity. At gamma=1, eps=.05, joint asymptotic lower state density >=5/3 and explicit sufficient upper <=506d. Physical frequency degree n_z=2 n_x in this class. Not an optimal numerical coefficient, a simultaneous arbitrary eps(V,L)->0 law, an orbital lower bound, storage or algorithmic runtime bound, continuum DFT theorem, or universal bound on additional XC memory. A positive oscillator reference plus bounded proper rational feedback cannot realize a response with degree greater than sum of their degrees; therefore the total bound is meaningful even where reference redesign eliminates correction memory. This review does not require an explicit reference construction.

## 2. Candidate proof
### Lemma A. Physical scale and uniform local classical expectations
Physical odd-particle seam is unfrustrated; the irreducible stoquastic occupation Hamiltonian has unique translation-zero, spin-flip-invariant positive ground state. Half density and E0<=0 imply u=<U>/L<=c/V. Project a bond onto configurations with both neighboring exterior bonds alternating. Its hopping has zero good-to-good matrix elements, hence c<=2 sqrt(4u) and c<=16/V. Union bound for an R-site alternating interval gives bad probability <=2(R-1)u. For a local observable with at least one buffer site, the alternating subspace off-diagonal matrix element vanishes, and spin flip makes the two projected probabilities equal. Its expectation differs from the classical Néel mixture by O(||O|| sqrt(R)/V). Stationarity for [U,B_i] gives V<[U,[U,B_i]]>=<[K,[U,B_i]]>; the left is Vc+O(V^-1), since outside occupations fail the classical hopping energy change only on O(u) probability, and the right is 2+O(V^-1) by local mixture evaluation. Thus Vc->2 uniformly.

### Lemma B. Joint uniform resonance transform
Let D_q be normalized density Fourier component divided by sqrt(4 sin²(q/2)), J_q normalized bond current Fourier component. Continuity gives [H,D_q]=unit phase times J_q. Lehmann weights give the exact Ward relation z² chi(z,q)=c+chi_J(z,q). Use local retarded current commutators to avoid small-q denominators. In the rotating frame K_I(t)=e^{iVUt}K e^{-iVUt}, each bond term has support <=4 and norm<=1, period 2pi/V. Its average K0 retains only U-conserving hops. Uniform time-dependent finite-range Lieb–Robinson locality bounds the current commutator by C min(1,exp(v|t|-a dist)), hence the sum over sites by C'(1+|t|). The Laplace transform at positive linewidth has integrable time tail. Truncate time T, spatial commutator sum and local rotating evolution to fixed intervals, choosing them before V,L. In the restricted interval A(t)=-K_I(t), primitive of A(t)-A0 has norm O(R/V) by periodic zero mean. Duhamel integration by parts gives propagator difference O(R(1+TR)/V), uniformly for |t|<=T. The observable rotated by U has bounded support/norm throughout. Compare truncated averaged commutators to the local Néel mixture using Lemma A, then undo truncations using the same LR bound. Every error is small beyond separate V,L thresholds. Fourier phases and e^{iVt} have modulus one; no global mixture approximation or uniform many-body gap used.

In the classical averaged Hamiltonian VU-K0, both Néel states are stationary and a single current hop creates one 11/00 pair. For a fixed background, configurations reversing an alternating interval of 2m sites have orthogonal representatives for bounded m and sufficiently large L. U-conserving hops expand or contract one end by two sites; the contraction at m=1 annihilates the pair, entering U=0, and is therefore forbidden. Each move shifts interval center by ±1; start parity and signed current amplitude are preserved. Fourier center phases sum to 2 cos q for each m step. For any fixed k and L>4(k+2) there is no wrap/complement collision for k steps from m=1. Return path moments of -K0 on the current vector equal zero for odd k, Catalan_(k/2)(2 cos q)^k for even k. Exact graph row degree <=4, so spectral probabilities supported [-4,4]. Fixed polynomial approximation of the resolvent on this interval proves uniform convergence to g_q(w), the semicircle Cauchy transform with variance 4 cos²q and g_q^-1=w-4 cos²q g_q. In particular the negative-frequency term of the averaged current susceptibility at z=V+w is O(1/V) on compact UHP w. Ward identity then yields V² chi(V+w,q)->g_q(w), joint uniformly in nonzero q and compact w. This recovers a known leading Ising-limit line shape, not its discovery. For detuning y=(lambda-V²)/(2V), the normalized oscillator-strength probability has Cauchy transform (2V/c)chi(sqrt(V²+2Vw),q), converging to g_q(w). Tightness follows from -A Im G(iA)=E[A²/(A²+y²)], first taking A large then V,L large. Stieltjes uniqueness and subsequence compactness give joint weak convergence uniformly in q. Finite path counts through k=12 agree with the formula; this is not a proof for arbitrary k or of Lieb–Robinson bounds.

### Lemma C. Uniform second moment without spectral-gap assumption
Put s=1/V and Z=U-sK. Fourier project each local Hermitian term F under U rotation onto energy changes F_m, and use I(F)=sum_(m!=0)F_m/m, P(F)=F_0. These have bounded support, and [I(F),U]=-(F-P(F)); I anti-Hermitian. Finite-order BCH recursion chooses S=sS1+s²S2+s³S3 such that e^S Z e^-S=U+sD1+s²D2+s³D3+R, all D_j local sums individually U-conserving, preserving translation/number/spin flip. Write A=-K and F1=A; F2=[S1,A]+[S1,[S1,U]]/2; F3=[S2,A]+([S1,[S2,U]]+[S2,[S1,U]]+[S1,[S1,A]])/2+[S1,[S1,[S1,U]]]/6. Set S_j=I(F_j), D_j=P(F_j). Support lengths <=4,10,16 respectively. For each anchored observable, overlapping local commutators grow interval length by <=16 per step; their summed norms divided by n! bounded by C(C'|s|)^n times (alpha)_n/n!, with polynomial growth factor. Consequently exact remainder anchored norm weighted by sqrt(1+nominal support length) is O(s^4) uniformly L. No global small extensive norm required.

Dressed ground psi=e^S g has defect density u'. Compare energy with symmetric classical cat phi. Each Hermitian U-conserving term D_j is scalar on buffered alternating configurations: with fixed exterior any nontrivial local change raises U, forbidden by conservation. Thus energy differences controlled by O(u') per site. Residual term expectation differences controlled by O(sqrt(length*u')) using alternating projector, spin flip, and Cauchy–Schwarz; for wrapped nominal support use full alternating projector and translation-zero cat, with bad probability <=Lu'. Variational inequality (1-Cs)u'<=Cs^4 sqrt(u') gives u'=O(s^8). Local observables conjugated through degree3 therefore have uniform polynomial expansions with O(s^4) remainder, coefficients computed in the cat. Their fixed connected supports fit in an interval of length <64, so coefficients equal those on an auxiliary L64 even spin ring, independent of physical L for sufficiently large rings. Exact coefficient computation (Appendix A) uses normalized sparse finite-ring perturbation through cubic, current commutator formula and integer arithmetic. Define a0=c/s, a1=M1/V, a2=M2/V³ in each normalized Fourier channel. Results:
a0=2-4s²+O(s³);
a1=2-(8 cos q+12 cos 2q)s²+O(s³);
a2=2+(20-16 cos q-8 cos 2q)s²+O(s³).
Hence E[y²]=(a2-2a1+a0)/(4s² a0)=4 cos²q+O(s). This transfer uses finite-support local moments rather than extrapolation from L64, and includes pi without treating staggered density applied to the classical ground as zero. Lemma B plus this moment convergence imply joint uniform W2 convergence. In particular E[y² 1_(|y|>5)]=o(1) uniformly and p_low=Pr(lambda<V²/16)=o(V^-2). No claim about number of low excitations.

### Lemma D. Approximation lower bound with arbitrary spatial mixing
At k fixed sample points w_i in [-1,1]+ia, a>gamma, use physical z_i=sqrt(V²+2Vw_i). Let scaled response G_i=(2V/c)chi(z_i). Block matrix K_ij=(G_i-G_j^*)/(bar w_j-w_i) of positive rational approximation is Gram of stacked residue square roots divided by (w_i-y_l), hence rank <=n_x. Relative error implies each perturbation block <=eps/a², total norm <=k eps/a². By Lemma B true block tends uniformly in q to scalar blocks with entries g_i conj(g_j)/(1-h²g_i conj(g_j)), h=2|cos q|. On h in [1,2], let t_i=h g_i; |t_i|<1, |g_i|>=m=1/(sqrt(1+a²)+4/a) and |t_i-t_j|>=b|w_i-w_j| with b=1/(m^-2+4), by the semicircle identity. Geometric expansion bounds K below by Vandermonde Gram times diag(g). Lagrange coefficient norms and equispaced nodes imply ||V_k^-1||<=sqrt(k)(2e/b)^(k-1); indeed product of spacings >=(2b/(k-1))^(k-1)(i-1)!(k-i)! >=(b/e)^(k-1). Thus lambda_min>=m²/[k(2e/b)^(2(k-1))]. For eps strictly below a²m²/[k²(2e/b)^(2(k-1))], all k eigenvalues on this momentum region survive the full block perturbation. Its asymptotic fraction is 2/3, giving n_x/d>= (2/3-o(1))k. Choose k of order log(1/eps), fixed before V,L, to get lower. Two-sample special case w=±1.5+1.1i gives >=5/3 at 5%: second eigenvalue on h∈[1,2] >.09067, perturbation <.06576, first eigenvalue all channels >=1/7.46. The interval formula is given in Appendix B. No channelwise assumption on approximant.

### Lemma E. Positive exact-moment upper
Split each physical probability into low lambda<V²/16, central detuning bins partitioning [-5,5] with width<=gamma/10, and two signed high tails. Compress low and each tail by <=2 positive Gaussian nodes, central bins by k>=2 Gaussian nodes, retaining original atoms if fewer. All nodes in corresponding convex hull, exact moments 0,1,2 of y and hence lambda. B=ceil(100/gamma), k=max(2,ceil(log2(20/eps)/2)), total degree <=(Bk+6)d. In near region |Re z|>=V/5 the detuning argument w=(z²-V²)/(2V) has |Im w|>=delta=gamma/5. Expand each central resolvent around the common bin mean through degree 2k-1. Equal moments cancel; remainder divided by |G|>=|Im G| is bounded by t^(2k)(1+t)[1+(1+t)^2]<=5*2^-2k, t=bin width/delta<=1/2, using the equal-bin-mass coupling to compare inverse squared distances. Signed tail differences relative to G are o(1): tail mass and abs first moment vanish by B,C, and Schur bound |1/G|<=|w|+sqrt(5)+5/delta from mean/variance controls relative error for all w. More explicitly bound w(Ghat-G) by the combined tail absolute first moments/delta, and Ghat-G by combined tail mass/delta. No frequency truncation.

Far region |Re z|<V/5, R=|z|: high distances >=(V²+R²)/50 and central mass ->1 gives -Re g_high>=C0/(V²+R²), g in physical x coordinate with probability mass1. High coupling mean displacement <=4 sqrt(5)V by bounded y second moment, so high compression difference <=10000 sqrt(5)V/(V²+R²)^2. Low transform original and compressed is o(1)/(V²+R²) because V²p_low=o(1) for R<=V using distance>=gamma², and distance>=15R²/16 for R>V. No large cancellation of high baseline, and relative far error o(1). Exact spectral positivity and M0,M1,M2. Together with Lemma D, the asserted theorem holds on joint rectangles beyond eps-dependent thresholds. This core deliberately has no uniform interacting-gap theorem, spectral flow or high-order spectral-moment interpolation.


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

The intended residual contribution is the uniform physical full-spectrum transfer and its application to the matching multichannel degree law, not the semicircle, local normal forms, Gaussian quadrature or Loewner matrices individually. Originality remains unqualified.

## Appendix A. Exact auxiliary coefficient certificate

The half-filled spin occupation basis is represented by bitstrings. In the translation-zero sector at s=0 the symmetric cat is isolated in that finite sector. Use ordinary analytic perturbation at fixed auxiliary size, not a uniform radius. Take both cat amplitudes equal to 6, norm squared 72. E1=E3=0,E2=-L. Let g1=U^-1 K g0 on U>0; g2=U^-1(K g1-L g0) on U>0 minus (L/2)g0; g3=U^-1(K g2-L g1) on U>0. The coefficient recursion and normalization can be checked directly. Stationarity gives real-space current coefficients 2<J_0 g,(Z-E)^(2j-1)J_r g>/72 through degree two; r outside [-4,4] vanishes by the local commutator identity. The degree-two arrays at r=0,+/-1,+/-2 are (0,-4,-6) and (20,-8,-4). The unnormalized kinetic coefficient array through degree three is normalized by 72. Support transfer is by bounded connected intervals: dressed kinetic observable through cubic has length <=17 and current moments through quadratic <=15 (bare current commutator length <=6). An auxiliary L=64 ring therefore suffices to compute the local coefficients exactly. This is not finite-size extrapolation.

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

For gamma=1 choose w_±=±x+ia, x=3/2,a=11/10. At h in [1,2] put A=x²-a²-4h², B=2xa, R=sqrt(A²+B²), p=sqrt((R+A)/2), q=sqrt((R-A)/2), D=(x+p)²+(a+q)². The smaller eigenvalue of the two-sample Gram block is 2(a+q)/(aD)-2/(sqrt(D)sqrt(x²+a²)). Direct rational interval arithmetic on 200 subintervals of width 1/200 of [1,2], using integer-square-root enclosing endpoints at precision 10^-30, bounds it below by 0.09. Error budget .05[1/a²+1/(a sqrt(x²+a²))]<0.066. Jensen gives the larger eigenvalue >=1/7.46 for h∈[0,2]. The interval check is a finite arithmetic certificate for the limiting Gram matrix, not for the microscopic resonance convergence. This special coefficient is optional; the logarithmic order theorem does not depend on it.


## 5. Broader candidate theorem: arbitrary rational output in physical frequency

The preceding positive reciprocal theorem and its special numerical coefficient concern the realization degree in x=z². A stronger candidate concerns the minimum McMillan degree r_z of arbitrary complex matrix rational approximants Q(z), with the same global right-relative operator error on Im z>=gamma. The approximant need not be reciprocal, passive, real, even, or moment-matched. For each sufficiently small fixed epsilon and fixed gamma>0, there exist separate V0(epsilon,gamma), L0(epsilon,gamma) and constants a_gamma,b_gamma>0 independent of epsilon,V,L such that on the rectangle V>=V0,L>=L0,
a_gamma (L-1) log(1/epsilon) <= min r_z <= b_gamma (L-1) log(1/epsilon).
The lower bound requires only the microscopic resonance convergence in Lemma B. The upper bound uses Lemmas C and E and actually satisfies positivity, reciprocity and exact three moments. The older 5% numerical coefficient is NOT claimed for this larger arbitrary-rational class. The theorem is about observable degree, not orbital count, memory bytes, runtime, or nonrational models.

### 5.1 Rank factorization

At fixed V,L, the relative bound forces Q(it)=O(t^-2) as t tends to positive infinity because the exact response has that decay. Thus Q is strictly proper rational. A minimal realization Q(z)=C(zI-A)^-1B has r_z states; all nonremovable poles lie outside the sampled domain. For any disjoint sets of left and right samples z_i,zeta_j in Im z>=gamma, form the full-block divided-difference matrix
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

The relative error controls each same-sign divided-difference perturbation by (2 epsilon/a)+o(1) because the target scaled norms tend to at most 1/a, and denominators have modulus at least one. Cross-sign perturbations are O(epsilon/V). Block row and column norm sums bound the entire perturbation by 2k epsilon/a+o(1); a safe eventual bound is 4k epsilon/a. This estimate is dimension independent and does not diagonalize the approximant. For fixed k and strict epsilon<a B_k/(8k), sufficiently large V,L retain all 2k singular values per active channel, by singular-value perturbation and the microscopic limit. The approximant's rank is at least that count. Therefore joint liminf r_z/(L-1)>=4k/3. Choose k proportional to log(1/epsilon), fixed before taking V,L to infinity, to obtain the stated logarithmic lower order. No quantitative microscopic rate or simultaneous arbitrary epsilon(V,L) is inferred.

For arbitrary rational functions in x=z² the same single block argument uses w=i alpha_i,i beta_j and z=sqrt(V²+2Vw), which lies in the physical domain eventually. This gives the logarithmic lower in x without requiring positive residues. For the physical-frequency upper use the positive exact-moment compression in Lemma E. Every positive squared-frequency pole of residue rank r contributes 2r to physical-z McMillan degree, since its two simple poles ±sqrt(lambda) each have residue rank r. Thus r_z<=2(B k_upper+6)(L-1), with B and k_upper from Lemma E. This proves the candidate matching order for the broader class, conditional on the microscopic lemmas. It neither proves an optimal factor of two nor extends the fixed-accuracy numerical coefficient of Appendix B to arbitrary rational approximants.

## 6. Additional classical model-reduction comparison

J. A. Ball and A. C. M. Ran, Optimal Hankel Norm Model Reductions and Wiener–Hopf Factorization I: The Canonical Case, SIAM J. Control Optim. 25 (1987), 362–382, DOI 10.1137/0325022, introduction Eqs. (1.1),(1.1') and continuous-time Sec. 3, is a directly relevant classical multichannel comparator. Statement-level extracted text was examined; no full visual proof inspection is claimed. The general principle that a stable degree-r approximation has H-infinity error at least the (r+1)-st target Hankel singular value follows from the rank-r Hankel operator of the approximant and the singular-value variational principle. No novelty is claimed for this principle or the Loewner factorization.

For the positive moment-matched class one can explicitly reduce the physical relative norm to an absolute shifted-line H-infinity bound. Put G(w)=(2V/c)chi(sqrt(V²+2Vw)); the PSD matrix measure of G has mass I and second moment <=5I eventually, and so does that of a moment-matched approximant. On w=u+ia with a>gamma the upper square root has imaginary part >=gamma exactly for u<=U_V=[V²(a²/gamma²-1)-gamma²]/(2V). The physical bound gives ||Ghat-G||<=epsilon/a there. On the remaining line, eventually u>U_V>0; splitting at |y|=u/2 bounds each Stieltjes transform by 2/u+20/(a u²), using the second-moment tail mass and the resolvent bound 1/a. Hence the full-line absolute difference is bounded by max(epsilon/a,4/U_V+40/(a U_V²)). At fixed epsilon the latter term is eventually <=epsilon/a. Under F(s)=G(i(s+a)), the line becomes the imaginary axis of a stable transfer function; its poles are at -a-iy. Classical Hankel theory implies the count of Hankel singular values exceeding epsilon/a as a lower bound on degree. This does not itself establish the logarithmic singular-value count or positive exact-moment upper. The finite-sample Loewner proof in Section 5 also applies without matched moments or stable shifted-line control. Neither mathematical comparator supplies the physical microscopic spectral convergence. Originality of the combined physical result remains open, including the inaccessible 2006 matrix-valued Markov approximation paper.

## 7. Bounded reviewer task

Act as a rigorous adversarial mathematical physics and realization-theory referee. Review this standalone proof packet, revision R2. The central candidate is the joint fixed-accuracy logarithmic observable McMillan-degree law for the periodic half-filled spinless chain, with arbitrary rational output in physical z allowed in the lower bound and a positive exact-moment upper. No repository access or prior project history is required. Attempt to falsify Lemmas A–E and Sections 5–6. Check every model and normalization assumption, uniformity and limit order, current identity and locality, all-order defect graph, third-order local unitary remainder and variational bound, exact moment coefficient transfer, relative-error estimates in both frequency regions, and realization rank for arbitrary complex mixing. Check the Cauchy inverse and paired-resonance singular-value estimates explicitly; distinguish the positive-class 5% certificate from the general-rational logarithmic bound. Compare closest primary physical and mathematical theorems, giving exact locators and actual access level; try an explicit reduction to prior art. Do not use finite numerical agreement as proof of a uniform theorem. Return PASS / MAJOR REVISION / REJECT with exact fatal/material/editorial objections, mathematical evidence and required repairs, checked/unchecked obligations, source access, prior exposure and reviewer/model identity if known. No new discovery campaign, agent launch, repository changes or publication. Stop after the bounded report. A PASS is not publication authorization.
