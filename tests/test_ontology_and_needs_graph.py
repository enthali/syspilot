import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OWN = ROOT / "docs" / "Syspilot Ontology"
PROFILE = ROOT / "profiles" / "tool-dev" / "ontology"

SAMPLE = """Sample
======

.. root:: Root
   :id: SAMPLE_ROOT
   :status: approved

.. story:: Story
   :id: SAMPLE_US
   :status: approved
   :tracked_by: SAMPLE_ROOT

.. req:: Requirement
   :id: SAMPLE_REQ
   :status: approved
   :implements: SAMPLE_US

.. design:: Design
   :id: SAMPLE_DES
   :status: approved
   :details: SAMPLE_REQ

.. ac:: Acceptance
   :id: SAMPLE_AC
   :status: approved
   :validates: SAMPLE_US

.. vc:: Requirement verification
   :id: SAMPLE_VC_REQ
   :status: approved
   :verifies: SAMPLE_REQ

.. vc:: Design verification
   :id: SAMPLE_VC_DES
   :status: approved
   :verifies: SAMPLE_DES

.. doc:: Documentation
   :id: SAMPLE_DOC
   :status: approved
   :includes: SAMPLE_REQ
"""


def directive(kind, title, ident, **links):
    lines = [f".. {kind}:: {title}", f"   :id: {ident}", "   :status: approved"]
    lines += [f"   :{option}: {target}" for option, target in links.items()]
    return "\n".join(lines) + "\n\n"


def sample_project(folder, spec=SAMPLE):
    root = Path(folder)
    docs = root / "docs"
    shutil.copytree(PROFILE, docs / "Acme Ontology")
    (docs / "conf.py").write_text(
        "project = 'Sample'\n"
        "extensions = ['myst_parser', 'sphinx_needs', 'sphinxcontrib.mermaid']\n"
        "needs_from_toml = 'Acme Ontology/ontology.toml'\n"
        "suppress_warnings = ['needs.deprecated']\n"
        "exclude_patterns = ['_build']\n",
        encoding="utf-8",
    )
    (docs / "index.rst").write_text(
        "Sample\n======\n\n.. toctree::\n\n   Acme Ontology/ontology\n   spec\n",
        encoding="utf-8",
    )
    (docs / "spec.rst").write_text(spec, encoding="utf-8")
    return root


def build(root):
    return subprocess.run(
        [sys.executable, "-m", "sphinx", "-b", "html", "docs", "build", "-W", "--keep-going"],
        cwd=root,
        capture_output=True,
        text=True,
    )


def load(path):
    return tomllib.loads(path.read_text(encoding="utf-8"))


class OntologySchemaTests(unittest.TestCase):
    def test_profile_schema_is_the_complete_seven_type_model(self):
        needs = load(PROFILE / "ontology.toml")["needs"]
        self.assertEqual(
            {entry["directive"] for entry in needs["types"]},
            {"root", "story", "req", "design", "ac", "vc", "doc"},
        )
        self.assertEqual(
            {entry["option"] for entry in needs["extra_links"]},
            {"tracked_by", "implements", "specializes", "details", "validates", "verifies", "includes"},
        )
        self.assertIn("realized_by", needs["extra_options"])

    def test_profile_page_describes_schema_without_needs_directives(self):
        page = (PROFILE / "ontology.md").read_text(encoding="utf-8")
        self.assertIn("```{mermaid}", page)
        self.assertNotRegex(page, r"(?m)^\s*\.\. (?:story|req|design|ac|vc|doc)::")
        self.assertNotIn("SYSP_REQ_", page)
        edges = {
            (source, link, target)
            for source, link, target in re.findall(
                r"(?m)^\s+(\w+) -->\|(\w+)\| (\w+)$",
                page,
            )
        }
        expected = {
            ("story", "tracked_by", "root"),
            ("req", "implements", "story"),
            ("req", "specializes", "req"),
            ("design", "details", "req"),
            ("ac", "validates", "story"),
            ("vc", "verifies", "req"),
            ("vc", "verifies", "design"),
            ("doc", "includes", "req"),
        }
        self.assertEqual(edges, expected)

    def test_active_conf_binding_is_literal_and_resolves(self):
        conf = (ROOT / "docs" / "conf.py").read_text(encoding="utf-8")
        match = re.search(r'(?m)^needs_from_toml = "([^"]+)"$', conf)
        self.assertIsNotNone(match)
        self.assertTrue((ROOT / "docs" / match.group(1)).is_file())


