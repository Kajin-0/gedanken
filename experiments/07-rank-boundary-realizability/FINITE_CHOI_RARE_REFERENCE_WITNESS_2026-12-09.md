# Explicit finite-gain Choi witness under arbitrary rare reference coherence
2026-12-09 EST. Q-RANK-001 supporting consequence/reproducibility, campaign role. GPT-6.2, same-model proof-exposed, not independent review. Parent 00e842e0f3759c793c6886cbdcf4d8a1e0041c35; main 728edc358299d7f3b863b8f32da55452a6a9d67e. $0/VPS0. Live handoff has no returned JWR-1 review. Rather than duplicate theorem audits, close a quantitative consequence absent from the previously established reference-free 13-setting witness. Keep JWR-1 immutable and its reviewer task unchanged. Not a new universal rate or a flagship theorem extension.

## 1. Scope and prior witness
Fixed Choi F(w)=diag(2 w_i²+w_(i-1)²)-ww^T with cyclic indices, equivalent to diagonals w_i²+w_(i-1)² and offdiag -w_i w_j. Positive by classical Choi determinant/minor argument, non-SOS. Tr F(w)=2 on unit directions. Six w=e_i or (e_i+e_j)/sqrt(2), i<j. For axes, H_i diagonal entries 1 on i, 1/4 on i+1, 4 on i-1; H_ij=-1 for j!=i on row/column i, other offdiagonals zero. For pair directions H_(i,j)=2(E_ij+E_ji). Bounds b_w=5 (axis), 2 (pair), sum 21. The prior EXACT witness in EXPLICIT_CHOI_FINITE_WITNESS_2026-12-08.md proves for all CP Grams G, sum_w tr(H_w G(w))>=0 by expansion as sum of squared linear coefficient vector combinations, while sum_w tr(H_w F(w))=-9/4. Reuse this result, not new novelty or independent verification. The finite reference-free inequality below follows directly and is reproduced to clarify scope.

Fix r>=max(2,1/R²), real control u=t w/sqrt(r), t in {0,1/10,1}. Common vacuum setting plus six directions each at t and 1 gives 13 settings. Let t=1/10, h=t²=1/100. For a charge-zero subnormalized supplied reference state with trace<=1, write its one-mark output M0(t,w). Define Q0(t,w)=r exp(t²) M0(t,w). Because joint twirl fully dephases signal for any charge-zero reference, Q0(t,w)=sum_(k>=0)t^(2k) A_k(w) with positive A_k; A_0 common across directions, A_1(w) a single CP Gram, including subnormalization. For t<=1, higher terms <=t^4 Q0(1,w) in PSD order. Thus
S(Q0)=sum_w tr[H_w Q0(t,w)]/t² +21 tr Q0(0)/t²+t² sum_w b_w tr Q0(1,w)>=0.
Proof: CP witness nonnegative on A_1, negative contributions from vacuum and k>=2 bounded by last two nonnegative terms using operator norms b_w. Homogeneity of score is crucial: no normalization by success probability or by vacuum-reference population.
For target Qtar(t,w)=t² exp(t²(1-2/r)) F(w), Qtar(0)=0:
S(Qtar)=-(9/4)exp(h(1-2/r))+42 h exp(1-2/r)<=-9/4+42h*3=-99/100, for all r>=2 using e<3.

