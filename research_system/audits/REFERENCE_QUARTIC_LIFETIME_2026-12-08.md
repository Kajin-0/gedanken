# Quartic useful lifetime of a fixed-width quantum phase reference

2026-12-08 EST / 2026-12-09 UTC. GPT-6.2, one bounded research cycle, zero additional spending, sandbox computation. Q-REF-001. Read live finite-reference-detection handoff (science 9a2a5dcee0f1fd2fd503606cc0f3579a5ea7a8bb), prior width upper 1474a71adec8ab5ab52891e6d7365aea0079a536 and earlier dyadic relaxation obstruction b6dbdec88316793874d212f2cdb5c12d80e0b91c. Preserve narrow-span theorem and exponential general upper. Material change: a genuine fixed nondegenerate reference and covariant binary detection instrument achieves superquadratic lifetime. NOT an optimal universal quartic upper. No manuscript, hardware, or independent verification.

## 1. Statement

Signal S has energies 0,Delta. Fresh independent coherent |+> versus I/2 at every all-null history; covariant instruments, invariant classical flags, no fresh asymmetry; stationary fresh ancillas permitted as in original model. Reference C has levels j Delta, j=0,...,K, no degeneracy; fixed Hamiltonian at ALL steps. For every fixed 0<a<1/2 there is an explicit pure initial reference and the SAME binary instrument at each trial with false alarm B=1/2, detection efficiency eta>=1/2+a for N>=c_a K^4 trials, at every null history, for all sufficiently large K. For this particular instrument and initial state, lifetime at fixed a is Theta(K^4). Thus universal O(K²) lifetime conjecture is false in the stated model. With W=K Delta the result is Omega((W/Delta)^4). Does not establish optimal exponent, finite-time duration, bounded thermodynamic reset cost, zero miss, or lifetime on arbitrary coherent-input histories. On equal-prior +/- signal discrimination the null update is same average I/2, and success probability conditioned on prior outcomes is also 1/2+c/2. Thus directly relevant to phase discrimination, not only asymmetrical hypothesis testing.

## 2. Stationary envelope and four Kraus operators

Let L=K+2, f(n)=n²(L-n)², Z=sum_(n=1)^(L-1) f(n)². Set pi_j=f(j+1)²/Z for j=0,...,K, initial |c>=sum_j sqrt(pi_j)|j>. Define total-excitation dependent probabilities p(e)=pi_e/(pi_e+pi_(e-1)) for 1<=e<=K, p(0)=1, p(K+1)=0; q(e)=1-p(e). Write p_0=p,p_1=q. For binary sign s=+/-1 and shift b=0,1, define
A_(s,b)=1/sqrt(2) sum_(e=b)^(K+b) sqrt(p_b(e)) |e-b>(<0,e|+s<1,e-1|),
where out-of-range bras are omitted; ordering signal, reference. These are fixed, real, charge-dependent amplitudes; no measurement of e or adaptive feedback. Each A has definite energy shift -b Delta. Different e map to different output charges for fixed b. Summing A* A over s cancels cross terms, summing b uses p+q=1 including boundary values; TP. Dilation V=sum_(s,b) A_(s,b) tensor |s,b> is isometry conserving energy if environment |s,b> has energy b Delta, with s invariant. Environment can be fresh stationary and discarded after sign readout; no coherent resource beyond initial reference, no retained extra width. This specifies legitimate covariant CP instrument, not arbitrary assignment of transition probabilities.

For null, A sign interference vanishes and conditional memory same for both signs, each probability 1/2. Exact null channel T(rho)=1/2 sum_(i,b) V_(i,b) rho V_(i,b)* with V_(i,b)|j>=sqrt(p_b(j+i)) |j+i-b>, invalid indices have zero weight. For coherent |+>, click effect is blockwise plus projector on paired total-energy sectors 1..K, and 1/2 on singleton end sectors. eta=1/2+(1/2) Re sum_(j=0)^(K-1) rho_(j+1,j). Same relational sign effects as usual optimal phase discrimination for nonnegative mode amplitudes; novelty is update, not measurement effect. In particular average success for +/- discrimination with equal priors same. Classical histories under null need not be stored; conditional state deterministic.

## 3. Exact population stationarity and positive adjacent-mode dynamics

