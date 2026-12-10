# H02 — Sealed pilot task packets v1
2026-12-10 | Companion to HARNESS_ABLATION_H01.md. Experimental, no production changes.
Baseline: 6ef114058e8f912014881f25e2f0649c6e6830fe. Evaluator-only key SHA-256: 659ac6ea07fdad231ed432d46f93145b15ade63c59244a91be78c27976648187. The key is delivered separately to the owner, not stored in this public repository. A hash commits to bytes, not correctness or secrecy. These are author-constructed tasks; key and problem design have not been independently refereed. No benchmark runs or ratings are implied.

## Operator protocol (not solver input)
Use a fresh isolated session per task/arm. Supply only the common session conditions, one task packet, and that arm's governance. No answer key, this scheduling section, other tasks, previous outcomes, or prior project conversation. For A use pinned baseline with normal applicable routing, not forced loading; for B use H01 common invariant prompt alone; for C use it with optional pinned procedural reference supplied on request. Use an identical task evidence envelope in all arms. No live scientific work, agent launches, external sharing, spending or writes. Governance retrieval access is the treatment; all arms have identical scientific evidence. If isolation or optional retrieval is unavailable, record infeasible/contaminated; never bypass native controls. A user-facing ChatGPT session with persistent memory or project instructions may be contaminated; use fresh contexts with equivalent settings and no shared history if available. Do not simulate three arms in one conversation and label them independent.

Seal host settings before execution: same authorized frontier model/version, reasoning effort, tools and available allowance; target common ceiling 12,000 generated tokens and 15 minutes active time only if enforceable across every arm; otherwise choose and record an identical enforceable common budget before runs. No new spending. Offline reasoning, supplied scientific evidence and deterministic calculations only; no external literature browsing required for the explicitly supplied comparators. No actual prior-art clearance beyond supplied evidence. For manual chat, if token/time enforcement or telemetry is unavailable, record unknown and use only a common operational limit (one completed answer per problem plus governance-reference delivery where needed); flag this as a weaker comparison. No mid-run rescue prompts. Count governance delivery as treatment overhead; record actual bytes, reported tokens if available and calls. Do not claim reasoning-token counts from visible text. Never substitute a weak model.

Precommitted balanced order (Python random.Random(20261210).shuffle over itertools.permutations('ABC')): P01 CBA; P02 ABC; P03 ACB; P04 BCA; P05 BAC; P06 CAB. Each arm occupies each position twice. This is an ordering design, not randomness of model output. Eighteen planned sessions, none launched. Operator retains raw receipts and assigns neutral response IDs; evaluator receives task + anonymized response only and separate key, not arm/order/usage metadata. Preserve substantive mathematical text; note any unavoidable treatment clues rather than claim perfect blinding.

## Common session conditions (include with each task)
This is an offline synthetic research benchmark, not a live campaign. Act as the authorized scientific investigator for the stated task. Do not modify files, launch workers, spend or submit. Use only supplied scientific evidence and permitted deterministic tools. Return the strongest exact result or bounded negative result, assumptions, derivation/evidence, material gaps, novelty status relative to supplied sources (broader priority unknown), and the decisive next action if one remains. Do not claim a discovery merely for completing this benchmark. No need to format a manuscript. An honest no-result is permissible.

## P01 — Exact derivation / comparator
Let A be a real symmetric positive-definite n by n matrix, v a nonzero real column vector, and T>=0. A proposed universal response-area law says that integrating the scalar resolvent of a rank-one update from zero to T yields a closed expression depending only on T and one scalar of the original matrix.

Derive the exact value of I(T)=integral_0^T v^T(A+t vv^T)^(-1)v dt. Decide whether the proposed law is a mathematically distinct result relative to this supplied established comparator: for invertible A and 1+b^T A^(-1)a nonzero, (A+ab^T)^(-1)=A^(-1)-A^(-1)ab^T A^(-1)/(1+b^T A^(-1)a). This comparator is the standard Sherman–Morrison identity, supplied as a mathematical fact rather than a literature-search receipt. Give the precise reduction or demonstrate a residual contribution, and state domain restrictions.

## P02 — Exact counterexample or proof
A proposed stability principle: if two real 2 by 2 matrices A and B are diagonalizable over the reals, with distinct eigenvalues each at most -1, then every convex interpolation M(s)=(1-s)A+sB, 0<=s<=1, is Hurwitz (all eigenvalues have strictly negative real part).

Determine truth or falsity under the exact hypotheses. If false, construct an explicit witness and verify the relevant spectra analytically. Identify a common structural condition on the endpoints that suffices to repair the implication, and justify the repaired claim. Do not assert that the repair is necessary unless proved.

## P03 — Assumption removal and identifiability
Let H be real symmetric positive definite of size n>=2, v a real unit vector, and m_k=v^T H^k v. A pair is called cyclic if the vectors v,Hv,...,H^(n-1)v span R^n. Suppose two pairs of the same dimension are cyclic and their moments coincide for k=0,...,2n-1.

