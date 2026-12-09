"""Offline schema and dependency checks; not a scientific proof verifier."""
import json
import re
from datetime import date
from pathlib import Path
from assessment import validate_assessment

ROOT = Path(__file__).resolve().parent
SHA = re.compile(r"[0-9a-f]{40}")
EDGE_TYPES = {"implies", "contradicts", "generalizes", "depends_on", "restricts", "reproduces", "analogizes", "suggests", "supports"}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def validate(portfolio, graph):
    require(portfolio["schema_version"] == graph["schema_version"] == 1, "schema version")
    campaigns = {}
    for c in portfolio["campaigns"]:
        require(c["id"] not in campaigns, "duplicate campaign")
        require(SHA.fullmatch(c["observed_commit"]), "invalid campaign commit")
        require(c["status"] in {"explore", "frozen", "parked", "closed"}, "campaign status")
        require(all(c[k] for k in ("repository", "branch", "state", "title", "next")), "missing routing field")
        campaigns[c["id"]] = c
    nodes = {}
    for n in graph["claims"]:
        require(n["id"] not in nodes, "duplicate claim")
        require(n["campaign"] in campaigns, "unknown campaign")
        require(n["status"] in {"candidate", "supported", "invalidated", "superseded"}, "claim status")
        require(all(n[k] for k in ("kind", "statement", "scope", "correctness", "novelty", "evidence")), "missing claim field")
        require(SHA.fullmatch(n["source"]["commit"]) and n["source"]["path"], "invalid source")
        require(isinstance(n["depends_on"], list) and len(set(n["depends_on"])) == len(n["depends_on"]), "invalid dependencies")
        if "significance" in n:
            s = n["significance"]
            require(isinstance(s, dict), "invalid significance object")
            require(type(s.get("potential")) is int and 0 <= s["potential"] <= 6, "invalid potential significance")
            require("achieved" in s and (s["achieved"] is None or (type(s["achieved"]) is int and 0 <= s["achieved"] <= 6)), "invalid achieved significance")
            require(isinstance(s.get("rationale"), str) and bool(s["rationale"].strip()), "missing significance rationale")
            day = s.get("assessed_on")
            try:
                require(isinstance(day, str) and date.fromisoformat(day).isoformat() == day, "invalid significance date")
            except ValueError:
                raise ValueError("invalid significance date") from None
        if "assessment" in n:
            validate_assessment(n["assessment"])
        nodes[n["id"]] = n
    for e in graph["relationships"]:
        require(e["from"] in nodes and e["to"] in nodes, "dangling edge")
        require(e["type"] in EDGE_TYPES and e["note"], "invalid edge")
        if e["type"] == "depends_on":
            require(e["to"] in nodes[e["from"]]["depends_on"], "dependency edge not registered")
    seen, active, blocked = set(), set(), set()
    def visit(i):
        require(i in nodes, "unknown dependency: " + i)
        require(i not in active, "dependency cycle: " + i)
        if i in seen:
            return i in blocked
        active.add(i)
        inherited = [visit(d) for d in nodes[i]["depends_on"]]
        if nodes[i]["status"] in {"invalidated", "superseded"} or any(inherited):
            blocked.add(i)
        active.remove(i)
        seen.add(i)
        return i in blocked
    for i in nodes:
        visit(i)
    for i in blocked:
        require(nodes[i]["status"] != "supported", "supported claim has invalid/superseded dependency: " + i)
    return len(campaigns), len(nodes), len(graph["relationships"]), sorted(blocked)

if __name__ == "__main__":
    p = json.loads((ROOT / "PORTFOLIO.json").read_text(encoding="utf-8"))
    g = json.loads((ROOT / "GRAPH.json").read_text(encoding="utf-8"))
    c, n, e, b = validate(p, g)
    print(f"STRUCTURE PASS: {c} campaigns, {n} claims, {e} relationships; blocked={b}")
