# B12 research and registry validation receipt
2026-12-08T14:29:25Z local structural run. Main input snapshot 74e466194c9f26af28c9b5fbf6001e9dfc40e110; research head 6511f6005f2f8df87a1c8bb11ba02b90473d5f7e. One agent, zero added expenditure.

Full remote GRAPH.json 6e4f8da8ec6eca37aa106159e449e50beb49f402 and PORTFOLIO.json 9b8abe34fe0ed59fa6bca6e54b7db92d48710ebd fetched at pinned main. Direct JS evaluation of all canonical structural predicates passed on full JSON: RAW REMOTE STRUCTURE PASS; 6 campaigns, 59 claims, 89 relationships, blocked=[].

Canonical Python validator sources copied from prior verified run, checked byte-identical with remote: validate.py be8de273326a479729374d49ff162d8130a1d589 and test_validate.py 61d2bbab8af6a35e969d9d90c6c01b389e78e90b. Local execution on predicate-preserving structural projection, previous B11 compact projection extended with seven B12 claims, thirteen edges, source commit and observed campaign head as fetched from remote. Exact identifiers, hashes, status values, dependencies, relationship endpoints/types retained. Fields tested only for truthiness replaced by true after direct raw-remote check. Not byte-identical full registry JSON. Projection 9d7b9c1600fea68cc4b2d62f13c399efbe52dbff; projected GRAPH.json f2937b33efa4c5516c033986a9ac5417f329ece4, PORTFOLIO.json 17e81fe20381bdf7fc1a1dae8314924d3f380ad7. Python 3.13.5; python validate.py; python test_validate.py, both exit 0. Actual stdout:
```
STRUCTURE PASS: 6 campaigns, 59 claims, 89 relationships; blocked=[]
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
No CI or scientific proof validation implied.

B12 scientific derivation pinned 1639e32c335cc4642a92071509741198d4aec172, blob 2f88109e03bce7d80946250a4e33e6a4fd0c836f, identical at live research head. B11 original proof blob 8c9db90e64cb9129add9bef5ddf1f08c6c203cdb verified unchanged. B12 executed verify_b12.py blob 5f17b03bd603b9092b2cd3aa39d6270dc1b19f18 and raw stdout b467fe5fe039616237bf01861a0dff8e6f4fbdb1; executed verify_b12_finite_band.py blob 49091fae9155d3f0ee0fb6abc20c3351990f8919 and raw stdout f3133a4f7aac74ac2bd579c743c12707b3dad175. All four remote blobs verified exactly against local executed hashes. Actual execution times 2026-12-08T14:17:55Z and T14:20:02Z, Python3.13.5 NumPy2.3.5 SciPy1.17.0, OPENBLAS_NUM_THREADS=1 python <script> | tee <stdout>, both pipelines status 0 0. Six selected-mode QRT diagnostics, four ideal Poisson decoder cases, eight spin identity/evolution cases (two illustrative outside small-drive proof scope), four angular Gram quadratures, twelve finite-band/discrete-reservoir time points. Not full nonlinear high-count output density matrix, physical spatial detector, continuum convergence or Maxwell simulation. HANDOFF 93efa1e4c4e17434e862a21fa9aedd7a57411de4, CURRENT_STATE 0c877c15a7456428ec5a0a7cd66ab71b332378c6.

B11 hostile audit found no contradiction within exact assumptions; same-agent only. B12 abstract single-mode information all-q lower uses reduced drive, not uniform full-throughput variance. Spin lower only purely collective or specified local-dominated/short-window design regimes; arbitrary weak local loss long-window not closed. Finite-band upper and quartic leading coefficient concern global orthogonal reservoir occupation, not spatial detector arrival or relativistic causal front. No independent scientific validation or priority clearance, no manuscript. Frozen tracks preserved.
