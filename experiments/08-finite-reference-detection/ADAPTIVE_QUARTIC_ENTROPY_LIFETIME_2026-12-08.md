# Common entropy dissipation: sharp quartic lifetime under adaptive nearest-shift resets
2026-12-08 EST session. GPT-6.2, one agent, zero additional expenditure, no VPS, manuscript or frozen edits. Parent 9137c6fb0e9f36438ba88d9ae5950523f7c78461; live main 83ca82f302a9f6c9297dd4c194f742ccb396df50. Material delta: remove stationarity and fixed reset profile from sharp quartic theorem; improve bound prefactor; genuinely common potential, not product of unrelated spectral gaps. Compare stationary resolvent (fails for switching), pointwise common linear potential (not justified), homogeneous entropy balancing diffusion against coherence loss (chosen). Stop at adaptive binary nearest-shift instrument family; general covariant instruments and other shift sets remain open. Read live governance and prior proof STATIONARY_QUARTIC_LIFETIME_UPPER_2026-12-08.md blob f5e19c5875dbd3ade7cc337ee09ae5e91dfa56ed at parent. Earlier physical stationary quartic lower main audit REFERENCE_QUARTIC_LIFETIME_2026-12-08.md blob 8dce35bbc06e2348b4eaa8272c620c5f407ce6bd, pinned main 0195550030119070c1e40e146775e4415bdb453d, preserved. No duplicate credit for lower. 
## 1. Exact theorem and physical restrictions
Reference fixed nondegenerate ladder energies j Delta, j=0,...,K, K>=1, fixed Hamiltonian and no extra retained quantum memory. Fresh independent balanced signal |+> alternative versus I/2 null. At each trial, given previous invariant sign history h and optional invariant classical randomization, choose arbitrary p_e in [0,1] for e=0,...,K+1, p_0=1,p_(K+1)=0, q_e=1-p_e. Apply same four-Kraus instrument FORM as stationary proof, with these new p:
 A_(s,b)=1/sqrt2 sum_e sqrt(p_b(e)) |e-b>(<0,e|+s<1,e-1|), p_0(e)=p_e,p_1(e)=q_e, b=0,1, s=+/-1, omit invalid indices.
Only sign s recorded; shift environment b discarded, NOT observed or retained. No other intervening quantum processing. Arbitrary starting density, arbitrary p changing each trial even by classical feedback on sign history. Under null both signs have probability 1/2 and identical conditional reference update for a given p. Advantage A_t(h)=eta_t(h)-B_t(h)=Re(sum_j rho_(j+1,j))/2, B=1/2. For this class,
 sum_(t>=1) E_null |A_t| <= 8(K+1)^4,
 and number of trials whose expected advantage >=a>0 <=8(K+1)^4/a, including intermittent useful trials. For fixed 0<a<1/2, maximum useful consecutive lifetime Theta_a(K^4) by prior physical stationary lower. Stronger pathwise absolute budget if arbitrary p choices along a fixed history. K=0 trivial. No claim arbitrary covariant instruments, observed shift labels, changing ladder, degeneracy, nonstationary ancillas, auxiliary retained modes, physical laboratory time, or reset cost. a dependence not sharp.

## 2. Exact split into forced averaging and reset
For complex adjacent modes x_j=rho_(j+1,j), null update T_p x as previous proof. To avoid phases and sign cancellation, dominate along each history by nonnegative vector x initially absolute adjacent mode, subsequently propagated with actual history-dependent nonnegative T_p. Then |rho_(j+1,j)(t)|<=x_j(t) componentwise, m_t=sum x_j(t)<=1 by substochasticity and initial positivity (sum sqrt(diagonal products)<=1).
Set u_e=sqrt p_e, v_e=sqrt q_e. Extend x by zero outside 0,...,K-1. Define y_e=(x_e+x_(e-1))/2 for e=0,...,K (averaging, mass m), and z_j=u_j u_(j+1)y_j+v_(j+1)v_(j+2)y_(j+1) for j=0,...,K-1 (reset). Expand coefficients to obtain exactly T_p x, including endpoints u_(K+1)=v_0=0. Let H_e=1-u_e u_(e+1)-v_e v_(e+1)=[(u_e-u_(e+1))²+(v_e-v_(e+1))²]/2 in [0,1]. Exact lost mass ell=m-sum z=sum_e y_e H_e. Thus m nonincreasing. Neither step assumes stationary reference populations or a stationary distribution. Both are classical positive-mode calculations, not additional accessible quantum operations.

