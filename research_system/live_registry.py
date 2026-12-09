"""Compile a disposable pinned portfolio graph; never promote scientific claims."""
import argparse
import json
from pathlib import Path


def collect(main, read, head, paths, compile_graph):
    """Dependency-injected read-only collector; returns manifest, graph or None, inputs."""
    root = "research_system/"
    inputs = {name: json.loads(read(main, root + name))
              for name in ("PORTFOLIO.json", "GRAPH.json", "QUESTIONS.json")}
    manifest = {"main": main, "coverage": "indexed claims plus discovered campaign-local fragments; not a complete scientific census",
                "campaigns": [], "errors": []}
    heads = {"main": main}
    fragments = []
    for campaign in inputs["PORTFOLIO.json"]["campaigns"]:
        row = {"campaign": campaign["id"], "branch": campaign["branch"],
               "indexed_status": campaign["status"], "fragments": []}
        manifest["campaigns"].append(row)
        try:
            if campaign["repository"] != "Kajin-0/gedanken":
                raise ValueError("cross-repository collection not supported")
            branch = campaign["branch"]
            if branch not in heads:
                heads[branch] = head(branch)
            sha = heads[branch]
            row["head"] = sha
            row["matches_index_observation"] = sha == campaign["observed_commit"]
            prefix = campaign["state"].rsplit("/", 1)[0] + "/claims/"
            # The caller ensures objects are present before listing a pinned tree.
            for path in sorted(paths(sha, prefix)):
                if not path.startswith(prefix) or not path.endswith(".json"):
                    continue
                data = json.loads(read(sha, path))
                if data["campaign"] != campaign["id"]:
                    raise ValueError("fragment campaign mismatch: " + path)
                row["fragments"].append({"path": path, "retrieved_at": sha,
                                         "source_commit": data["source_commit"]})
                fragments.append(data)
            row["coverage"] = "fragments_found" if row["fragments"] else "no_fragments_found_not_zero_claims"
        except Exception as exc:
            row["coverage"] = "failed"
            manifest["errors"].append(f"{campaign['id']}: {exc}")
    graph = None
    if not manifest["errors"]:
        try:
            graph = compile_graph(inputs["PORTFOLIO.json"], inputs["GRAPH.json"], fragments)
        except Exception as exc:
            manifest["errors"].append(f"strict compilation: {exc}")
    manifest["base_claims"] = len(inputs["GRAPH.json"]["claims"])
    manifest["compiled_claims"] = None if graph is None else len(graph["claims"])
    return manifest, graph, inputs


def main():
    from recover import git, remote_head, read_at
    from compile_graph import compile_graph
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()

    def paths(sha, prefix):
        # Ensure the pinned object exists without moving any branch.
        ensure(sha)
        return [p for p in git("ls-tree", "-r", "--name-only", "-z", sha, "--", prefix).split("\0") if p]

    def ensure(sha):
        import subprocess
        try:
            git("cat-file", "-e", sha + "^{commit}")
        except subprocess.CalledProcessError:
            git("fetch", "--no-tags", "--no-write-fetch-head", "origin", sha)

    pinned_main = remote_head("main")
    manifest, graph, inputs = collect(pinned_main, read_at, remote_head, paths, compile_graph)
    # Exclusive directory creation; no source registry is overwritten.
    args.output_dir.mkdir(parents=False, exist_ok=False)
    outputs = {"manifest.json": manifest}
    if graph is not None:
        outputs.update({"GRAPH.json": graph, "PORTFOLIO.json": inputs["PORTFOLIO.json"],
                        "QUESTIONS.json": inputs["QUESTIONS.json"]})
    for name, data in outputs.items():
        with (args.output_dir / name).open("x", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
            file.write("\n")
    print(json.dumps(manifest, indent=2, ensure_ascii=False))
    return 0 if graph is not None else 1


if __name__ == "__main__":
    raise SystemExit(main())
