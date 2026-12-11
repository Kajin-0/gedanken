# Finite phase-reference consumption: curvature-controlled metastability and a reset-record discriminator

Revision R1, 2026-12-11 UTC. Standalone provisional proof packet from the existing finite-reference campaign. All reviewed baseline files are preserved. No independent review result is available; this packet is not a manuscript, priority clearance or S5/S6 claim. The statements below concern a specified coherence-assisted detection instrument and a finite-system interaction, not universal clocks or the creation of fresh coherence.

## 1. Operational task and exact channel

The retained reference R has nondegenerate energy j Delta, j=0,...,K; Delta>0. Each fresh signal S is a qubit with energies0,Delta. Consumption trials use independent I/2 null inputs. A terminal test distinguishes |+> and |-> with equal priors. All other incoming quantum systems are stationary, no fresh asymmetry is introduced during the consumption sequence, and no extra quantum memory is retained. Only invariant classical readout is allowed.

For real probabilities p_0=1,p_(K+1)=0 and 0<p_e<1 inside, put q_e=1-p_e. For sign s=+/-1 and discarded charge b=0,1 define

    A_(s,b) = 1/sqrt2 sum_e sqrt(p_b(e)) |e-b>
                                  (<0,e|+s<1,e-1|),
    p_0(e)=p_e, p_1(e)=q_e,                          (1)

omitting invalid bras/outputs. Each Kraus operator has energy shift -b Delta. Summing s,b gives the identity. For each null input, the two sign outcomes have probability1/2 and identical conditional retained state; the following channel is therefore valid at every sign-only all-null history, not just after averaging rare histories. Terminal average discrimination success is

    P_success(n)=(1+Re C_n)/2,
    C_n=sum_(j=0)^(K-1) rho_(j+1,j)(n).             (2)

This relational effect and the quartic lower witness are pinned prior campaign inputs; no novelty is claimed for them. The new results concern its physical decay mechanism and a measurable missing reset variable.

Write x_j=rho_(j+1,j), u_e=sqrt p_e,v_e=sqrt q_e. The mode channel is T=T0+T1, where T0 has diagonal

    a_j=u_j u_(j+1)/2

and upward column coefficient u_(j+1)u_(j+2)/2, while T1 has diagonal

    b_j=v_(j+1)v_(j+2)/2

and downward column coefficient v_j v_(j+1)/2. This subscript on T labels discarded charge, not the sign outcome. Define

    H_e=1-u_e u_(e+1)-v_e v_(e+1)
       =|| (u_e,v_e)-(u_(e+1),v_(e+1)) ||²/2,
    delta_j=(H_j+H_(j+1))/2.                       (3)

The column sum of T is1-delta_j. Thus loss is the distinguishability of neighboring charge-dependent reset amplitudes. It is not simply how far the population random walk diffuses. Equation3 involves the environment amplitudes of this particular real reset; arbitrary instrument phases can change it, as Section5 demonstrates.

## 2. Smooth-profile metastability theorem

Set L=K+2,h=1/L, f positive on(0,1) and

    f(x)=x^alpha (1-x)^beta g(x), alpha,beta>=2,

where g is fixed, positive C³ on[0,1], bounded above/below away from zero. The profile is fixed as L grows; arbitrarily rough or K-dependent control errors are not included. Define

    Z_L=sum_(r=1)^(L-1) f(rh)²,
    pi_j=f((j+1)h)²/Z_L,
    p_e=pi_e/(pi_e+pi_(e-1)), 1<=e<=K,
    |c_L>=sum_j sqrt(pi_j)|j>.                      (4)

Populations remain exactly pi under null trials by detailed balance. Put w_j=sqrt(pi_j pi_(j+1)), C0=sum w, and D_L=sum_j w_j delta_j=C0-C1. Let r_L be the Perron eigenvalue of T. With Z=integral_0^1 f² define

    gamma(f)= [integral f² ((log f)'')²]/(8 Z)
            = (1/32) integral rho ((log rho)'')²,
    rho=f²/Z.                                      (5)

