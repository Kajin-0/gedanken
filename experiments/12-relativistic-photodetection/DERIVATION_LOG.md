# Dated scientific log
## 2026-12-09 — RPD-01
Selection: direct sharp local testing law vs optical identifiability inverse problem vs measurement thermodynamics. Choose first as bounded mathematical attack; others prospective. No equivalence proved. GPT-6.2 same-session derivation, zero new expenditure, CPU/inference time not measured.
Prior art: read Falcone–Conti arXiv:2509.11599v1 HTML (PRD DOI 10.1103/ydmg-5vjm), local effects and commutant triangle bound, and arXiv:2601.10354v1 HTML eqs 1–13, coherent states and geometry. Existing bounds not necessarily sharp. Related single-particle Rindler PhysRevA.107.L030203 abstract only. Standard Neyman–Pearson and Reeh–Schlieder are not novelty. arXiv:2607.08760 and 1311.4722 abstracts flag testing-region and reverse-test prior art. No exhaustive priority audit.
Proof: Omega=sqrt(1-q) sum_{n>=0} q^(n/2)|n,n>, 0<q<1. P0(n)=(1-q)q^n. Alternative sqrt(1-q) a_R†Omega has reduced P1(n)=n(1-q)^2 q^(n-1) for n>=1, zero at n=0. Both commute, arbitrary right effect equivalent to its number-basis diagonal. Likelihood ratio n(1-q)/q strictly increases. Neyman–Pearson gives threshold n>=m with boundary randomization. Sum geometric tail: p=q^m and eta=q^m[1+m(1-q)/q] for integer m>=1. eta(0)=0, eta(p)=1 for p>=q; interpolate linearly between adjacent thresholds. For fixed q, m=log(1/p)/log(1/q)+O(1), so eta~[(1-q)/(q log(1/q))] p log(1/p). At p=q, eta=1, so q->0 shows lack of uniformity over changing regulated pairs. This does NOT imply failure at fixed Minkowski energy or bounded region.
Same-session JS summed n=m..19999 for q={.1,.3,.5,.8,.95}, m={1,2,3,5,10,20,40}. 35 cases; max abs(sum/formula-1)=2.1094237467877974e-15. Equivalent Python script provided, not executed here. Numerical agreement not proof.
Disposition: baseline only, M3/N0/T3/L2/F3, conditional S0-S1 scoped, parent S6, achieved unknown. Next decisive test: bounded-region normalized one-particle state with finite inertial energy, explicit continuum limit and uniform converse/counterexample. Compare to existing AQFT hypothesis testing and local-probe realizability. Pivot if no physical closure or new obstruction.

## 2026-12-09 — RPD-02
Candidate continuum matching logarithmic order for mean-energy-bounded one-particle local detection in massless scalar 3+1D. See RPD02_LOGARITHMIC_LAW.md for proof sketches, assumptions, closest prior art and next objections. Upper uses coherent-state phase average and energy-radius relative entropy; lower uses compactly supported Gaussian carrier local canonical mode and a rare high-energy component. M2/N1, conditional scoped S3–S4, achieved unknown. No additional spending; no independent verification; no manuscript. Hard spectral cutoff and physical detector resource closure unresolved. Qualitative limit alone likely standard phase-space compactness consequence; do not claim novelty.


## 2026-12-09 — RPD-03
Reconstructed RPD02 upper/lower; no fatal defect, M3 conservative. Derived entropy-tightness lemma via two-outcome nondestructive conditioning and lsc, applied to bandlimited coherent data to prove candidate F_cutoff=o(log^-1), strict separation from mean-energy candidate. Proof and scoped limitations in RPD03_CUTOFF_SEPARATION.md. New literature: arXiv:2604.18383 and Shirokov continuity/disturbance (abstracts). Full Marzlin PDF inaccessible. No independent audit, numerics, spending or manuscript. M3/N1, achieved unknown. Next quantitative cutoff rate or sharp falsifier, primary reduction.


