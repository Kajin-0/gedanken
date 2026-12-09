import copy
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from convergence import ROOT, load, snapshot, validate_questions
from compile_graph import compile_graph
from validate import validate

class ConvergenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p=load(ROOT/"PORTFOLIO.json")
        cls.g=load(ROOT/"GRAPH.json")
        cls.q=load(ROOT/"QUESTIONS.json")

    def test_real_snapshot(self):
        d=snapshot(self.p,self.g,self.q)
        self.assertEqual(d["counts"]["claims"],len(self.g["claims"]))
        self.assertTrue(d["proof_queue"])
        self.assertTrue(d["novelty_queue"])
        eligible={c["id"] for c in self.p["campaigns"] if c["status"]=="explore"}
        self.assertTrue(all(r["campaign"] in eligible for k in ("proof_queue","novelty_queue") for r in d[k]))
        self.assertFalse(next(q for q in d["questions"] if q["id"]=="Q-MELT-001")["eligible"])

    def test_unknown_question_claim(self):
        q=copy.deepcopy(self.q)
        q["questions"][0]["claim_ids"].append("not-real")
        with self.assertRaises(ValueError):
            validate_questions(self.p,self.g,q)

    def test_checked_requires_evidence(self):
        q=copy.deepcopy(self.q)
        obligation=q["questions"][0]["obligations"][0]
        obligation.pop("evidence",None)
        for status in ("checked","refuted"):
            with self.subTest(status=status):
                obligation["status"]=status
                with self.assertRaises(ValueError):
                    validate_questions(self.p,self.g,q)
        obligation["status"]="checked"
        obligation["evidence"]="synthetic regression fixture; not scientific evidence"
        validate_questions(self.p,self.g,q)

    def test_blocked_descendants(self):
        g=copy.deepcopy(self.g)
        d=snapshot(self.p,g,self.q)
        parent=d["proof_queue"][0]["id"]
        next(n for n in g["claims"] if n["id"]==parent)["status"]="invalidated"
        d2=snapshot(self.p,g,self.q)
        self.assertGreater(d2["counts"]["blocked"],1)
        self.assertNotIn(parent,{r["id"] for r in d2["proof_queue"]})
        self.assertNotIn(parent,{r["id"] for r in d2["novelty_queue"]})

    def test_nonlogical_edges_do_not_change_queue(self):
        g=copy.deepcopy(self.g)
        a,b=g["claims"][:2]
        g["relationships"].append(dict(**{"from":a["id"],"to":b["id"],"type":"analogizes","note":"test"}))
        self.assertEqual(snapshot(self.p,g,self.q)["proof_queue"],snapshot(self.p,self.g,self.q)["proof_queue"])

    def fragment(self):
        n=copy.deepcopy(self.g["claims"][0])
        return dict(schema_version=1,campaign=n["campaign"],source_commit=n["source"]["commit"],claims=[n],relationships=[])

    def test_duplicate_fragment(self):
        f=self.fragment()
        self.assertEqual(compile_graph(self.p,self.g,[f,f]),self.g)

    def test_conflicting_fragment(self):
        f=self.fragment()
        f["claims"][0]["statement"]+=" conflict"
        with self.assertRaises(ValueError):
            compile_graph(self.p,self.g,[f])

    def test_additive_fragment(self):
        f=self.fragment()
        f["claims"][0]["id"]="test.new"
        out=compile_graph(self.p,self.g,[f])
        self.assertEqual(len(out["claims"]),len(self.g["claims"])+1)
        self.assertEqual(out["claims"][-1]["id"],"test.new")

    def test_fragment_bad_campaign(self):
        f=self.fragment()
        f["campaign"]="unknown"
        with self.assertRaises(ValueError):
            compile_graph(self.p,self.g,[f])

    def test_dangling_fragment_edge(self):
        f=self.fragment()
        f["relationships"].append({"from":f["claims"][0]["id"],"to":"missing","type":"suggests","note":"test"})
        with self.assertRaises(ValueError):
            compile_graph(self.p,self.g,[f])

    def test_conflicting_edge(self):
        e=copy.deepcopy(self.g["relationships"][0])
        e["note"]+=" conflict"
        f=self.fragment()
        f["relationships"]=[e]
        with self.assertRaises(ValueError):
            compile_graph(self.p,self.g,[f])

if __name__=="__main__":
    unittest.main()
