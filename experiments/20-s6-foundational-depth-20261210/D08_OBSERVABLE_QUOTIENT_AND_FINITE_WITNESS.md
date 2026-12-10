# The observable quotient: nonidentifiable ensembles and a finite witness

2026-12-10, 21:20 UTC. Complete scoped derivations reported; no independent validation, external contact or priority clearance. This emerged from the same parent question: which microscopic autonomous structures are actually constrained by a one-time channel semigroup? It corrects the inverse object without claiming a full stable-dilation classification. Conventional finite-projection tomography and Fourier analysis are established ingredients.

## 1. The observable map

For a qutrit, fix the population basis and use the **traceless diagonal** Hamiltonian

    h(x,y)=diag((2x+y)/3,(y-x)/3,-(x+2y)/3).

Its gaps are x on01, y on12 and x+y on02. A fixed real normalized L1 density p on R2 gives one-time dephasing factors

    phi_01(t)=p_hat(t,0), phi_12(t)=p_hat(0,t),
    phi_02(t)=p_hat(t,t),
    p_hat(s,t)=integral p(x,y) exp[-i(sx+ty)] dx dy.          (1)

The other coherences are conjugates; populations are fixed. Complete process tomography at **every** free-evolution time supplies only these three Fourier lines. Diagonal/traceless restrictions and fixed matrix-basis conventions have already been imposed. They do not make this restricted Fourier map injective.

## 2. An explicit six-point kernel and two finite positive ensembles

Let the signed finite measure nu have coefficients

    +(2,1), -(1,2), -(2,0), +(0,2), +(1,0), -(0,1),

each of magnitude1. Its generating polynomial is

    H(z,w)=(z-1)(w-1)(z-w)
          =z^2 w-z w^2-z^2+w^2+z-w.                       (2)

The x, y and x+y marginals of nu all vanish. Equivalently H vanishes at z=1, w=1 and z=w. This verifies the kernel for all real observation times, not just a finite grid.

For a finite prototype, put mass1/3 on the three positive sites to obtain nu_plus, and mass1/3 on the three negative sites to obtain nu_minus. Each is a legitimate probability measure and they are distinct. Both x and y are uniform on{0,1,2}; x+y is uniform on{1,2,3}. Thus both finite diagonal ensembles generate exactly the same channels for every real time and every input state. A pointwise scalar energy floor can make each member positive. This finite example has no divergent-energy or distributional-state subtlety, although its common channel path is periodic, not a dissipative semigroup.

## 3. Smooth strictly positive alternatives for an exact Markov law

To meet an L1-density formulation and an exact semigroup simultaneously, let c(u)=1/[pi(1+u^2)], choose alpha=1/7,beta=2/5, and put

    p(x,y)=c(x-alpha)c(y-beta),  h=nu*p.

Then h is a real smooth L1 function, has integral0, and has zero marginals in all three directions. It is nonzero because its Fourier transform is

    h_hat(s,t)=exp[-|s|-|t|-i(alpha s+beta t)]
               H(exp(-is),exp(-it)).                     (3)

For any real u and shift a,

    c(u-a)/c(u)=(1+u^2)/(1+(u-a)^2)<=2(1+a^2).

Indeed u=(u-a)+a and 1+u^2<=2(1+a^2)[1+(u-a)^2]. Applying this to the two coordinates and adding the six bounds gives

    |h(x,y)|<=136 p(x,y).

Consequently the distinct densities

    p_plus=p+h/272, p_minus=p-h/272                        (4)

are everywhere at least p/2, normalized, smooth and L1. They have the same gap marginals as p and therefore the same exact semigroup:

    phi_01(t)=exp[-|t|-i alpha t],
    phi_12(t)=exp[-|t|-i beta t],
    phi_02(t)=exp[-2|t|-i(alpha+beta)t].                    (5)

For t>=0 this is a CPTP dephasing semigroup, directly witnessed by the positive density p. It also obeys phi_02(t)=phi_01(t)phi_12(t) for every t. Nevertheless (4) are **dependent** joint laws: their individual marginals remain c(x-alpha),c(y-beta), whose product is p, while h is nonzero. Equality of the characteristic functions on the diagonal does not imply independence of two variables.

