# Second foundational backcasting campaign — resumable checkpoint

2026-12-10, Research OS v4.2. Live main base `94ecf3fd499d98b8e5ccd9c56b309ae46e01ee64`; branch `research/s6-foundational-backcasting-20261210`; isolated worktree `/home/User/worktrees/gedanken/s6-foundational-backcasting-20261210`. This directory contains all campaign changes. No S5/S6 breakthrough, independent validation, manuscript readiness or priority clearance is established.

## Scientific outcome

Five elementary questions were backcast from decisive positive **and** negative answers in [BACKCASTS.md](BACKCASTS.md), with consequences, exact targets, hidden premises, tractable footholds, literature and overlap screening. Two received concrete mathematical investigations. The first campaign and IQ37/38 were recovered and preserved, not extended; see [RECOVERY.md](RECOVERY.md).

**FC01: could every unknown quantum identity move right in a closed local world?** [The complete R1 proof packet](FC01_OSCILLATOR_WORKSPACE.md) constructs an exact data-qubit shift with one ordinary oscillator per cell, identity return of every oscillator, eight nearest-neighbor/onsite microlayers, local generator norm<=4, and intermediate reference-energy amplification<=40. It folds a known half-plane chiral SWAP drive into oscillator binary digits. Finite cutoffs retain a compensating opposite high-energy bit shift; their energy-constrained channel error is O(sqrt(E/Lambda)), with a matching-order coherent falsifier. Conservation of energy at **every** step obstructs the exact shift already in the two-mode one-excitation sector; endpoint conservation alone does not. Full assumptions and domains are in the packet.

This falsifies the proposed rescue of the finite-spin shift obstruction by finite mean-energy regularity alone. It does **not** classify physically realizable bosonic dynamics. The control manipulates infinitely many binary digits; bounded local generator norm and mean energy do not bound spectral bandwidth or control complexity. The half-plane mechanism, unrestricted infinite-factor trivialization, binary dictionary, one-particle index and cutoff method all have direct prior art. The fixed-spectrum combination may be useful synthesis; originality remains unresolved, not implied by the parent question's depth.

**FC02: does finite thermodynamics make commuting observables independent parts?** [The scoped derivation](FC02_ENERGY_AND_PARTS.md) gives both answers under different assumptions. Any finite bounded measurement/control list on its cyclic space admits a global H=D^2 with finite Gibbs trace at every beta>0, bounded commutators with sqrt(H), and finite energy after every fixed finite protocol. A free-product group supplies explicit commuting non-typeI factors. Conversely, positive affiliated local energies with compact additive total sublevels (also allowing a bounded interaction) force commuting factors to be typeI with finite multiplicity. A random-measurement counterattack heats the explicit group model indefinitely, E[H]_n>=n^2/36. Finite-history energy therefore cannot masquerade as a uniform no-heating condition. The route collides with word-filtration spectral geometry, standard factor corners, heat vision and split/nuclearity theory. STOP it as a standalone breakthrough route. No claim that its explicit group's finite correlation table separates from tensor correlations is made.

## Actual checks and limitations

Both committed scripts were executed successfully on the final recorded script hashes; receipts are [fc01_checks.json](fc01_checks.json) and [fc02_checks.json](fc02_checks.json). FC01 uses existing NumPy2.4.2; FC02 uses Python standard-library exact integers/Fractions. No dependencies installed, external inference launched or workers used.

FC01 checks 8241 half-plane trajectories; 1080 finite-cylinder vertices across heights1--12 including both boundary flows; 5208 local two-cycles; coherent interpolation and pure-state error formulas; and 1000 seeded coherent channel-error samples. FC02 checks 3070 reduced words, 27630 exact left/right commutations, 18420 length/energy transfers, and 60 exact rational radial heating steps, comparing the first6 with full group evolution. Floating partition tails are diagnostics, not interval certificates. Universal, domain and factor statements rely on the archived analytic reasoning and stated standard imports, not finite checks. No proof assistant, experiment or independent audit was run.

Reproduce from repository root:

