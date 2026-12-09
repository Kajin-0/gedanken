# Local harmonic potential: quartic reference lifetime with arbitrary covariant recovery and observed outcomes
2026-12-08 EST session, GPT-6.2, one bounded investigation. Parent df8f775074cccf551f33e895da7f57e54e32a686; main de747c0d77d5e1494d696420bff4146a5c35bf66. Zero additional spending, no VPS, no manuscript, no frozen edits. Actual deterministic connector diagnostic executed twice. Evidence delta: arbitrary recovery charge shifts, arbitrary finite recovery Kraus multiplicities and retained recovery outcomes, instead of the prior two shifts and sign-only feedback. New common local potential; previous global Shannon argument not simply generalized. Competing routes: conditional Shannon entropy (fails for free splitting across disconnected coherence support), conditional variance (same difficulty), local harmonic pair functional (chosen). Stop at nondegenerate memory with specified maximal relational effects. Prior ADAPTIVE_QUARTIC_ENTROPY_LIFETIME_2026-12-08.md at parent blob 9b31b7c72473f276c592bd234cb887add161cb05 and main physical quartic lower REFERENCE_QUARTIC_LIFETIME_2026-12-08.md blob 8dce35bbc06e2348b4eaa8272c620c5f407ce6bd (pinned main 0195550030119070c1e40e146775e4415bdb453d) preserved. Q-REF-001 O1/O2 partial, no claim universal width upper.

## 1. Model and exact scope
Fixed nondegenerate ladder |j>, j=0,...,K, energies j Delta, Delta>0, K>=1. Fresh independent qubit S, |+> alternative vs I/2 null. Each trial implements the fixed relational sign effects E_s=M_s* M_s, s=+/-1, where
 M_s=1/sqrt2 sum_(e=0)^(K+1) |e>(<0,e|+s<1,e-1|)
 with invalid endpoint bras omitted. Intermediate nondegenerate total-charge ladder e=0,...,K+1. Effects sum I, interior rank-one projectors in each total-energy block, endpoint effects 1/2. Under null sign probability 1/2; conditional intermediate state is average of two isometric energy translations of input reference density, independent of sign. Adjacent coherence mode x_j has conditional evolution y_e=(x_e+x_(e-1))/2 with zero extension. Advantage A=eta-B=(1/2) Re sum_j rho_(j+1,j), B=1/2. 
After sign, allow ANY finite-dimensional covariant recovery instrument from intermediate to the retained nondegenerate ladder with arbitrary recorded invariant classical outcomes. Each outcome CP map, sum TP. Can adapt on complete past sign and recovery history and invariant randomization. Definite-shift Kraus operators have form L_l=sum_e a_(e,l)|e-k_l><e|, k_l integer, a zero if invalid output. Sum_l |a_(e,l)|²=1. Proof works if some Kraus labels not recorded; no unobserved Kraus labels supplied to actual controller. Arbitrary complex amplitudes and arbitrary initial mixed states. This class also includes any covariant instrument with the fixed sign effects E_s, even if not physically performed in two stages: every Kraus K_(s,l) vanishes on ker M_s since sum_l K* K=M_s* M_s. M_s is onto intermediate ladder, right inverse M_s^+ exists and respects energy. L_(s,l)=K_(s,l) M_s^+ gives K=L M_s and sum L*L=I. Kraus shifts preserved, and signs may have different recovery instruments. This factorization is exact, not an imposed extra measurement of charge. Only effects fixed; arbitrary covariant recovery allowed. Finite extra memory that is discarded can be incorporated in CP map; no extra retained degenerate quantum memory. No claim arbitrary detection effects, variable output degeneracy or unrestricted general instruments.
Claim sum_(t>=1) E_null |A_t| <= (21/4)(K+1)^4, thus N useful times with E A_t>=a bounded by (21/4)(K+1)^4/a. For fixed 0<a<1/2, prior stationary lower gives Theta_a(K^4) in this class. For K=0 trivial. Bounds cumulative in expectation, not conditional pathwise normalized advantage once recovery outcomes observed. No hardware or reset-energy estimate.