Each of (4) gives a normal positive-H autonomous dilation in the campaign's precise model: take the environment L2(R2) with wavefunction sqrt(p_plus) or sqrt(p_minus), and the decomposable system Hamiltonian h(x,y)-min spec h(x,y)I. These are positive self-adjoint multiplication operators on their maximal domains with dense bounded-label cores. The common scalar floor changes no coherence. Initial mean energy need not be finite. The Markov example is not a finite-energy counterexample to a known energy no-go.

Under the common convention h=(lambda_3 L_3+lambda_8 L_8)/2 for Gell-Mann matrices, lambda_3=x, lambda_8=(x+2y)/sqrt(3). This invertible change of coordinates converts (4) into distinct ordinary L1 densities in that Cartan parameterization, with Jacobian sqrt(3)/2 in the reverse direction. No arbitrary global-energy coordinate or change of basis accounts for the kernel.

## 4. Negativity is not a function of these data without quotienting

For every real M, q_M=p+M h is normalized, real and L1 and has exactly the same one-time channels as p. At x=alpha,y=beta+1, the quantities after multiplication by pi^2 are p=1/2 and h=-2/5; hence q_2=-3/10<0 there and on a neighborhood. This is a signed smooth ensemble representing a law with an explicit positive ensemble. Its negativity does not establish nonexistence of all positive representations.

Moreover, since h is nonzero, integrable and has zero integral, integral(h_-) is positive. On {h<0}, integral(q_M)_- >= M integral(h_-)-integral_{h<0}p tends to infinity as M increases. Apparent negativity can thus be unbounded within one observable fiber. A representation-dependent measure must not be called an identified property of the channel law without an additional selection rule. An intrinsic feasibility question asks whether the fiber contains **any** positive probability measure; an intrinsic negativity functional would optimize over the fiber as well. This does not invalidate qubit Fourier uniqueness or prove that all qutrit laws have positive representations.

The same mechanism exists for any finite set of Fourier lines in dimension r>=2. Choose a nonzero translation a_l perpendicular to each observed direction v_l and convolve the finite signed measures (delta_0-delta_(a_l)). Their Fourier product vanishes on every observed line and is not identically zero. Convolution with a smooth positive product-Cauchy density gives a nonzero L1 kernel; finite translation ratios are bounded, so sufficiently small positive and negative perturbations remain probabilities. The resulting finite-projection nullspace is an established tomography structure, not claimed novel. Its application prevents using a restricted matrix Fourier homomorphism as an injective full transform.

## 5. A different observable distinguishes the alternatives

The finite ensembles in Sec.2 can be separated by two intervals. Prepare coherence01, evolve for duration s, cyclically permute 0->1->2->0, evolve for duration t, and undo the permutation. With the same static hidden Hamiltonian in both intervals, the resulting coherence factor is p_hat(s,t), rather than one of the three lines in(1).

At s=pi,t=pi/2, (2) gives nu_hat=-4, so the two finite ensembles differ by -4/3 in that coherence factor. For (4) the difference is -exp[-3pi/2-i(alpha pi+beta pi/2)]/34, also nonzero. Varying independently signed gap durations (orientation reversals use permutations) supplies the full two-dimensional characteristic function and restores ordinary Fourier uniqueness in the static model. One additional setting separates these explicit pairs; a finite number of added directions does not identify an arbitrary joint law. This is a controlled multitime observable and must not be inferred from one-time process tomography or a quantum-regression assumption.

## 6. A finite robust certificate of no static Hamiltonian ensemble

Nonuniqueness does **not** prevent positivity from being excluded by a correct dual witness. Here is a finite certificate requiring neither unique inverse reconstruction nor Cauchy fitting.

For all real x,y, f(theta)=pi|sin(theta/2)| satisfies f(x+y)<=f(x)+f(y). Its elementary Fourier series is

    f(theta)=2-4 sum_(n=1)^infinity cos(n theta)/(4n^2-1).

Direct integration of |sin(theta/2)| gives these coefficients. Let f_N truncate the sum at N. Telescoping gives

    sup_theta |f_N-f|<=4 sum_(n>N)1/(4n^2-1)=2/(2N+1).