Null upward transition j->j+1 probability p(j+1)/2, downward j->j-1 q(j)/2, others hold. Detailed balance pi_j p(j+1)=pi_(j+1) q(j+1) exactly. Thus diag rho_t=pi at ALL null times. Let x_j(t)=rho_(j+1,j)(t), j=0..K-1. Starts w_j=sqrt(pi_j pi_(j+1)), stays nonnegative by explicit T, bounded above by w_j by positivity and stationary populations. Mode column j transfers with coefficients
up_j=1/2 sqrt(p(j+2)p(j+1));
down_j=1/2 sqrt(q(j+1)q(j));
stay_j=1/2 [sqrt(p(j+1)p(j))+sqrt(q(j+2)q(j+1))].
Out-of-range transfers zero due endpoint values. Define H_e=1-sqrt(p(e+1)p(e))-sqrt(q(e+1)q(e)), e=0..K, half squared Euclidean difference of square-root probabilities. Mode column sum g_j=1-(H_j+H_(j+1))/2. Thus total useful coherence C_t=sum_j x_j(t) satisfies
0<= C_t-C_(t+1)=1/2 sum_j x_j(t)(H_j+H_(j+1)) <= D_K=1/2 sum_j w_j(H_j+H_(j+1)).
All quantities exact; not assumption of Markov evolution of a pure reference. Also mode matrix T_mode reversible relative to w: up_j w_j=down_(j+1) w_(j+1); hence symmetric diagonal conjugation S with diag stay, offdiag sqrt(up_j down_(j+1)). For starting w, C_t=(sqrt w)^T S^t sqrt w. No need PSD eigenvalues for the lower proof.

## 4. Uniform quartic estimate

Interior e=1..K-1. Let theta_e=log(p(e)/q(e))=4[log((e+1)/e)+log((K+1-e)/(K+2-e))]. Then
theta_(e+1)-theta_e=4[log(1-1/(e+1)²)+log(1-1/(K+1-e)²)].
Set d_l=e+1, d_r=K+1-e, both >=2 with sum L. By -log(1-z)<=4z/3 on 0<=z<=1/4,
|theta_(e+1)-theta_e|<=16/3(d_l^-2+d_r^-2).
The vector v(theta)=(sqrt(sigmoid theta),sqrt(1-sigmoid theta)) has derivative norm sqrt(pq)/2<=1/4. Consequently H_e<= (delta theta)²/32 <=16/9(d_l^-4+d_r^-4).
For each of the adjacent bond weights w_(e-1),w_e use f(n)f(n+1)/Z<=L^4(n+1)^4/Z and reflection around L/2. Both <=L^4(d_l+1)^4/Z and <=L^4(d_r+1)^4/Z. Hence each weighted H_e contribution (w_(e-1)+w_e)H_e/2<=18 L^4/Z, since ((d+1)/d)^4<=81/16. At endpoints H_0,H_K<=1, w_0,w_(K-1)<=4L^4/Z; combined contribution <=4L^4/Z. Therefore D_K<= [18(K-1)+4] L^4/Z <=18L^5/Z=O(L^-4). For L>=4 there are at least L/4 integers in [L/4,3L/4], f(n)^2 >=(3L²/16)^4 there, Z>=L^9 (3/16)^4/4. Thus explicit conservative D_K<=72(16/3)^4/L^4. Initial C_0=sum f(n)f(n+1)/Z, f(0)=f(L)=0, so 1-C_0=sum_(n=0)^(L-1)(f(n+1)-f(n))²/(2Z)<=L^7/(8Z)=O(L^-2), by |f'|<=L³/2. Exact guaranteed number at advantage a when C0>=2a:
N>=1+floor((C0-2a)/D_K).
Indeed C_t>=C0-t D_K for t>=0; trial t+1 uses C_t. This proves quartic lower and fixed-horizon state-independent control. For given K computed D_K, this bound is exact-real (numerical evaluations not interval certified).

For matching upper within THIS instrument: all interior theta_e in [-4log2,4log2], so v lies on unit quadrant arc whose angle derivative magnitude sqrt(pq)/2>=2/17. Interior |delta theta|>=4(d_l^-2+d_r^-2)>=32/L². Thus H_e=1-cos(delta angle)>=2(delta angle)²/pi_math²>=8192/(289 pi_math² L^4)>1/L^4. At boundaries H_e>=1-sqrt(16/17)>1/L^4 for L>=3. Thus every column sum <=1-L^-4, C_t<=C0(1-L^-4)^t, and lifetime at fixed a is O(L^4). Not a universal upper. Finite K=1 matches prior narrow result for this particular choice of instrument (not claimed optimal across a). Strict loss respects no-broadcasting and no energy-span growth.

