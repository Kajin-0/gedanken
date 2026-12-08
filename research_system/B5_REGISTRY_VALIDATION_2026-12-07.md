# B5/B5b canonical registry validation receipt
2026-12-08T04:56:16Z–04:56:18Z (Dec 7 EST). Local execution on byte-identical copies of canonical remote files; Python 3.13.5. No new paid compute or CI claimed. Main input snapshot 665b686a8f04083c7eb2d1a44f54085f431f4a74; research HEAD 2a475a38fb441d97211cb6a823336bfccbe9e04c.

Git blob hashes locally computed and separately fetched from live main (exact matches):
- GRAPH.json ec3e442a9660171db4d3429787d1ddad5294d978
- PORTFOLIO.json 3d227af2d8f8eae5cd7149afa3bd13a769df9da5
- validate.py be8de273326a479729374d49ff162d8130a1d589
- test_validate.py 61d2bbab8af6a35e969d9d90c6c01b389e78e90b

The previous byte-identical registry snapshot was patched locally, hash checked against remote before tests. Actual commands (both exit 0):
```
python research_system/validate.py
python research_system/test_validate.py
```
Actual stdout:
```
STRUCTURE PASS: 6 campaigns, 27 claims, 38 relationships; blocked=[]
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

Remote verification:
- B5 pinned e01e2ca29f97303839ad15b713c64d71ffc2aee8; proof blob 0ead186089cd45991d8c317f7d12d81f598ba0a3 (verified immutable ref and live branch).
- B5b pinned 5c8dbc64d95ec73049f65a423a4ed8a02efac478; proof blob 145bd1aa6e6293a1d35ef0d3f8bd81ce20007e4e (same).
- HANDOFF.md blob 6647bd2eadd51fec5ef13eecf0f1ef3b7fd3ec4a; CURRENT_STATE.md blob 70d1fd3728cfeb516e942f63b52a807aeca21316.
- Compared research branch to 246dcdf3db56b697b7f5a3397f0a4c8f0634524d: five commits, only two new research notes, handoff, and appended state pointer; no historical scientific text deleted. Main from b61106eb84d93e50ade4e454a32651849e88bf72 to validation input head changed only registry and portfolio. This receipt is a subsequent documentation-only commit.

Scope: tests validate registry structure, not analytical correctness, scientific originality, independent replication, or full-wave simulations. B5/B5b remain same-agent analytical candidates. No new load-bearing scientific numerical tests run; no fabricated execution receipt. Frozen tracks/manuscripts unchanged. No manuscript prepared.
