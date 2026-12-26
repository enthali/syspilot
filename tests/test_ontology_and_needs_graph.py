import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OWN = ROOT / "docs" / "Syspilot Ontology"
PROFILE = ROOT / "profiles" / "tool-dev" / "ontology"
IMPACT = ROOT / ".github" / "skills" / "syspilot.impact-python" / "scripts" / "get_need_links.py"

SAMPLE = """Sample
======

.. root:: Root
   :id: SAMPLE_ROOT
   :status: approved

.. area:: Core
   :id: AREA_CORE
   :status: approved
   :tracked_by: SAMPLE_ROOT

.. story:: Story
   :id: SAMPLE_US
   :status: approved
   :tracked_by: AREA_CORE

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


def sample_project(folder, spec=SAMPLE, ontology=PROFILE):
    root = Path(folder)
    docs = root / "docs"
    shutil.copytree(ontology, docs / "Acme Ontology")
    (docs / "conf.py").write_text(
        "project = 'Sample'\n"
        "extensions = ['myst_parser', 'sphinx_needs']\n"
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


def incoming_impact(root, depth):
    return subprocess.run(
        [
            sys.executable, str(IMPACT), "SAMPLE_ROOT", "--flat", "--direction", "in",
            "--depth", str(depth), "--ontology",
            str(root / "docs" / "Acme Ontology" / "ontology.toml"),
            "--needs-dir", str(root / "build" / "needs_id"), "--no-build",
        ],
        capture_output=True,
        text=True,
    )


def load(path):
    return tomllib.loads(path.read_text(encoding="utf-8"))


def schema_failures(output):
    return set(re.findall(
        r"(?m)^\s*Need path: +(\w+)[^\n]*\n\s*Schema path: +(\w+)\[",
        output,
    ))


class OntologySchemaTests(unittest.TestCase):
    def test_profile_schema_is_the_complete_eight_type_model(self):
        needs = load(PROFILE / "ontology.toml")["needs"]
        self.assertEqual(
            {entry["directive"] for entry in needs["types"]},
            {"root", "area", "story", "req", "design", "ac", "vc", "doc"},
        )
        self.assertEqual(
            {entry["option"] for entry in needs["extra_links"]},
            {"tracked_by", "implements", "specializes", "details", "validates", "verifies", "includes", "relates_to"},
        )
        self.assertIn("realized_by", needs["extra_options"])

    def _validate_svg(self, svg_path: Path) -> tuple[set[str], set[tuple[str, str, str]]]:
        ns = "{http://www.w3.org/2000/svg}"
        raw = svg_path.read_text(encoding="utf-8")
        # Strip only the standard SVG xmlns declaration before checking for external URLs.
        without_xmlns = raw.replace('xmlns="http://www.w3.org/2000/svg"', "")
        self.assertNotRegex(without_xmlns, r"https?://|@import|(?<!:)//")
        root = ET.fromstring(raw)
        self.assertEqual(root.tag, f"{ns}svg", svg_path)
        self.assertEqual(list(root.iter(f"{ns}script")), [], svg_path)
        title = root.find(f"{ns}title")
        desc = root.find(f"{ns}desc")
        self.assertIsNotNone(title, svg_path)
        self.assertTrue((title.text or "").strip(), svg_path)
        self.assertIsNotNone(desc, svg_path)
        self.assertTrue((desc.text or "").strip(), svg_path)

        nodes = set()
        edges = set()
        for group in root.iter(f"{ns}g"):
            node_name = group.attrib.get("data-node")
            if node_name:
                nodes.add(node_name)
                texts = ["".join(t.itertext()).strip() for t in group.iter(f"{ns}text")]
                self.assertTrue(any(texts), f"Missing <text> label for node {node_name} in {svg_path}")
            if {"data-from", "data-link", "data-to"} <= group.attrib.keys():
                edges.add((group.attrib["data-from"], group.attrib["data-link"], group.attrib["data-to"]))
        for elem in root.iter():
            for attr, val in elem.attrib.items():
                if attr.endswith("href") and not val.startswith("#"):
                    self.fail(f"External href {val!r} found in {svg_path}")
        self.assertTrue(nodes, f"No named <g data-node=...> groups in {svg_path}")
        return nodes, edges

    def test_profile_page_describes_schema_without_needs_directives(self):
        page = (PROFILE / "ontology.md").read_text(encoding="utf-8")
        self.assertIn("ontology.svg", page)
        self.assertNotIn("```{mermaid}", page)
        self.assertNotRegex(page, r"(?m)^\s*\.\. (?:area|story|req|design|ac|vc|doc)::")
        self.assertNotIn("SYSP_REQ_", page)

        profile_nodes, profile_edges = self._validate_svg(PROFILE / "ontology.svg")
        self.assertEqual(
            profile_nodes,
            {"root", "area", "story", "req", "design", "ac", "vc", "doc"},
        )
        self.assertEqual(
            profile_edges,
            {
                ("story", "tracked_by", "area"),
                ("story", "relates_to", "story"),
                ("area", "tracked_by", "root"),
                ("req", "implements", "story"),
                ("req", "specializes", "req"),
                ("design", "details", "req"),
                ("ac", "validates", "story"),
                ("vc", "verifies", "req"),
                ("vc", "verifies", "design"),
                ("doc", "includes", "req"),
            },
        )

        own_nodes, own_edges = self._validate_svg(OWN / "ontology.svg")
        self.assertEqual(
            own_nodes,
            {"root", "area", "story", "req", "ac", "vc", "doc"},
        )
        self.assertEqual(
            own_edges,
            {
                ("story", "tracked_by", "area"),
                ("story", "relates_to", "story"),
                ("area", "tracked_by", "root"),
                ("req", "implements", "story"),
                ("req", "specializes", "req"),
                ("ac", "validates", "story"),
                ("vc", "verifies", "req"),
                ("doc", "includes", "req"),
            },
        )

        self._validate_svg(ROOT / "docs" / "branching.svg")
        self._validate_svg(ROOT / "docs" / "change-contract.svg")

    def test_active_conf_binding_is_literal_and_resolves(self):
        conf = (ROOT / "docs" / "conf.py").read_text(encoding="utf-8")
        match = re.search(r'(?m)^needs_from_toml = "([^"]+)"$', conf)
        self.assertIsNotNone(match)
        self.assertTrue((ROOT / "docs" / match.group(1)).is_file())


class SeededOntologyBuildTests(unittest.TestCase):
    def test_product_area_membership_in_both_ontologies(self):
        area = directive("area", "Product Area", "SAMPLE_AREA", tracked_by="SAMPLE_ROOT")
        related_story = (
            directive("story", "Related Story", "SAMPLE_US_REL", tracked_by="AREA_CORE", relates_to="SAMPLE_US")
            + directive("req", "Related Req", "SAMPLE_REQ_REL", implements="SAMPLE_US_REL")
            + directive("ac", "Related AC", "SAMPLE_AC_REL", validates="SAMPLE_US_REL")
            + directive("vc", "Related VC", "SAMPLE_VC_REL", verifies="SAMPLE_REQ_REL")
        )
        expected = {
            "SMP_US_MISSING": "tracked_by_exactly_one_parent",
            "SMP_US_MULTIPLE": "tracked_by_exactly_one_parent",
            "SMP_US_WRONG": "tracked_by_story_parent",
            "SMP_US_ROOT_DIRECT": "tracked_by_story_parent",
            "SMP_AREA_MISSING": "tracked_by_exactly_one_parent",
            "SMP_AREA_MULTIPLE": "tracked_by_exactly_one_parent",
            "SMP_AREA_WRONG": "tracked_by_area_parent",
            "SMP_DOC_WRONG": "tracked_by_from_story_or_area",
        }
        malformed = [
            directive("area", "Missing parent", "SMP_AREA_MISSING"),
            directive("area", "Two parents", "SMP_AREA_MULTIPLE", tracked_by="SAMPLE_ROOT, SAMPLE_AREA"),
            directive("area", "Nested area", "SMP_AREA_WRONG", tracked_by="SAMPLE_AREA"),
            directive("doc", "Invalid source", "SMP_DOC_WRONG", tracked_by="SAMPLE_ROOT", includes="SAMPLE_REQ"),
            directive("doc", "Doc missing includes", "SMP_DOC_NO_INCLUDES"),
        ]
        for case, parent in (
            ("MISSING", ""),
            ("MULTIPLE", "SAMPLE_ROOT, SAMPLE_AREA"),
            ("WRONG", "SAMPLE_REQ"),
            ("ROOT_DIRECT", "SAMPLE_ROOT"),
        ):
            story = f"SMP_US_{case}"
            req = f"SMP_REQ_{case}"
            malformed.extend((
                directive("story", case, story, **({"tracked_by": parent} if parent else {})),
                directive("req", case, req, implements=story),
                directive("ac", case, f"SMP_AC_{case}", validates=story),
                directive("vc", case, f"SMP_VC_{case}", verifies=req),
            ))
        for ontology in (OWN, PROFILE):
            with self.subTest(ontology=ontology), tempfile.TemporaryDirectory() as folder:
                flat = SAMPLE
                if ontology == OWN:
                    flat = re.sub(r"(?m)^\.\. (?:design:: Design|vc:: Design verification)\n(?: +[^\n]+\n)+\n", "", flat)
                root = sample_project(folder, flat + "\n" + related_story, ontology)
                result = build(root)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                payload = json.loads((root / "build" / "needs.json").read_text(encoding="utf-8"))
                needs = next(iter(payload["versions"].values()))["needs"]
                self.assertEqual(needs["SAMPLE_US_REL"]["relates_to"], ["SAMPLE_US"])
                self.assertEqual(needs["SAMPLE_US"]["relates_to_back"], ["SAMPLE_US_REL"])
                for depth, expected_ids in (
                    (1, ["AREA_CORE"]),
                    (2, ["AREA_CORE", "SAMPLE_US", "SAMPLE_US_REL"]),
                ):
                    result = incoming_impact(root, depth)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(json.loads(result.stdout), expected_ids)

                # Multi-area build: SAMPLE_AREA tracks SAMPLE_US, AREA_CORE tracks SAMPLE_US_REL
                grouped = flat.replace(":tracked_by: AREA_CORE", ":tracked_by: SAMPLE_AREA")
                spec = root / "docs" / "spec.rst"
                spec.write_text(grouped + "\n" + area + "\n" + related_story, encoding="utf-8")
                result = build(root)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                payload = json.loads((root / "build" / "needs.json").read_text(encoding="utf-8"))
                needs = next(iter(payload["versions"].values()))["needs"]
                self.assertEqual(set(needs["SAMPLE_ROOT"]["tracked_by_back"]), {"AREA_CORE", "SAMPLE_AREA"})
                self.assertEqual(needs["SAMPLE_AREA"]["tracked_by_back"], ["SAMPLE_US"])
                self.assertEqual(needs["AREA_CORE"]["tracked_by_back"], ["SAMPLE_US_REL"])
                for depth, expected_ids in (
                    (1, ["AREA_CORE", "SAMPLE_AREA"]),
                    (2, ["AREA_CORE", "SAMPLE_AREA", "SAMPLE_US", "SAMPLE_US_REL"]),
                ):
                    result = incoming_impact(root, depth)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(json.loads(result.stdout), expected_ids)

                spec.write_text(grouped + "\n" + area + "\n" + related_story + "".join(malformed), encoding="utf-8")
                result = build(root)
                output = result.stdout + result.stderr
                self.assertNotEqual(result.returncode, 0, output)
                self.assertEqual(expected.items() - schema_failures(output), set(), output)
                lines = output.splitlines()
                start = next(
                    (index for index, line in enumerate(lines) if line.startswith("doc_lacks_includes:")),
                    None,
                )
                self.assertIsNotNone(start, output)
                end = next(
                    (
                        index
                        for index in range(start + 1, len(lines))
                        if re.match(r"^[A-Za-z_]+: (?:failed|passed)$", lines[index])
                        or lines[index].startswith("Needs successfully")
                    ),
                    len(lines),
                )
                self.assertIn("SMP_DOC_NO_INCLUDES", "\n".join(lines[start:end]))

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
                {"root", "area", "story", "req", "design", "ac", "vc", "doc"},
            )
            per_id = root / "build" / "needs_id"
            for need_id in (
                "SAMPLE_ROOT",
                "AREA_CORE",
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
                directive("story", "Story missing validates", "SMP_US_VALIDATE", tracked_by="AREA_CORE")
                + directive("req", "Req", "SMP_REQ_VALIDATE", implements="SMP_US_VALIDATE")
                + directive("vc", "VC", "SMP_VC_VALIDATE", verifies="SMP_REQ_VALIDATE"),
                directive("story", "Story missing implements", "SMP_US_IMPLEMENT", tracked_by="AREA_CORE")
                + directive("ac", "AC", "SMP_AC_IMPLEMENT", validates="SMP_US_IMPLEMENT"),
                directive("req", "Req missing verifies", "SMP_REQ_VERIFIES", implements="SAMPLE_US"),
                directive("req", "Req missing implements", "SMP_REQ_IMPLEMENTS")
                + directive("vc", "VC", "SMP_VC_IMPLEMENTS", verifies="SMP_REQ_IMPLEMENTS"),
                directive("design", "Design missing verifies", "SMP_DES_VERIFIES", details="SAMPLE_REQ"),
                directive("design", "Design missing details", "SMP_DES_DETAILS")
                + directive("vc", "VC", "SMP_VC_DETAILS", verifies="SMP_DES_DETAILS"),
                directive("doc", "Doc missing includes", "SMP_DOC_INCLUDES"),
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
                "doc_lacks_includes": "SMP_DOC_INCLUDES",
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
                "doc_lacks_includes",
            }
            lines = output.splitlines()
            failures = schema_failures(output)
            for diagnostic, need_id in expected.items():
                with self.subTest(diagnostic=diagnostic, need_id=need_id):
                    if diagnostic not in warning_names:
                        self.assertIn((need_id, diagnostic), failures, output)
                        continue
                    start = next(
                        index for index, line in enumerate(lines)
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

    def test_product_stories_are_grouped_under_product_areas(self):
        areas = {"AREA_CORE", "AREA_TOOL_DEV", "AREA_GENERIC"}
        self.assertEqual(set(self.needs["ROOT_SYSPILOT"]["tracked_by_back"]), areas)
        stories = {need_id for need_id, need in self.needs.items() if need["type"] == "story"}
        grouped = set()
        for area_id in areas:
            area = self.needs[area_id]
            self.assertEqual(area["type"], "area")
            self.assertEqual(area["tracked_by"], ["ROOT_SYSPILOT"])
            children = set(area["tracked_by_back"])
            self.assertTrue(children)
            self.assertLessEqual(children, stories)
            for story_id in children:
                self.assertEqual(self.needs[story_id]["tracked_by"], [area_id])
            grouped.update(children)
        self.assertEqual(grouped, stories)

    def test_product_requirements_do_not_realize_local_working_copies(self):
        local_paths = ("docs/Syspilot Actors/", "docs/Syspilot Contracts/")
        for need_id, need in self.needs.items():
            if need["type"] == "req":
                target = (need.get("realized_by") or "").replace("\\", "/")
                with self.subTest(need_id=need_id):
                    self.assertFalse(any(path in target for path in local_paths), target)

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
            "SYSP_REQ_TD_DEVELOPER",
            "SYSP_REQ_TD_TESTER",
            "SYSP_REQ_CHANGE_VERIFICATION",
            "SYSP_REQ_TD_CODING_GUIDELINES",
            "SYSP_VC_TD_DEVELOPER_1",
            "SYSP_VC_TD_TESTER_1",
            "SYSP_VC_CHANGE_VERIFICATION_1",
        }
        self.assertEqual(expected - set(self.needs), set())

    def test_core_requirements_have_verification_and_implementation_links(self):
        for need_id in (
            "SYSP_REQ_TD_DEVELOPER",
            "SYSP_REQ_TD_TESTER",
            "SYSP_REQ_CHANGE_VERIFICATION",
            "SYSP_REQ_TD_CODING_GUIDELINES",
        ):
            with self.subTest(need_id=need_id):
                need = self.needs[need_id]
                self.assertTrue(need.get("verifies_back"), need_id)
                self.assertTrue(need.get("implements"), need_id)


if __name__ == "__main__":
    unittest.main()
