# B9 registry and research validation receipt
2026-12-08T13:20:33Z. Main input snapshot 1d09914003c7c4a117f35550f4dd280ec5f18b7e; research head e7fcfca0176fae206d65f9006b57acd615387935. One agent, $0 added expense.

Full remote GRAPH.json blob 58916c27d274e0627035bc1d415561f87e98fcd2 and PORTFOLIO.json ee483fabc9f2d9c2aa2d36df8c00d44acdbd4fa6 fetched at pinned main. Direct JS evaluation of all canonical structural predicates against full JSON passed (schema, fields, enums, IDs, hashes, dependencies, edge consistency, cycles, blocked status): 6 campaigns, 42 claims, 61 relationships, blocked=[]. An initial retrieval script attempted to parse the Python source as JSON and failed before any validation; corrected retrieval then checked full JSON. No validation failure concealed.

Canonical Python validator source hashes byte-identical to remote: validate.py be8de273326a479729374d49ff162d8130a1d589; test_validate.py 61d2bbab8af6a35e969d9d90c6c01b389e78e90b. Connector does not mount full raw JSON locally. Canonical Python execution used predicate-preserving structural projection of fetched registry (exact IDs, statuses, source commits, dependencies, edge endpoints/types; fields tested solely for truthiness replaced by true after direct full remote check). Projection source blob cd0a070f93a5d01222b0693e5ce4c830ff3eab3b, reconstructed GRAPH.json 8dc9273b212a08006be6a3854b96442d992f5ceb, PORTFOLIO.json 5dc7b68607cc30ee0b89753e6db25aefb9ca189d. This is NOT byte-identical raw registry. Python 3.13.5; commands python validate.py and python test_validate.py, both exit 0. Actual stdout:
```
STRUCTURE PASS: 6 campaigns, 42 claims, 61 relationships; blocked=[]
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
Full remote predicate check and local canonical projection execution distinct. No CI or scientific proof validation claimed.

Remote B9 proof pinned d9a698ec6aeca13c2b9c486a32fbba26094386e0, blob 2b77ed03e573f92bd5efdb4944be3183e7af9d2a, verified identical at live research head. Script 71dfccc408a363e76a5051c19a856bc3acecb9bb and stdout 295d41ff7dc83bbf43976517261952e013dfdef8 verified match actual local run 2026-12-08T13:13:49Z, exit 0, 125 scalar cases, 32 passive networks, four chain exponents and four weak phase coefficients. HANDOFF 43e4c7a79638babd6b22feaaad130697e47105fb; CURRENT_STATE 6fcaabbf992df5109f8c6b8da7dee764df5428a3. All scientific results same-agent analytical candidates, no independent replication, full Maxwell verification, physical prep/reset closure, or originality clearance. No manuscript. Earlier research and frozen tracks retained.
