# Arbitrary covariant detection: quartic lifetime on a nondegenerate retained ladder
2026-12-08 EST. Campaign role, GPT-6.2. Parent 5ef6f349b13de703f938f1c6c81de51287b04d2a; main ee1d237f49e655652d03122c6f107acb7639eb13. Zero additional spend, no VPS or manuscript. Task key Q-REF-001 O1/O2: remove fixed detection effects from arbitrary recovery theorem; compare virtual emission cut (exponential), forced averaging (not general), local mixing and weighted curvature (chosen). Stop at fixed nondegenerate ladder; degeneracy open. Material delta is assumption removal, not stationary variant. Governance update read before write; campaign role unchanged. Prior proofs: GENERAL_RECOVERY_QUARTIC_HARMONIC_2026-12-08.md at parent; main quartic lower audit REFERENCE_QUARTIC_LIFETIME_2026-12-08.md blob 8dce35bbc06e2348b4eaa8272c620c5f407ce6bd at 0195550030119070c1e40e146775e4415bdb453d.

## 1. Model and claim
Fresh qubit S energies 0,Delta, alternative |+>, null I/2, independent at each trial. All retained quantum memory is nondegenerate ladder j Delta, j=0..K, K>=1 fixed. Arbitrary covariant finite-outcome instrument on S+memory into same memory; binary acceptance from invariant recorded outcomes; arbitrary history-dependent choices, stationary independent ancillas, no extra retained quantum memory. Fine Kraus labels need not be observed. Intertrial covariant maps absorbed into instrument. Arbitrary initial density. Claim sum_t (E_null |A_t|)^4 <= (123/2)(K+1)^4, where A_t=eta_t-B_t conditional on past null history. Therefore N times with E A_t>=a>0 at most (123/2)(K+1)^4/a^4, including intermittent times. Prior stationary lower yields Theta_a(K^4) for fixed 0<a<1/2. Dependence on a unmatched. K=0 trivial. No claim arbitrary degeneracy or varying Hamiltonians.

## 2. Envelope and effect overlap
At each unnormalized null history use positive envelope x_i>=|rho_(i+1,i)|, i=0..K-1, zero extended, mass m<=1 initially by PSD. A definite-shift fine Kraus L_l maps |0,e> and |1,e-1> to |e-k_l> with complex coefficients c_(e,l),d_(e,l), zero for invalid indices. TP gives unit nonnegative amplitude vectors U_e=(|c_(e,l)|)_l, e=0..K, and V_e=(|d_(e,l)|)_l, e=1..K+1. Interior sum_l conj(c_(e,l)) d_(e,l)=0.
Unshifted alpha_(e,l)=x_e U_(e,l)U_(e+1,l), beta_(e,l)=x_(e-1) V_(e,l)V_(e+1,l), e=0..K. Terms outside input support zero. z_l=(alpha_l+beta_l)/2 translated by -k_l is fine output envelope. Coarse outcomes sum fine envelopes, dominate actual mode by triangle. Loss ell=m-sum_l ||z_l||_1=(1/4) sum_i x_i(||U_i-U_(i+1)||²+||V_(i+1)-V_(i+2)||²).
Define o_i=<U_(i+1),V_(i+1)> in [0,1], d=sum_i x_i o_i. Unnormalized |advantage|<=d/2: accepted cross effect sum conj(c)d has modulus <=min(sum_accept |cd|,sum_reject |cd|)<=o_i/2 by TP cancellation. Contract against adjacent rho; signal difference offdiagonal entries each 1/2, yielding real part. 

## 3. Harmonic mixing
P(x)=sum_i h(x_i,x_(i+1)), h(a,b)=2ab/(a+b), h(0,0)=0. P homogeneous, superadditive, translation invariant, 0<=P<=m. Prior recovery-only bound applies separately to the U branch and translated V branch, whose averaged losses equal ell: sum_l(P(alpha_l)+P(beta_l))/2>=P(x)-20ell. Define nonnegative G=sum_l[P((alpha_l+beta_l)/2)-(P(alpha_l)+P(beta_l))/2]. Child potential deltaP>=G-20ell, including coarse mergers.
For each pair i,i+1 and l, A=(alpha_i,alpha_(i+1)), B=(beta_i,beta_(i+1)). Harmonic Jensen gap J(A,B)=s_A s_B/(s_A+s_B)(A_1/s_A-B_1/s_B)^2, zero if either sum zero. In root coordinates sqrt J=min_(c in [0,1]) ||(f_c(sqrt A),f_c(sqrt B))||_2 with f_c(v)=v_1²/||v||-c||v||, f_c(0)=0. Each f_c 4-Lipschitz on nonnegative quadrant (gradient norm first term<=3, second<=1, extend continuously at 0). Hence sqrt J is 4-Lipschitz in concatenated roots.
For i=0..K-1 ideal pairs A0=(x_i,x_(i+1))*U_(i+1,l)^2, B0=(x_(i-1),x_i)*V_(i+1,l)^2. Geometric mean between its factors implies total squared root perturbation over i,l <=2 sum_i x_i(||U_i-U_(i+1)||²+||V_(i+1)-V_(i+2)||²)=8ell. Each edge counted at most twice; invalid endpoint multiplied by zero. G0=sum ideal gaps; actual restricted gap sum <=G. Minkowski sqrt G0<=sqrt G+4 sqrt(8ell).
Let q_i=(x_i-x_(i-1))/(x_i+x_(i-1)) or 0 for zero pair; C=sum_i x_i o_i²(q_i-q_(i+1))². Ideal pair sums >=x_i U² and x_i V², ratios differ by (q_i-q_(i+1))/2. Therefore J0>=x_i U² V²/(U²+V²)*(q_i-q_(i+1))²/4. CS over labels yields sum U²V²/(U²+V²)>=o_i²/2 by unit norms. Thus G0>=C/8 and sqrt C<=sqrt(8G)+32sqrt ell.