## 2. Positive envelope on history tree
Use unnormalized history states rho_h, trace null probability of history. At each node let nonnegative x_h dominate componentwise magnitudes of adjacent modes. Initially x_j=|rho_(j+1,j)|, m=sum x<=1 by PSD and Cauchy-Schwarz. Sign s gives scaled y/2; can equivalently analyze conditional sign averaging y with later sum weighted 1/2. For each fine recovery Kraus l, output positive envelope z_l at position e-k_l equals y_e r_(e,l) with r_(e,l)=|a_(e,l) a_(e+1,l)|; outside range zero. In each observed outcome group add these envelopes; actual mode bounded by triangle. Total child mass before sign weights m'=sum_l sum_e y_e r_(e,l)=m-ell, where 
 H_e=1-sum_l r_(e,l)=(1/2)sum_l (|a_(e,l)|-|a_(e+1,l)|)^2,
 ell=sum_e y_e H_e>=0.
H_e in [0,1]. All envelopes count actual null-history probabilities implicitly; no conditional success amplification. Sum mass across all histories decreases. Sum_h |unnormalized advantage_h| <= (1/2)sum_h m_h. Since trace rho_h is null probability, this bounds expected absolute conditional advantage. Arbitrary feedback applies nodewise. Sign and randomization weights handled by homogeneity.

## 3. Local potential and exact forced-averaging gain
Define h(a,b)=2ab/(a+b) for a,b>=0, h(0,0)=0. Let P(x)=sum_i h(x_i,x_(i+1)) with zero extension to all integers. h is nonnegative, homogeneous degree1 and concave (h=(a+b)/2-(a-b)^2/[2(a+b)], quadratic-over-linear convex); hence P homogeneous, concave, superadditive and translation invariant. 0<=P(x)<=m. Crucially if distant components are split into separate outcomes with no adjacent overlap, this potential is unchanged; Shannon entropy can be reduced by such a split without mode loss.
For x supported 0,...,K-1, y_i=(x_i+x_(i-1))/2. Write s_i=x_(i-1)+x_i and q_i=(x_i-x_(i-1))/s_i if s_i>0 else0. For i with x_i>0, both s_i,s_(i+1)>0. The exact Jensen gap for h on neighboring pairs (x_(i-1),x_i), (x_i,x_(i+1)) is
 h((x_(i-1)+x_i)/2,(x_i+x_(i+1))/2) - [h(x_(i-1),x_i)+h(x_i,x_(i+1))]/2
 = [s_i s_(i+1)/(s_i+s_(i+1))] (q_i-q_(i+1))²/4.
This follows by writing h=2s p(1-p) with p=first/s. If either pair sum zero gap0. Since s_i,s_(i+1)>=x_i, coefficient >=x_i/8. Sum all i (including boundaries):
 P(y)-P(x)>= (1/8)sum_i x_i(q_i-q_(i+1))².
Define J=sum_i (x_i-x_(i-1))²/(x_i+x_(i-1)) with zero pair0. Discrete summation by parts J=sum_i x_i(q_i-q_(i+1)). Cauchy gives gain>=J²/(8m) when m>0. Also J>=sum_i (sqrt x_i-sqrt x_(i-1))²>=4m/(K+1)² by Dirichlet sine gap 2(1-cos(pi/(K+1)))>=4/(K+1)². Therefore
 P(y)-P(x)>=2m/(K+1)^4.
This is a fourth-order uniform forced gain, rather than earlier second-order Shannon gain. No smoothness, positivity away from zero or stationarity of x assumed.

## 4. Recovery bound linear in lost mass (arbitrary shifts and observed branches)
For adjacent intermediate envelope values a=y_e,b=y_(e+1), let r_l=|a_(e,l)a_(e+1,l)|, s_l=|a_(e+1,l)a_(e+2,l)|. Write U_l=|a_(e,l)|, V_l=|a_(e+1,l)|, W_l=|a_(e+2,l)| (unit Euclidean vectors). Complete r,s to probability vectors by appending two distinct dummy labels carrying losses H_e,H_(e+1), with opposite dummy entry zero. Dummy contributions h=0. For a,b>0 exact harmonic split deficit is
 h(a,b)-sum_l h(a r_l,b s_l)
 = 2a²b²/(a+b)² sum_l (r_l-s_l)²/(a r_l+b s_l).