## 2026-12-09 — RPD-04
New independent-of-coherent-entropy method: BDL known energy-modular norm bound, Gaussian endpoint on complementary real subspace, graph interpolation gives explicit uniform cutoff bound; split at K~log(1/p) and match RPD02 higher-moment lower. Candidate all s>0 Theta(log^-s), hard cutoff O(p^alpha) alpha<1/2. Scalar M3/N1 scoped S4 conditional, achieved unknown. Maxwell field-strength transfer sketch M2/N1 separately; full source and physical realizability unresolved. Proof and literature in RPD04_MOMENT_HIERARCHY.md. No independent review, tests, new spend or manuscript. Next hostile audit and closest-priority reduction rather than incremental scalar variants.


## 2026-12-09 — RPD-05
Reconstructed RPD04 both fields. Read exact BDL PDF p32 eq(9.7) and Longo–Morinelli–Preta–Rehren pp15–16 screenshots; Maxwell BGL/Wightman identification closed at source level. Re-read Falcone–Conti eqs1–9. Full 2611.35128 PDF and 2610.30473 HTML unavailable; abstracts only. Added optional two-level algebraically local JC probe with eta>=w(1-nu)/(1+nu), no dynamical resource claim. Same-model scoped M4/N2 provisional, achieved unknown. Graduation disposition converge/qualify; standalone RPD05_REVIEW_PACKET.md and bounded reviewer prompt, no manuscript. Independent review requires owner relay, no agent launched. No numerical tests/new spend. Next adjudicate report, priority and physical closure only after core gates.


## 2026-12-09 — RPD-06
Qualification-side physical architecture discriminator: derive exact Gaussian global ROC and local matching p log(1/p) order, independent of spectral moments; conditional separation from RPD05. Characteristic-function proof and source access in RPD06_GAUSSIAN_OBSTRUCTION.md. M3/N1 scoped S2–S3, joint S4 conditional, achieved unknown. FJR and MN full publisher HTML selected sections read; distinguish expectation tomography and single-shot effects, no resource closure. Gulla–Skaar/Marzlin full inaccessible. RPD05 frozen review revision unchanged; independent review still pending. No tests, spending, manuscript or reviewer launched.


## 2026-12-09 — RPD-07
Extend RPD06 converse to finite adaptive positive-kernel Gaussian protocols via occupied-mode compression and exponential vacuum radial distribution. Exact relaxation bound p[1+2log(1/p)], matching asymptotic order; derive worst binary Weyl-symbol depth/fair-coin robustness necessary bound for unrestricted hierarchy. Mari–Eisert arXiv:1208.3660v2 PDF p3 inspected, established positivity formalism. No exact relaxation attainability or resource sufficiency claimed. M3/N1 scoped S1–S2; achieved unknown; no independent reviewer, numerical tests, spending or manuscript. RPD05 review revision unchanged. Details in RPD07_WIGNER_RESOURCE.md.


## 2026-12-09 — RPD-08
Priority correction: read Fewster arXiv:2508.21426v1 full HTML sections 1–4, published pp3–4 screenshots; exact compact copy-KG-field swap known. Conditional fixed coupling in O_R preserves RPD05 hierarchy via exact probe readout identity on O_(R/16), no p-dependent interaction profile, no final detector-resource closure. Maxwell naive D² gauge obstruction at cutoff, narrow negative result. RPD08_CAUSAL_TRANSFER.md. M3/N1 scoped dependency, S1–S2 potential, achieved unknown. No numerical experiments, new spend, independent review or manuscript. Stop routine extensions pending RPD05 external review; deliver exact packet/prompt. Prior packet untouched.


## 2026-12-09 — Independent review phase 1/2 receipt
Owner relayed Gemini foundational report; raw preserved, partial scoped pass. BDL text reproduction corroborates pinned import; new direct PDF unavailable. SymPy exact finite-dimensional factorization verified; stronger conformal bound requires rigorous representation lift, no promotion. See RPD05_REVIEW_PHASE1_RESPONSE.md. Phase 2 pending; original packet unchanged.


## 2026-12-09 — Independent review phase 2/3 receipt
Gemini independent upper/cutoff audit passes original theorem, all constants and s>0; p domain editorial correction. Proposed stronger cutoff still conditional on unresolved conformal lifting. Raw report and response saved; owner corrected phase count to three. No score or proof revision, no spend. Next Phase 3 lower/probe and consolidated priority review.


