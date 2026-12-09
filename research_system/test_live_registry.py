import json
import unittest
from live_registry import collect


class CollectorTests(unittest.TestCase):
    def setUp(self):
        self.campaign = dict(id="a", branch="research/a", repository="Kajin-0/gedanken",
                             state="experiments/a/STATE.md", status="explore", observed_commit="old")
        self.fragment = dict(campaign="a", source_commit="proof", claims=[{"id": "new", "campaign": "a"}])
        self.files = {("main", "research_system/PORTFOLIO.json"): {"campaigns": [self.campaign]},
                      ("main", "research_system/GRAPH.json"): {"claims": [{"id": "base", "campaign": "a"}]},
                      ("main", "research_system/QUESTIONS.json"): {"questions": []},
                      ("newhead", "experiments/a/claims/a.json"): self.fragment}

    def read(self, sha, path):
        return json.dumps(self.files[sha, path])

    def compiler(self, portfolio, base, fragments):
        return {"claims": base["claims"] + [n for f in fragments for n in f["claims"]]}

    def run_collect(self, **kw):
        defaults = dict(main="main", read=self.read, head=lambda branch: "newhead",
                        paths=lambda sha, prefix: [prefix + "a.json"], compile_graph=self.compiler)
        return collect(**(defaults | kw))

    def test_new_pinned_fragment(self):
        m, g, _ = self.run_collect()
        self.assertEqual(m["compiled_claims"], 2)
        self.assertEqual(m["campaigns"][0]["fragments"][0]["retrieved_at"], "newhead")
        self.assertFalse(m["campaigns"][0]["matches_index_observation"])
        self.assertEqual(g["claims"][1]["id"], "new")

    def test_coverage_counts(self):
        m, g, _ = self.run_collect()
        row = m["campaigns"][0]
        self.assertEqual((row["base_indexed_claims"], row["compiled_indexed_claims"],
                          row["new_indexed_claims"], row["fragment_files"]), (1, 2, 1, 1))
        self.assertEqual(row["observed_commit"], "old")
        self.assertEqual(m["coverage_summary"]["head_differs"], 1)
        self.assertEqual(m["coverage_summary"]["campaigns_with_fragments"], 1)

    def test_no_fragment_coverage_counts(self):
        m, g, _ = self.run_collect(paths=lambda *args: [])
        row = m["campaigns"][0]
        self.assertEqual((row["compiled_indexed_claims"], row["new_indexed_claims"], row["fragment_files"]), (1, 0, 0))
        self.assertEqual(m["coverage_summary"]["campaigns_without_fragments"], 1)

    def test_failed_collection_counts_unknown(self):
        def bad(branch):
            raise ValueError("missing")
        m, g, _ = self.run_collect(head=bad)
        row = m["campaigns"][0]
        self.assertIsNone(g)
        self.assertIsNone(row["compiled_indexed_claims"])
        self.assertIsNone(row["new_indexed_claims"])
        self.assertIsNone(row["fragment_files"])
        self.assertEqual(m["coverage_summary"]["head_unknown"], 1)
        self.assertEqual(m["coverage_summary"]["campaigns_failed"], 1)

    def test_missing_branch_fails_closed(self):
        def bad(branch):
            raise ValueError("missing")
        m, g, _ = self.run_collect(head=bad)
        self.assertIsNone(g)
        self.assertTrue(m["errors"])

    def test_compiler_conflict_fails_closed(self):
        def conflict(*args):
            raise ValueError("conflicting claim")
        m, g, _ = self.run_collect(compile_graph=conflict)
        self.assertIsNone(g)
        self.assertIn("conflicting claim", m["errors"][0])

    def test_empty_is_not_zero_science(self):
        m, g, _ = self.run_collect(paths=lambda *args: [])
        self.assertEqual(m["campaigns"][0]["coverage"], "no_fragments_found_not_zero_claims")
        self.assertEqual(len(g["claims"]), 1)

    def test_wrong_campaign(self):
        self.fragment["campaign"] = "other"
        m, g, _ = self.run_collect()
        self.assertIsNone(g)
        self.assertTrue(m["errors"])

    def test_malformed_fragment(self):
        self.fragment.clear()
        m, g, _ = self.run_collect()
        self.assertIsNone(g)
        self.assertTrue(m["errors"])


if __name__ == "__main__":
    unittest.main()
