"""Revision-bound audit manifests. Integrity checks are not proof verification."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

HEX40 = re.compile(r"[0-9a-f]{40}\Z")
HEX64 = re.compile(r"[0-9a-f]{64}\Z")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def require(test, message):
    if not test:
        raise ValueError(message)


def nonempty(s):
    return isinstance(s, str) and bool(s.strip())


def validate_source(s):
    require(set(s) == {"commit", "path", "sha256"}, "source fields")
    require(isinstance(s["commit"], str) and HEX40.fullmatch(s["commit"]), "commit")
    require(nonempty(s["path"]) and not s["path"].startswith("/")
            and all(p not in {"", ".", ".."} for p in s["path"].split("/")), "path")
    require(isinstance(s["sha256"], str) and HEX64.fullmatch(s["sha256"]), "source digest")


def validate(manifest):
    require(set(manifest) == {"schema_version", "claim_id", "proof", "assumptions",
                             "dependencies", "audit", "method", "independence",
                             "obligations", "verdict", "limitations"}, "manifest fields")
    require(type(manifest["schema_version"]) is int and manifest["schema_version"] == 1, "schema version")
    for k in ("claim_id", "assumptions", "method", "limitations"):
        require(nonempty(manifest[k]), k)
    validate_source(manifest["proof"])
    validate_source(manifest["audit"])
    require(manifest["independence"] in {"same_agent", "same_model_fresh_context", "independent", "formal"}, "independence")
    require(manifest["verdict"] in {"pass_scoped", "fail", "incomplete"}, "verdict")
    deps = manifest["dependencies"]
    require(isinstance(deps, list), "dependencies")
    seen = set()
    for d in deps:
        require(set(d) == {"claim_id", "source", "certificate_id"}, "dependency fields")
        require(nonempty(d["claim_id"]) and d["claim_id"] != manifest["claim_id"] and d["claim_id"] not in seen, "dependency id")
        seen.add(d["claim_id"])
        validate_source(d["source"])
        c = d["certificate_id"]
        require(c is None or (isinstance(c, str) and HEX64.fullmatch(c)), "dependency certificate id")
    obs = manifest["obligations"]
    require(isinstance(obs, list) and bool(obs), "obligations")
    seen = set()
    for o in obs:
        require(set(o) == {"id", "statement", "status", "evidence"}, "obligation fields")
        require(all(nonempty(o[k]) for k in ("id", "statement", "evidence")), "obligation text")
        require(o["id"] not in seen, "duplicate obligation")
        seen.add(o["id"])
        require(o["status"] in {"checked", "open", "refuted"}, "obligation status")
    if manifest["verdict"] == "pass_scoped":
        require(all(o["status"] == "checked" for o in obs), "pass with open/refuted obligation")
    if manifest["verdict"] == "fail":
        require(any(o["status"] == "refuted" for o in obs), "fail without refutation")
    return digest(canonical(manifest))


def verify(envelope, read, dependency_envelopes=None, active=None):
    """Verify exact pinned bytes and recursively supplied certificate identities.

    A dependency with no certificate is only a pinned source, not an audited proof.
    Never infer M/N/S or current scientific status from a successful integrity check.
    """
    require(set(envelope) == {"manifest", "certificate_id"}, "envelope fields")
    m = envelope["manifest"]
    cid = validate(m)
    require(cid == envelope["certificate_id"], "certificate digest mismatch")
    active = set() if active is None else active
    require(cid not in active, "certificate cycle")
    active = active | {cid}
    dependency_envelopes = {} if dependency_envelopes is None else dependency_envelopes
    for source in [m["proof"], m["audit"]] + [d["source"] for d in m["dependencies"]]:
        require(digest(read(source["commit"], source["path"])) == source["sha256"],
                "source digest mismatch: " + source["path"])
    for d in m["dependencies"]:
        if d["certificate_id"] is not None:
            dep = dependency_envelopes.get(d["certificate_id"])
            require(dep is not None, "missing dependency certificate: " + d["claim_id"])
            require(dep["certificate_id"] == d["certificate_id"], "dependency identity mismatch")
            require(dep["manifest"]["claim_id"] == d["claim_id"] and dep["manifest"]["proof"] == d["source"], "dependency scope mismatch")
            require(dep["manifest"]["verdict"] == "pass_scoped", "dependency verdict")
            verify(dep, read, dependency_envelopes, active)
    return cid


def reuse_check(old, proposed):
    """Conservative scope comparison. True means same manifest scope only."""
    validate(old)
    validate(proposed)
    fields = ("claim_id", "proof", "assumptions", "dependencies", "obligations")
    return old["verdict"] == "pass_scoped" and all(old[k] == proposed[k] for k in fields)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("certificate", type=Path)
    p.add_argument("--dependency", action="append", type=Path, default=[])
    args = p.parse_args()
    env = json.loads(args.certificate.read_text(encoding="utf-8"))
    deps = {}
    for path in args.dependency:
        d = json.loads(path.read_text(encoding="utf-8"))
        require(d["certificate_id"] not in deps, "duplicate dependency certificate")
        deps[d["certificate_id"]] = d
    def read(commit, path):
        return subprocess.check_output(["git", "show", commit + ":" + path])
    cid = verify(env, read, deps)
    print("INTEGRITY PASS", cid, "(not a proof or novelty verdict)")


if __name__ == "__main__":
    main()
