"""Combine explicitly retrieved pinned claim fragments; no network or writes to source graph."""
import argparse
import copy
import json
import re
from pathlib import Path
from convergence import ROOT, load
from validate import validate, require

def compile_graph(portfolio, base, fragments):
    merged = copy.deepcopy(base)
    claims = {n["id"]: n for n in merged["claims"]}
    edge_key = lambda e: (e["from"], e["to"], e["type"])
    edges = {}
    for e in merged["relationships"]:
        # Preserve existing graph edge multiplicity and notes; never silently normalize legacy.
        edges.setdefault(edge_key(e), []).append(e)
    require(len(claims)==len(merged["claims"]), "duplicate base claim")
    campaigns = {c["id"] for c in portfolio["campaigns"]}
    for f in fragments:
        require(f["schema_version"]==1 and f["campaign"] in campaigns, "fragment schema/campaign")
        require(bool(re.fullmatch(r"[0-9a-f]{40}",f["source_commit"])), "fragment source commit")
        for n in f["claims"]:
            require(n["campaign"]==f["campaign"], "fragment claim campaign mismatch")
            i=n["id"]
            if i in claims:
                require(claims[i]==n, "conflicting claim: "+i)
            else:
                claims[i]=copy.deepcopy(n)
                merged["claims"].append(claims[i])
        for e in f["relationships"]:
            k=edge_key(e)
            if k in edges:
                require(e in edges[k], "conflicting edge: "+str(k))
            else:
                edges[k]=[copy.deepcopy(e)]
                merged["relationships"].append(edges[k][0])
    validate(portfolio,merged)
    return merged

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("fragments",nargs="+",type=Path)
    p.add_argument("--output",required=True,type=Path)
    a=p.parse_args()
    # Exclusive creation prevents source or previous artifact overwrite, including symlinks.
    merged=compile_graph(load(ROOT/"PORTFOLIO.json"),load(ROOT/"GRAPH.json"),
                         [load(f) for f in sorted(a.fragments)])
    with a.output.open("x",encoding="utf-8") as out:
        json.dump(merged,out,indent=2,ensure_ascii=False)
        out.write("\n")

if __name__=="__main__":
    main()
