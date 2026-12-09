# Sharp square-root obstruction for degenerate harmonic recovery, and exact zero-SLD-cost detection
2026-12-08 EST. Campaign role, GPT-6.2. Parent 5fdb53e5bd6948d5c0d836687aacdcbf3bcd4f9c. Main portfolio and question reviewed through 80d905500be01518ee866d9f15c84d7cafe89b0c. No additional spending, VPS or manuscript. Q-REF-001 O1/O2. Prior DEGENERATE_HARMONIC_RECOVERY_2026-12-08.md at parent blob 4269619b4de25caf96e7601b10b7916352ed5eae; nondegenerate quartic theorem 3915ce90c34e0139da900f0465031adca96c8639; REPEATED_USE_CONSUMPTION.md and SPECTRAL_WIDTH_LIFETIME.md retained. Competing routes: improve operator recovery penalty to linear (falsified); plain SLD budget (falsified); regular QFI or geometric chi-square (unresolved). Stop at two exact obstructions. No new lifetime exponent. Material delta is sharpness of recovery stability and operational falsification of alternative budget.

## 1. Physical counterexample
Three charges 0,1,2 with internal dimension4 each (system qubit and invariant flag). Define
 A_+=(1/4)[[3,1],[1,1]], A_-=(1/4)[[3,-1],[-1,1]],
 B_+=(1/4)[[1,1],[1,3]], B_-=(1/4)[[1,-1],[-1,3]].
All trace1, determinant1/8, positive definite. Set A=A_+ directsum A_-, B=B_+ directsum B_-.
 rho=(1/8)[[A,A,0],[A,A+B,B],[0,B,B]].
