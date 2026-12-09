# Explicit finite Choi-target witness and falsification review
2026-12-08 EST session, GPT-6.2 same-agent review (not independent), $0 extra, no VPS. Parent 7560b9a7b5bd9f96c164d3e35028a6ee423129ff; observed main 991721d38454bb86054f8fac9c6269ecd2472e07. Q-RANK-001-O2/O3. No manuscript or frozen changes.

## Purpose and limits
Earlier master audit (327a574a4953f4c3f7b29100c2eded475c58c751, blob 1325dd72093105176533922badb1c77cf98086ae) and finite-test proof (7560b9a7b5bd9f96c164d3e35028a6ee423129ff, blob a1a454071d251c63e9c1c233b3fc7fbbae38c643) specify asymptotic model-dependent constants but no calibrated finite-resource discriminator. Instead of pretending to commission independent review, explicitly derive a finite, no-reference benchmark and audit critical assumptions. Evidence delta: finite operational certificate for one standard target, NOT a new universal rate or an independent validation of full theorem.

## Target and SOS separation
Indices i cyclic modulo 3; let F(x)=diag(2 x_i²+x_(i-1)²)-x x^T. Thus diagonal x_i²+x_(i-1)², offdiag -x_i x_j. This is the classical Choi non-SOS example (Choi 1975, Positive semidefinite biquadratic forms, LAA12, 95-100, DOI10.1016/0024-3795(75)90058-0; verify DOI before manuscript). Positivity directly: write a=x_0²,b=x_1²,c=x_2², principal 2x2 minors nonnegative by products of diagonal entries >=x_i² x_j²; determinant a²b+ac²+b²c-3abc>=0 by AM-GM. Tr F(x)=2||x||². No novelty for this positive map or generic SOS separation.

Use six unit directions w=e_i or w=(e_i+e_j)/sqrt2, i<j. For axes define H_i real symmetric, diagonal H_ii=1, H_(i+1,i+1)=1/4, H_(i-1,i-1)=4, offdiagonals H_ij=H_ji=-1 for j!=i, others zero. For pair define H_ij=2(E_ij+E_ji). Set L(G)=sum_w tr[H_w G(w)], b_w=5 axes,2 pairs, sum b_w=21, with ||H_w||op<=b_w by max absolute row sum.
For any SOS G(x)=L_amp(x)L_amp(x)* with row vectors l_(a,i) of its linear amplitude coefficients, expansion gives
 L(G)=||sum_i l_(i,i)||² + sum_{i<j} ||2 l_forbidden + (1/2) l_allowed||² >=0.
For each unordered i,j the vectors are l_(i,j),l_(j,i); exactly one has output row=input column-1 mod3 (forbidden). The other is allowed. Cross terms are 2 Re inner products and weighted norms as written, independent of complex env dimension. For target, each axis term 5/4, each pair term -2, so L(F)=-9/4. Hence for any SOS G, max_six ||G(w)-F(w)||_1 >=(9/4)/21=3/28. No optimization or numerical PSD inference. Exact certificate verified using integer scaled 9x9 Gram matrix.

## Direct finite linear inequality for reference-free receivers
Same full coherent source model r, ball radius R>0, neutral marked Poisson target Pi_F, arbitrary normal CPTP receiver after global twirl. Assume no supplied inter-number coherence (any charge-diagonal independent reference including arbitrary degeneracies allowed). Effective source dephased in total signal photon number, because each reference charge block is diagonal; independent reference can be absorbed into fixed CPTP receiver. For w unit and t real, let M(t,w) be receiver's subnormalized one-mark block at u=t w/sqrt(r), and Q(t,w)=r exp(t²) M(t,w). Then exactly
 Q(t,w)=sum_{n>=0} t^(2n) A_n(w), A_n>=0,
where A_n=(r/n!) times one-mark output on normalized |w^tensor n>; A_0 same for all directions and A_1(w)=T(ww^T) for a single CP map T. This remains true for arbitrary receiver and all photon sectors. For 0<t<=1, sum_{n>=2}t^(2n)A_n <= t^4 Q(1,w) in PSD order, because t^(2n)<=t^4 and Q(1,w)=sum A_n. Thus with b_w bounds,
 S = sum_w tr[H_w Q(t,w)]/t² + 21 tr Q(0)/t² + t² sum_w b_w tr Q(1,w) >=0.
Proof: one-photon contribution L(A_1)>=0; negative vacuum and high-count contributions bounded by the latter two positive terms using ||H_w||<=b_w. This is a single observable linear inequality for 13 predetermined settings (six directions at t and 1, common vacuum). No tomography of >1 mark sectors, no explicit optimized decision-game ancilla; measure H_w on one-mark sector (zero outside) and one-mark occurrence. Score Q includes known scaling r exp(t²), not postselection on detection. No assumption of a physical optical apparatus implementing the optimal channel.

