# B6/B7 registry and research validation receipt
2026-12-08T06:08:24Z. Main input snapshot a1e3232e87e2b3410a2bd3f2d4a685df072d887a; research head 0713a17747393c0ff7b1f7fb540fcb97b02efbc2. Zero added expenditure.

Full remote GRAPH.json (dcc06d4f9702d54ac9da888bb8cbd4e3c50f9854) and PORTFOLIO.json (9d2daef8521d75e9f4724fb89fa7e6e7fdf0eecc) fetched at the immutable main snapshot; all canonical structural predicates evaluated directly in JS (schema, nonempty fields, enums, hashes, unique IDs/dependencies, edge consistency, DFS cycle and blocked status). Result: 6 campaigns, 33 claims, 50 relationships, blocked=[]. No CI claimed.

For canonical Python execution, connector returns text rather than mounting files in local container. Used a predicate-preserving structural projection of fetched registry: exact campaign/claim IDs, schema versions, hashes, status, dependency and edge identities/types; fields tested only for truthiness replaced by their observed Boolean values. This is NOT a byte-identical copy of full JSON. Compact projection blob d14058c35e0313d6cebc6c4be81419032b2a4f60. Canonical script and regression source byte-identical to remote (git hash-object validate.py=be8de273326a479729374d49ff162d8130a1d589, test_validate.py=61d2bbab8af6a35e969d9d90c6c01b389e78e90b). Commands python validate.py and python test_validate.py, local Python 3.13.5, exit 0. Actual stdout:
```
STRUCTURE PASS: 6 campaigns, 33 claims, 50 relationships; blocked=[]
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
Separate full remote JS predicate check passed; no claim exact raw JSON ran through Python. Registry checks do not validate science or novelty.

Verified immutable B6 pin 0901fcadb1554f0edf3fbe80eb32040de5bb6f20, blob fa2dfe7d59a1534415bd4de254d23a6e5a4afc75. B6 pre-existed this cycle, historical tests not replayed. Verified B7 pin 3b8da823c1808601b8b1ae092f5734ddd2ad36dc, blob 339b7181375875c8c32a64bc0d9eb675cb0e8653 at both immutable pin and live branch. B7 actual executed script and stdout hash matches: 982ccdb100ffde391366ff54d120886b06198319, 94ec89ab5147a45d7bbfbd7d0df15797dde0c80b. Handoff b9f4a7fe6b0c795bd8a27448d1d02c820603c65c; current state 94b7e9827391c6835979cd67720aaa1b8d35d533. All new analytical claims remain candidates. No full-wave or quantum-device validation, independent replication, or originality clearance; no manuscript.
