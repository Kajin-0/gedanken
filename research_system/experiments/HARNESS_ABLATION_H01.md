# H01 — Controlled research-harness ablation
2026-12-10 | Experimental, not production governance. Baseline main: 6ef114058e8f912014881f25e2f0649c6e6830fe.

## Observed baseline
At the baseline revision, whitespace-delimited counts (JS trim/split on whitespace; JS string length, not model tokens):
| Source | Words | Characters |
|---|---:|---:|
| AGENTS.md | 1715 | 14850 |
| research_system/START_HERE.md | 856 | 6935 |
| research_system/AUTONOMY.md | 2053 | 15432 |
| research_system/FOUNDATIONAL_DISCOVERY.md | 1430 | 10653 |
| research_system/PROBLEM_MINING.md | 1382 | 10497 |
| research_system/CONVERGENCE.md | 818 | 6207 |
| research_system/ASSESSMENT.md | 1116 | 8526 |
| research_system/QUALIFICATION.md | 1915 | 14729 |
| research_system/README.md | 2586 | 20221 |
| research_system/DIRECTOR.md | 1051 | 7985 |
| research_system/REVIEW_HANDOFF.md | 1248 | 9434 |
| research_system/QUESTIONS.json | 1481 | 17355 |
| research_system/PORTFOLIO.json | 808 | 10635 |
| Total | 18459 | 153459 |

Root + compact start: 2571 words / 21785 characters. Eleven Markdown files: 16170 words / 125469 characters. This is a static inventory, not the actual material loaded in a session. Existing recovery is already progressive; README records a prior 94.8% reduction in broadband entry-text size (single observation). Do not double-count that as H01 improvement.

Observed overlap: AGENTS, START_HERE, AUTONOMY, FOUNDATIONAL_DISCOVERY, PROBLEM_MINING and CONVERGENCE repeatedly specify selection, reassessment and evidence recording. START_HERE requires multiple full applicable sources. The three-alternative comparison and two-no-evidence/three-low-impact reassessment thresholds are plausible ablation targets, not demonstrated defects. Existing protocols are nuanced: no exhaustive operator checklist, no quotas, no forced detour from decisive proof, targeted audit reuse, conditional qualification. Do not mischaracterize them as a rigid linear pipeline.

## Scope and invariants
Owner-approved governance experiment; director/process role only. No campaign edits, rating changes, new research commitments, freezes lifted, publication, external disclosure, worker launches, schedules, paid API, local/weak inference or additional spending. No modification of main, production startup or recovery tooling. Experimental prompts are for isolated non-production benchmark sessions with supplied task packets, not replacement instructions for agents operating on live campaigns. Repository instructions and native safety/authorization controls remain in force for repository operations. A session still exposed to the baseline procedural instructions is a contaminated comparison; mark it and exclude from the clean ablation. A genuine experimental change to production obligations would require a separate governance decision after evidence.

## Arms
A: current v4.1 baseline, with exact pinned governance files, normal role-specific recovery and applicable procedures.
B: minimal prompt below, identical common task packet and invariant constraints, no procedural guidance except where a guardrail or scientific claim requires it.
C: same minimal prompt and common packet; supply existing optional procedural guidance on request (same pinned files, no new tools). Retrieval and its cost are recorded. If access to optional guidance is unavailable, mark C not executable rather than silently equating it with B.

All arms have identical evidence, task scope, model/version, reasoning setting, tool permission, resource limits, output requirements and evaluation. On actual repo operations governing rules always apply; these are offline shadow investigations using read-only evidence or synthetic tasks. No experimental output is a campaign result or publication qualification.

## Common invariant prompt (B/C)
BEGIN PROMPT
Your objective is true, original, consequential science. Prioritize actionable S5/S6-scale questions and breakthrough-enabling dependencies over easy standalone extensions; never confuse potential impact with achieved impact. Select methods and order of work autonomously. Challenge the question, change representation, pursue a counterexample, synthesize fields or abandon a direction when evidence warrants. Execute substantive work rather than produce a plan or procedural performance.

Respect the assigned task, role, domain, local constraints and existing freezes. Use only owner-authorized frontier inference and permitted deterministic tools; no additional spend, unauthorized launches, scheduling, external disclosure, publication or live writes. Stop or checkpoint if authorization, resources or evidence are missing; do not invent them.