Positive as sum of two positive embedded blocks |0+1><0+1| tensor A and |1+2><1+2| tensor B (unnormalized ket sums); trace1. Adjacent modes X0=A/8, X1=B/8; total mass m=1/2.
For h_Q(C,D)=2 min_effect Tr[C Z^2+D(I-Z)^2], both sign blocks have unique optimizer Z=diag(1/4,3/4), because (A_s+B_s)Z+Z(A_s+B_s)=2 B_s. Hence h_Q(A_s,B_s)=3/4 and P_Q=3/16.
Apply a controlled real rotation R_theta^T on charge0, flag+ only; R_theta=[[cos theta,-sin theta],[sin theta,cos theta]]. Then discard flag (pad stationary |0> if desired). This is a deterministic covariant CPTP recovery, independent of asymmetry resources. At the shared middle charge the initial canonical endpoints are unchanged by the controlled unitary. Output modes Y0=(A_+ R_theta+A_-)/8 and Y1=(B_++B_-)/8. Set Y=A_+ R_theta+A_-, A0=diag(3/2,1/2), B0=diag(1/2,3/2). det Y>0 for sufficiently small theta. For real 2x2 positive determinant, nuclear norm squared equals (Y11+Y22)^2+(Y12-Y21)^2. Here trace=1+cos theta, skew difference=-sin theta, so ||Y||_1=2 cos(theta/2). Exact ell=(1-cos(theta/2))/4=theta^2/32+O(theta^4).
Let C(theta)=sqrt(YY^T), C(0)=A0. Differentiating C^2=YY^T at zero gives C'_11=Y'_11=1/4, C'_22=Y'_22=-1/4. h_Q(C(theta),B0) smooth near zero (PD Sylvester solution); derivative 2 Tr[Z^2 C'(0)] =2[(1/16)(1/4)+(9/16)(-1/4)]=-1/4, optimizer derivative vanishes by stationarity. Homogeneity gives P_out=3/16-theta/32+O(theta^2). Therefore drop/sqrt ell tends to 1/sqrt32 and drop/ell diverges. For every beta>1/2, drop/ell^beta diverges. No uniform inequality P_out>=P_in-C ell^beta for beta>1/2 even fixed K=2, d=4, single deterministic channel family. Square-root exponent in prior bound sharp, not constant. Does not rule out different potentials or joint loss budgets; NOT superquartic lifetime witness.

## 2. Physical detector with exactly zero SLD QFI loss in every null outcome
Memory qubits A,B have gaps g>Delta and Delta, respectively (g=m Delta integer m>=2 for ladder). Width W=g+Delta, four distinct occupied energies. Let c=Delta/g,s=sqrt(1-c^2),p=(1+c)/4,q=(1-c)/4.
 |psi> = sqrt(q)(|00>+|11>)+sqrt(p)(|01>+|10>).
Both reduced qubit states (I+s sigma_x)/2. Initial pure memory F_Q=4 Var(H_A+H_B)=2p(g-Delta)^2+2q(g+Delta)^2=g^2+Delta^2-2g Delta c=g^2-Delta^2 (hbar=1). Reduced A QFI=g^2 s^2=g^2-Delta^2, reduced B QFI=Delta^2 s^2>0. Partial trace B preserves QFI without recovering state.
Actual fresh signal S gap Delta, alternative |+>, null I/2. Projectively measure S,B in invariant basis |00>, psi_+=(|01>+|10>)/sqrt2, psi_-=(|01>-|10>)/sqrt2, |11>. Record all four labels; accept iff psi_+. Discard S,B and retain A, resetting B to stationary |0> if fixed retained Hamiltonian required. Covariant instrument, no fresh asymmetry. Null probabilities all 1/4. Define v0=(sqrt(q),sqrt(p))^T,v1=(sqrt(p),sqrt(q))^T (norm squared 1/2). Unnormalized A outputs under null: v0 v0*/2, rho_A/4, rho_A/4, v1 v1*/2. Normalized endpoint pure states have offdiagonal 2sqrt(pq)=s/2, same as sign outputs rho_A. For any qubit gap g phase SLD QFI=4g^2 |rho01|^2 (Bloch derivative perpendicular to Bloch vector; holds pure too). Hence EVERY recorded null outcome retains exactly g^2-Delta^2. False-alarm B=1/4, alternative eta=(1+s)/4, advantage s/4. At g=2Delta, a=sqrt3/8≈0.216506, QFI=3Delta^2. As g→infty advantage approaches1/4. Strictly positive one-step SLD loss at fixed positive advantage cannot be universally required, even for nondegenerate memory at W>=3Delta, with branchwise accounting. Remaining memory A has only gap g and NO frequency Delta mode; cannot detect another fresh Delta signal usefully without more asymmetry. No catalysis, no repeated-use witness. Total timing sensitivity is not equivalent to signal-resolved resources. This does not contradict earlier zero-miss consumption law (eta<1), narrow-span law, nondegenerate quartic candidate, or asymmetry no-broadcasting. Not a counterexample to regular QFI consumption or frequency-resolved budgets.

## 3. Evidence
Exploratory SymPy rational expressions and NumPy SVD checks executed in container. Deterministic JS diagnostic executed repeatedly with final source below: 30 exact BigInt rotation identities, 9 small-angle tests, 13 exact QFI numerator identities, 52 actual conditional outputs computed by Born vectors, all pass. Finite checks not independent proof; no lifetime simulation.
```json
{
  "exact_rational_rotation_cases": 30,
  "rotation_asymptotic_cases": 9,
  "rotation_rows": [
    {
      "theta": 0.19933730498232408,
      "loss": 0.0012407024475027163,
      "potential_drop": 0.006894919053275217,
      "drop_over_loss": 5.557270453647688,
      "drop_over_sqrt_loss": 0.1957471070924392
    },
    {
      "theta": 0.0599820097137558,
      "loss": 0.00011242411940831073,
      "potential_drop": 0.0019343148105830377,
      "drop_over_loss": 17.20551444621809,
      "drop_over_sqrt_loss": 0.1824304837931974
    },
    {
      "theta": 0.019999333373330475,
      "loss": 0.000012499062578118167,
      "potential_drop": 0.0006316246416014359,
      "drop_over_loss": 50.533761044384825,
      "drop_over_sqrt_loss": 0.17865712610593557
    },
    {
      "theta": 0.005999982000097199,
      "loss": 0.0000011249924063069529,
      "potential_drop": 0.00018809723146917534,
      "drop_over_loss": 167.19866766625375,
      "drop_over_sqrt_loss": 0.17734036904595935
    },
    {
      "theta": 0.0019999993333337336,
      "loss": 1.2499990625007808e-7,
      "potential_drop": 0.00006256639058910274,
      "drop_over_loss": 500.53150011113433,
      "drop_over_sqrt_loss": 0.1769645426013436
    },
    {
      "theta": 0.00019999999933333334,
      "loss": 1.249999990625e-9,
      "potential_drop": 0.0000062506640468584784,
      "drop_over_loss": 5000.531274990767,
      "drop_over_sqrt_loss": 0.17679547804108617
    },
    {
      "theta": 0.000019999999999333336,
      "loss": 1.2499999999062503e-11,
      "potential_drop": 6.250066406643384e-7,
      "drop_over_loss": 50000.531256897106,
      "drop_over_sqrt_loss": 0.17677857356678017
    },
    {
      "theta": 0.0000019999999999993333,
      "loss": 1.2499999999990624e-13,
      "potential_drop": 6.2500066400073e-8,
      "drop_over_loss": 500000.531200959,
      "drop_over_sqrt_loss": 0.17677688310447073
    },
    {
      "theta": 1.9999999999999933e-7,
      "loss": 1.2499999999999907e-15,
      "potential_drop": 6.250000628149621e-9,
      "drop_over_loss": 5000000.502519734,
      "drop_over_sqrt_loss": 0.1767767130633918
    }
  ],
  "max_nuclear_norm_error": 4.440892098500626e-16,
  "exact_qfi_identity_cases": 13,
  "physical_detector_configurations": 13,
  "conditional_outcomes_checked": 52,
  "max_relative_qfi_error": 3.3339248598714373e-16,
  "max_null_probability_error": 1.1102230246251565e-16,
  "max_advantage_error": 2.498001805406602e-16,
  "status": "PASS"
}
```

## 4. Prior art and limits
Retrieved primary sources: Marvian and Spekkens arXiv:1812.08766 (2020 revised), Eq.6 pure-input tradeoff and Lemma4; read full text and p4 screenshot. Gao, Li, Marvian, Rouze arXiv:2302.02341, Prop1.1 generic SLD sufficiency failure, Thm1.6 exact asymmetry recoverability via regular QFI for full-rank states; explicitly notes prior pure-to-mixed SLD preservation. Zhang, Li, Luo PRA111 062423 (2025), DOI10.1103/538y-43nf, abstract on WY no-broadcasting. Generic SLD recoverability failure and nonadditivity not new. New contribution candidate is explicit detection-specific zero-cost example and sharpness of chosen operator potential loss exponent. No proof-level novelty clearance. M3/N1, conditional standalone S2-S3, achieved unknown; central S4-S5 potential unchanged. Do not continue seeking linear penalty for P_Q or plain SLD budget. Operator mixing gain unresolved; even with fourth-order gain, square-root penalty would yield only hypothetical eighth-order by elementary telescope. Next consider a different dimension-independent frequency-sensitive invariant with explicit width constants (geometric chi-square relative to twirl, regular QFI or other), or park for independent audit. General exponential upper and nondegenerate quartic candidate unchanged. No promotion/manuscript.
