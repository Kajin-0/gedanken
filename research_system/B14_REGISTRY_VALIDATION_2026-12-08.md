# B14 research and registry validation receipt
2026-12-08T15:02:54Z local registry run. Main snapshot 34209658af44034b1d95ed61c1b7b65d6bc60d61; research head c58848946739bfd9a9acf6ceabb0310ef895762e. One agent, zero additional expenditure.

Raw remote GRAPH.json 0af979ef3f88556eb13842e48d643bfd7a00b8de and PORTFOLIO.json 10c973148c961d2f6b666ca523d2239d14ec5ba9 fetched at pinned main. Direct evaluation of all canonical structural predicates against full JSON passed: RAW REMOTE STRUCTURE PASS; 7 campaigns, 67 claims, 101 relationships, blocked=[].

Canonical Python scripts copied from prior verified B13 run, byte-identical to remote hashes validate.py be8de273326a479729374d49ff162d8130a1d589 and test_validate.py 61d2bbab8af6a35e969d9d90c6c01b389e78e90b. Python3.13.5 execution on predicate-preserving projection of fetched registry (prior B13 projection updated with exact remote B14 four claims, five relationships, one source and campaign head). Exact IDs, statuses, commit hashes, dependencies, edge endpoints/types; truthiness-only fields replaced by true after raw remote check. NOT byte-identical raw JSON. Projection blob 6434e65d719ff0cefd075394b1abaf761d3719bd, projected GRAPH.json 8bcee428532499582d529357d39f92dbecbea394, PORTFOLIO.json 5cbacfa4a27afcdc78a898bd592277f3d7d50220. Actual command python validate.py && python test_validate.py, exit0. Actual stdout:
```
STRUCTURE PASS: 7 campaigns, 67 claims, 101 relationships; blocked=[]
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

B14 derivation pinned 517670c29f70751bb2e8af61fb304620e6355d30, blob 1a3adca5774061d528aa493e7e12a083d6263ca7, verified identical at live branch. B11 8c9db90e64cb9129add9bef5ddf1f08c6c203cdb, B12 2f88109e03bce7d80946250a4e33e6a4fd0c836f, B13 e21824ec1b1b5a4c354b8e3bd7a8385e045b54f6 unchanged. Actual local B14 run 2026-12-08T14:56:57Z, Python3.13.5 NumPy2.3.5 SciPy1.17.0, OPENBLAS_NUM_THREADS=1 python verify_b14.py | tee b14_stdout.txt, pipeline statuses 0 0. Script 25ed5ca17b19f0ed783923905ac979e429997421 and stdout ec57af262e2f1ff138dc948b72e9c1e7049369a5 verified exact remote hash match on first upload. Seven diagnostics: three finite-regularity compact 1D derivative-field correlation integrals, one smooth-bump slope diagnostic, three finite oscillator Weyl-qubit evolutions. Not full Maxwell, continuum error certification or experimental detection. HANDOFF 34c7deb5125a6f97fd8507b3136a791a227e056a, CURRENT_STATE 25ffb8660eaf75c727f8744e668f28eca2aefd10.

B14 joint bounds are same-agent analytical candidates, no independent replication or originality clearance. Two-hop path delay uses rigid finite-dimensional material and independent fields, not actual relativistic internal material propagation. Smooth-profile onset not uniform under profile shrinking. Strict-locality/finite-photon incompatibility established prior art, not new theorem; mixed extension recent abstract only, full PDF unavailable. Energy calibration does not price full source/receiver work. B11–B13 hard-support models retained within original scopes. No manuscript; all frozen campaigns preserved.
