# Third campaign — primitive inquiry checkpoint

2026-12-10. Branch `research/s6-primitive-inquiry-20261210`, worktree `/home/User/worktrees/gedanken/s6-primitive-inquiry-20261210`, live main base `d1c5df6b0e459de9986e262daff93ed250a04170`. All campaign changes are confined to this directory. **No S5/S6 discovery, independent validation or priority clearance is established.** No frozen science, central governance or other campaign was edited.

## What was investigated and why

[BACKCASTS.md](BACKCASTS.md) records elementary questions about independence/composition, composable probability transformations, causal order and distance, followed by a distinct pivot to autonomous memoryless laws. Each compares a decisive answer and its negation, assumptions, downstream consequence and the counterfactual in which the exact proposed reduction succeeds. Several seemingly attractive reductions were rejected before technical work because the full result would leave the original obstruction untouched or duplicate established theorems. These are unexecuted routes, not negative research results.

[RECOVERY.md](RECOVERY.md) pins live governance, indexed and unindexed campaign heads, IQ exclusions and the first/second campaign review artifact hashes. Those earlier campaigns were recovered and preserved, not extended. Included GPT-6.1-Sol xhigh authority was verified from actual session metadata; no other model, worker, paid process, scheduling, submission or external dispatch was used.

## Executed mathematics

**PI01 — independence that survives repetition.** [Complete derivation](PI01_INDEPENDENCE_AND_REPETITION.md). For any finite real quantum bipartite state whose single-use local statistics factor, the covariance of two local swap measurements on two iid repetitions equals the squared Hilbert--Schmidt distance from the product of its marginals. Thus one-use independence plus its preservation under iid repetition and grouped local access forces a product state. A known hidden carrier omega=(I-J tensor J)/4 evades this by correlated repeats. For n perfect pair carriers, operational independence across the two laboratories forces at least n-1 bits of temporal total correlation locally; a known rank-two Gamma_(2n) family attains this bound.

The iid repeat promise is load-bearing, not independently inferred from single-use data. Theorem1 is not a theory-independent iid certificate; Theorem2 concerns canonical emitted carrier rebits, not every unknown-dimensional real simulator. Real/complex network separation, global complexness frames, broadcasting and real de Finetti failure are direct prior art. This closes the chosen stability obstruction but fails to settle the broader primitive: no noncircular physical rule for independent repeats was derived. Preserve the useful assumptions distinction; stop carrier/witness elaboration. Do not claim to refute either Renou's network theorem or Hoffreumon/Woods' sequential-simulation theorem.

**PI02 — finite accuracy of autonomous memoryless laws.** [Complete standalone R1 packet](PI02_AUTONOMOUS_MARKOV_ENERGY.md). For H>=0 and initial sigma supported on P, spectral integration gives integral_0^infinity ell(t)dt/t^2<=pi Tr(H sigma). A target with initial loss g(t)>=a t therefore requires at least

    (a/pi)[log(2aT/epsilon)-1+epsilon/(2aT)]

mean total energy for uniform full channel error epsilon on[0,T], when epsilon<2aT. Every genuinely dissipative finite-dimensional GKLS generator has such a pure-state loss on some fixed short interval. Truncating the known positive-ramp Cauchy dephasing dilation achieves O(gamma log(1/epsilon)) mean energy; the universal lower bound gives the matching order. The packet defines the exact worst-input mean-energy minimax quantity for dephasing on[0,1/gamma].

The qualitative exact no-go and positive dephasing construction are known. The residual is an integrated finite-accuracy resource consequence; it might be useful synthesis rather than original science. A fixed observation dead time, unaccounted time-dependent controller, or change from mean energy to generator norm changes the problem. There is no arbitrary-GKLS matching upper bound, thermal bath, finite bath, material realization or optimal constant. A classical positive-Hamiltonian finite-energy distribution has exactly linear short-time leakage, so the same bound cannot be transported by equating classical energy with its Koopman generator. That failure is an explicit cross-theory falsifier, not discarded evidence.

## Evidence actually executed

Both scripts ran with existing NumPy2.4.2, OPENBLAS_NUM_THREADS=1, exit0. [PI01 receipt](pi01_checks.json): nine deterministic arbitrary real-state examples in dimensions2--4 per part, the omega_t limiting family, and common-carrier states through four repetitions including all local sign-code projector ranks. Swap covariance residual <=1.51e-16. [PI02 receipt](pi02_checks.json): eleven finite spectral area cases; cutoff ratios4,16,64, 201 time points, quadrature orders512/1024 (largest comparison residual2.18e-14); mean-energy formula checks; analytic error/energy evaluations at epsilon1e-2 through1e-12. Large-cutoff results are formula evaluations, not oscillatory quadrature or laboratory simulations.

