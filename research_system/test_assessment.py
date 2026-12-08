"""Adversarial structural tests; synthetic data, no scientific certification."""
import unittest
from copy import deepcopy
from assessment import validate_assessment, inventory, historical_inventory
from validate import validate
from test_validate import P, G

A = dict(assessed_on="2026-12-08", maturity=3, novelty_evidence=1, tractability=None,
         leverage=2, falsifiability=None, confidence="low", basis="Fixture",
         next_step="Check proof", blocker="Unreviewed", likelihood=dict(band="unknown",
         milestone="Check lemma", horizon="one cycle", rationale="Not calibrated"),
         cost=dict(inference_minutes=None, cpu_minutes=0),
         obligations=[dict(id="a", statement="Proof", status="open")])

class AssessmentTests(unittest.TestCase):
    def test_valid(self):
        validate_assessment(A)
    def test_unknown(self):
        a = deepcopy(A)
        a.update(maturity=None, novelty_evidence=None, leverage=None)
        validate_assessment(a)
    def test_zero_distinct_from_unknown(self):
        a = deepcopy(A)
        a.update(maturity=0, novelty_evidence=0, leverage=0)
        validate_assessment(a)
    def test_axis_bounds(self):
        for key, value in [("maturity",6),("novelty_evidence",-1),("tractability",True),("leverage",5),("falsifiability","4")]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate_assessment({**A,key:value})
    def test_missing_axis(self):
        a=deepcopy(A); del a["maturity"]
        with self.assertRaises(ValueError): validate_assessment(a)
    def test_missing_basis(self):
        with self.assertRaises(ValueError): validate_assessment({**A,"basis":" "})
    def test_date(self):
        with self.assertRaises(ValueError): validate_assessment({**A,"assessed_on":"2026-02-30"})
    def test_bad_confidence(self):
        with self.assertRaises(ValueError): validate_assessment({**A,"confidence":"certain"})
    def test_probability_not_accepted_as_band(self):
        a=deepcopy(A); a["likelihood"]["band"]=0.95
        with self.assertRaises(ValueError): validate_assessment(a)
    def test_forecast_scope(self):
        a=deepcopy(A); a["likelihood"]["horizon"]=""
        with self.assertRaises(ValueError): validate_assessment(a)
    def test_cost(self):
        a=deepcopy(A); a["cost"]["cpu_minutes"]=-1
        with self.assertRaises(ValueError): validate_assessment(a)
    def test_duplicate_obligation(self):
        a=deepcopy(A); a["obligations"].append(a["obligations"][0])
        with self.assertRaises(ValueError): validate_assessment(a)
    def test_bad_obligation_status(self):
        a=deepcopy(A); a["obligations"][0]["status"]="90%"
        with self.assertRaises(ValueError): validate_assessment(a)
    def test_legacy_inventory(self):
        r=inventory(G)
        self.assertEqual((r["total"],r["significance_rated"],r["assessment_present"]),(3,0,0))
    def test_integration(self):
        g=deepcopy(G); g["claims"][0]["assessment"]=deepcopy(A)
        self.assertEqual(validate(P,g),(1,3,1,[]))
        self.assertEqual(inventory(g)["assessment_present"],1)
        g["claims"][0]["assessment"]["maturity"]=9
        with self.assertRaises(ValueError): validate(P,g)
    def test_historical_inventory(self):
        f=dict(id="family", title="Fixture", rationale="Scoped", disposition="Frozen", potential_range=[3,5], achieved=None, source=dict(repository="test/repo",branch="main",commit="a"*40,path="state.md"),assessment=deepcopy(A))
        d=dict(schema_version=1,families=[f])
        self.assertEqual(historical_inventory(d),d)
        for key,value in [("potential_range",[5,3]),("achieved",True),("source",{**f["source"],"commit":"main"})]:
            with self.subTest(key=key),self.assertRaises(ValueError):
                historical_inventory(dict(schema_version=1,families=[{**f,key:value}]))
        with self.assertRaises(ValueError):
            historical_inventory(dict(schema_version=1,families=[f,f]))
if __name__=="__main__":
    unittest.main()