Therefore any positive joint gap law satisfies

    D_N=-2+4 sum_(n=1)^N Re[phi_01(n tau)+phi_12(n tau)
                           -phi_02(n tau)]/(4n^2-1)
        <=6/(2N+1).                                      (6)

Only finitely many one-time coherences are used. Uniform absolute errors epsilon in each of the three measured real coherence components change D_N by at most

    3 epsilon [2-2/(2N+1)]<6 epsilon.                      (7)

For D05's CP semigroup, with rates(1,1,3), take tau=log(18/17) and N=128. All target samples are rational: r^n,r^n,r^(3n), r=17/18. Exact Fraction arithmetic in the companion script proves

    D_128-6/257>3/100.

Thus errors epsilon<=1/250 leave a strict positive certified gap above(6). The largest time is128 log(18/17), approximately7.316 inverse rate units. These are proposed synthetic test parameters, not reported experimental data or an assertion of practical feasibility. The entire target is realized by the positive quantum-bath construction D05. Time-dependent classical Poisson noise also realizes it and is **not** excluded.

### Leakage and general static member Hamiltonians

If exact population preservation is known at the base duration tau, any positive ensemble of arbitrary static system Hamiltonians has diagonal U(tau) almost surely: each off-diagonal transition probability is a nonnegative random variable with zero mean. Then U(n tau)=U(tau)^n is diagonal and defines a joint random **phase** law, so(6) applies without assuming that the underlying Hamiltonians were diagonal or knowing behavior between grid times.

There is also an explicit conservative leakage correction. Let

    eta=sum_(j!=k) <j|Phi_tau(|k><k|)|j>

be the total off-diagonal population leakage summed over the three basis preparations. In a static ensemble let V=U(tau), and let W be diagonal with W_jj the phase of V_jj (arbitrary if zero). Then ||V-W||_F^2<=2 sum_(j!=k)|V_jk|^2. The unitary telescoping identity gives ||V^n-W^n||<=n||V-W||. Consequently the measured process coefficient C_jk(n)=<j|Phi_(n tau)(|j><k|)|k> differs from the phase-ensemble coefficient by at most2n sqrt(2eta). Inserting into(6) gives the corrected bound

    D_N(C)<=6/(2N+1)+24 sqrt(2eta) sum_(n=1)^N n/(4n^2-1).
                                                               (8)

Tomography errors add(7). At N=128 the rational coefficient24 sum n/(4n^2-1) is strictly below35. Thus eta<=1/200000000 and epsilon<=1/250 still leave a strict gap for the ideal target, using >.03-.0035-.024>0. These very small leakage tolerances reflect a deliberately loose worst-case telescoping estimate, not a claim that a specific apparatus achieves them. An experimental use would need actual calibration and confidence intervals for C and eta. The ideal dephasing theorem(6) is independent of this correction.

## 7. Exact primary-source conflict and scope

Chen et al., arXiv:1811.09053v4(22Aug2019), main uniqueness discussion and Supplementary Note8, Lemma4, especially the step following Eq.(105), assert injectivity for real normalized L1 densities of diagonal Hamiltonians. Their convolution calculation establishes a homomorphism; it does not supply all Fourier directions. Equations(2)--(4) are an explicit kernel and two strictly positive L1 preimages in that stated class. Supplementary Note6.2/Eq.(77)'s independence inference is also tested directly by(4)--(5). The current v4, not just an earlier preprint, was recovered; the published2019 article and2021 follow-up were accessed at the same stated-claim scope. No complete review of their other results or allegation about author conduct is made. A restricted canonical ansatz or independently supplied two-time extension would be a materially different claim.

This candidate conflict needs independent adversarial review before external use. No correction/comment was established in the bounded search; that is not proof of novelty or absence of prior correction. The general finite-projection kernel is familiar mathematics. The consequential residual is the explicit failure of identified ensemble negativity in the stated higher-dimensional inverse problem, plus a valid finite-data replacement certificate and a controlled observable that accesses the missing information. Neither result solves the full positive-H classification or earns the parent question's significance automatically.