```sh
OPENBLAS_NUM_THREADS=1 /home/User/numpy_venv/bin/python experiments/16-s6-foundational-backcasting-20261210/check_fc01.py
python3 experiments/16-s6-foundational-backcasting-20261210/check_fc02.py
```

[SOURCES.md](SOURCES.md) separates direct primary proof comparisons from abstract/indexed-only access and records retained source hashes. No full copyrighted articles are committed. All remote persistence and repository-integrity claims must be checked against the actual final transport receipt, not inferred from this document.

## Qualification and next authorized action

At this checkpoint FC01 is M3 (complete scoped derivation reported), residual N1 (priority unresolved); FC02 is M3, N0 for the recognized ingredients. Achieved original significance is unknown. No same-agent audit is called independent review. The structured assessment below applies to exact scoped results, not the parent foundational questions.

```json
[
  {"candidate":"FC01-R1","assessed_on":"2026-12-10","maturity":3,"novelty_evidence":1,"tractability":3,"leverage":2,"falsifiability":3,"confidence":"medium","significance_potential":null,"significance_achieved":null,"basis":"Archived analytic derivation and finite deterministic diagnostics; direct comparisons with GNVW, chiral SWAP and unrestricted infinite-factor shift proofs. Fixed-spectrum residual not adversarially priority-cleared.","next_step":"Bounded manual proof/prior-art review of the exact R1 packet, then repair or abandon on substantive evidence.","blocker":"No authorized fresh external reviewer available within this session; owner can relay prepared packet manually. No permission to dispatch or spend is inferred.","likelihood":{"band":"unknown","milestone":"original defensible residual after review","horizon":"one bounded review","rationale":"Known mechanisms dominate; independent correctness and closest-priority result unresolved."},"cost":{"inference_minutes":null,"cpu_minutes":null}},
  {"candidate":"FC02","assessed_on":"2026-12-10","maturity":3,"novelty_evidence":0,"tractability":0,"leverage":2,"falsifiability":3,"confidence":"medium","significance_potential":null,"significance_achieved":null,"basis":"Scoped filtration and factor-corner proofs reported; exact group/heating diagnostics; direct heat-vision theorem collision. Standard classification imports not newly audited.","next_step":"Stop standalone route; reuse only as a scoped assumptions audit.","blocker":"No original foundational consequence beyond known machinery established.","likelihood":{"band":"unknown","milestone":"a new operational subsystem axiom with a nonstandard consequence","horizon":"unspecified future investigation","rationale":"No credible new proof lever identified; not forecast from the current elementary reductions."},"cost":{"inference_minutes":null,"cpu_minutes":null}}
]
```

The manual review deliverable is complete: give the owner-relayed reviewer [FC01_OSCILLATOR_WORKSPACE.md](FC01_OSCILLATOR_WORKSPACE.md) and the full [copy-ready R1 prompt](FC01_REVIEW_PROMPT_R1.txt). [REVIEW_MANIFEST_R1.json](REVIEW_MANIFEST_R1.json) binds both hashes and scope. **Prepared only; not dispatched.** Gemini has no allowance. No inference quota exhaustion is asserted; the stopping reason is scientific convergence at the available review/priority gate and lack of a distinct credible new foundational lever among the screened alternatives. Filling remaining time with digit-control variants or corner lemmas would contradict this campaign's backcasting objective.

Reopen FC01 on a substantive returned review, a direct fixed-spectrum source collision, or a new operationally justified restriction with a concrete decisive proof/falsifier and a consequential implication. Repair exact affected claims and rerun only affected checks. Do not automatically promote the result after PASS. Reopen FC02 only with an actual new locality/energy axiom beyond the already exposed distinction; do not extend easy filtrations. Other parked backcasts need a fresh discriminatory lever before technical work. No scheduling or promise of unattended continuation.

## Preservation

Retain this active worktree and private primary-source evidence for resumption. No other worktree was removed or moved, and no destructive cleanup was performed. There are no retained builds or newly installed dependencies. Before any later write, fetch live main and this exact branch, inspect drift and apply the root integrity protocol. The first campaign's exact f71344a checkpoint and R2 manual packet remain authoritative for that separate campaign.