## 2026-12-09 — Independent review phase 3/4 receipt
Gemini matching scalar/Maxwell lower-bound audit passes. Accepted explicit cutoff radius, carrier choice, oscillator form domain; clarify shell labels and form expectation. Raw and adjudication preserved; owner corrected phase count to four. Core scoped correctness favorable, no formal score promotion until consolidated report. Stronger modular input and priority remain unresolved. Phase 4 ancillary probe audit pending. No new spend.


## 2026-12-09 — Independent review phase 4/5 receipt
Owner relayed Gemini ancillary probe PASS with minor phrasing edits. Preserved transcribed report and response. Verified exact excitation-sector argument and third orthogonality; clarify dimensionless carrier, p-dependent coupling, p<=1/2 and limit physical objections to demonstrated scope. Four math phases pass; Phase 5 originality pending. No new spending or proof revision.


## 2026-12-09 — Independent review phase 5/6 receipt
Gemini originality structural audit, no external source retrieval; no direct subsumption established. Accepted standard ingredients and endpoint truncation, scoped varying-reference modular counterexample. Agent separately inspected FC eq9 and coherent example, MN abstract/introduction, two closest 2026 HTML retrieval failures. Originality remains blocked. Raw report and adjudication preserved. Final Phase 6 pending. No new spend or science revision.


## 2026-12-09 — final Phase 6 review and disposition
Gemini final scalar/Maxwell/probe minor revision, cutoff major revision on sharpness (original true), originality blocked/no external sources accessed. 2.5/10 current, conditional ceiling 4/10. Original scoped independent reconstruction M5 conditional on imported lemmas; N2 provisional, achieved unknown, scoped S2–S3 potential. Nine objections adjudicated; seven precision repairs in separate R2 internal proof packet, stronger cutoff conditional, priority blocked. Actual BDL/LMPR/FC/MN arXiv HTML rechecked, two nearest sources inaccessible directly. Raw report preserved, no manuscript, spending, numerical computation or re-review. Park standalone route; retain high-leverage dependencies and reopen on material new leverage or explicit owner request. See RPD05_REVIEW_PHASE6_RESPONSE.md.


## 2026-12-09 — RPD-09 resource-model discriminator
Compared endpoint-energy counterexample, gauge-invariant scattering, autonomous record thermodynamics, localized entropy-energy route. Derived scoped algebraic joint cap frontier via W0>=Delta p0 and exact CCR/Duhamel annihilator formula controlling vacuum deposited energy uniformly along abstract JC path; matching moment dilution. Fixed gap, unconstrained drive; no causal work claim. Read Longo 2409.14408 intro eq3, APS Schwarzhans et al DOI 10.1103/wm5p-tjtg abstract/popular summary, FC 2601.10354 abstract/intro opening, FV abstracts; no closest proof-level priority clearance. See RPD09_VACUUM_ENERGY_DISCRIMINATOR.md. M3/N1 scoped S1–S2, achieved unknown. Preserved RPD05 proof/review and publication park, no new spending or independent audit. Next physical constraint or pivot.


## 2026-12-09 — RPD-10 autonomous locality obstruction
Compared exact autonomous additive conservation, transfer bandwidth, causal/record models. Proved candidate analytic-vector rigidity of bounded local A using vacuum correlation reflection and Fourier support, then exact factorization of any local joint U conserving lower-bounded additive H via finite-energy apparatus slices. Hard one-sided spectral transfer cap likewise impossible for nontrivial operation; exponential moment obstruction, no quantitative tail or actual scattering impossibility. Source access abstracts/indexed excerpts only; standard AQFT, novelty unqualified. M3/N1 S1–S2 dependency, achieved unknown. RPD10_AUTONOMOUS_LOCALITY_OBSTRUCTION.md. Stop exact model; pursue genuinely approximate/relational scattering model only with concrete leverage, else pivot. No expenditure/independent audit/manuscript. RPD05 pinned files preserved.