## 3. Homogeneous Shannon entropy forced increase
Use natural logarithms, E(x)=-sum_j x_j log(x_j/m), E(0)=0, 0 log0=0. For K components, 0<=E(x)<=m log K. For m>0, normalize a=x/m and b=shifted x/m in K+1 coordinates (each mass1). Then E(y)-E(x)=m Jensen-Shannon(a,b). Componentwise, half f(A)+half f(B)-f((A+B)/2) with f(s)=s log s is at least (A-B)²/[4(A+B)] by binary Pinsker; equivalently (A+B)/2 times D(Bern(A/(A+B))||Bern(1/2)). The zero pair contributes0. Since (A-B)²/(A+B)>=(sqrt A-sqrt B)²,
 E(y)-E(x)>=1/4 sum_(e=0)^K (sqrt x_e-sqrt x_(e-1))².
Dirichlet nearest-neighbor discrete Laplacian on K sites with zero boundary has smallest eigenvalue 2(1-cos(pi/(K+1)))>=4/(K+1)². Applying to sqrt x gives
 E(y)-E(x)>=m/(K+1)².
This lower bound holds even when x has holes or mass<1.

## 4. Reset entropy loss: row-dependent log-sum, no inverse stationary weights
Let D=K+1, m>0, m'=m-ell. Apply log-sum convex inequality to each z_j with reference row weights p_(j+1)=u_(j+1)² and q_(j+1)=v_(j+1)² (sum1). Write alpha_j=u_j u_(j+1)y_j, beta_j=v_(j+1)v_(j+2)y_(j+1). Then
 z_j log(z_j/m)<= alpha_j log(alpha_j/(m p_(j+1))) + beta_j log(beta_j/(m q_(j+1))).
When denominator zero its corresponding numerator is zero, term defined as zero (or limit). Expand RHS using logs of y_e/m and the amplitude ratios, sum j:
 sum_j z_j log(z_j/m)
 <= sum_e (1-H_e)y_e log(y_e/m)
 + sum_e y_e [u_e u_(e+1) log(u_e/u_(e+1))+v_e v_(e+1) log(v_(e+1)/v_e)].
Boundary absent terms zero; zero amplitude times logarithm defined by continuity. Use log x<=x-1:
 bracket <=u_e(u_e-u_(e+1))+v_(e+1)(v_(e+1)-v_e)
 <=sqrt(u_e²+v_(e+1)²) sqrt(2H_e)<=2 sqrt(H_e).
