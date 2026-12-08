"""Regression checks for the v1 registry validator using a fixed synthetic fixture."""
from copy import deepcopy
from validate import validate

H = "a" * 40
P = {"schema_version": 1, "campaigns": [{"id": "c", "title": "fixture", "repository": "test/repo", "branch": "main", "observed_commit": H, "state": "state.md", "status": "explore", "next": "check"}]}
G = {"schema_version": 1, "claims": [dict(id=i, campaign="c", kind="theorem", statement="fixture", scope="fixture", status="candidate", correctness="reported_derivation", novelty="unverified", evidence="indexed_source_only", source=dict(commit=H, path="state.md"), depends_on=[]) for i in ("a", "b", "c")], "relationships": [{"from": "a", "to": "c", "type": "analogizes", "note": "not a dependency"}]}

def reject(name, mutate, expected):
    p, g = deepcopy(P), deepcopy(G)
    mutate(p, g)
    try:
        validate(p, g)
    except ValueError as exc:
        assert expected in str(exc), (name, exc)
    else:
        raise AssertionError(name)
    print("PASS", name)

if __name__ == "__main__":
    assert validate(P, G) == (1, 3, 1, [])
    reject("duplicate campaign", lambda p,g:p["campaigns"].append(p["campaigns"][0]), "duplicate campaign")
    reject("duplicate claim", lambda p,g:g["claims"].append(g["claims"][0]), "duplicate claim")
    reject("dangling edge", lambda p,g:g["relationships"][0].update(to="missing"), "dangling edge")
    reject("missing dependency", lambda p,g:g["claims"][0].update(depends_on=["missing"]), "unknown dependency")
    reject("cycle", lambda p,g:(g["claims"][0].update(depends_on=["b"]),g["claims"][1].update(depends_on=["a"])), "dependency cycle")
    reject("invalidated ancestor", lambda p,g:(g["claims"][0].update(status="invalidated"),g["claims"][1].update(depends_on=["a"]),g["claims"][2].update(depends_on=["b"],status="supported")), "supported claim has invalid/superseded dependency")
    reject("superseded ancestor", lambda p,g:(g["claims"][0].update(status="superseded"),g["claims"][1].update(depends_on=["a"],status="supported")), "supported claim has invalid/superseded dependency")
    g = deepcopy(G)
    g["claims"][0].update(status="invalidated")
    assert validate(P, g)[3] == ["a"]
    print("PASS analogy does not propagate invalidity")
    sig = dict(potential=6, achieved=None, rationale="Landmark target; proof incomplete", assessed_on="2026-12-08")
    g = deepcopy(G)
    g["claims"][0]["significance"] = sig.copy()
    assert validate(P, g) == (1, 3, 1, [])
    print("PASS optional significance; unknown achievement")
    g["claims"][0]["significance"].update(achieved=2)
    assert validate(P, g) == (1, 3, 1, [])
    print("PASS separate achieved tier")
    for key, value, msg in [
        ("potential", 7, "invalid potential"),
        ("potential", True, "invalid potential"),
        ("achieved", -1, "invalid achieved"),
        ("achieved", "S5", "invalid achieved"),
        ("rationale", "  ", "missing significance rationale"),
        ("assessed_on", "2026-02-30", "invalid significance date"),
    ]:
        reject("significance " + key + " " + str(value),
               lambda p,g: g["claims"][0].update(significance={**sig, key:value}), msg)
    print("16 structural checks passed")
