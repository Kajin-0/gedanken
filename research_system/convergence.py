"""Read-only research routing; never infer scientific validity or novelty."""
import argparse
import json
from collections import Counter
from pathlib import Path
from validate import validate, require
from qualification_view import qualification_view, compare_snapshots

ROOT = Path(__file__).resolve().parent
ACTIVE = {"explore"}
BLOCKED = {"invalidated", "superseded"}

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def validate_questions(portfolio, graph, registry):
    require(registry["schema_version"] == 1, "question schema")
    campaigns = {c["id"]: c for c in portfolio["campaigns"]}
    claims = {c["id"]: c for c in graph["claims"]}
    seen, obligations = set(), set()
    for q in registry["questions"]:
        require(q["id"] not in seen, "duplicate question")
        seen.add(q["id"])
        require(q["campaign"] in campaigns, "unknown question campaign")
        require(q["status"] in {"open", "parked", "closed"}, "question status")
        require(type(q["potential"]) is int and 0 <= q["potential"] <= 6, "question potential")
        require(bool(q["target"].strip()) and bool(q["scope_note"].strip()), "empty question")
        require(len(q["claim_ids"]) == len(set(q["claim_ids"])), "duplicate question claim")
        require(all(i in claims for i in q["claim_ids"]), "unknown question claim")
        require(bool(q["obligations"]), "missing obligations")
        for o in q["obligations"]:
            require(o["id"] not in obligations, "duplicate question obligation")
            obligations.add(o["id"])
            require(bool(o["statement"].strip()), "empty obligation")
            require(o["status"] in {"open", "partial", "reported", "checked", "refuted"}, "obligation status")
            if o["status"] in {"checked", "refuted"}:
                require(bool(o.get("evidence")), "missing obligation evidence")

