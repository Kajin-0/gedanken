# B13 research and registry validation receipt
2026-12-08T14:48:07Z final local registry run. Main snapshot d92cd2130b5ac57fc2ed7ef3b41610d06e926e12; research head ffd7f71c66f55519ffb251353506f499b7500b37. One agent for this research cycle, zero added expense.

Initial registry snapshot 16282cf915ea87a77ebad466f6ab72981f6512e9 passed full remote structural predicates and canonical projected Python run at 14:46:25Z (6 campaigns, 63 claims, 96 relationships, blocked=[], 8/8 regressions). Before receipt creation main advanced concurrently. Write guard stopped. Compare endpoint disconnected; fetched new head and exact commit patch, which appended arithmetic-predictability campaign to portfolio and changed indexed_on. Raw GRAPH.json unchanged a86d4f59ed0cfd52ecdfcbca0ca5df58b232b918; new PORTFOLIO.json c970744f3a6eff3a4db93988153648f2f79004b5. Preserved concurrent work, no overwrite. Rechecked all canonical predicates directly against full JSON at new pinned main; passed 7 campaigns, 63 claims, 96 relationships, blocked=[].

Canonical Python scripts copied from prior B12 verified run, byte-identical to remote: validate.py be8de273326a479729374d49ff162d8130a1d589, test_validate.py 61d2bbab8af6a35e969d9d90c6c01b389e78e90b. Used predicate-preserving structural projection of fetched registry (exact IDs, hashes, statuses, dependencies, relationship endpoints/types; truthiness-only fields replaced by true after raw remote check). Initial B13 projection extended B12 with four claims, seven edges; final projection includes newly observed seventh campaign. NOT byte-identical raw registry. Final hashes: projection 6caf42e382d8641d03f8ba18403d74dd53b01304, projected GRAPH.json 4394d865d5e042bef3aaa6087b57dabebd00b830, PORTFOLIO.json bb972e8ea66f29bea98e84ca34432b673e1a6d0f. Python3.13.5; actual command python validate.py && python test_validate.py, exit0. Actual stdout:
```
STRUCTURE PASS: 7 campaigns, 63 claims, 96 relationships; blocked=[]
PASS duplicate campaign
PASS duplicate claim
PASS dangling edge
PASS missing dependency
PASS cycle
PASS invalidated ancestor
PASS superseded ancestor
PASS analogy does not propagate invalidity
8 adversarial structural checks passed
```
No CI or proof validation implied.

B13 proof pinned 910798b6b47a8c7c8a8f49e83a10dd9e7cb9050b, blob e21824ec1b1b5a4c354b8e3bd7a8385e045b54f6, identical at live branch. B11 original blob 8c9db90e64cb9129add9bef5ddf1f08c6c203cdb and B12 blob 2f88109e03bce7d80946250a4e33e6a4fd0c836f verified unchanged. B13 actual local run 2026-12-08T14:38:37Z, Python3.13.5 NumPy2.3.5 SciPy1.17.0, OPENBLAS_NUM_THREADS=1 python verify_b13.py > b13_stdout.txt, exit0. Executed script blob 3615263ecf783c7f5520f51a884112136f5bdd9e and stdout 83479212211cf3ae35390d72d883bd9baf4fcbc4 exact remote hash match. Initial upload had extra blank line (43e5d4783d845730a9a0b7708f0ae6833443bbd3); corrected at 69dc675f0f650ce38a7817a2a9185383dce76efe. 10 weak scalar crossover, 16 latency, 4 Markov comparison diagnostics passed. Finite-dimensional quadrature only, no rigorous continuum error, new nonlinear many-photon simulation, spatial detector or Maxwell validation. HANDOFF a2eb8708d3dfc7d15bcb06f91c7853f953b6368b, CURRENT_STATE ab7aec28d20b1ba7ce3094a2bb94dc224d645773.

All new science same-agent analytical candidate, no independent replication or priority clearance. Non-Markov nonlinear photon upper, scalar 4/3/2 laws and controlled linear finite-mode Markov crossover distinct; general active saturation lower and relativistic localized signalling still open. No manuscript; frozen campaigns and concurrent portfolio addition preserved.
