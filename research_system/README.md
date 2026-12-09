# Gedanken research operating system — v3
2026-12-07. Default: one agent, zero additional spend, Git + Markdown + JSON. No daemon, paid API, orchestration service or mandatory second model. Existing scientific files and publication freezes are preserved. The initial index is intentionally small; expand only as research requires.

## Autonomous entrypoint

[CONVERGENCE.md](CONVERGENCE.md) adds question-centered research, anti-circularity, scientific compression and adversarial novelty reduction. [QUESTIONS.json](QUESTIONS.json) is the initial prospective question map. Run `python3 research_system/convergence.py` for dependency-aware proof and novelty queues and explicit missing-index coverage. `compile_graph.py` combines explicit pinned local fragments per [CLAIM_FRAGMENT.md](CLAIM_FRAGMENT.md), without replacing the existing authoritative snapshot.

**Historical research:** Consult [the dated cross-repository significance review](HISTORICAL_SIGNIFICANCE_REVIEW_2026-12-08.md) during frontier selection and synthesis; the local campaign registry does not include the whole historical portfolio. Candidate significance is conditional, not established. Preserve all source-repository freezes.
Read [AUTONOMY.md](AUTONOMY.md) for the discovery-first decision policy and bounded autonomous loop. Run `python3 research_system/recover.py` from a local clone for live branch routing; `--campaign ID` retrieves the selected pinned entrypoint. If the script cannot recover an entrypoint, use direct branch-pinned reads. It is not a scheduler or a proof checker. Existing science and freezes are unchanged.

### Bounded recovery and live registry views

`recover.py --campaign ID` now prints a verbatim, line-addressed checkpoint section for five known archive layouts (arithmetic-spectra, arithmetic-predictability, rank-boundary-realizability, quantum-thermalization and tddft-memory). These are routing views, not proof summaries. Unknown layouts and oversize/missing checkpoints remain explicit blockers; do not fall back to an older checkpoint. Read the pinned full source, local rules and load-bearing dependencies before relying on a result. Keep new HANDOFF files concise; do not append full historical archives to them. No archive is deleted or rewritten by the selector.

From a clone with origin configured, generate a disposable, branch-pinned registry using:

```bash
python3 research_system/live_registry.py --output-dir /tmp/gedanken-live-unique
python3 research_system/convergence.py --graph /tmp/gedanken-live-unique/GRAPH.json --portfolio /tmp/gedanken-live-unique/PORTFOLIO.json --questions /tmp/gedanken-live-unique/QUESTIONS.json
```

The collector pins main and each indexed branch, enumerates only campaign-local claims/ JSON fragments, and reuses the strict existing compiler. It records retrieval revisions and missing coverage, and emits no compiled graph on any collection or compilation error. Branch pins are individually observed, not an atomic portfolio snapshot. An empty fragment directory is not zero scientific progress; the central index is still selective. Campaign status in the manifest is the indexed status, not a live authorization decision. Resolve live handoffs and constraints before selection. Never auto-promote M/N/S or overwrite source files. The output directory must be new.

Local tests: `python3 research_system/recovery_view.py -v` and `python3 -m unittest discover -s research_system -p test_live_registry.py -v`. These exercise the recovery selection and collector control flow, not remote Git access or mathematical validity.

## Scientific assessment
The [historical assessment inventory](HISTORICAL_ASSESSMENTS.json) retains the twelve previously reviewed research families with pinned cross-repository provenance and separate assessment axes. Use `python3 research_system/assessment.py --historical --json` for both inventories. Family and claim counts overlap; do not sum them. Resolve live source branches and respect freezes before research.
Use [ASSESSMENT.md](ASSESSMENT.md) for all significance tiers, proof maturity, novelty evidence, tractability, leverage, falsifiability, forecast uncertainty and cost. Run `python3 research_system/assessment.py` for coverage and next-step inventory. Score meaningful lower-tier claims as well as flagship candidates, progressively as evidence is inspected. Unknown is not zero; no manufactured likelihood or proof completion percentage.