## 5. Executed diagnostics

Actual chat-container Python execution with OPENBLAS_NUM_THREADS=1 python /tmp/check_quartic_reference.py, exit0, NumPy and SciPy. Archived identical authored source at ed68b115c542651c700a7c7442bbee79630c1e77 research_system/audits/check_reference_quartic_lifetime.py, blob 8e005464b7bd884ff06d3644902fc78206ab6f6d. 240 full Kraus-channel steps for K=1..12, 20 each; max completeness residual 2.220446049250313e-16, covariance residual 6.661338147750939e-16, mode-map residual 5.551115123125783e-17, stationary diagonal residual 1.6653345369377348e-16. Verified both null outputs identical, B=1/2, eta formula, nonnegative modes; tested analytic bounds and detailed balance. Seven larger K mode spectral lifetimes via symmetric tridiagonal eigensolve, no full many-step simulation, no interval certification.
K, C0, D_K, floor-linear-guarantee estimated, spectral-lifetime estimate at a=.25:
8,.9420178374669965,.006865385595478113,65,89
16,.9816790745055074,.0008855666953690392,544,771
32,.9948253489217677,.00008460944351162811,5849,8298
64,.9986236952506853,.000006706697594698125,74348,104715
128,.9996450439236382,.0000004766450269897279,1048254,1466575
256,.9999098659255286,.00000003187687955519399,15682523,21847528
512,.9999772898888903,.000000002063296347908872,242319670,336778369
Largest eigenvalue at K512 .9999999979418973; estimates sensitive to floating point near one, not certified exact integer thresholds. Source formula and proof are load bearing. No hardware simulation or empirical detector prediction.

## 6. Priority and strategic implications

Primary Bartlett/Rudolph/Spekkens/Turner, Degradation of a quantum reference frame, NJP8 58 (2006), DOI10.1088/1367-2630/8/4/058, arXiv:quant-ph/0602069v2, screenshots printed pp7,9 reviewed. Eqs21,26,27 use adjacent coherence sum, homogeneous half-stay quarter-up quarter-down recurrence on oscillator with unbounded accessible support, quadratic scaling in initial mean number. Appendix A minimal disturbance of Lüders update for a projector and frameness monotone before additional constraints does NOT establish optimal repeated fixed-width control: the full projected joint state may be retained with larger generator, and the present nonunital fixed-width reset acts after same relational measurement (end singleton effect 1/2). Standard relative-phase detection and mode transfer known; new candidate is tailored stationary envelope and quartic total loss. Bartlett/Rudolph/Spekkens RMP79 555 (2007), DOI10.1103/RevModPhys.79.555, arXiv:quant-ph/0610030v3 printed p47 screenshot reviewed, explicitly raises whether quadratic scaling general. Do NOT claim unresolved as of 2026 or solve every interpretation of that question. Marvian/Spekkens and Lostaglio/Muller 2019 no-broadcast prior preserved, finite lifetime here consistent; Wigner-Yanase skew information 2025 and RLD purity of coherence literature (abstracts checked) do not provide universal quadratic bound in stated model. Bounded search for superquadratic/optimized/nonunital reference longevity no exact collision found, not exhaustive. Need check optimized phase-reference channels, covariant instruments, quantum metrology/control, finite-state clocks, thermodynamic reset and phase-estimation literature. Distinguish fixed mean energy, fixed spectral width, fixed operation family, unital channels, and extra symmetric resources.

Earlier attempted entropy-based uniform per-step loss at fixed a would need at most O(log K/K^4) scale along some steps of this example: asymmetry budget <=log(K+1) and N~K^4, so cannot yield universal quadratic via per-step lower Omega(K^-2) at fixed a. SLD QFI already known inadequate. New physical superquadratic witness answers separation arm of Q-REF-001-O1; universal sharp upper unresolved. Exact narrow-span and exponential upper remain. Register provisional S5 potential conditional, M3/N2 (primary comparison, proof still needs fresh hostile reconstruction), achieved unknown. This is a major candidate, not certified priority or independently verified breakthrough. Next hostile audit of TP, stationary diagonal, boundary exponent, all-null and +/- equivalence; independent proof and focused competing optimization priority before publication. Explore quartic optimality only after validation. No submission.
