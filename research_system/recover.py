#!/usr/bin/env python3
"""Read-only branch-pinned research recovery; standard library + git."""
import argparse
import json
import subprocess
import sys
from recovery_view import select_view

def git(*args):
    return subprocess.check_output(["git", *args], text=True, stderr=subprocess.PIPE)

def remote_head(branch):
    ref = "refs/heads/" + branch
    rows = [line.split() for line in git("ls-remote", "--exit-code", "origin", ref).splitlines()]
    matches = [row[0] for row in rows if len(row) == 2 and row[1] == ref]
    if len(matches) != 1:
        raise ValueError("Cannot resolve exact remote branch: " + branch)
    return matches[0]

def read_at(sha, path):
    # Download only a pinned object if absent, without changing a branch or FETCH_HEAD.
    try:
        git("cat-file", "-e", sha + "^{commit}")
    except subprocess.CalledProcessError:
        git("fetch", "--no-tags", "--no-write-fetch-head", "origin", sha)
    return git("show", sha + ":" + path)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--campaign", help="Stable portfolio campaign ID")
    parser.add_argument("--full-governance", action="store_true", help="Print full AUTONOMY directive instead of compact operating contract")
    parser.add_argument("--max-chars", type=int, default=12000, help="Maximum entrypoint routing view length; unrecognized or oversized sections require explicit reads")
    args = parser.parse_args()
    if args.max_chars < 1:
        parser.error("--max-chars must be positive")
    main_sha = remote_head("main")
    portfolio = json.loads(read_at(main_sha, "research_system/PORTFOLIO.json"))
    print("Live governance:", main_sha)
    governance_path = "research_system/AUTONOMY.md" if args.full_governance else "research_system/START_HERE.md"
    print(read_at(main_sha, governance_path))
    print("Read pinned AGENTS.md; use START_HERE.md (v4.2) for task-specific retrieval. Load applicable controlling sections, campaign constraints and evidence before relying on claims or acting where scope is uncertain. Load research_system/DIRECTOR.md for director work, research_system/QUALIFICATION.md for qualification, and research_system/REVIEW_HANDOFF.md for review decisions; optional discovery methods are on demand.")
    campaigns = portfolio["campaigns"]
    if args.campaign:
        campaigns = [c for c in campaigns if c["id"] == args.campaign]
        if not campaigns:
            parser.error("Unknown campaign ID")
    heads = {"main": main_sha}
    failures = 0
    for c in campaigns:
        print("\n==", c["id"], "==", c["status"])
        try:
            if c["repository"] != "Kajin-0/gedanken":
                raise ValueError("Cross-repository campaign: resolve its own remote directly")
            branch = c["branch"]
            if branch not in heads:
                heads[branch] = remote_head(branch)
            sha = heads[branch]
            print("Branch:", branch, "HEAD:", sha)
            print("Index observation:", c["observed_commit"], "(current)" if sha == c["observed_commit"] else "(different; live HEAD controls)")
            print("Indexed next (historical hint):", c["next"])
            path = c["entrypoint"]
            print("Entrypoint:", path, "\nCanonical state:", c["state"])
            if args.campaign:
                content = read_at(sha, path)
                local_rules = c["state"].rsplit("/", 1)[0] + "/AGENTS.md"
                print("Read campaign-local rules if present:", local_rules)
                view, first, last, disposition = select_view(c["id"], content, args.max_chars)
                print("Entrypoint archive size:", len(content), "characters")
                if view:
                    print("Recovery view:", disposition, "lines", first, "through", last,
                          "from pinned", sha + ":" + path)
                    if disposition != "full":
                        print("PARTIAL ROUTING VIEW ONLY. Read the full relevant proof, dependencies, local rules and earlier context before research.")
                    print(view)
                elif len(content) <= args.max_chars and disposition in {"missing_checkpoint", "unrecognized_trailing_section"}:
                    print("Recovery view: FULL PINNED ENTRYPOINT (unrecognized layout; no latest-checkpoint inference)")
                    print(content)
                else:
                    print("ENTRYPOINT NOT PRINTED:", disposition, "; inspect pinned source via git show", sha + ":" + path)
                    failures += 1
        except (subprocess.CalledProcessError, ValueError, KeyError) as exc:
            print("RECOVERY BLOCKED:", exc, file=sys.stderr)
            failures += 1
    if not args.campaign:
        print("\nCompare eligible live campaign entrypoints using --campaign ID; respect the owner-assigned role. Frozen tracks are not default candidates.")
    return 1 if failures else 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (subprocess.CalledProcessError, ValueError, KeyError) as exc:
        print("RECOVERY BLOCKED:", exc, file=sys.stderr)
        sys.exit(1)