## Inference quality and compute boundary
The mandatory frontier-inference policy in AUTONOMY.md applies portfolio-wide. Only owner-authorized frontier models perform research reasoning or scientific judgment. No Ollama or weaker fallback. Deterministic mathematical computation is encouraged; quota exhaustion triggers checkpoint/suspension of model-dependent work, not substitution. Provider choice, costs and unattended execution require the relevant owner authorization.

## Constitution
Truth over ambition, ambition over completion, discovery over publication volume. Seek fundamental, falsifiable, mathematically rigorous insights and explain their physical meaning. No hypothesis is entitled to survive. Preserve negative results, failed routes, assumptions, citations, evidence and limitations. No artificial disciplinary boundaries: take detours, spin off, reverse course or combine campaigns when prospectively more significant. Do not inflate novelty, mistake an analogy for a theorem, or treat agent agreement as proof. Do not disclose internal identities, checkpoint labels, private links or repository identifiers in external papers. No spending, external actions or publication beyond owner authorization. No human-referee requirement as a completion gate; distinguish internal review from independent external replication.

## First 5 minutes of a fresh context
1. Read this file from live main and PORTFOLIO.json. Resolve requested campaign by stable ID, not experiment number (two existing branches use 04). If unspecified, compare frontiers and choose a bounded task rather than assume the most recent branch is the user's intent.
2. Fetch the selected branch head; compare it with the portfolio's observed commit. Read the campaign's own AGENTS.md if present, then the portfolio `entrypoint` on the live branch (a concise HANDOFF when available, otherwise the existing canonical state), followed by only the necessary state/log/claim ledger. The `state` path remains the historical canonical record; never rewrite frozen work to standardize filenames. Root legacy CONTEXT_HANDOFF.md is Experiment 03 history, not the portfolio pointer. On older research branches fetch this protocol separately from main; do not merge unrelated science just to recover governance.
3. Read full proofs, code, sources and actual execution receipts only for the active task. State the exact question, assumptions, last validated result, unresolved defects, next action and stop criterion. Check branch/head before writes; on drift inspect differences and preserve concurrent work.
4. If recovery is incomplete, explicitly mark missing evidence. Never reconstruct a proof or test result from memory as though verified. Distinguish live branch state from pinned historical evidence.

Targets (heuristics): governance <=2000 tokens; index <=3000; campaign digest <=4000; task handoff <=1000. Do not truncate scientific proofs to fit. Read selectively; preserve originals. If tools cannot fetch branch refs, report the blocker.

## One research cycle (sequential by default)
Director: choose a high-value falsifiable question and compare direct advance, reverse-assumption test, lateral spin-off, and synthesis. Write a bounded task, decisive test, competing prior art and stop/pivot criterion before expensive work.
Explorer/theorist: derive from explicit assumptions and units; separate known identities from candidate contribution; seek minimal counterexample and physically admissible extension. Use a scratchpad only until an insight becomes meaningful, then persist it.
Adversary: restate the claim without defending it; attack limiting cases, quantifiers, hidden assumptions, dimensional consistency, numerical stability, competing explanations and known examples. Where feasible use a second method or independently written implementation. A single agent changing hats is same-agent review, NOT independent verification.
Literature auditor: consult primary sources, record exact scope and collisions. No fabricated DOI or source; distinguish metadata, abstract, full-text review. No novelty established by failed search alone.
Synthesist/director: compare results across registry; choose next frontier, park, stop or spin off. Analogy/suggestion edges do not imply validity. A failed conjecture can be the most important result.
Archivist: update state, dated log and task handoff, link claims and evidence; verify persisted remote files and head. No paperwork-only cycles, no paper quota, no routine repeated score polishing. For a small result one log entry plus state/handoff suffices; register only reusable significant claims.