def snapshot(portfolio, graph, registry):
    _, _, _, blocked = validate(portfolio, graph)
    validate_questions(portfolio, graph, registry)
    nodes = {n["id"]: n for n in graph["claims"]}
    campaigns = {c["id"]: c for c in portfolio["campaigns"]}
    blocked = set(blocked)
    eligible = {i for i,n in nodes.items() if i not in blocked and campaigns[n["campaign"]]["status"] in ACTIVE}
    children = {i: set() for i in nodes}
    for i,n in nodes.items():
        for d in n["depends_on"]:
            children[d].add(i)
    def descendants(i):
        seen, stack = set(), list(children[i])
        while stack:
            j = stack.pop()
            if j not in seen:
                seen.add(j)
                stack.extend(children[j])
        return seen
    def axis(n, k):
        return n.get("assessment", {}).get(k)
    def potential(n):
        return n.get("significance", {}).get("potential")
    def high(n):
        return (potential(n) or 0) >= 4
    def mature(n):
        return (axis(n,"maturity") or 0) >= 4
    def novelty(n):
        return (axis(n,"novelty_evidence") or 0) >= 3
    proof, priority = [], []
    for i in sorted(eligible):
        n = nodes[i]
        affected = descendants(i) & eligible
        high_affected = sum(high(nodes[j]) for j in affected)
        row = dict(id=i, campaign=n["campaign"], source=n["source"],
                   potential=potential(n), maturity=axis(n,"maturity"),
                   novelty=axis(n,"novelty_evidence"),
                   descendants=len(affected), high_potential_descendants=high_affected,
                   next_step=n.get("assessment",{}).get("next_step"),
                   blocker=n.get("assessment",{}).get("blocker"))
        if not mature(n) and (high(n) or high_affected):
            proof.append(row)
        if mature(n) and high(n) and not novelty(n) and row["novelty"] != 0:
            priority.append(row)
    # Explicit lexicographic triage, not composite ordinal arithmetic.
    proof.sort(key=lambda r:(-r["high_potential_descendants"],-r["descendants"],-(r["potential"] or 0),r["id"]))
    priority.sort(key=lambda r:(-(r["potential"] or 0),-r["high_potential_descendants"],r["id"]))
    counts = Counter(n["campaign"] for n in nodes.values())
    coverage = [{"campaign":i,"status":c["status"],"indexed_claims":counts[i],
                 "observed_commit":c["observed_commit"],
                 "coverage":"partial_or_unknown" if counts[i] else "unindexed_or_unknown"} for i,c in sorted(campaigns.items())]
    questions = []
    for q in registry["questions"]:
        questions.append({"id":q["id"],"campaign":q["campaign"],"target":q["target"],
                          "status":q["status"],"eligible":q["status"]=="open" and campaigns[q["campaign"]]["status"] in ACTIVE,
                          "obligations":q["obligations"],"blocked_claims":sorted(set(q["claim_ids"])&blocked)})
    qualification = qualification_view(nodes, campaigns, blocked)
    return dict(scope="Indexed snapshot only; live branch coverage unknown; no scientific scores inferred.",
                qualification=qualification,
                counts=dict(claims=len(nodes), relationships=len(graph["relationships"]),
                            high_potential=sum(high(n) for n in nodes.values()),
                            m4_plus=sum(mature(n) for n in nodes.values()),
                            high_m4_n3=sum(high(n) and mature(n) and novelty(n) for n in nodes.values()),
                            achieved_rated=sum(n.get("significance",{}).get("achieved") is not None for n in nodes.values()),
                            blocked=len(blocked)),
                coverage=coverage, questions=questions, proof_queue=proof, novelty_queue=priority)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--graph", default=ROOT/"GRAPH.json", type=Path)
    p.add_argument("--portfolio", default=ROOT/"PORTFOLIO.json", type=Path)
    p.add_argument("--questions", default=ROOT/"QUESTIONS.json", type=Path)
    p.add_argument("--live-dir", type=Path, help="Read a disposable live_registry output directory and its manifest")
    p.add_argument("--baseline", type=Path, help="Compare with an earlier v4.1 --json snapshot")
    p.add_argument("--json", action="store_true")
    p.add_argument("--limit", type=int, default=10)
    a = p.parse_args()
    if a.limit < 0:
        p.error("--limit must be nonnegative")
    manifest = None
    if a.live_dir is not None:
        if (a.graph, a.portfolio, a.questions) != (ROOT/"GRAPH.json", ROOT/"PORTFOLIO.json", ROOT/"QUESTIONS.json"):
            p.error("--live-dir cannot be combined with explicit registry paths")
        a.graph, a.portfolio, a.questions = (a.live_dir/n for n in ("GRAPH.json", "PORTFOLIO.json", "QUESTIONS.json"))
        manifest = load(a.live_dir/"manifest.json")
        if manifest.get("errors") or manifest.get("compiled_claims") is None:
            p.error("live manifest reports failed/incomplete compilation")
    d = snapshot(load(a.portfolio),load(a.graph),load(a.questions))
    if manifest is not None:
        if manifest["compiled_claims"] != d["counts"]["claims"] or sorted(r["campaign"] for r in manifest["campaigns"]) != sorted(r["campaign"] for r in d["coverage"]):
            p.error("manifest count or campaign coverage does not match supplied registry")
        d["supplied_pins"] = dict(main=manifest["main"], campaigns=[dict(campaign=r["campaign"], head=r.get("head"), coverage=r["coverage"], matches_index_observation=r.get("matches_index_observation")) for r in manifest["campaigns"]], scope="Supplied manifest, not a cryptographic binding or complete census")
    if a.baseline is not None:
        previous = load(a.baseline)
        if "qualification" not in previous or "questions" not in previous or "counts" not in previous:
            p.error("baseline must be a v4.1 --json snapshot")
        d["delta"] = compare_snapshots(previous, d)
    if a.json:
        print(json.dumps(d,indent=2,ensure_ascii=False))
    else:
        print(d["scope"])
        print(json.dumps(d["counts"],sort_keys=True))
        for k in ("proof_queue","novelty_queue"):
            print(f"\n{k}: {len(d[k])} eligible indexed entries")
            for r in d[k][:a.limit]:
                print(f"  {r['id']} | M{r['maturity']} N{r['novelty']} S{r['potential']} | high downstream {r['high_potential_descendants']}")
        v = d["qualification"]
        print("\nQualification review (advisory only; no gate pass inferred):", len(v["review"]), "review,", len(v["excluded"]), "excluded")
        print(json.dumps(v["reason_counts"], sort_keys=True))
        for r in v["review"][:a.limit]:
            print(f"  {r['id']} | M{r['maturity']} N{r['novelty']} S{r['potential']} | {', '.join(r['reasons'])}")
        for r in v["excluded"][:a.limit]:
            print(f"  Excluded {r['id']} | {', '.join(r['reasons'])}")
        print("\nQuestion obligations (indexed status only):")
        for q in d["questions"]:
            print(f"  {q['id']} | {q['status']} | {dict(sorted(Counter(o['status'] for o in q['obligations']).items()))}")
        if "supplied_pins" in d:
            print("\nSupplied main pin:", d["supplied_pins"]["main"])
            for r in d["supplied_pins"]["campaigns"]:
                print(f"  {r['campaign']} | {r['head']} | {r['coverage']} | matches indexed observation: {r['matches_index_observation']}")
        if "delta" in d:
            delta = d["delta"]
            print("\nRecorded snapshot delta (not a scientific census):", delta["counts"])
            for key in ("qualification", "obligations"):
                for kind, ids in delta[key].items():
                    print(f"  {key} {kind}: {len(ids)} | {', '.join(ids[:a.limit])}")
            for r in delta["obligation_status_transitions"][:a.limit]:
                print(f"  {r['id']}: {r['before']} -> {r['after']}")
        print("\nCoverage (not live branch census):")
        for r in d["coverage"]:
            print(f"  {r['campaign']}: {r['indexed_claims']} ({r['coverage']})")

if __name__ == "__main__":
    main()