class SeededOntologyBuildTests(unittest.TestCase):
    def test_seeded_build_and_batched_failures_share_one_fixture(self):
        with tempfile.TemporaryDirectory() as folder:
            root = sample_project(folder)
            result = build(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertNotIn("WARNING", result.stdout + result.stderr)
            payload = json.loads((root / "build" / "needs.json").read_text(encoding="utf-8"))
            needs = next(iter(payload["versions"].values()))["needs"]
            self.assertEqual(
                {need["type"] for need in needs.values()},
                {"root", "story", "req", "design", "ac", "vc", "doc"},
            )
            per_id = root / "build" / "needs_id"
            for need_id in (
                "SAMPLE_ROOT",
                "SAMPLE_US",
                "SAMPLE_REQ",
                "SAMPLE_DES",
                "SAMPLE_AC",
                "SAMPLE_VC_REQ",
                "SAMPLE_DOC",
            ):
                exported = json.loads((per_id / f"{need_id}.json").read_text(encoding="utf-8"))
                exported_need = next(iter(exported["versions"].values()))["needs"][need_id]
                self.assertEqual(exported_need["id"], need_id)
            negatives = [
                directive("story", "Story missing validates", "SMP_US_VALIDATE", tracked_by="SAMPLE_ROOT")
                + directive("req", "Req", "SMP_REQ_VALIDATE", implements="SMP_US_VALIDATE")
                + directive("vc", "VC", "SMP_VC_VALIDATE", verifies="SMP_REQ_VALIDATE"),
                directive("story", "Story missing implements", "SMP_US_IMPLEMENT", tracked_by="SAMPLE_ROOT")
                + directive("ac", "AC", "SMP_AC_IMPLEMENT", validates="SMP_US_IMPLEMENT"),
                directive("req", "Req missing verifies", "SMP_REQ_VERIFIES", implements="SAMPLE_US"),
                directive("req", "Req missing implements", "SMP_REQ_IMPLEMENTS")
                + directive("vc", "VC", "SMP_VC_IMPLEMENTS", verifies="SMP_REQ_IMPLEMENTS"),
                directive("design", "Design missing verifies", "SMP_DES_VERIFIES", details="SAMPLE_REQ"),
                directive("design", "Design missing details", "SMP_DES_DETAILS")
                + directive("vc", "VC", "SMP_VC_DETAILS", verifies="SMP_DES_DETAILS"),
                directive("vc", "Wrong validates source", "SMP_VC_VALIDATE_SOURCE",
                          validates="SAMPLE_US", verifies="SAMPLE_REQ"),
                directive("ac", "Wrong validates target", "SMP_AC_VALIDATE_TARGET",
                          validates="SAMPLE_REQ"),
                directive("design", "Wrong implements source", "SMP_DES_IMPLEMENT_SOURCE",
                          details="SAMPLE_REQ", implements="SAMPLE_US"),
                directive("req", "Wrong implements target", "SMP_REQ_IMPLEMENT_TARGET",
                          implements="SAMPLE_REQ"),
                directive("ac", "Wrong verifies source", "SMP_AC_VERIFY_SOURCE",
                          verifies="SAMPLE_REQ", validates="SAMPLE_US"),
                directive("vc", "Wrong verifies target", "SMP_VC_VERIFY_TARGET",
                          verifies="SAMPLE_US"),
                directive("req", "Wrong details source", "SMP_REQ_DETAILS_SOURCE",
                          details="SAMPLE_REQ", implements="SAMPLE_US"),
                directive("design", "Wrong details target", "SMP_DES_DETAILS_TARGET",
                          details="SAMPLE_US"),
            ]
            expected = {
                "story_lacks_incoming_validates": "SMP_US_VALIDATE",
                "story_lacks_incoming_implements": "SMP_US_IMPLEMENT",
                "req_lacks_incoming_verifies": "SMP_REQ_VERIFIES",
                "req_lacks_outgoing_implements": "SMP_REQ_IMPLEMENTS",
                "design_lacks_incoming_verifies": "SMP_DES_VERIFIES",
                "design_lacks_outgoing_details": "SMP_DES_DETAILS",
                "validates_from_ac": "SMP_VC_VALIDATE_SOURCE",
                "validates_to_story": "SMP_AC_VALIDATE_TARGET",
                "implements_from_req": "SMP_DES_IMPLEMENT_SOURCE",
                "implements_to_story": "SMP_REQ_IMPLEMENT_TARGET",
                "verifies_from_vc": "SMP_AC_VERIFY_SOURCE",
                "verifies_to_req_or_design": "SMP_VC_VERIFY_TARGET",
                "details_from_design": "SMP_REQ_DETAILS_SOURCE",
                "details_to_req": "SMP_DES_DETAILS_TARGET",
            }
            (root / "docs" / "spec.rst").write_text(
                SAMPLE + "\n" + "\n".join(negatives),
                encoding="utf-8",
            )
            result = build(root)
            output = result.stdout + result.stderr
            self.assertNotEqual(result.returncode, 0, output)
            warning_names = {
                "story_lacks_incoming_validates",
                "story_lacks_incoming_implements",
                "req_lacks_incoming_verifies",
                "req_lacks_outgoing_implements",
                "design_lacks_incoming_verifies",
                "design_lacks_outgoing_details",
            }
            lines = output.splitlines()
            for diagnostic, need_id in expected.items():
                with self.subTest(diagnostic=diagnostic, need_id=need_id):
                    if diagnostic not in warning_names:
                        start = next(
                            index
                            for index, line in enumerate(lines)
                            if f"Need '{need_id}'" in line and "ERROR:" in line
                        )
                        end = next(
                            (
                                index
                                for index in range(start + 1, len(lines))
                                if lines[index].startswith("ERROR: Need ")
                                or lines[index].startswith("build finished")
                            ),
                            len(lines),
                        )
                    else:
                        start = next(
                            index
                            for index, line in enumerate(lines)
                            if line.startswith(f"{diagnostic}:")
                        )
                        end = next(
                            (
                                index
                                for index in range(start + 1, len(lines))
                                if re.match(r"^[A-Za-z_]+: (?:failed|passed)$", lines[index])
                                or lines[index].startswith("Needs successfully")
                            ),
                            len(lines),
                        )
                    block = "\n".join(lines[start:end])
                    self.assertIn(need_id, block)
                    self.assertIn(diagnostic, block)


class BuiltNeedsGraphTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.path = ROOT / "docs" / "_build" / "html" / "needs.json"
        if not cls.path.is_file():
            raise unittest.SkipTest("strict documentation build not present")
        cls.data = json.loads(cls.path.read_text(encoding="utf-8"))
        cls.needs = cls.data["versions"][cls.data["current_version"]]["needs"]

    def test_realized_by_targets_exist_or_are_profile_paths(self):
        missing = []
        for need_id, need in self.needs.items():
            target = need.get("realized_by")
            if not isinstance(target, str) or not target.strip():
                continue
            candidate = ROOT / target.split()[0]
            if not candidate.exists() and not any(character in target for character in ("*", "<", " ")):
                missing.append((need_id, target))
        self.assertEqual(missing, [])

    def test_expected_verification_diet_needs_are_resolved(self):
        expected = {
            "SYSP_REQ_DEVELOPER",
            "SYSP_REQ_TESTER",
            "SYSP_REQ_CHANGE_VERIFICATION",
            "SYSP_REQ_CODING_GUIDELINES",
            "SYSP_VC_DEVELOPER_1",
            "SYSP_VC_TESTER_1",
            "SYSP_VC_CHANGE_VERIFICATION_1",
        }
        self.assertEqual(expected - set(self.needs), set())

    def test_core_requirements_have_verification_and_implementation_links(self):
        for need_id in (
            "SYSP_REQ_DEVELOPER",
            "SYSP_REQ_TESTER",
            "SYSP_REQ_CHANGE_VERIFICATION",
            "SYSP_REQ_CODING_GUIDELINES",
        ):
            with self.subTest(need_id=need_id):
                need = self.needs[need_id]
                self.assertTrue(need.get("verifies_back"), need_id)
                self.assertTrue(need.get("implements"), need_id)


if __name__ == "__main__":
    unittest.main()
