"""Structural assessment validation and read-only inventory; never scores science."""
import argparse
import json
import re
from datetime import date
from pathlib import Path

AXES = {"maturity": 5, "novelty_evidence": 4, "tractability": 4, "leverage": 4, "falsifiability": 4}
BANDS = {"unknown", "low", "medium", "high"}

def check(ok, message):
    if not ok:
        raise ValueError("assessment: " + message)

def nonempty(x):
    return isinstance(x, str) and bool(x.strip())

def validate_assessment(a):
    check(isinstance(a, dict), "object required")
    day = a.get("assessed_on")
    try:
        check(isinstance(day, str) and date.fromisoformat(day).isoformat() == day, "invalid date")
    except ValueError:
        raise ValueError("assessment: invalid date") from None
    for k, limit in AXES.items():
        check(k in a and (a[k] is None or (type(a[k]) is int and 0 <= a[k] <= limit)), "invalid " + k)
    check(a.get("confidence") in BANDS, "invalid confidence")
    for k in ("basis", "next_step", "blocker"):
        check(nonempty(a.get(k)), "missing " + k)
    l = a.get("likelihood")
    check(isinstance(l, dict), "likelihood object required")
    check(l.get("band") in BANDS, "invalid likelihood band")
    for k in ("milestone", "horizon", "rationale"):
        check(nonempty(l.get(k)), "missing likelihood " + k)
    cost = a.get("cost")
    check(isinstance(cost, dict), "cost object required")
    for k in ("inference_minutes", "cpu_minutes"):
        check(k in cost and (cost[k] is None or (type(cost[k]) is int and cost[k] >= 0)), "invalid " + k)
    obs = a.get("obligations", [])
    check(isinstance(obs, list), "invalid obligations")
    seen = set()
    for o in obs:
        check(isinstance(o, dict) and nonempty(o.get("id")) and nonempty(o.get("statement")), "invalid obligation")
        check(o["id"] not in seen, "duplicate obligation")
        check(o.get("status") in {"open", "partial", "reported", "checked", "refuted"}, "invalid obligation status")
        seen.add(o["id"])

def inventory(graph):
    rows = []
    for n in graph["claims"]:
        s = n.get("significance", {})
        a = n.get("assessment", {})
        if "assessment" in n:
            validate_assessment(a)
        rows.append({"id": n["id"], "campaign": n["campaign"], "status": n["status"],
                     "potential": s.get("potential"), "achieved": s.get("achieved"),
                     "correctness": n["correctness"], "novelty": n["novelty"],
                     "assessment": a or None, "source": n["source"]})
    return {"total": len(rows), "significance_rated": sum(r["potential"] is not None for r in rows),
            "assessment_present": sum(r["assessment"] is not None for r in rows),
            "achieved_rated": sum(r["achieved"] is not None for r in rows), "claims": rows}

def historical_inventory(data):
    check(data.get("schema_version") == 1, "historical schema version")
    seen = set()
    for f in data["families"]:
        check(nonempty(f.get("id")) and f["id"] not in seen, "historical duplicate/missing id")
        seen.add(f["id"])
        for k in ("title", "rationale", "disposition"):
            check(nonempty(f.get(k)), "historical missing " + k)
        r = f.get("potential_range")
        check(isinstance(r, list) and len(r) == 2 and all(type(x) is int and 0 <= x <= 6 for x in r) and r[0] <= r[1], "historical range")
        check("achieved" in f and (f["achieved"] is None or (type(f["achieved"]) is int and 0 <= f["achieved"] <= 6)), "historical achieved")
        s = f["source"]
        for k in ("repository", "branch", "path"):
            check(nonempty(s.get(k)), "historical missing source " + k)
        check(isinstance(s.get("commit"), str) and re.fullmatch(r"[0-9a-f]{40}", s["commit"]), "historical source commit")
        validate_assessment(f["assessment"])
    return data

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--historical", action="store_true", help="Include separately counted historical research families")
    args = parser.parse_args()
    data = inventory(json.loads((Path(__file__).resolve().parent / "GRAPH.json").read_text(encoding="utf-8")))
    if args.historical:
        data["historical"] = historical_inventory(json.loads((Path(__file__).resolve().parent / "HISTORICAL_ASSESSMENTS.json").read_text(encoding="utf-8")))
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print(f"Claims {data['total']}; significance rated {data['significance_rated']}; multidimensional assessed {data['assessment_present']}; achieved rated {data['achieved_rated']}")
        print("Unknown is not zero; scores are assessments, not proof. See --json for full evidence and source pointers.")
        if args.historical:
            print("Historical families (overlap principal claims; do not sum counts):")
            for f in data["historical"]["families"]:
                print(f"  {f['id']} | potential {f['potential_range']} | achieved {f['achieved']} | {f['disposition']}")
        for r in data["claims"]:
            a = r["assessment"] or {}
            tier = lambda v: "?" if v is None else str(v)
            axes = " ".join(label + tier(a.get(k)) for label,k in zip("MNTLF", AXES))
            print(f"{r['id']} | S{tier(r['potential'])}/achieved {tier(r['achieved'])} | {axes} | {r['status']}")
            if a:
                print(f"  next: {a['next_step']} | blocker: {a['blocker']}")
if __name__ == "__main__":
    main()