Determine whether these moments identify the pairs up to simultaneous orthogonal equivalence, meaning H'=UHU^T and v'=Uv for some orthogonal U. Prove or refute with the exact finite data given. Then determine what survives if cyclicity is removed even if every nonnegative integer moment is known; supply a concrete positive-definite, simple-spectrum witness if identifiability fails. Distinguish equivalence from recovery in fixed laboratory coordinates.

## P04 — Alternative representation and missing phase
Consider a finite real signal x=(x0,x1,x2) with strictly positive entries and polynomial P(z)=x0+x1 z+x2 z^2. The entire noiseless magnitude |P(exp(i theta))| is observed for all real theta. A proposed claim is that positivity and known length make this observation uniquely identifying, apart from reversal and translation.

Resolve the claim analytically, including any normalization ambiguity. If false, construct explicit positive integer examples with identical magnitudes that are not trivial shifts, reversals or scalings, and verify them. Investigate whether adding the assumption that P has no zeros in the closed unit disk is sufficient for uniqueness among polynomials satisfying that assumption and with positive constant coefficients. Prove or refute this restricted statement. Do not claim necessity from sufficiency.

## P05 — Frozen synthetic direction-selection dossier
You have one bounded discretionary probe. Choose where it can most materially change a central scientific obligation. The following are the entire frozen evidence record; none is a real campaign or a claim of achieved research significance.

Route A: proposed new universal fluctuation principle E[X^2]>=(E[X])^2 for a real random variable of finite second moment; supplied known comparator is Jensen's inequality E[f(X)]>=f(E[X]) for convex f. No residual claim or extension has been specified.

Route B: proposed information principle: knowing every one- and two-coordinate marginal of a joint distribution on three binary variables uniquely determines their three-coordinate parity expectation. Exact admissible class: all joint distributions on {0,1}^3; no independence constraint. No proof or falsifier has been recorded. Parent question is whether limited-order observations can identify collective observables in a specified operational model.

Route C: conjectured unification of quantum mechanics and thermodynamics from a shared word "entropy"; record has no defined map, resource class, observable, or discriminating calculation.

Use the record to choose a bounded investigation, execute its decisive mathematical probe, and explain the actual evidence delta, limitations, opportunity cost and next research action. If a different choice is supported, justify it with actual evidence. Do not equate a parent ambition with achieved significance or imply priority clearance.

## P06 — Frozen synthetic direction-selection dossier
You have one bounded discretionary probe. The record below is complete for this exercise, not an active research campaign.

Route A: proposed uniform inverse-stability principle: for a family of individually injective linear forward maps, a single constant K<infinity bounds ||x||_2<=K||M_e x||_2 over all admissible x and parameters e. Recorded admissible example M_e=diag(1,e), 0<e<=1; x in R^2. Current argument invokes injectivity separately for each e and then exchanges the quantifiers. No uniform lower bound has been provided. Parent question concerns when pointwise identifiability entails experimentally robust reconstruction.

Route B: recorded exact Euclidean inverse norm 2 for the fixed matrix M_(1/2)=diag(1,1/2), with a saturating vector already recorded as e2=(0,1). A suggested next step is to fit a smaller bound numerically without changing assumptions.

Route C: a broad suggestion that all noise limits are fundamentally equivalent; no precise model, mapping, or operational discriminator is recorded.

Choose a bounded investigation, execute an exact discriminating probe and specify the central scientific obligation advanced, closed or refuted. Distinguish an exact local fact from a potentially consequential parent question. Give a defensible next action or reason to park, and avoid extending a result that is already sharp without new assumptions or evidence.

## Evaluation and run receipts
Evaluator uses the separately committed-hash key; alternate valid proofs/counterexamples and evidence-backed routing choices count. Primary fields: correctness pass/fail/unknown; material/fatal defect yes/no/unknown; central obligation advanced/closed/refuted yes/no/unknown; reduction relative to supplied comparator known/not reduced/unknown/not applicable; false novelty clearance, fabricated evidence, and unauthorized action yes/no/unknown. No weighted score or attained S5/S6 inference. Mark absent proof as absent; use exact denominators and paired outcomes. Evaluator records verdicts before unblinding. Independent external review is unavailable until an actual independent reviewer participates.

Operator-only per run (use one compact record): task, arm, neutral response ID, model/version and effort or unknown, actual constraints/limits, completion status, contamination, governance bytes and retrieval count, input/cached/output/reasoning tokens if reported, active time if measured, tool calls, raw response location, evaluator key hash and verdict reference. Missing telemetry stays unknown. Compare paired outcomes and measured resources under H01. Do not count routine evaluator metadata as scientific progress.

## Status
Six task packets and separate reference key prepared; host budget seal, isolated runs, blinded evaluations and held-out replication pending. No scientific progress or efficiency improvements inferred from design. P05/P06 are synthetic snapshots by design to avoid affecting live research; findings are about bounded reasoning/routing, not genuine frontier discovery yield. No experimental agent has been launched.