Zero terms omitted; if a or b zero deficit0. Identity follows via weighted variance of posterior probability a r/(a r+b s), or algebra. Cauchy on sqrt r,s gives (sqrt r+sqrt s)^2/(a r+b s)<=1/a+1/b, so deficit<=h(a,b) sum_l (sqrt r_l-sqrt s_l)^2.
On real labels sqrt r_l=sqrt(U_l V_l), sqrt s_l=sqrt(V_l W_l). Geometric mean lies between its factors, so |sqrt(UV)-V|<=|U-V| and |sqrt(VW)-V|<=|W-V|. Then sum real labels squared difference <=2||U-V||²+2||W-V||²=4(H_e+H_(e+1)). Dummy squared difference adds H_e+H_(e+1). Hence pair deficit<=5 h(a,b)(H_e+H_(e+1))<=10[a H_e+b H_(e+1)], since h<=2 min(a,b). Summing e gives
 sum_l P(z_l) >= P(y)-20 ell.
Translation invariance handles arbitrary shift k_l, including negative shifts and boundary truncation (invalid amplitudes zero). For outcomes that merge many l, superadditivity P(sum z_l)>=sum P(z_l); no assumption recovery label is recorded. Sign splitting by 1/2 and any classical mixing preserve the inequality by homogeneity. The recovery bound does not rely on row-stochasticity or a fixed common stationary distribution.

## 5. Common telescoping budget
For each parent history:
 sum_children P(x_child)-P(x_parent) >= 2m_parent/(K+1)^4 -20 ell_parent.
Sum across tree by generation. Let M_t=sum histories m_h at cut t, P_t=sum P(x_h) (0<=P_t<=M_t<=1), E_t=M_t-M_(t+1)>=0. Then P_(t+1)-P_t>=2M_t/(K+1)^4-20 E_t. Telescope n trials, sum E_t<=1 and P_n-P_0<=1, hence sum_(t=0)^(n-1) M_t <= (21/2)(K+1)^4. Taking n infinity and expected absolute advantage <=M_t/2 proves result. Works even if all fine labels recorded or adaptively forgotten; arbitrary allowed recovery outcomes. Also any additional covariant processing between trials on the same nondegenerate ladder has the recovery-only inequality P_after-P_before>=-20 mass loss, by identical local proof with no forced averaging. Such steps can be charged to same budget. No guarantee of pathwise bound for normalized state on rare successful branches. Scope requires fixed relational effects; arbitrary weak or charge-dependent detection effects may not force same averaging. For degenerate retained memory, scalar amplitude vectors no longer represent general Kraus blocks and the proof does not extend immediately. Universal exponential upper preserved.

## 6. Diagnostic and priority
Deterministic JS tests executed twice: arbitrary valid shifts from -K to K+1, two Kraus labels per shift, random sparse or biased charge profiles; all individual label branches and their coarse merging tested, plus switched merged evolutions. Floating tolerance 1e-12. The tree proof is analytic, not a simulation of all feedback histories. Actual output:
```json
{
  "single_step_inputs": 960,
  "switched_paths": 48,
  "switched_steps": 3840,
  "total_steps": 4800,
  "local_pair_checks": 78000,
  "branch_merging_checks": 4800,
  "min_forced_gain_over_bound": 4,
  "max_recovery_loss_over_bound": 0.0972391422418075,
  "max_mass_balance_error": 1.1102230246251565e-15,
  "max_positive_dissipation_violation": 0,
  "status": "PASS"
}
```
Indexed primary prior search Bartlett et al arXiv:quant-ph/0602069 (reference degradation); Dynamics of a quantum reference frame undergoing selective measurements and coherent interactions arXiv:1005.0798 (recorded vs averaged measurement records); A Class of New Metrics Based on Triangular Discrimination indexed https://www.mdpi.com/2078-2489/6/3/361. No novelty for harmonic mean, triangular discrimination, subgradient-free Jensen/Dirichlet identities or covariant shift Kraus representation. Candidate residual is local potential with linear loss bound and uniform quartic telescoping on arbitrary observed covariant recovery histories. No new proof-level priority clearance, independent review, or calibrated optimal constant. M3/N1 new extension; combined conditional S4-S5, achieved unknown. Next: either generalize to arbitrary detection effects without forced averaging, or examine degenerate memory where rank-one shift reduction fails. No routine recovery variants; independent audit before publication. 