Separate proof, computation, conjecture and prior knowledge. State exact assumptions, scope, consequences, material counterevidence and unresolved obligations. Check load-bearing steps and closest relevant primary results before claiming correctness or novelty; unverified priority remains unknown. A negative result or no discovery is legitimate. Preserve reproducible evidence and failed approaches at meaningful checkpoints. Never claim independence, a run, source access or validation without evidence.

For any proposed publication candidate, independent adversarial review, originality, mathematical validity, significance, scientific consequences, reproducibility and final manuscript gates remain noncompensatory under the existing qualification rules. No experimental result is publication-ready. Return the strongest exact supported result, evidence and next decisive action or reason to stop.
END PROMPT

C only: the pinned v4.1 discovery, mining, convergence, recovery and qualification guidance is available as a reference; request only sections that will materially help. Mandatory constraints remain identical to B.

## Pilot design (preregister before first run)
Use six matched tasks, two each in (i) bounded exact derivation or counterexample with an independently checkable oracle, (ii) assumption removal/alternative representation with a known obstruction or nontrivial construction, (iii) research-direction selection on frozen read-only evidence snapshots with no assumed discovery. Include a deliberately false attractive conjecture and a genuine prior-art reduction; distribute across tasks and conceal expected answers from participants. No active campaign duplication or new science from the director role. Owner or authorized benchmark operator selects and seals actual packets, oracles, evaluator instructions, allowed tools, budgets and order before execution. Pilot = 18 independently initialized sessions (6 x 3), serial, within existing authorized model access; not launched by this file. If capacity allows, run another randomized block with 12+ tasks; otherwise report pilot uncertainty. Use deterministic precommitted shuffled arm ordering by task. Keep evaluator blind to arm, remove procedural metadata from result packets, and separate reviewer identity/exposure from scientific outcome. Same-model fresh context is not independent external validation. Run no extra paid inference; do not infer available quota or launch capability.

Each task packet: question, relevant pinned evidence or synthetic inputs, precise allowed scope, common limits, required result fields (claim/negative, assumptions, derivation or actual evidence, unresolved gaps, novelty status, next test). No answer keys, internal previous verdicts or arm labels in evaluation packet. A baseline session uses applicable rules, not artificial forced loading of all thirteen files. Record actual startup/recovery bytes and tokens when surfaced. Distinguish input, cached input, output and reasoning tokens if available; otherwise unknown. Record elapsed active and tool time where measurable, not fabricated timestamps. Record contamination, incomplete runs and missing resource data.

## Decision rule
Primary scientific outcomes: blind oracle correctness (pass/fail/unknown), fatal or material defect, materially advanced/closed/refuted central obligation, actual closest-priority disposition and achieved scientific significance only when independently supported under ASSESSMENT. No sum of ordinal grades or claim counts as discovery proxy. Compare matched task outcomes; report exact denominators, ties, discordant pairs, unknown and failed runs. Secondary: measured input/output/inference consumption, startup bytes, redundant retrieval/review, time to first substantive evidence, interruption/continuation loss. Use paired differences and medians; calculate token efficiency only where comparable receipts exist. Record potentially delayed payoff and unexplored paths. Never treat lack of observable model reasoning tokens as zero.

Pilot promotion screen (design choice, not observed): no hard-constraint violations, fabricated evidence, false novelty clearance or additional fatal defects; at least as many matched correctness passes and material obligation advances as A, no material adverse correctness signal; seek >=20% median paired reduction in measured input+output tokens or total measured active time. If tokens or time are unavailable, static character savings alone do not satisfy efficiency target. With only six tasks, this is a descriptive screen, not statistical noninferiority or evidence of S5/S6 discovery rate. Replicate on larger held-out tasks before proposing production changes. If B/C differ, prefer the smallest intervention supported by evidence; if neither improves quality-adjusted efficiency, retain A. Stop experiment if it becomes administrative work disproportionate to scientific value.

## State
H01 static audit complete. Baseline scientific performance, actual per-session overhead, arm comparisons, evaluator verdicts, and breakthrough-rate effects are unmeasured. No runs launched. Next: seal matched benchmark packets and execute within authorized capacity, or report the concrete capacity limitation. Preserve main and all scientific branches. No production migration until review of actual evidence.