```sh
OPENBLAS_NUM_THREADS=1 /home/User/numpy_venv/bin/python experiments/17-s6-primitive-inquiry-20261210/check_pi01.py
OPENBLAS_NUM_THREADS=1 /home/User/numpy_venv/bin/python experiments/17-s6-primitive-inquiry-20261210/check_pi02.py
```

Universal and infinite-dimensional statements rely on the archived proofs, not finite checks. No theorem prover, independent referee or empirical experiment was used. Source access, comparisons and failed access attempts are explicit in [SOURCES.md](SOURCES.md); retained raw-byte hashes are in [SOURCE_MANIFEST.json](SOURCE_MANIFEST.json). Actual remote persistence is verified separately at the final immutable commit; Git transport is not scientific validation. No matching experiment17 CI exists in the inherited path-filtered workflows, so no CI qualification is claimed.

## Assessment and honest stopping boundary

M3 for both complete scoped derivations reported; residual N1 at most, with N0 for recognized ingredients and carriers. Achieved original significance remains unknown. No parent-question score is inherited. The structured records below describe the bounded next action, not a forecast of a foundational discovery.

```json
[
 {"candidate":"PI01","assessed_on":"2026-12-10","maturity":3,"novelty_evidence":1,"tractability":0,"leverage":2,"falsifiability":3,"confidence":"medium","significance_potential":null,"significance_achieved":null,"basis":"Complete matrix derivations reported; finite swap/carrier checks; direct prior global-carrier and de Finetti formula collisions. No universal simulation theorem.","next_step":"Preserve and stop this standalone route; reopen only on a genuinely different operational repeat-preparation axiom with a consequential implication.","blocker":"The stronger premise needed to restore matrix independence is not derived, and known correlated carriers evade it.","likelihood":{"band":"unknown","milestone":"field-selection or operational preparation reconstruction","horizon":"unspecified","rationale":"No current new significance-preserving reduction."},"cost":{"inference_minutes":null,"cpu_minutes":null}},
 {"candidate":"PI02-R1","assessed_on":"2026-12-10","maturity":3,"novelty_evidence":1,"tractability":3,"leverage":2,"falsifiability":3,"confidence":"medium","significance_potential":null,"significance_achieved":null,"basis":"Complete scoped area/finite-error/minimax derivation and finite diagnostics; exact proof comparison to qualitative spectral no-go and identical untruncated Cauchy dilation. Closest quantitative priority unresolved.","next_step":"One bounded manual correctness/closest-priority review of exact R1, then repair, narrow or abandon.","blocker":"No authorized external reviewer available in-session; no independent audit or broad quantitative lineage clearance.","likelihood":{"band":"unknown","milestone":"defensible original quantitative residual","horizon":"one bounded review","rationale":"Known ingredients compose simply; priority and exact formulation need challenge."},"cost":{"inference_minutes":null,"cpu_minutes":null}}
]
```

The existing authorized inference was not reported exhausted. Scientific stopping is specific to these screened routes: the exact primitive-selection consequence remains unproved, the qualitative autonomous-law obstruction is already known, and the finite-accuracy core has converged at a correctness/priority gate. Accumulating more carrier cases, constants or finite cutoffs would lose the campaign's significance objective. This is not a claim that all foundational science is exhausted.

Give an owner-relayed reviewer the actual [PI02 proof packet](PI02_AUTONOMOUS_MARKOV_ENERGY.md) and full [copy-ready bounded prompt](REVIEW_PROMPT_PI02_R1.txt). [REVIEW_MANIFEST_PI02_R1.json](REVIEW_MANIFEST_PI02_R1.json) binds their exact hashes. **Prepared only; not dispatched.** Gemini has no allowance. Return a report bound to R1 and proof hash; adjudicate substantive objections before changing dependent claims. No duplicate PI01 review task is manufactured for recognized carrier results.

A potentially more consequential future question is to classify finite-dimensional semigroups admitting a semibounded autonomous dilation even when infinite initial energy is allowed. Known positive-observable long-time no-go results and faithful-invariant-state structure are leads, not a proved equivalence or a novel route established here. In particular, neither “only unital laws” nor “all laws with faithful invariant state” is asserted. Before pursuing it, find an actual sufficiency construction or falsifier and compare exact prior literature; do not turn a necessary-condition corollary into a classification.

## Resume and preservation

Fetch live main and the campaign target before every later write; inspect drift and exact target blobs. Resume with a substantive returned PI02 review, a direct source collision or a genuinely new primitive-level reduction. Do not routinely extend either earlier campaign or these scoped probes. Keep this active worktree and primary-source evidence. No worktree was removed, relocated or cleaned destructively; no dependencies were installed and no builds require retention. The separate transport receipt records local precursor reachability and final remote-file equality. Nothing continues automatically.