**Theorem A.** For this fixed smooth-profile class:

    L²(1-C0) -> [integral(f')²]/(2Z),
    L⁴ D_L -> gamma(f),
    L⁴(1-r_L) -> gamma(f),
    C_floor(tau L⁴) -> exp(-gamma(f) tau).           (6)

The last convergence is uniform for tau in compact nonnegative intervals. There is a separation between the O(L²) conservative equilibration scale and the O(L⁴) useful-coherence scale. More precisely, the second gap of I-S is bounded above/below by constants times L^-2, while its first gap is asymptotic to gamma L^-4. S is the symmetric matrix diagonally similar to T. Constants may depend on f, not L.

For fixed target success1/2+a with 0<a<1/2, the maximum number of preceding null trials divided by L⁴ converges to log(1/(2a))/gamma. Counting the first useful trial adds1 and does not change this limit. This sharp prefactor is for the displayed family; it is NOT an optimal universal prefactor or an independent proof of the pending arbitrary-instrument upper bound.

For f=x²(1-x)² the exact constants are

    gamma=147,  lim L²(1-C0)=6.                     (7)

For f=x³(1-x)³ they are3003/20 and39/5. These are not fit coefficients. More generally g may be varied smoothly: the same mechanism survives but its rate is the functional5. No state-only or universal new resource measure is asserted.

## 3. Proof of Theorem A, including the singular boundaries

### 3.1 Initial overlap and one-step loss

Extend sampled f by zero at r=0,L. Exactly,

    1-C0 = sum_(r=0)^(L-1) [f((r+1)h)-f(rh)]²/(2Z_L).

Riemann convergence gives the first limit6. In the interior, logit(p_e)=2[log f((e+1)h)-log f(eh)]. The second difference yields

    logit(p_(e+1))-logit(p_e)
       =2h²(log f)''(eh)+O_epsilon(h³).

The derivative of (sqrt(sigmoid theta),sqrt(1-sigmoid theta)) has squared norm p q/4, tending to1/16. Equation3 therefore gives, uniformly on any fixed compact interior,

    h^-4 H_e -> ((log f)'')²/8.                    (8)

The same limit holds for delta_j with the corresponding continuum point. This proves the proposed integrand and fixes its factor; simply squaring a first derivative of f would give a different answer.

The endpoint terms cannot be passed through a uniform Taylor expansion. For interior e use the exact second difference of alpha log x and beta log(1-x), together with bounded derivatives of log g and the global derivative bound of the square-root sigmoid curve. This gives a constant C_f such that

    H_e <= C_f[(e+1)^-4+(L-e-1)^-4+h⁴], 1<=e<=K-1.

Boundary H_0,H_K<=1. Near the left end the bond weights are bounded by C_f h^(2alpha+1)(j+2)^(2alpha). Hence the contribution of the layer0<=j<=epsilon/h to h^-4 D_L is at most C_f[epsilon^(2alpha-3)+h^(2alpha-3)], with the analogous right estimate. The exponents are positive. This proves uniform tail control, allows epsilon->0 after L->infinity and establishes the second limit6. It also proves finiteness of5 under the stated hypotheses. No formal extension to a slower-vanishing envelope is used.

For f=x²(1-x)², Z=B(5,5)=1/630, (log f)''=-2/x²-2/(1-x)², and the numerator in5 is28/15. Thus gamma=(28/15)*630/8=147. Integral(f')²/(2Z)=6. The alpha3 constants follow from the same beta integrals. Code checks these with exact rational factorial arithmetic.

### 3.2 Reversible conservative comparison

Detailed balance holds exactly: up_j w_j=down_(j+1) w_(j+1). Normalize mu_j=w_j/C0 and put c_j=up_j mu_j. In the backward weighted representation, I-T has Rayleigh form

    E_L(v)=sum_j c_j(v_(j+1)-v_j)²
                         +sum_j mu_j delta_j v_j².           (9)

Adding the lost mass to each diagonal gives a conservative reversible chain Q with the first term as its Dirichlet form. Its spectral gap is Theta(h²). Here is a uniform lower proof rather than an assumed continuum limit. All interior p_e,q_e stay between two positive constants depending only on alpha,beta and the upper/lower bounds of g. The weights mu are uniformly comparable to the weights from g=1. Those base weights are unimodal, since log[x^alpha(1-x)^beta] is concave.

For that base measure nu and any vector v,

    Var_nu(v)=sum_(i<j) nu_i nu_j(v_i-v_j)²
       <= L sum_edges nu(left)nu(right)(Delta v)².

For an edge to the left of the mode, nu(left)<=L nu_j; to the right, nu(right)<=L nu_(j+1). Since c_j is bounded below by a fixed multiple of either neighboring base weight (adjacent ratios are uniformly bounded), Var_mu(v)<=C_f L² sum c_j(Delta v)². Comparison of measures only changes C_f. A smooth nonconstant sampled test function gives the reverse O(h²) gap bound. The same argument applies to the physical population chain with stationary pi: a small diagonal population perturbation relaxes on a quadratic scale, even while useful adjacent coherence has the quartic scale.

### 3.3 Principal eigenfunction and the decay law

The Rayleigh test v=1 gives lambda1=1-r_L<=D_L/C0=O(h⁴). The graph is connected with positive transition coefficients and at least one positive killing term, so lambda1>0 and its eigenfunction v_L can be chosen strictly positive, normalized by sum mu v_L²=1. From9 and the Poincare bound,

    Var_mu(v_L)<=C_f h^-2 E_L(v_L)=O(h²).

Its mean therefore tends to1. On every compact interior, c_j>=c_epsilon h. Equation9 bounds the total squared discrete gradient there by O_epsilon(h³). Cauchy-Schwarz along O(1/h) edges gives oscillation O_epsilon(h). Together with the variance bound this proves v_L->1 uniformly on each compact interior.

Now discard the nonnegative gradient energy in9 and restrict its killing term to a compact interior. Equation8 and uniform v_L->1 yield liminf h^-4 lambda1 >= the corresponding truncated integral in5. Send epsilon->0. The Rayleigh upper bound and the already proved one-step limit give the matching limsup. Thus the THIRD limit6 is proved without treating the boundary killing as a small perturbation in operator norm; it is not small there.

Let S be the symmetric similarity of T. Its eigenvalues have modulus<=1 because T is nonnegative substochastic. Starting from w, exact spectral decomposition gives

    C_n/C0 = a_L r_L^n + remainder_n,
    a_L=(sum_j mu_j v_L(j))²=1-O(h²),
    |remainder_n|<=1-a_L=O(h²), for EVERY n>=0.              (10)

Indeed the expansion coefficients are squared overlaps of the constant vector with an orthonormal weighted eigenbasis, summing to1. This also handles any negative eigenvalues; no PSD assumption for S was made. Equation10 and the principal-gap limit prove the fourth limit6 uniformly on compact tau intervals. Minmax applied to9 and the conservative graph gives lambda2>=c_f h². The two-dimensional span of1 and a fixed smooth nonconstant sampled function gives lambda2<=C_f h². Positivity and substochasticity make C_n nonincreasing, which gives the threshold-time conclusion from the strictly decreasing limit curve.

### 3.4 Physical interpretation and established mathematics

The reset must undo the null diffusion without learning much about adjacent charges. Detailed balance makes its rotation angle proportional, to first order, to the charge-density score. The angle DIFFERENCE is then proportional to the score's derivative, so squared environmental distinguishability is fourth order in the charge spacing. Equation5 is the familiar squared-log-curvature functional appearing in classical Fisher-information dissipation under heat flow. It is not SLD QFI for time translation and is not introduced as a new asymmetry monotone. The reversible-chain, Poincare, minmax and rare-killing arguments are established tools; their use in this exact operational reset and the resulting decay/prediction require priority qualification.

## 4. Explicit finite energy-conserving implementation premise

Equation1 can be realized with the SAME signal qubit emerging as the discarded charged bit B, and one fresh degenerate two-level pointer M initially in |0>. No extra coherent charged ancilla is necessary. In an interior total-energy block e, use logical basis |0,e>,|1,e-1> for S+R. Apply: (i) SWAP of this block's logical qubit with M; (ii) a real rotation on S+R taking logical0 to sqrt(p_e)|0,e>+sqrt(q_e)|1,e-1>; (iii) Hadamard on M and computational-basis pointer readout s. Complete the unitary on the logical1 pointer inputs by the orthogonal rotated state. At the lower singleton endpoint use the pointer Hadamard; at the upper endpoint apply pointer X followed by Hadamard, so its sign amplitude is s/sqrt2. That endpoint phase matters for coherences involving the highest charge. Reading M and tracing the outgoing S gives exactly1.

All these blocks have the same total bare energy e Delta and M is degenerate, so the full unitary commutes with H_S+H_R. Every finite-K block unitary has a finite Hermitian logarithm; choosing its branch and adding scalar offsets supplies bounded, stable finite-duration ideal generators. Section9 gives a stronger realization for a finite spin reference: SIX fixed kinds of low-degree covariant Hamiltonians suffice, without assuming charge projectors as available primitives. The target still encodes K prescribed reset angles, and no bound on compilation duration, number of switches or precision is proved. Generic Jaynes-Cummings sqrt(e) couplings and driven SNAP/displacement universality do NOT by themselves supply these gates without checking resources. Off-resonant spectator errors, higher levels and the controller's physical cost remain to be characterized on hardware.

The initial |c_L> is the one prepared asymmetry resource; its width is K Delta and its preparation is not free. Fresh null signals carry no asymmetry but have mean energy Delta/2. At the stationary populations, energy conservation gives mean outgoing B energy Delta/2 per trial. The unbiased sign pointer is a fresh clean DEGENERATE memory resource and must be read/disposed/reset or stored; the protocol is not a closed autonomous reusable laboratory clock and makes no universal zero-work claim. External switching and timing resources, coupling complexity and finite coherence times are not bounded by Theorem A. The qubit |+> or |-> used only in a terminal diagnostic carries the tested alternative coherence, not a replenishment during the null sequence.

## 5. A microscopic phase error invisible to the effects and population walk

Before discarding B, append the interaction

    H_err = - hbar chi N_R tensor |1><1|_B,
    U_phi = exp(i phi N_R tensor |1><1|_B), phi=chi tau.       (11)

This is a finite-dimensional bounded self-adjoint Hamiltonian on the stipulated K ladder, commutes with the bare energy, and can be made nonnegative by a scalar shift without changing its channel. It adds no phase-reference state. In a dispersive device such a term is a known effective interaction; whether11 is accurate across ALL occupied levels must be calibrated, not assumed from its name.

The Kraus operators become A'_(s,b)=exp(i phi b N_R) A_(s,b). Therefore EVERY effect A_s* A_s is unchanged for ANY input, and ALL null population transitions are unchanged. The stationary pi and reference energy width are unchanged too. Yet exactly

    T_phi = T0 + exp(i phi) T1.                              (12)

Thus the state, detection effects and calibrated population walk do not by themselves identify the longevity. A discarded-charge CONDITIONAL phase is an extra operational variable. It must not be confused with known linear reference phase rotation, which covariant dynamics can echo without contrast loss.

**Theorem B (finite calibration ceiling).** Define

    kappa_K=min_j 2 a_j b_j/(a_j+b_j)>0.

For arbitrary initial adjacent modes, any fixed phi,

    ||x_n||_1 <= ||x_0||_1 [1-kappa_K sin²(phi/2)]^n.        (13)

The same product bound holds for varying phases phi_t, even alternating signs. Intervening energy-diagonal phase corrections cannot undo this contraction. For the quartic profile, p_e,q_e>=1/17 on every interior sector, so a_j,b_j>=1/34 and kappa_K>=1/34 uniformly in K. Hence an uncorrected residual phase a fixed distance from2pi Z caps useful lifetime independently of K. To retain N proportional to L⁴ at fixed positive advantage it is NECESSARY that the residual phase be O(L^-2), or that it be canceled using additional information. This is an engineering condition for11, not a fundamental noise law or a sufficient guarantee against other errors.

Proof: off-diagonal magnitudes in12 equal those of T. Its diagonal magnitude obeys

    |a_j+exp(i phi)b_j|
       =(a_j+b_j)sqrt[1-4a_j b_j sin²(phi/2)/(a_j+b_j)²]
       <=a_j+b_j-[2a_j b_j/(a_j+b_j)]sin²(phi/2).

Thus each absolute column sum is <=1-delta_j-kappa_K sin²(phi/2). Apply the induced l1 norm successively. A diagonal unitary changes only the phases of x_j. More generally the first-mode trace norm is nonincreasing on average under covariant processing: definite-shift Kraus coefficients obey sum_l |a_(j,l)a_(j+1,l)|<=1 by Cauchy-Schwarz, and triangle handles coarse outcomes. Such processing cannot restore the lost budget while the uncorrected reset12 is still applied. This is the standard mode-norm monotonicity, not a new theorem about all noisy instruments.

Equation13 quantifies the microscopic residual coupling via the measurable chi tau; no phenomenological epsilon was fitted. For a=.25, for example, n<=log(C0/.5)/[-log(1-kappa_K sin²(phi/2))] is a necessary bound. Phases exactly2pi times an integer are harmless for this model. Recording the reset bit can also remove the error, as below.

## 6. Earliest discriminator: two null uses, echo, and one-bit recovery

Use the symmetric quartic profile. Reflection j->K-1-j exchanges T0,T1 and fixes w. Let

    C2=1^T(T0+T1)²w, B_K=1^T T0 T1 w>0.

Apply+phi after the first reset and-phi after the second, using12. Exactly

    C2_echo = 1^T T_(-phi) T_phi w
             = C2-4 B_K sin²(phi/2),                       (14)
    P_ideal-P_echo = 2 B_K sin²(phi/2).                    (15)

The echoed total coherence is real. Proof: expand the two matrices, and use reflection to equate the two equal-charge masses and the two cross masses. A one-use additional identity is C1_phi=exp(i phi/2) cos(phi/2) C1; it concerns this symmetric initial state, not a general multiplicative n-use law. In particular it is INVALID to assume C_n_phi=cos(phi/2)^n C_n from that identity alone.

If outgoing B is measured in ENERGY and its value b is used to apply exp(-i phi b N_R) before disposal, each corrected Kraus equals the ideal A_(s,b). Coarse-graining b then restores the ENTIRE ideal channel, not only a moment or one initial state. Both measurement and correction are covariant, with no extra retained quantum reference. They do require a measured bit, classical feedforward and calibrated control. Erasing/storing that record and its hardware backaction are real resources. An unknown independent dephasing source is not repaired by this record.

**Proposed three-arm test (not performed):** fix K=8 and the initial state4. Independently calibrate p_e using energy-basis transitions, and the conditional phase using adjacent-number Ramsey spectroscopy with B fixed in0 or1. Set phi=.6 radians per use in magnitude. In all arms, perform two independent I/2 null trials and discard sign records from the analysis, then a terminal balanced |+>/|-> discrimination. ArmA cancels phi before each discard. ArmB applies+phi,-phi and forgets b. ArmC applies the same echo but uses b to correct before discard. Measuring b but forgetting it in ArmB is equivalent to tracing B and makes readout overhead comparable.

Exact ideal-model predictions (synthetic, not raw data):

    P_A=P_C=0.964187330629826,
    P_B=0.923603981736024,
    P_A-P_B=0.040583348893802.                            (16)

For phi=pi/2 the predicted echo success is0.731836878230411, a much larger discriminator. A known reference-only linear phase produces NO echoed contrast loss, since it commutes with the covariant null channel. A reset-bit-independent dephasing model can reduce contrast but is NOT removed by the conditional correction. Thus all three arms distinguish a specific microscopic source of consumption, rather than simply fitting a shorter lifetime. Agreement validates this controlled channel mechanism, not the optimal quartic upper or a universal law of physical references.

For two independent Bernoulli arms, m repetitions per arm give simultaneous errors <=eta with probability>=1-alpha whenever m>=log(4/alpha)/(2eta²). Taking eta=(P_A-P_B)/4 and alpha=.05 gives21285 repetitions per arm for phi=.6 (650 for pi/2), BEFORE calibration/systematic errors. These are conservative Hoeffding counts, not actual measurements or a full three-arm confidence analysis. A three-arm simultaneous claim should use the corresponding union bound with6/alpha. Calibration and state preparation must be bounded below the predicted separation.

## 7. Error budget and precise physical blockers

Equation16 assumes no leakage outside0..K, the actual energy-conserving shaped instrument, the stated initial modes, and controlled11. Population calibration alone cannot certify these assumptions. Independently characterize adjacent-coherence response, pointer/reset readout errors, energy leakage, background dephasing and initial C0. The outgoing signal can serve as B, so no additional charged reset qubit is silently consumed; retaining any unmeasured controller coherence instead would change the resource model.

Higher-order dispersive terms F(N_R)|1><1|_B give adjacent phases phi_j=tau[F(j+1)-F(j)]/hbar. Then the EXACT replacement is T_F=T0+diag(exp(i phi_j))T1. The simple sine echo15 requires phi_j to be uniform within calibration error; otherwise use this matrix prediction. Heeres et al.1503.01496v1 Eq1 explicitly includes the leading conditional interaction and discusses measured higher-order corrections. Its coherent drives and displacements are not proof that the shaped covariant reset has been implemented without fresh asymmetry.

A conservative finite-use bound is useful for an actual test: if the per-use mode-map difference has induced l1 norm<=epsilon_T, initial mode error<=epsilon_0, then n-use C error is <=epsilon_0+n epsilon_T by telescoping contractive maps. If only root-amplitude reset errors are known, with max(|sqrt p-sqrt p_hat|,|sqrt q-sqrt q_hat|)<=eta, the mode-map difference is <=4eta. If |phi_j-phi|<=eta_phi, the extra error is <=eta_phi ||T1||_(1->1)<=eta_phi. Thus these systematic terms, plus terminal readout bias and binomial uncertainty, must be included, not absorbed into a fitted gamma. An imperfect b classifier also leaves a calculable residual; perfect record correction is an ideal limit, not a demonstrated device performance.

No identified public experiment implements the COMPLETE channel1 with the required repeated no-fresh-asymmetry resource accounting. The cited circuit experiments establish relevant calibrated dispersive/phase-control primitives, not this protocol. Missing empirical constraints are the charge-resolved complex reset transfer amplitudes, leakage and dephasing per cycle, duration/selectivity errors over the full chosen ladder, and the cost of the commuting controller. These are explicit reopening measurements. No experiment, reviewer contact, raw-data fabrication or hardware performance claim was made.

## 8. Evidence and significance boundary

The exact rational constants7, finite-K lifetimes and full Kraus checks are reproducible in check_physical_mechanism_2026-12-11_R1.py. New checks compare phase-modified Kraus effects, covariance, stationary populations, the complex mode matrix, echo identities, feedforward and column contraction. Spectral samples up to K512 support the profile theorem but do not prove it or provide certified integer thresholds at arbitrary K. They are synthetic model predictions only.

The historical quadratic reference-degradation result is not presumed to remain an open universal question. Poulin/Yard2007 already distinguish drift and fluctuations for polarized/unpolarized SU(2) sources; Ahmadi/Jennings/Rudolph2010 analyze selective records and corrective interactions using extra polarized particles. Catalytic coherence and no-broadcasting are also substantial prior art. Their exact physical premises differ from the fixed U(1) retained ladder and reset studied here. Neither analogy nor a bounded unsuccessful search clears priority. Closest optimized-control and phase-reference literature still requires qualification.

Potential contribution: a controlled law connecting a broad smooth reset class to a physical curvature leakage coefficient, plus a short phase/record discriminator and an explicit calibration ceiling. Achieved originality and significance remain unknown; informal same-session proofs only, no independent validation. The already reviewed sharp-exponent candidate remains unchanged and separately pending review. This packet does not reopen the degenerate budget route or certify a laboratory clock lifetime, universal energy cost or flagship-paper readiness.

## 9. Exact covariant spin-control realization with six simple generators

This finite-dimensional result removes a concrete implementation assumption without pretending to settle the controller-cost problem. Represent R as an ACTUAL irreducible spin J=K/2, so N_R=J_z+J has exactly0,...,K. It is not an oscillator truncated only in a simulation. For a collective atomic spin, preservation of this irreducible sector would itself require justification; no uncontrolled leakage into other spin sectors is included.

Let Z_S=|0><0|-|1><1|, sigma_+=|1><0| and sigma_-=sigma_+*. Let X_M,Z_M be pointer Paulis, with pointer bare Hamiltonian zero. Apart from the commuting bare drift H0=Delta(N_R+|1><1|_S), suppose one can switch real signed bounded coefficients of

    Z_S, X_M, Z_M,
    G_ex=sigma_+ J_-+sigma_- J_+,
    G_z=Z_S J_z,
    G_m=Z_S Z_M.                                  (17)

**Theorem C.** For each FIXED finite K, these controls implement the exact instrument1 for every p_e, by some finite-duration, finite piecewise-constant pulse sequence and the initialized stationary pointer of Section4. The same finite sequence works on arbitrary reference states, including coherence between total-energy sectors. No frequency-selective transverse coherent drive, approximate Trotter limit, prepared charge sector or extra coherent reference is assumed. All six generators commute with H0, are finite matrices on the full stipulated space, and have full self-adjoint domains. They are local couplings within the apparatus. Scalar time-dependent offsets can make each total Hamiltonian nonnegative; this does not bound its thermodynamic implementation cost.

Proof in the dynamical Lie algebra (irrelevant factors of i and nonzero real constants suppressed). On each interior total-charge block e=1,...,K, S+R is a logical qubit with

    G_ex|_e = g_e X_e,  g_e=sqrt(e(K+1-e))>0,
    G_z|_e = I/2 + d_e Z_e, d_e=e-(K+1)/2,
    Z_S|_e = Z_e.                                  (18)

The exchange vanishes on the two singleton endpoint sectors. Choose D=G_z+Z_S/3, which is an allowed linear combination. Repeated EVEN commutators ad_D^(2r)(G_ex) give, up to nonzero common constants,

    sum_e g_e(d_e+1/3)^(2r) X_e, r=0,...,K-1.      (19)

The K squared numbers (d_e+1/3)² are distinct: equality for e!=f would require d_e+d_f+2/3=0, but d_e+d_f is an integer. The Vandermonde matrix is invertible. Linear combinations therefore isolate EVERY X_e with zero action on all other charge sectors. Commutation with Z_S supplies Y_e, and [X_e,Y_e] supplies Z_e. Thus independent su(2) control of all interior logical qubits is present as an exact Lie-algebra statement.

Now [X_e,G_m] yields Y_e tensor Z_M; another logical commutator yields Z_e tensor Z_M. Global pointer X_M,Z_M and logical Paulis generate all nine cross products and all three logical Paulis in that block. Moreover

    [Z_e tensor X_M, Z_e tensor Y_M]
                   is proportional to P_e tensor Z_M,

because Z_e²=P_e is its block projector. This gives all three BLOCK-SELECTIVE pointer Paulis as well. These15 independent traceless matrices generate su(4) in block e, with no action on other sectors.

Subtract their interior components from global pointer X_M,Z_M to obtain (P_low+P_high) tensor X_M,Z_M. Subtract the interior logical-Z tensor Z_M terms from G_m to obtain (P_low-P_high) tensor Z_M. Linear combination isolates pointer Z_M separately at each endpoint; commutators with the endpoint-sum pointer X_M supply independent su(2) at each endpoint. Hence the reachable Lie algebra contains

    [direct sum_(e=1)^K su(4)] direct_sum su(2)_low direct_sum su(2)_high.   (20)

Relative charge phases require care. The specific interior block unitary (R_e tensor H_M)SWAP of Section4 has determinant-1. Multiply ONE UNUSED input column with pointer state|1> by-1. This changes its determinant to+1 without changing ANY column with pointer input|0>, hence without changing any physical Kraus operator. Do the same to the unused pointer|1> column of the lower endpoint Hadamard; the upper endpoint H_M X_M already has determinant+1. The desired physical isometry therefore has an extension in the EXACT product of special-unitary groups20, with its populated-column relative phases unchanged. Merely proving mixed-state controllability within a direct sum would not have settled these inter-sector phases.

For clarity on exact versus approximate reachability: with real signed piecewise-constant controls, finite products of the original one-parameter groups form the reachable subgroup. Its tangent algebra is the generated Lie algebra. One way to see the finite-product conclusion is to choose finitely many reachable conjugates of the original generators spanning this tangent algebra. Their exponential product map has surjective derivative at the identity, so the inverse/submersion theorem gives a reachable neighborhood in the connected analytic subgroup. Finite products of that neighborhood generate its entire connected component. Consequently20, and the specified special-unitary extension, are actually reachable; no limiting commutator simulation is being declared exact. This is established finite-dimensional Lie controllability, here applied with a complete phase-preserving isometry extension.

The bare drift commutes with all controls. Work in its interaction picture; after the finite control word, idle until the TOTAL duration is an integer multiple of2pi hbar/Delta. Bare charges are integers, so the drift phase is then exactly the identity on every sector. The additional idle time is less than one such period. Alternatively track the known covariant phase. No actual duration bound for the preceding word is supplied.

All operator domains here are full finite-dimensional spaces. Normalizing the spin generators to impose a fixed amplitude cap does not change their Lie algebra for a fixed K; it can enlarge the required duration. Natural exchange and longitudinal norms grow with spin size, so neither a fixed laboratory power nor a K-independent runtime is inferred from the existence proof. Negative controls, independent tunability of17, precise resonance/equal spacing and negligible environmental decoherence are explicit implementation premises. A platform with only one fixed coupling ratio is not silently included.

Schirmer/Fu/Solomon quant-ph/0010031v2 Theorem1 and Schirmer/Pullen/Solomon quant-ph/0503150v2 Theorem2/AppendicesA,B are closest established controllability machinery. The latter discusses direct-sum mixed-state controllability, for which relative block phases do not affect the specified states. Our populated input columns have inter-charge coherence, so the extension argument above is essential; no source theorem about block-diagonal states is automatically imported for them. No new Lie-control theorem is claimed. Numerical Lie closure for K1..5 and exact rational distinct-frequency checks support the displayed calculation but do not replace it.

This realization is a new route toward an actual experiment within this investigation, not a demonstrated device or a claim of cheap control. The remaining physical discriminator is to compile17 with measured pulse count/duration and verify that its cycle errors meet the phase/coherence bounds of Sections5-7. If this cannot be achieved before native decoherence, the abstract quartic use count may have little laboratory longevity benefit; that adverse outcome would be scientifically meaningful.