For target Q_tar(t,w)=t² exp(t²(1-2/r)) F(w), Q_tar(0)=0. Fix t=1/10 and r>=max(2,1/R²) so all settings lie in ball. Target score
 S_tar=-(9/4) exp(.01(1-2/r)) + 42*.01 exp(1-2/r) <= -2.25+.42*3=-.99.
If each full or vacuum-plus-one-mark compressed output has half trace error <=eps, mark observable expectation error <=2 b_w eps and one-mark event probability error <=eps. Therefore |S-S_tar|<=r eps[2*21 exp(.01)/.01 +21/.01+21*.01 e] <=6384.63 r eps (exp(.01)<1.02, e<3). Since S>=0 and S_tar<=-.99,
 eps >= .99/(6384.63 r) > 1/(7000 r).
This explicit constant is conservative and valid for every finite r>=max(2,1/R²), not merely asymptotic. It is a sufficient lower-bound certificate, not the exact optimum; actual deficiency can be much larger. At r=10^3 lower ~1.43e-7, so experimental sample cost can be prohibitive. No claim of demonstrated hardware. Coherent supplied reference invalidates the exact number-sector expansion; the score is NOT a test of arbitrary W>0 or all-model asymptotic theorem. 
Alternative calibration possible by solving SDP for CP witness norm or optimizing t; not essential and do not claim optimal constants.

## Hostile review and priority
- Checked earlier finite witness proof's quotient interpolation step: midpoint cosine grid excludes t=0 for even M, all nodes |t_j|>=H/M; trig Bernstein via scalar dual gives sup <=2 max; derivative sampled at t_* separately, not assumed accurate off-grid. Finite source compression must preserve trace (replace overflow by vacuum), diamond/half-trace factors matter. Reopened Jenčová arXiv:1512.07016v2 Theorem4 p19 (zero-based18 screenshot actually retrieved) confirms factor 2 epsilon in trace norm and restriction to d_K² equiprobable auxiliary ensemble. Prior auxiliary-game existence valid in stated finite compression scope. Our explicit score concerns receiver outputs for W=0, not the optimal auxiliary guessing game.
- Source-reference phase independence and sign: upper uses independent supplied token, joint twirl, all channels invariant with neutral output, coarse orbit statistics independent of shared phase. Number measurement alone cannot resolve radial sign; previous middle tap uses same joint decoder, resolves sign relative to token. No contradiction identified from this check. Reference preparation, reset and device constraints not modeled; no physical low-total-energy claim. Cannot promote M5.
- Stronger claim that this inequality proves sharp reference width at all finite W is false: cross-sector coherences allow cancellations in the positive input polynomial. Do not extrapolate. Master theorem still concerns asymptotic existence with model-dependent constants and very large onsets.
- Literature search this cycle located Choi 1975 exact non-SOS example, Marvian/Spekkens arXiv:1312.0680 mode simulation, general hyperplane channel certification (Dall'Arno et al., Device-independent tests of quantum channels, 2017, PMC5378235). Last two indexed statements only, no new proof-level priority clearance. Generic separating hyperplanes and known Choi positivity are not candidate discoveries. Concrete number-sector calibration inequality and finite constant are subordinate evidence, not claimed major novelty. Master M4/N3 scoped candidate remains, achieved significance unknown, no separate-agent review. Explicit witness M3 pending independent check, S2-S3 potential as supporting result. Next: independent verification or genuinely new high-leverage question, not routine width variations; no publication without owner authorization. If separate agent unavailable, record blocker and do not pretend otherwise.

## Actual verification receipt
Executed deterministic JS verify() in connector runtime in this turn. Exact integer operations below 2^53, verified all 81 entries of 8 times the Gram matrix against 2 times sum of integer outer products, 500 integer quadratic vectors, exact target functional -9/4, row norm bounds, conservative scalar bound. Output:
```json
{
  "exact_gram_entries": 81,
  "integer_quadratic_checks": 500,
  "max_integer_error": 0,
  "target_functional": -2.25,
  "operator_norm_sum": 21,
  "score_upper": -0.99,
  "lipschitz_bound": 6384.63,
  "certified_r_times_error": 0.00015505988600748985,
  "rounded_down": 0.00014285714285714287,
  "status": "PASS"
}
```
Source check_explicit_choi_witness.js reproduces this output with Node. Algebraic certificate proof is load-bearing; sampled integer evaluations are redundant diagnostics, no full channel simulation or independent review. Determinant expansion also checked locally with SymPy (a²b+ac²+b²c-3abc).
