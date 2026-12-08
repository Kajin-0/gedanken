# Infrastructure v1 execution receipt
2026-12-08T03:51:41Z (2026-12-07 22:51:41 EST). Local execution in assistant container, Python 3.13.5. No paid API or external compute. No independent agent or CI run. This is infrastructure verification, not verification of historical science.

Commands (from repository root after checkout):
```
python research_system/validate.py
python research_system/test_validate.py
git hash-object research_system/PORTFOLIO.json research_system/GRAPH.json research_system/validate.py research_system/test_validate.py
```

The actual local runs were from a temporary directory using byte-identical copies of these files. The three already-remote inputs were reconstructed locally and matched their fetched Git blob hashes. The regression script was executed locally before upload. Exit status 0 for both validation and regression.

Git blob hashes:
- PORTFOLIO.json f1a353b4f4492bfa8e5431ca34c64bb02944f5fe
- GRAPH.json 5da855b06468da910a637270abaeea61723a2e6e
- validate.py be8de273326a479729374d49ff162d8130a1d589
- test_validate.py 61d2bbab8af6a35e969d9d90c6c01b389e78e90b

Raw stdout:
```
STRUCTURE PASS: 6 campaigns, 3 claims, 1 relationships; blocked=[]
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

An additional local harness ran the same eight mutations against the actual registry instead of the fixed fixture and passed. All six canonical state paths were fetched at their pinned commits via GitHub. No full scientific re-audit or automated remote link checker; claim nodes remain candidates. No new publication or scientific result is claimed. The index is intentionally incomplete. Future work: test actual fresh-context recovery, measure context overhead, improve the registry only as necessary for scientific reuse, add cross-repository records incrementally, and consider stronger status/evidence validation if supported claims are registered.
