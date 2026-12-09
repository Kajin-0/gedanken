import copy
import unittest
from qualification_view import qualification_view, compare_snapshots


class QualificationViewTests(unittest.TestCase):
    def setUp(self):
        self.campaigns = {"a": {"status": "explore"}, "b": {"status": "parked"}}

    def claim(self, m=4, n=3, s=4, achieved=None, campaign="a", status="candidate"):
        return dict(campaign=campaign, status=status, source={"commit": "fixture", "path": "proof"},
                    assessment={"maturity": m, "novelty_evidence": n},
                    significance={"potential": s, "achieved": achieved})

    def view(self, nodes, blocked=()):
        return qualification_view(nodes, self.campaigns, set(blocked))

    def test_m4_n3_remains_visible(self):
        r = self.view({"x": self.claim()})["review"][0]
        self.assertEqual(r["reasons"], ["stronger_verification_review", "achieved_significance_unknown"])

    def test_m5_n4_never_auto_ready(self):
        r = self.view({"x": self.claim(5, 4, achieved=4)})["review"][0]
        self.assertEqual(r["reasons"], ["inspect_exact_qualification_packet"])

    def test_unknown_novelty(self):
        r = self.view({"x": self.claim(n=None)})["review"][0]
        self.assertIn("closest_priority_review", r["reasons"])

    def test_known_collision_and_parked_excluded(self):
        v = self.view({"x": self.claim(n=0), "y": self.claim(campaign="b")})
        self.assertEqual(v["review"], [])
        self.assertEqual(len(v["excluded"]), 2)

    def test_blocked_and_invalidated(self):
        v = self.view({"x": self.claim(), "y": self.claim(status="invalidated")}, ["x"])
        self.assertEqual(len(v["excluded"]), 2)
        self.assertEqual(v["review"], [])

    def test_low_maturity_or_significance_not_graduated(self):
        v = self.view({"x": self.claim(m=3), "y": self.claim(s=3)})
        self.assertEqual(v["review"], [])
        self.assertEqual(v["coverage"][0]["high"], 1)

    def test_low_achieved_distinct_from_unknown(self):
        r = self.view({"x": self.claim(achieved=0)})["review"][0]
        self.assertIn("below_flagship_achieved_target", r["reasons"])
        self.assertNotIn("achieved_significance_unknown", r["reasons"])

    def test_no_mutation_and_deterministic(self):
        n = {"b": self.claim(), "a": self.claim()}
        before = copy.deepcopy(n)
        v = self.view(n)
        self.assertEqual(n, before)
        self.assertEqual([r["id"] for r in v["review"]], ["a", "b"])
        self.assertEqual(v["coverage"][1]["claims"], 0)

    def test_delta_absence_not_refutation(self):
        before = dict(counts={"claims": 1}, qualification=self.view({"x": self.claim()}),
                      questions=[{"obligations": [{"id": "o", "status": "open"}]}])
        after = dict(counts={"claims": 1}, qualification=self.view({"y": self.claim()}),
                     questions=[{"obligations": [{"id": "o", "status": "checked"}]}])
        d = compare_snapshots(before, after)
        self.assertEqual(d["qualification"]["absent"], ["x"])
        self.assertEqual(d["qualification"]["added"], ["y"])
        self.assertEqual(d["obligation_status_transitions"], [{"id": "o", "before": "open", "after": "checked"}])

    def test_gate_change_visible(self):
        before = dict(counts={}, questions=[], qualification=self.view({"x": self.claim()}))
        after = dict(counts={}, questions=[], qualification=self.view({"x": self.claim(m=5)}))
        self.assertEqual(compare_snapshots(before, after)["qualification"]["changed"], ["x"])


if __name__ == "__main__":
    unittest.main()
