import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "skills" / "syspilot.impact-python" / "scripts" / "get_need_links.py"
spec = importlib.util.spec_from_file_location("impact_query", SCRIPT)
impact = importlib.util.module_from_spec(spec)
spec.loader.exec_module(impact)


class OntologyConfigurationTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.root = Path(self.temp_dir.name)
        self.conf = self.root / "docs" / "conf.py"
        self.conf.parent.mkdir()
        spec = importlib.util.spec_from_file_location("impact", SCRIPT)
        self.impact = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.impact)

    def test_relative_binding_uses_configuration_directory_without_execution(self):
        self.conf.write_text(
            'raise RuntimeError("must not execute")\n'
            'needs_from_toml = "../model/customer.toml"\n', encoding="utf-8"
        )
        self.assertEqual(
            self.impact.resolve_ontology_path(self.conf),
            (self.root / "model" / "customer.toml").resolve(),
        )

    def test_absolute_and_annotated_binding(self):
        ontology = self.root / "customer.toml"
        self.conf.write_text(
            f"needs_from_toml: str = {str(ontology)!r}\n", encoding="utf-8"
        )
        self.assertEqual(self.impact.resolve_ontology_path(self.conf), ontology.resolve())

    def test_unavailable_binding_requires_explicit_override(self):
        for configuration in (
            "", "needs_from_toml = ''", "needs_from_toml = None",
            'needs_from_toml = str("../model/customer.toml")', "invalid [",
        ):
            with self.subTest(configuration=configuration):
                self.conf.write_text(configuration, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "--ontology"):
                    self.impact.resolve_ontology_path(self.conf)
        self.conf.unlink()
        with self.assertRaisesRegex(ValueError, "--ontology"):
            self.impact.resolve_ontology_path(self.conf)


