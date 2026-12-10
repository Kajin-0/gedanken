"""Local Git end-to-end fixture; no real remote, science, or source registry writes."""
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from verification import validate as certificate_id

TOOLS = Path(__file__).resolve().parent


class GitIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.origin = self.root / "origin"
        self.origin.mkdir()
        self.git(self.origin, "init", "-q", "-b", "main")
        self.git(self.origin, "config", "user.email", "fixture@example.invalid")
        self.git(self.origin, "config", "user.name", "Fixture")
        self.write(self.origin, "seed", "seed\n")
        seed = self.commit(self.origin, "seed")
        self.campaign = "arithmetic-predictability"
        self.prefix = "experiments/fixture/"
        self.portfolio = {"schema_version": 1, "campaigns": [dict(id=self.campaign,
            repository="Kajin-0/gedanken", branch="research/fixture", observed_commit=seed,
            status="explore", title="Fixture", next="Historical hint", state=self.prefix+"STATE.md",
            entrypoint=self.prefix+"HANDOFF.md")]}
        self.base = dict(id="fixture.base", campaign=self.campaign, status="candidate",
            kind="lemma", statement="Base fixture", scope="fixture", correctness="reported",
            novelty="unverified", evidence="fixture", source=dict(commit=seed,path="seed"), depends_on=[])
        self.graph = dict(schema_version=1,claims=[self.base],relationships=[])
        self.write(self.origin,"research_system/PORTFOLIO.json",self.portfolio)
        self.write(self.origin,"research_system/GRAPH.json",self.graph)
        self.write(self.origin,"research_system/QUESTIONS.json",dict(schema_version=1,questions=[]))
        self.write(self.origin,"research_system/AUTONOMY.md","Fixture full governance\n")
        self.write(self.origin,"research_system/START_HERE.md","Fixture compact contract\n")
        self.main = self.commit(self.origin,"main registry")
        self.git(self.origin,"switch","-q","-c","research/fixture")
        self.write(self.origin,self.prefix+"HANDOFF.md","# Live handoff new\nlatest marker\n# Live handoff old\n"+"old marker\n"*2000)
        self.write(self.origin,self.prefix+"proof.md","fixture proof\n")
        self.write(self.origin,self.prefix+"audit.md","fixture audit\n")
        self.source = self.commit(self.origin,"proof and handoff")
        self.claim = dict(self.base,id="fixture.new",statement="New fixture",source=dict(commit=self.source,path=self.prefix+"proof.md"),depends_on=["fixture.base"])
        self.fragment = dict(schema_version=1,campaign=self.campaign,source_commit=self.source,claims=[self.claim],relationships=[])
        self.write(self.origin,self.prefix+"claims/new.json",self.fragment)
        self.head = self.commit(self.origin,"fragment")
        self.clone = self.root / "clone"
        self.git(self.root,"clone","-q","--no-local","--single-branch","--branch","main",str(self.origin),str(self.clone))

    def git(self, cwd, *args):
        return subprocess.check_output(["git",*args],cwd=cwd,text=True,stderr=subprocess.PIPE).strip()

    def write(self, root, path, content):
        p = root / path
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(content if isinstance(content,str) else json.dumps(content),encoding="utf-8")

    def commit(self, cwd, message):
        self.git(cwd,"add",".")
        self.git(cwd,"commit","-q","-m",message)
        return self.git(cwd,"rev-parse","HEAD")

    def run_tool(self, name, *args, expect=0):
        p = subprocess.run([sys.executable,str(TOOLS/name),*map(str,args)],cwd=self.clone,
                           text=True,capture_output=True,timeout=30)
        self.assertEqual(p.returncode,expect,p.stdout+p.stderr)
        return p.stdout

    def test_complete_readonly_pipeline(self):
        refs = self.git(self.clone,"show-ref")
        out = self.run_tool("recover.py","--campaign",self.campaign,"--max-chars",100)
        self.assertIn("latest marker",out)
        self.assertIn("research_system/QUALIFICATION.md",out)
        self.assertIn("research_system/QUALIFICATION.md for qualification",out)
        self.assertIn("optional discovery methods are on demand",out)
        self.assertNotIn("(v4.1)",out)
        self.assertIn("Fixture compact contract",out)
        self.assertNotIn("Fixture full governance",out)
        full = self.run_tool("recover.py","--campaign",self.campaign,"--full-governance")
        self.assertIn("Fixture full governance",full)
        self.assertNotIn("Fixture compact contract",full)
        self.assertNotIn("old marker",out)
        self.assertIn(self.head,out)
        dest = self.root/"view"
        manifest = json.loads(self.run_tool("live_registry.py","--output-dir",dest))
        self.assertEqual(manifest["main"],self.main)
        self.assertEqual(manifest["campaigns"][0]["head"],self.head)
        self.assertEqual(manifest["compiled_claims"],2)
        self.assertEqual(manifest["errors"],[])
        result = json.loads(self.run_tool("convergence.py","--graph",dest/"GRAPH.json","--portfolio",dest/"PORTFOLIO.json","--questions",dest/"QUESTIONS.json","--json"))
        self.assertEqual(result["counts"]["claims"],2)
        self.assertEqual(self.git(self.clone,"show-ref"),refs)
        self.assertEqual(self.git(self.clone,"rev-parse","HEAD"),self.main)
        self.assertEqual(self.git(self.clone,"status","--porcelain"),"")
        self.run_tool("live_registry.py","--output-dir",dest,expect=1)
        self.assertEqual(json.loads((dest/"GRAPH.json").read_text())["claims"][1]["id"],"fixture.new")

    def test_compact_changed_handoff_layout(self):
        self.write(self.origin, self.prefix+"HANDOFF.md", "# New compact title\ncurrent checkpoint\n")
        head = self.commit(self.origin, "compact new handoff format")
        refs = self.git(self.clone, "show-ref")
        out = self.run_tool("recover.py", "--campaign", self.campaign, "--max-chars", 100)
        self.assertIn("FULL PINNED ENTRYPOINT", out)
        self.assertIn("current checkpoint", out)
        self.assertIn(head, out)
        self.assertNotIn("old marker", out)
        self.assertEqual(self.git(self.clone, "show-ref"), refs)
        self.assertEqual(self.git(self.clone, "status", "--porcelain"), "")
        self.run_tool("recover.py", "--campaign", self.campaign, "--max-chars", 5, expect=1)

    def test_real_compiler_conflict(self):
        changed = dict(self.fragment,claims=[dict(self.base,statement="conflicting fixture")])
        self.write(self.origin,self.prefix+"claims/conflict.json",changed)
        self.commit(self.origin,"conflicting fragment")
        dest = self.root/"failed"
        manifest = json.loads(self.run_tool("live_registry.py","--output-dir",dest,expect=1))
        self.assertIn("conflicting claim",manifest["errors"][0])
        self.assertFalse((dest/"GRAPH.json").exists())

    def test_pinned_certificate_bytes(self):
        self.run_tool("recover.py","--campaign",self.campaign,"--max-chars",100)
        def source(name):
            path=self.prefix+name
            return dict(commit=self.source,path=path,sha256=hashlib.sha256((self.origin/path).read_bytes()).hexdigest())
        manifest=dict(schema_version=1,claim_id="fixture.new",proof=source("proof.md"),audit=source("audit.md"),
                      assumptions="fixture",dependencies=[],method="fixture",independence="same_agent",verdict="pass_scoped",
                      limitations="not science",obligations=[dict(id="1",statement="fixture",status="checked",evidence="fixture")])
        envelope=dict(manifest=manifest,certificate_id=certificate_id(manifest))
        path=self.root/"certificate.json"
        self.write(self.root,path.name,envelope)
        self.assertIn("INTEGRITY PASS",self.run_tool("verification.py",path))
        manifest["proof"]["sha256"]="0"*64
        envelope["certificate_id"]=certificate_id(manifest)
        self.write(self.root,path.name,envelope)
        self.run_tool("verification.py",path,expect=1)


if __name__ == "__main__":
    unittest.main()
