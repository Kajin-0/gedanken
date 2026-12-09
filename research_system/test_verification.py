import copy
import unittest
from verification import canonical, digest, validate, verify, reuse_check


class CertificateTests(unittest.TestCase):
    def setUp(self):
        self.files = {("a" * 40, "proof.md"): b"proof", ("b" * 40, "audit.md"): b"audit"}
        self.m = dict(schema_version=1, claim_id="test.claim", proof=self.source("a", "proof.md"),
                      audit=self.source("b", "audit.md"), assumptions="fixed assumptions", dependencies=[],
                      method="hostile reconstruction", independence="same_agent", verdict="pass_scoped",
                      limitations="no novelty assessment", obligations=[dict(id="1", statement="lemma", status="checked", evidence="audit section 1")])

    def source(self, c, p):
        return dict(commit=c * 40, path=p, sha256=digest(self.files[c * 40, p]))

    def read(self, c, p):
        return self.files[c, p]

    def env(self, m=None):
        m = self.m if m is None else m
        return dict(manifest=m, certificate_id=validate(m))

    def test_valid(self):
        self.assertEqual(verify(self.env(), self.read), validate(self.m))

    def test_canonical(self):
        self.assertEqual(canonical(self.m), canonical(dict(reversed(list(self.m.items())))))

    def test_changed_proof(self):
        e = self.env()
        self.files["a" * 40, "proof.md"] = b"new"
        with self.assertRaisesRegex(ValueError, "source digest"):
            verify(e, self.read)

    def test_changed_assumptions(self):
        e = self.env()
        changed = copy.deepcopy(self.m)
        changed["assumptions"] += " extra"
        self.assertFalse(reuse_check(self.m, changed))
        e["manifest"] = changed
        with self.assertRaisesRegex(ValueError, "certificate digest"):
            verify(e, self.read)

    def test_open_obligation(self):
        self.m["obligations"][0]["status"] = "open"
        with self.assertRaisesRegex(ValueError, "pass with"):
            validate(self.m)

    def test_pinned_dependency(self):
        self.m["dependencies"] = [dict(claim_id="dep", source=self.m["proof"], certificate_id=None)]
        verify(self.env(), self.read)

    def test_dependency_certificate_missing(self):
        self.m["dependencies"] = [dict(claim_id="dep", source=self.m["proof"], certificate_id="1" * 64)]
        with self.assertRaisesRegex(ValueError, "missing dependency certificate"):
            verify(self.env(), self.read)

    def test_dependency_scope(self):
        dep = copy.deepcopy(self.m)
        dep["claim_id"] = "dep"
        d = self.env(dep)
        self.m["dependencies"] = [dict(claim_id="dep", source=dep["proof"], certificate_id=d["certificate_id"])]
        verify(self.env(), self.read, {d["certificate_id"]: d})
        self.m["dependencies"][0]["source"] = dep["audit"]
        with self.assertRaisesRegex(ValueError, "dependency scope"):
            verify(self.env(), self.read, {d["certificate_id"]: d})

    def test_changed_dependency(self):
        other = copy.deepcopy(self.m)
        other["dependencies"] = [dict(claim_id="dep", source=other["proof"], certificate_id=None)]
        self.assertFalse(reuse_check(self.m, other))

    def test_path_traversal(self):
        self.m["proof"]["path"] = "../proof.md"
        with self.assertRaisesRegex(ValueError, "path"):
            validate(self.m)


if __name__ == "__main__":
    unittest.main()