class ImpactQueryCliTests(unittest.TestCase):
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
option = "implements"
incoming = "implemented by"
outgoing = "implements"
[[needs.extra_links]]
option = "customer_rel"
incoming = "customer incoming"
outgoing = "customer outgoing"
""".strip(),
            encoding="utf-8",
        )
        needs = {
            "ROOT": {
                "id": "ROOT",
                "type": "root",
                "title": "Root",
                "status": "approved",
                "links": ["STANDARD"],
                "links_back": [],
                "implements": ["TYPED"],
                "implements_back": ["BACK"],
                "customer_rel": ["CUSTOM", "TYPED"],
                "customer_rel_back": [],
            },
            "TYPED": self.need("TYPED", implements=["ROOT"]),
            "CUSTOM": self.need("CUSTOM", customer_rel=["ROOT"]),
            "STANDARD": self.need("STANDARD", links=["ROOT"]),
            "BACK": self.need("BACK", implements=["ROOT"]),
        }
        for need_id, need in needs.items():
            payload = {"versions": {"": {"needs": {need_id: need}}}}
            (self.needs_dir / f"{need_id}.json").write_text(
                json.dumps(payload), encoding="utf-8"
            )

    def tearDown(self):
        self.temp_dir.cleanup()

    @staticmethod
    def need(need_id, **links):
        need = {
            "id": need_id,
            "type": "req",
            "title": need_id,
            "status": "approved",
            "links": [],
            "links_back": [],
            "implements": [],
            "implements_back": [],
            "customer_rel": [],
            "customer_rel_back": [],
        }
        need.update(links)
        return need

    def run_cli(self, *args, ontology=None, needs_dir=None, no_build=True, env=None):
        command = [
            sys.executable,
            str(SCRIPT),
            *args,
            "--ontology",
            str(ontology or self.ontology),
            "--needs-dir",
            str(needs_dir or self.needs_dir),
        ]
        if no_build:
            command.append("--no-build")
        return subprocess.run(command, capture_output=True, text=True, env=env)

    def test_flat_traverses_standard_and_customer_links_once(self):
        options = impact.load_link_options(self.ontology)
        self.assertEqual(
            impact.get_all_linked_ids("ROOT", self.needs_dir, options, 1, "out"),
            ["CUSTOM", "STANDARD", "TYPED"],
        )

    def test_typed_output_names_option_and_direction_per_pair(self):
        edges = impact.trace_typed_edges(
            "ROOT",
            self.needs_dir,
            impact.load_link_options(self.ontology),
            1,
            "both",
        )
        self.assertEqual(
            edges,
            [
                {"source": "BACK", "target": "ROOT", "option": "implements", "direction": "in", "depth": 1},
                {"source": "ROOT", "target": "CUSTOM", "option": "customer_rel", "direction": "out", "depth": 1},
                {"source": "ROOT", "target": "STANDARD", "option": "links", "direction": "out", "depth": 1},
                {"source": "ROOT", "target": "TYPED", "option": "customer_rel", "direction": "out", "depth": 1},
                {"source": "ROOT", "target": "TYPED", "option": "implements", "direction": "out", "depth": 1},
            ],
        )

    def test_standard_links_work_without_extra_link_configuration(self):
        standard_only_ontology = self.root / "standard-only.toml"
        standard_only_ontology.write_text("[needs]\n", encoding="utf-8")

        self.assertEqual(
            impact.get_all_linked_ids(
                "ROOT",
                self.needs_dir,
                impact.load_link_options(standard_only_ontology),
                1,
                "out",
            ),
            ["STANDARD"],
        )

    def test_converging_shorter_path_still_expands_descendants(self):
        converging_needs = {
            "ROOT": self.need("ROOT", links=["A", "X"]),
            "A": self.need("A", links=["X"]),
            "X": self.need("X", links=["Y"]),
            "Y": self.need("Y"),
        }
        for need_id, need in converging_needs.items():
            payload = {"versions": {"": {"needs": {need_id: need}}}}
            (self.needs_dir / f"{need_id}.json").write_text(
                json.dumps(payload), encoding="utf-8"
            )

        self.assertEqual(
            impact.get_all_linked_ids(
                "ROOT",
                self.needs_dir,
                impact.load_link_options(self.ontology),
                2,
                "out",
            ),
            ["A", "X", "Y"],
        )

    def test_simple_and_nested_preserve_direction_and_cycle_protection(self):
        options = impact.load_link_options(self.ontology)
        simple = impact.get_links("ROOT", self.needs_dir, options, "in")
        self.assertEqual(simple["links_incoming"], ["BACK"])

        tree = impact.trace_impact("ROOT", self.needs_dir, options, 2, "out")
        child_ids = [child["id"] for child in tree["links"]]
        self.assertEqual(child_ids, ["CUSTOM", "STANDARD", "TYPED"])
        self.assertTrue(
            any(
                grandchild.get("truncated")
                for child in tree["links"]
                for grandchild in child.get("links", [])
            )
        )

    def test_unknown_need_is_non_success(self):
        result = self.run_cli("UNKNOWN")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not found", result.stderr)

    def test_missing_or_invalid_ontology_is_non_success(self):
        missing = self.run_cli("ROOT", ontology=self.root / "missing.toml")
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn("ontology", missing.stderr.lower())

        invalid_path = self.root / "invalid.toml"
        invalid_path.write_text("not = [valid", encoding="utf-8")
        invalid = self.run_cli("ROOT", ontology=invalid_path)
        self.assertNotEqual(invalid.returncode, 0)
        self.assertIn("ontology", invalid.stderr.lower())

        malformed_links_path = self.root / "malformed-links.toml"
        malformed_links_path.write_text(
            '[needs]\nextra_links = "implements"\n', encoding="utf-8"
        )
        malformed_links = self.run_cli("ROOT", ontology=malformed_links_path)
        self.assertNotEqual(malformed_links.returncode, 0)
        self.assertIn("extra_links must be a list", malformed_links.stderr)

    def test_missing_needs_data_without_build_is_non_success(self):
        result = self.run_cli("ROOT", needs_dir=self.root / "missing-needs")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Needs data", result.stderr)

    def test_unusable_build_prerequisite_is_non_success(self):
        environment = os.environ.copy()
        environment["PATH"] = ""
        result = self.run_cli(
            "ROOT",
            needs_dir=self.root / "missing-needs",
            no_build=False,
            env=environment,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Could not run sphinx-build", result.stderr)
        self.assertIn("Needs data", result.stderr)


if __name__ == "__main__":
    unittest.main()
