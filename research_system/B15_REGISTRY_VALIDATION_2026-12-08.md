# B15 research and registry validation receipt
2026-12-08T15:15:16Z local registry run. Main snapshot 322cbe72d29f6a5e80f31ac01572c2be550eb551; research head 201c285ab74c6b2449ee54a75ef7f8a0c4904d5b. One agent, zero additional expenditure.

Raw remote GRAPH.json 49150c7e3d538f01e40cd387f9914684cfb5b379 and PORTFOLIO.json b12656841b7cec6d9d269cad02cd6d2a8a0fd59e fetched at pinned main. Direct evaluation of canonical structural predicates against full remote JSON passed: 7 campaigns, 71 claims, 107 relationships, blocked=[].

Canonical Python sources copied from verified B14 run, exact matching remote hashes validate.py be8de273326a479729374d49ff162d8130a1d589 and test_validate.py 61d2bbab8af6a35e969d9d90c6c01b389e78e90b. Python 3.13.5. Canonical execution on predicate-preserving projection (prior B14 projection updated with exact remote B15 four claims, six relationships, source commit and campaign head; truthiness-only fields replaced with true after full remote check). NOT byte-identical raw JSON. Projection 8948950ea42b85679068377db49897ac9899a2a1, projected GRAPH.json f3ecc1df1217994f994218edef9a7b9c1a3d7b60, PORTFOLIO.json 2bc2f8c3884bd9cc3453c7cf4a79c0d4c7df40f7. Actual command python validate.py && python test_validate.py, exit0. Output:
```
STRUCTURE PASS: 7 campaigns, 71 claims, 107 relationships; blocked=[]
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
Not CI or proof verification.

B15 derivation pinned b09aba47d81ed5843ad6d0134b026a9cc6b2667e, blob f7cdac4e9c79523420d893194a168d162d531d93, identical at live branch. B14 1a3adca5774061d528aa493e7e12a083d6263ca7, B13 e21824ec1b1b5a4c354b8e3bd7a8385e045b54f6, B12 2f88109e03bce7d80946250a4e33e6a4fd0c836f, B11 8c9db90e64cb9129add9bef5ddf1f08c6c203cdb unchanged. Local final numerical run 15:09:24Z Python3.13.5 NumPy2.3.5 SciPy1.17.0, OPENBLAS_NUM_THREADS=1 python verify_b15.py > b15_stdout.txt 2>&1 exit0. Exact remote script 871e7e54e6b490ebd5a66f24eec0d9ca5380e2ad and stdout 69076405039b2c3c6c0073d1c18a5ba977251231 verified. Initial extended run 15:09:14Z pipeline statuses 1 0, archived exact script 78e853340bb62c963f1ed055af29d194a9bbee9e and stdout 13b9e1c761a7805e6262ca830a379d03248a61f8. Failed two-internal-field exponent 7.7785077350483265 vs target 8 and tolerance .2; final shortened times [.4,.32,.256,.2048] same tolerance gives 7.80887094. Initial stderr assertion observed but not captured in stdout. Final diagnostics 16 XY time points, 15 overlapping field/probe cases and 10 serial field cases including cutoff comparisons. No continuum truncation certification, full Maxwell or experiment. HANDOFF 17d6fc26af3bff147ff0f61d18101d1ad16aad72, CURRENT_STATE 0a19bfc749fb9ef5cbc2bad005647e67e5c079d5.

B15 same-agent analytical candidates; known LR weak-link and unbounded-onsite bounds and Weyl ingredients distinguished from joint serial bound. Independent link fields, bounded onsite operators, no shared-field shortcuts, rigid-cell interior and finite lattice tail caveats. No full relativistic matter, unified hard cap, operational long-time capacity or originality clearance. Frozen campaigns preserved, no manuscript.