Consequently total bracket contribution <=2 sqrt(m ell) by weighted Cauchy-Schwarz. This uses local column weights y_e, NOT weights from potentially large neighboring output; this is why naive row-sum entropy estimates are avoided. Loss of original entropy terms is sum_e y_e H_e log(m/y_e). Since H_e<=1, bound by sum_e ell_e log(m/ell_e)<=ell log(D m/ell), where ell_e=y_e H_e and use concavity (zero loss interpreted by limit). Finally E(z)=-sum z log(z/m)+m' log(m'/m), with m' log(m'/m)>=-ell (including m'=0). Thus
 E(z)>= E(y)-2 sqrt(m ell)-ell log(D m/ell)-ell.
For 0<=ell<=m, ell log(m/ell)<=(2/e_math) sqrt(m ell) since max_(0<=v<=1) sqrt(v) log(1/v)=2/e_math. Combine sections3 and4:
 E(z)-E(x)>=m/D² - (2+2/e_math) sqrt(m ell) -(1+log D)ell.
The SAME homogeneous entropy works for every p; no differentiability or p interior assumption. This is the decisive common dissipation law. It is not an entropy monotone per step: diffusion and reset compete, and the bound accounts for actual coherence consumption. It is not the von Neumann entropy of the physical reference.

## 5. Telescope arbitrary products, cumulative bound
For any finite sequence of profiles, let S_n=sum_(t=0)^(n-1)m_t, ell_t=m_t-m_(t+1)>=0. Sum inequality; sum ell<=1, sum sqrt(m_t ell_t)<=sqrt(S_n). E(x_n)<=log K, E(x_0)>=0. Hence
 S_n/D² <= (2+2/e_math) sqrt(S_n)+1+log D+log K.
Since D>=2, 1+log D+log K<=D² (e.g. 1+2log D<=D²). Put X=sqrt(S_n)/D². Then X²<=(2+2/e_math)X+1, implying X<4 (positive root <4). Therefore S_n<=16D^4 for every n and monotone limit sum_t m_t<=16D^4. With |A_(t+1)|<=m_t/2 obtain sum absolute advantages<=8D^4 along every path. A classical feedback protocol simply selects a possibly different sequence along every history; pointwise inequality holds for every such sequence, including history-conditioned random choices, since sign-only conditional null update is deterministic given p. Take expectation, Tonelli; if E A_t>=a then E |A_t|>=a. Covers arbitrary intermittent useful times; no fixed-horizon denominator and no artificial postselection. Does NOT extend automatically to observed b or other ancillary outcomes, since their conditional update may break forced averaging. For fixed a<1/2, prior stationary quartic lower is available as special case. Previous stationary all-spectrum theorem remains useful for relaxation spectrum, although common entropy supersedes its lifetime prefactor.

## 6. Diagnostics and priority
Actual deterministic connector JS verify executed twice this session; checks exact split mass accounting, forced entropy spreading, reset bound and total common inequality with sparse x, exact boundary probabilities, random and state-feedback switching, flat/strongly varying profiles and stationary quartic envelope. Floating checks, absolute tolerance 1e-12, not an exhaustive proof or full quantum-channel simulation. Near-zero mass skipped for ratio comparisons only, not mass-balance checks; actual output:
```json
{
  "single_step_cases": 2250,
  "adaptive_paths": 144,
  "adaptive_steps": 43200,
  "stationary_steps": 7000,
  "total_entropy_checks": 52450,
  "profiles_with_exact_interior_zero_or_one": 709,
  "max_positive_common_inequality_violation": 0,
  "min_smoothing_over_mass_gap": 2.7725887222397807,
  "max_reset_loss_over_bound": 0.6194617712706396,
  "max_sampled_cumulative_budget_fraction": 0.01331428023138238,
  "max_mass_balance_residual": 4.365648467730132e-15,
  "status": "PASS"
}
```
Primary indexed search: Bartlett, Rudolph, Spekkens, Turner, Degradation of a quantum reference frame, arXiv:quant-ph/0602069 / DOI10.1088/1367-2630/8/4/058, and Poulin/Yard-related directional reference literature including Dynamics of a quantum reference frame undergoing selective measurements and coherent interactions, arXiv:1005.0798 / DOI10.1103/PhysRevA.82.032320 (verify authors before external use; indexed abstract only this cycle). Previous proof-level Bartlett comparison retained. Search does not establish novelty or that general problem remains open today. Log-sum, Pinsker, discrete Laplacian, entropy inequalities standard; candidate contribution is common coherence-loss/entropy balance and sharp adaptive quartic scaling for this exact instrument family. M3/N1 new upper, conditional S4-S5 combined potential, achieved unknown. No independent review or publication. Next decisive extension: arbitrary covariant post-measurement recovery, including multiple charge shifts and/or observed recovery labels. Need new inequality, not assume row weights sum1 as above. General width exponential upper remains. No routine profile variants; if no extension leverage, consolidate and pursue independent/priority assessment.