## 2. Rare-reference perturbation bound weighted by actual output occupancy
Let rho be any independent reference with nonvacuum q=Pr(N!=0)<=p, arbitrary width and degeneracy. Purify as f, split f=f0+f1 using charge-zero reference projection on the supplied system (purification label unchanged). Then ||f1||²=q. Stinespring contraction V to one-mark output includes twirl total-charge labels, receiver and purification environment, so A(t,w)=V[|tw> tensor f], A0=V[|tw> tensor f0], C=A-A0, ||C||<=sqrt(q). One-mark blocks M=partialtrace A A*, M0=partialtrace A0 A0*. The projected state is subnormalized, charge-zero, exactly the admissible input for S(Q0)>=0. No receiver access to the purification is required. For rank-one outer products and partial trace contractivity,
||M0-M||_1<=2||A|| ||C||+||C||²<=2 sqrt(p tr M)+p.
This is the crucial stronger estimate near vacuum: the cross term is suppressed by actual one-mark occupancy. A state-independent D(rho,rho0)<=sqrt(p) bound would only certify p=O(r^-2), not the correct rarity threshold scale O(r^-1).
Assume full output half-trace error at all 13 settings <=eps; same proof if error is tested only after CPTP compression preserving one-mark and sending all else to vacuum. Then ||M-Mtar||_1<=2eps and |tr M-tr Mtar|<=eps, with tr Mtar=(2t²/r)exp(-2t²/r)<=2t²/r. At vacuum tr M<=eps and tr M0<= (sqrt(eps)+sqrt(p))². Put X=r eps, Y=rp. Hence
r ||M0(t,w)-Mtar(t,w)||_1<=2X+2sqrt(Y(2t²+X))+Y,
r |tr M0(1,w)-tr Mtar(1,w)|<=X+2sqrt(Y(2+X))+Y,
r tr M0(0)<=(sqrt(X)+sqrt(Y))².
Using e^h<1.02, e<3, and the b_w norm bounds in S, this gives
S(Q0)-S(Qtar)<= B(X,Y)
= (21*1.02/h)[2X+2sqrt(Y(2h+X))+Y]
 + (21/h)(sqrt(X)+sqrt(Y))²
 + 63h[X+2sqrt(Y(2+X))+Y].
Since S(Q0)>=0 and S(Qtar)<=-.99, necessarily B(X,Y)>=.99.
This is an explicit finite resource/error tradeoff for this fixed target, any reference width, arbitrary normal channel. Valid also when rho chosen as function of r. No postselected metric. It follows from one-mark blocks only; do not interpret as full-state reconstruction.

## 3. Certified constants and interpretation
B is nondecreasing in X,Y>=0. At X=1/14000, Y=1/2000000, replace sqrt(Y(2h+X)) by 101/10^6, sqrt(X) by 85/10^4, sqrt(Y) by 71/10^5, sqrt(Y(2+X)) by 1001/10^6. Each squared upper bound exceeds its exact rational radicand. Then
B<=183838437/200000000 = .919192185 < .99,
strict gap 14161563/200000000=.070807815.
Therefore for r>=max(2,R^-2), p<=1/(2e6 r) implies eps>1/(14000r) at at least one of the 13 settings (optimal uniform infimum >=1/(14000r)). This is a conservative SUFFICIENT threshold, not sharp constants or a necessity for all p. No constraint on W. At r=1000, p<=5e-10, eps>=7.142857e-8, so direct sampling may be prohibitive. No demonstrated hardware or sample-size guarantee. This verifies a finite boundary regime of the lower-bound prediction; neither checks the logarithmic regime at large rp nor establishes the upper construction. Do not use it to upgrade M/N/S or infer independent confirmation.

## 4. Actual evidence and source recheck
Executed local container command python /mnt/data/gedanken_rare_witness/check_rare_witness.py | tee /mnt/data/gedanken_rare_witness/stdout.json, output PASS; exact Fraction arithmetic, 7 asserted inequalities/equalities, 4 square-root majorants and final strict margin. Source SHA256 41e189e026895f83efb9c29b516757aa034179b592dce6a52d4a03a5412a2e32, raw stdout SHA256 62421eb1fbd829b2c0c039e21f09da5b90d961cec53238e55b840db7c19f1423, adjacent source/output. This checks finite constants, not the mathematical projection argument or a channel optimization. 
Current-turn primary source recheck: https://arxiv.org/pdf/2603.13954, Klep–Magron–Schötz v1 dated 14 Mar 2026. Actual full PDF retrieved and rendered printed pp2–3 inspected; Theorem1 eqs1–2 and Theorem2 eqs4–6 confirm explicit degree expression for fixed 0<=tau<1 and qualitative-only degree at tau=1. Previous direct certificate comparison remains valid only for its specified unrescaled polynomial amplitude. No fresh proof-level comparison of other sources or broader priority clearance.
Disposition: support for finite mathematical consequence, not independent verification. Main JWR-1 proof and prompt unchanged, no review received or launched; M4 scoped internal/N2, conditional S4–S5, achieved unknown. Publication NO-GO. No further low-impact finite variants or same-model audits without concrete defect. Next substantive action is integrate revision-bound referee report; no authorized fresh independent reviewer runtime available in this session. 