## 2026-12-09 — RPD-11 quantitative locality stability
Exact stationary effect norm distance to local effects equals scalar midpoint distance, sharp advantage 2 epsilon. Free massless Huygens + vacuum mixing + split factor yield fixed-normal-state local predual relaxation, extending converse to arbitrary controller/readout under exact additive conservation and uniform joint norm locality. Time-shift counterexample rules out uniform relaxation modulus under moment-only input constraints. Actual publisher WAY abstract, LMPR arXiv HTML contents/text-reproduction split statement and Dybalski abstracts accessed; no priority clearance. M3/N1 S2 conditional, no numerical/independent audit. Three probes RPD09–11, no causal physical implementation; reassess/pivot. RPD05 frozen reviewed files preserved. No expenditure.


## 2026-12-09 — RPD-12 constructive gauge transfer
Reassessed three resource probes. Compared autonomous scattering, relational clock, gauge-invariant constitutive modulation; chose exact impedance-matched differential optical time. Derived subluminal compact two-Maxwell model, finite propagation homogeneous readout identity, normal local CCR pullback and a_k->1/2 fixed-delay carrier overlap; conditional matching moment minimax with fixed interaction, no transfer dark floor in selected readout. Read FV publisher HTML Theorem 3.3/5.2 and Sci Rep 2024 PMC11219753 Maxwell/impedance passages. Novelty unqualified, global gauge-reduced scattering theorem and physical readout/dispersion/controller open. M3/N1 S2–S3 conditional dependency. RPD12_MAXWELL_CONSTITUTIVE_TRANSFER.md. No independent review, computation, expenditure or manuscript. Prior proof packets unchanged.


## 2026-12-09 — RPD-13 dispersive transfer
Derived matching conditional shifted exponent s+2r for fixed passive vacuum spectral transfer with two-sided amplitude E^-r, homogeneous subnormalized output energy bound and matched-carrier dilution. Example causal temporal two-port rational filter r=1, not microscopic or compact 3+1 Maxwell realization. Actual PMC full-text passages 10673840 eq4 high-frequency T/susceptibility sum rule and 9637183 frequency-dependent pure-loss capacities; direct Nature failed. No implication from material sum rule to general transfer exponent; no universal dispersion dark floor. M3/N1, S2–S3 conditional, achieved unknown. RPD13_DISPERSIVE_TRANSFER.md. No independent audit, computation, expenditure or manuscript; previous proofs preserved. Next microscopic smoothing/noise discriminator or pivot.


## 2026-12-09 — RPD-14 finite-strength resonant counterexample
Compared strength-only scattering implication, microscopic regularity and finite-window transfer. Constructed fixed Herglotz/Cayley passive two-port with finite oscillator weight and exact area sum rule, arbitrarily high unit peaks and non-power tail area. Conditional RPD05 Gaussian carrier lower along resonances rules out universal additional log exponent >1/2 in this port model; finite window Fourier POVM controls high transfer by spectral tail area but yields no universal power. Read actual PMC10673840 eqs 4–5 and S-matrix caveats (lines 126–133,197–201), other search snippets only. No microscopic Maxwell falsification, no joint time/local instrument. RPD14_RESONANT_SUMRULE_COUNTEREXAMPLE.md. M3/N1 S2–S3 conditional, no independent audit, computation, expenditure or manuscript. Reassess after three constructive probes, park routine variants. Previous proofs preserved.


## 2026-12-09 — RPD-15 compact Maxwell–Lorentz scattering bridge
Derived gauge-invariant positive-energy stationary Lorentz model, bounded effective V_k=-F+O(k^-2), local Maxwell resolvent O(k^-1), Herglotz O(k^-1), exact normalized Born expansion and sharp cross-block norm. Matched readout angular Gaussian on narrow transverse tube gives carrier-adjoint overlap Theta(K^-2) squared, hence conditional log^-(s+2) asymptotic photon minimax. No quantum scattering/readout proof. Web search excerpts only, IMA journal full text failed, no PDF. M3/N1 S2–S3 enabling conditional, achieved unknown; no independent audit, numerical experiment, spend or manuscript. Park routine variants and reassess higher-impact questions. Reviewed original files unchanged. See RPD15_MAXWELL_LORENTZ_SCATTERING.md.
