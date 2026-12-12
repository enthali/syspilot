import json
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = PROJECT_ROOT / ".github" / "skills" / "syspilot.mece" / "scripts" / "analyze_mece.py"
TRACE_SCRIPT = PROJECT_ROOT / ".github" / "skills" / "syspilot.trace" / "scripts" / "analyze_trace.py"
mece_spec = importlib.util.spec_from_file_location("analyze_mece", SCRIPT)
mece = importlib.util.module_from_spec(mece_spec)
mece_spec.loader.exec_module(mece)
trace_spec = importlib.util.spec_from_file_location("analyze_trace", TRACE_SCRIPT)
trace = importlib.util.module_from_spec(trace_spec)
trace_spec.loader.exec_module(trace)


class MeceCliTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.needs_dir = self.root / "needs_id"
        self.needs_dir.mkdir()
        self.ontology = self.root / "ontology.toml"
        self.ontology.write_text(
            '[[needs.types]]\ndirective = "capability"\ntitle = "Capability"\nprefix = "CAP_"\ncolor = "#fff"\nstyle = "node"\n',
            encoding="utf-8",
        )
        self.write_need(
            "A",
            docname="one",
            quality_claims={"shared": True, "conflict": "allow"},
            expected_coverage=["shared", "conflict", "missing"],
            responsibility="owner",
        )
        self.write_need(
            "B",
            docname="one",
            quality_claims={"shared": True, "conflict": "deny"},
            responsibility="owner",
        )
        self.write_need("C", docname="two", quality_claims={"other": True})
        self.write_need("OTHER", need_type="different", docname="one")

    def tearDown(self):
        self.temp_dir.cleanup()

    def write_need(self, need_id, need_type="capability", **fields):
        need = {"id": need_id, "type": need_type, "title": need_id, **fields}
        payload = {"versions": {"": {"needs": {need_id: need}}}}
        (self.needs_dir / f"{need_id}.json").write_text(json.dumps(payload), encoding="utf-8")

    def run_cli(self, need_id, scope):
        return subprocess.run(
            [sys.executable, str(SCRIPT), need_id, "--scope", scope, "--ontology", str(self.ontology), "--needs-dir", str(self.needs_dir)],
            capture_output=True,
            text=True,
        )

    def test_peer_scopes_are_exact_and_deterministic(self):
        needs = mece.load_needs(self.needs_dir)
        types = mece.load_types(self.ontology)
        same_file = mece.analyze("A", "same-document", types, needs)
        repeated = mece.analyze("A", "same-document", types, needs)
        all_type = mece.analyze("A", "all-type", types, needs)
        self.assertEqual(same_file, repeated)
        self.assertEqual(same_file["peers"], ["B"])
        self.assertEqual(all_type["peers"], ["B", "C"])

    def test_structured_negative_findings_are_reported(self):
        payload = mece.analyze(
            "A",
            "same-document",
            mece.load_types(self.ontology),
            mece.load_needs(self.needs_dir),
        )
        kinds = {finding["kind"] for finding in payload["findings"]}
        self.assertEqual(kinds, {"overlap", "contradiction", "missing-coverage", "responsibility-collision"})
        self.assertIn("semantic-content-review-required", payload["limitations"])

    def test_missing_peer_data_is_an_explicit_limitation(self):
        payload = mece.analyze(
            "C",
            "same-document",
            mece.load_types(self.ontology),
            mece.load_needs(self.needs_dir),
        )
        self.assertIn("no-comparable-peers-discovered", payload["limitations"])

    def test_missing_or_undeclared_inputs_fail(self):
        missing = self.run_cli("UNKNOWN", "all-type")
        undeclared = self.run_cli("OTHER", "all-type")
        self.assertNotEqual(missing.returncode, 0)
        self.assertNotEqual(undeclared.returncode, 0)

    def test_current_data_discovers_requirement_peers(self):
        project_root = PROJECT_ROOT
        needs_dir = project_root / "docs" / "_build" / "html" / "needs_id"
        if not needs_dir.exists():
            self.skipTest("strict documentation build not present")
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "SYSP_REQ_QUALITY", "--scope", "same-document", "--ontology", str(project_root / "docs" / "Syspilot Ontology" / "ontology.toml"), "--needs-dir", str(needs_dir)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["type"], "req")


class TraceCliTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.needs_dir = self.root / "needs_id"
        self.needs_dir.mkdir()
        self.ontology = self.root / "ontology.toml"
        self.ontology.write_text(
            """
[needs]
[[needs.extra_links]]
option = "flows_to"
incoming = "flows from"
outgoing = "flows to"
""".strip(),
            encoding="utf-8",
        )
        for index in range(5):
            self.write_need(f"N{index}", flows_to=[f"N{index + 1}"] if index < 4 else [])

    def tearDown(self):
        self.temp_dir.cleanup()

    def write_need(self, need_id, **fields):
        need = {
            "id": need_id,
            "type": "capability",
            "title": need_id,
            "links": [],
            "links_back": [],
            "flows_to": [],
            "flows_to_back": [],
            **fields,
        }
        (self.needs_dir / f"{need_id}.json").write_text(
            json.dumps({"versions": {"": {"needs": {need_id: need}}}}),
            encoding="utf-8",
        )

    def run_cli(self, need_id="N0", depth=1, direction="out"):
        return subprocess.run(
            [
                sys.executable,
                str(TRACE_SCRIPT),
                need_id,
                "--depth",
                str(depth),
                "--direction",
                direction,
                "--ontology",
                str(self.ontology),
                "--needs-dir",
                str(self.needs_dir),
            ],
            capture_output=True,
            text=True,
        )

    def test_depth_and_typed_edges_are_exact(self):
        payload = trace.analyze("N0", 3, "out", self.ontology, self.needs_dir)
        self.assertEqual(payload["neighborhood"], ["N0", "N1", "N2", "N3"])
        self.assertEqual({edge["option"] for edge in payload["edges"]}, {"flows_to"})
        self.assertTrue(all(edge["resolved"] for edge in payload["edges"]))
        self.assertIn("semantic-content-review-required", payload["limitations"])

    def test_unresolved_target_is_reported_and_incoming_preserves_orientation(self):
        self.write_need("BAD", flows_to=["MISSING"])
        payload = trace.analyze("BAD", 1, "out", self.ontology, self.needs_dir)
        self.assertEqual([item["kind"] for item in payload["findings"]], ["unresolved-target"])
        self.write_need("IN", flows_to_back=["N0"])
        payload = trace.analyze("IN", 1, "in", self.ontology, self.needs_dir)
        self.assertTrue(
            any(edge["source"] == "N0" and edge["target"] == "IN" for edge in payload["edges"])
        )


if __name__ == "__main__":
    unittest.main()