## Evidence and claim gates
Use separate axes: correctness (conjecture / reported derivation / proof checked / refuted), novelty (unverified / collision / bounded audit), empirical status (not tested / numerical / experimental), reproducibility (missing / actual receipt / independently reproduced). These are not a ladder; a proof does not require an experiment and a numerical check does not prove a theorem. Record method and actor/session; fresh-context same-model review is not independent replication. All legacy entries in GRAPH.json are conservative index entries, not newly validated claims.
A load-bearing run requires actual command, source commit or file hash, software/version, parameters, raw output or durable reference, exit status, and timestamp. Never claim execution from a drafted script or from another agent's unsupported summary. Record inability to run. For analytic proof record the full argument and hostile review, not just a score. Claim status is candidate, supported, invalidated or superseded; no publication on status alone. When invalidated, treat all transitive proof dependencies as blocked until reviewed; analogy edges do not propagate invalidity.
Significance assessment: use the S0–S6 calibration, separate potential from achieved significance, and preserve serendipitous discoveries and cross-theory bridges under AUTONOMY.md. Record a rationale rather than optimize scores. Correctness, novelty and evidence are noncompensatory publication gates. New or materially reassessed significant graph nodes may carry an optional `significance` object: `potential` (integer 0–6), `achieved` (integer 0–6 or null when unknown), `rationale` (nonempty string), `assessed_on` (ISO date). Existing entries need not be retroactively rated. A rating is not a status promotion. In discovery reports prioritize actual findings, then clearly labeled high-potential candidates and important negative results; zero findings is acceptable.

## Checkpoint before context exhaustion
After each meaningful positive or negative result (not only when the conversation ends), persist the relevant derivation or failure, append a timestamped log entry, and refresh the concise live handoff using HANDOFF_TEMPLATE.md. Include the exact next command or mathematical operation, open defects, failed approaches, evidence receipts and pinned source references. Check remaining context if available; otherwise checkpoint before a long tool sequence or change of task. On interruption, preserve partial results with an explicit incomplete label. Never depend on conversation memory. Verify remote persistence; local-only work is explicitly local.

## Multi-agent upgrade without redesign
Default one active task and one writer. Later each agent receives a small independent task packet, pins parent commit, uses a unique task branch/worktree and does not edit another worker's state. No recursive spawning, API spend or background scheduling without authorization. Each task has a finite budget and stop condition. A coordinator compares outputs, checks dependency conflicts and integrates via non-force fast-forward or reviewed PR. Concurrent workers propose immutable claim/evidence deltas; one coordinator merges registry changes. If work duplicates another task, stop or reconcile. Record failed branches; don't delete history to hide them.

## Exceptional scientific exposition
A manuscript is downstream of verified significance, not the work target. Start with a deep physical question and the answer in plain language; show mechanism/intuition and a useful conceptual diagram when appropriate; state precise theorem, definitions, units, derivation, prior-art boundary, measurable consequence, failure regimes and uncertainty. Separate proof, simulations and experiments. Include reproducible methods and evidence; inspect actual rendered pages and citations. Avoid jargon where unnecessary, internal labels, inflated novelty and misleading figures. Preserve manuscript history and frozen tracks.

## Use
- PORTFOLIO.json: branch-aware routing, not a live status monitor.
- GRAPH.json: selective registry of significant results, negative findings, mechanisms and open questions; immutable commit/path sources and typed genealogy edges. Use `depends_on` only for logical proof dependence; `generalizes`, `suggests` and `analogizes` do not imply validity. Preserve separate correctness, novelty, empirical and reproducibility status; do not register every minor calculation.
- HANDOFF_TEMPLATE.md: lightweight recovery packet; adopt incrementally.
- validate.py: offline structural check; does not prove science or verify remote URLs.
Run from repo root: python research_system/validate.py
New agents should read this protocol and the active campaign's local rules. Preserve stricter scientific requirements and all explicit freezes. Apply this protocol prospectively; do not mass rewrite old campaigns or revalidate everything solely to populate the registry.

## Recovery overhead (2026-12-07 benchmark)
Measured connector-side wall time, not agent inference or total task latency: initial B3 retrieval of 2 branch heads and 7 files took 2.181 s and returned 43,247 JS string characters (not tokens). Post-update portfolio-wide lookup of 4 unique branch heads and 6 verified entry files took 1.057 s. Active broadband HANDOFF is 3,406 characters versus historical CURRENT_STATE 65,627 characters before the new pointer (94.8% reduction in entry-text size); proofs remain intact and are loaded as needed. Melting already has a 3,723-character HANDOFF. Other campaigns retain existing entrypoints rather than manufacture new summaries. These are single-batch measurements, not general latency claims. Refresh observations after meaningful work; do not run administrative benchmarks as a substitute for science.
