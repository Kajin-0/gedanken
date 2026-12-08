# B4 registry validation receipt — 2026-12-08 UTC

Validated at 2026-12-08T04:29:58Z in the local execution environment against byte-identical copies of the canonical files fetched from GitHub. Main snapshot: f9bfaba87daa3ac4766ccbcdd90a0ebb93a66328. Research head: 246dcdf3db56b697b7f5a3397f0a4c8f0634524d.

Git blob hashes (local git hash-object matched fetched GitHub blobs):
- GRAPH.json: 91d35ff9d1571fe4095195b08632172eed29df2c
- PORTFOLIO.json: f02cebd3bfa2a3ee00ad1ee7fcafa0b4ac536ed7
- validate.py: be8de273326a479729374d49ff162d8130a1d589
- test_validate.py: 61d2bbab8af6a35e969d9d90c6c01b389e78e90b

Commands:
```
python research_system/validate.py
python research_system/test_validate.py
```

Actual stdout:
```
STRUCTURE PASS: 6 campaigns, 19 claims, 23 relationships; blocked=[]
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

Both commands completed successfully. During manual reconstruction, a superscript 4 in the graph was initially transcribed as caret notation; blob verification caught the mismatch and the exact remote spelling was restored before rerunning both tests. This receipt validates registry structure and dependency semantics only; it does not establish scientific correctness, novelty, or independent replication. No CI run claimed.

Research artifact blob hashes independently re-fetched at the research head:
- B4_FINITE_DURATION_2026-12-07.md: 48feb07435cea5af4ecd346aa1e8db182c3f3774
- verify_b4_finite_time.py: 89b6c25d020ecc074ef8253db87d1491805f194c
- b4_finite_time_stdout.txt: 1fb76f826c3a4749dc6d022f76aba33a4f8d9d03
- HANDOFF.md: dd91afc4461d60de6f12e236615939979c98d01c
- CURRENT_STATE.md: ffe1f882ce87bd17914d263eeba25585501eb8db