## 4. Weighted curvature
D=K+1. E=sum internal edges min(x_i,x_(i-1))(o_i-o_(i-1))². |o_i-o_(i-1)|<=||U_(i+1)-U_i||+||V_(i+1)-V_i|| implies E<=8ell, by matching weights to loss; E<=m as overlaps in [0,1]. Boundary min=0.
T=sum_edges o_hi² (x_i-x_(i-1))²/(x_i+x_(i-1)), hi the larger-x index (tie arbitrary), zero for zero pair. f_i=sqrt(x_i)o_i zero extended. Edge square <=2 o_hi² (sqrt x_i-sqrt x_(i-1))²+2 min(x_i,x_(i-1))(o_i-o_(i-1))². Dirichlet gap >=4/D² implies T>=2 sum x_i o_i²/D²-E.
Summation by parts S=sum_i x_i o_i²(q_i-q_(i+1))=sum_edges(x_i o_i²-x_(i-1)o_(i-1)²) q_i. Expand difference as larger-x overlap squared times signed x difference plus smaller-x times difference of overlaps squared. |q_i|<=1, |o_i²-o_(i-1)²|<=2|o_i-o_(i-1)|, CS and sum min<=m give S>=T-2sqrt(mE). Also S<=sqrt(m C). Using sum x_i o_i²>=d²/m, E<=m, obtain 2d²/(m^(3/2)D²)<=sqrt C+3sqrt(8ell). Combine with section 3: <=sqrt(8G)+(32+3sqrt8)sqrt ell. Square via (a+b)^2<=2a²+2b², divide by 4, round upward: d^4/(m³D^4)<=4G+900ell. Thus d^4/(m³D^4)<=4 deltaP+980ell, zero term when m=0. Uniform in profiles, no physical realizability required for inequality alone.

## 5. History tree
M_t total envelope mass, P_t total potential. M_0<=1, nonincreasing, 0<=P_t<=M_t. Sum losses generation=M_t-M_(t+1). Hölder sum_h d_h^4/m_h³>=(sum_h d_h)^4/M_t³>=(2 E_null |A_(t+1)|)^4; omit zero terms. Unnormalized history density trace is actual history probability, no conditional rescaling. Telescope: 16 sum_t (E_null |A_t|)^4 /D^4<=4+980=984. Lifetime <=61.5 D^4/a^4. Fixed relational a^-1 bound remains stronger there. Degenerate memory not covered; operator norms in place of scalar amplitudes do not automatically establish overlap/curvature inequality. Universal degeneracy-independent exponential upper unchanged.

## 6. Evidence and limitations
Executed deterministic JS diagnostic repeatedly in current connector session, latest successful run immediately before this commit, seed 20261208, K=1,2,3,4,8,16,32,64, 100 configurations per width, sparse and biased unit profiles, floating tolerance 1e-12. Not complete physical instrument simulation (magnitudes relax orthogonality), nested pairs not independent tests. Source and raw result:
```json
{
  "configurations": 800,
  "local_pair_label_checks": 1120000,
  "positive_overlap_cases": 776,
  "zero_loss_cases": 3,
  "max_mass_balance_residual": 7.997075224253081e-16,
  "max_root_error_ratio": 0.49999999999999994,
  "max_weighted_curvature_ratio": 0.014558945870373846,
  "min_dissipation_over_required": 1250.0000000000007,
  "status": "PASS"
}
```
Actually retrieved primary-source abstracts: Bartlett et al arXiv:quant-ph/0602069, DOI10.1088/1367-2630/8/4/058 (specific protocols); Lostaglio and Müller arXiv:1812.08214, PRL123 020403 (exact no-broadcasting); https://quantum-journal.org/papers/q-2023-11-06-1166/ (approximate catalytic simulation). No proof-level novelty clearance; no novelty claim for harmonic mean, CS or covariant Kraus decomposition. Same-agent derivation M3/N1, conditional S4-S5 potential, achieved unknown, no independent review. Next degeneracy or independent proof/priority clearance, no routine instrument variants. No publication.