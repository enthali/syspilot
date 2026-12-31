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
            set(needs["links"]),
            {"tracked_by", "implements", "specializes", "details", "validates", "verifies", "includes", "relates_to"},
        )
        self.assertIn("realized_by", needs["fields"])
        self.assertEqual(
            needs["fields"]["status"]["schema"]["enum"],
            ["draft", "open", "approved", "implemented", "verified", "deprecated"],
        )
        for deprecated_key in ("extra_options", "statuses", "extra_links"):
            self.assertNotIn(deprecated_key, needs)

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
        self.assertNotRegex(page, r"\b(?:SYSP_)?REQ_[A-Z0-9_]+")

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
        self.assertEqual(set(self.needs["ROOT"]["tracked_by_back"]), areas)
        stories = {need_id for need_id, need in self.needs.items() if need["type"] == "story"}
        grouped = set()
        for area_id in areas:
            area = self.needs[area_id]
            self.assertEqual(area["type"], "area")
            self.assertEqual(area["tracked_by"], ["ROOT"])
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
            "REQ_TD_DEVELOPER",
            "REQ_TD_TESTER",
            "REQ_CHANGE_VERIFICATION",
            "REQ_TD_CODING_GUIDELINES",
            "VC_TD_DEVELOPER_VERIFIED_REALIZATION",
            "VC_TD_TESTER_REQUIREMENT_BASED",
            "VC_CHANGE_VERIFICATION_RECORDS_CAPTURE",
        }
        self.assertEqual(expected - set(self.needs), set())

    def test_core_requirements_have_verification_and_implementation_links(self):
        for need_id in (
            "REQ_TD_DEVELOPER",
            "REQ_TD_TESTER",
            "REQ_CHANGE_VERIFICATION",
            "REQ_TD_CODING_GUIDELINES",
        ):
            with self.subTest(need_id=need_id):
                need = self.needs[need_id]
                self.assertTrue(need.get("verifies_back"), need_id)
                self.assertTrue(need.get("implements"), need_id)


class DualReadAndUvOnlyTests(unittest.TestCase):
    IMPACT_SCRIPTS = (
        ROOT / ".github" / "skills" / "syspilot.impact-python" / "scripts" / "get_need_links.py",
        ROOT / "profiles" / "tool-dev" / "skills" / "syspilot.impact-python" / "scripts" / "get_need_links.py",
    )
    NEEDS_CHECK_SCRIPT = (
        ROOT / "profiles" / "tool-dev" / "skills" / "syspilot.needs-check" / "scripts" / "check_contract_needs.py"
    )

    def _load_module(self, path: Path, name: str):
        import importlib.util

        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(module)
        return module

    def test_get_need_links_cli_dual_read_edges_and_mixed_union(self):
        modern = (
            "[needs]\n"
            "[needs.fields.realized_by]\nnullable = true\n"
            "[needs.fields.status.schema]\nenum = ['open', 'approved']\n"
            "[needs.links.custom_a]\nincoming = 'a in'\noutgoing = 'a out'\n"
            "[needs.links.custom_b]\nincoming = 'b in'\noutgoing = 'b out'\n"
        )
        legacy = (
            "[needs]\n"
            "extra_options = ['realized_by']\n"
            "[[needs.statuses]]\nname = 'open'\n"
            "[[needs.statuses]]\nname = 'approved'\n"
            "[[needs.extra_links]]\noption = 'custom_a'\nincoming = 'a in'\noutgoing = 'a out'\n"
            "[[needs.extra_links]]\noption = 'custom_b'\nincoming = 'b in'\noutgoing = 'b out'\n"
        )
        mixed = (
            "[needs]\n"
            "[needs.links.custom_a]\nincoming = 'a in'\noutgoing = 'a out'\n"
            "[[needs.extra_links]]\noption = 'custom_b'\nincoming = 'b in'\noutgoing = 'b out'\n"
        )
        need_payload = {
            "versions": {
                "": {
                    "needs": {
                        "NODE_A": {
                            "id": "NODE_A",
                            "type": "req",
                            "title": "Node A",
                            "status": "approved",
                            "links": [],
                            "links_back": [],
                            "custom_a": ["NODE_B"],
                            "custom_a_back": [],
                            "custom_b": [],
                            "custom_b_back": ["NODE_C"],
                        }
                    }
                }
            }
        }
        expected_edges = [
            {"source": "NODE_A", "target": "NODE_B", "option": "custom_a", "direction": "out", "depth": 1},
            {"source": "NODE_C", "target": "NODE_A", "option": "custom_b", "direction": "in", "depth": 1},
        ]
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            needs_dir = base / "needs_id"
            needs_dir.mkdir()
            (needs_dir / "NODE_A.json").write_text(json.dumps(need_payload), encoding="utf-8")
            m_path, l_path, x_path = base / "modern.toml", base / "legacy.toml", base / "mixed.toml"
            m_path.write_text(modern, encoding="utf-8")
            l_path.write_text(legacy, encoding="utf-8")
            x_path.write_text(mixed, encoding="utf-8")

            for script_path in self.IMPACT_SCRIPTS:
                with self.subTest(script=str(script_path.relative_to(ROOT))):
                    outputs = {}
                    for label, ont in (("modern", m_path), ("legacy", l_path), ("mixed", x_path)):
                        proc = subprocess.run(
                            [
                                sys.executable,
                                str(script_path),
                                "NODE_A",
                                "--direction",
                                "both",
                                "--depth",
                                "1",
                                "--typed",
                                "--no-build",
                                "--ontology",
                                str(ont),
                                "--needs-dir",
                                str(needs_dir),
                            ],
                            capture_output=True,
                            text=True,
                        )
                        self.assertEqual(proc.returncode, 0, proc.stderr)
                        data = json.loads(proc.stdout)
                        outputs[label] = (data["edges"], proc.stderr)
                    self.assertEqual(outputs["modern"][0], expected_edges)
                    self.assertEqual(outputs["legacy"][0], expected_edges)
                    self.assertEqual(outputs["mixed"][0], expected_edges)
                    self.assertEqual(outputs["modern"][1], "")
                    self.assertIn("DEPRECATION WARNING", outputs["legacy"][1])
                    self.assertIn("[[needs.extra_links]]", outputs["mixed"][1])

    def test_check_contract_needs_cli_dual_read_and_no_uv_prebuilt(self):
        import os

        modern = (
            "[needs]\n"
            "[[needs.types]]\ndirective = 'req'\nprefix = 'REQ_'\n"
            "[needs.fields.status.schema]\nenum = ['draft', 'approved']\n"
            "[needs.links.implements]\nincoming = 'is implemented by'\noutgoing = 'implements'\n"
        )
        legacy = (
            "[needs]\n"
            "extra_options = ['realized_by']\n"
            "[[needs.types]]\ndirective = 'req'\nprefix = 'REQ_'\n"
            "[[needs.statuses]]\nname = 'draft'\n"
            "[[needs.statuses]]\nname = 'approved'\n"
            "[[needs.extra_links]]\noption = 'implements'\nincoming = 'is implemented by'\noutgoing = 'implements'\n"
        )
        mixed = (
            "[needs]\n"
            "[[needs.types]]\ndirective = 'req'\nprefix = 'REQ_'\n"
            "[needs.fields.status.schema]\nenum = ['draft']\n"
            "[[needs.statuses]]\nname = 'approved'\n"
        )
        base_needs = {"current_version": "1", "versions": {"1": {"needs": {}}}}
        head_needs = {
            "current_version": "1",
            "versions": {
                "1": {
                    "needs": {
                        "REQ_DEMO": {
                            "id": "REQ_DEMO",
                            "type": "req",
                            "status": "draft",
                            "title": "Demo",
                            "docname": "spec",
                        }
                    }
                }
            },
        }
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            contract = base / "contract.md"
            contract.write_text(
                "# Change Contract: demo\n\n## Goals\n\n"
                "| Goal | Owner | Oracle | Checked by | Status |\n"
                "|---|---|---|---|---|\n"
                "| **Architecture & Specification** | Architect | — | Quality | open |\n",
                encoding="utf-8",
            )
            base_json, head_json = base / "base.json", base / "head.json"
            base_json.write_text(json.dumps(base_needs), encoding="utf-8")
            head_json.write_text(json.dumps(head_needs), encoding="utf-8")
            m_path, l_path, x_path = base / "modern.toml", base / "legacy.toml", base / "mixed.toml"
            m_path.write_text(modern, encoding="utf-8")
            l_path.write_text(legacy, encoding="utf-8")
            x_path.write_text(mixed, encoding="utf-8")

            env = os.environ.copy()
            env["PATH"] = ""
            results = {}
            for label, ont in (("modern", m_path), ("legacy", l_path), ("mixed", x_path)):
                proc = subprocess.run(
                    [
                        sys.executable,
                        str(self.NEEDS_CHECK_SCRIPT),
                        "--contract",
                        str(contract),
                        "--ontology",
                        str(ont),
                        "--base-needs",
                        str(base_json),
                        "--head-needs",
                        str(head_json),
                    ],
                    capture_output=True,
                    text=True,
                    env=env,
                )
                results[label] = (proc.returncode, proc.stdout, proc.stderr)
            self.assertEqual(results["modern"][0], 1, results["modern"][2])
            self.assertEqual(results["legacy"][0], results["modern"][0])
            self.assertEqual(results["mixed"][0], results["modern"][0])
            self.assertEqual(results["legacy"][1], results["modern"][1])
            self.assertEqual(results["mixed"][1], results["modern"][1])
            self.assertEqual(results["modern"][2], "")
            for key in ("extra_options", "[[needs.statuses]]", "[[needs.extra_links]]"):
                self.assertIn(key, results["legacy"][2])
            self.assertIn("[[needs.statuses]]", results["mixed"][2])

    def test_cli_build_paths_use_uv_only_and_never_call_sentinel(self):
        import os

        cli_runner = (
            "import json, os, pathlib, runpy, subprocess, sys\n"
            "target = sys.argv[1]\n"
            "sys.argv = [target, *sys.argv[2:]]\n"
            "real_run = subprocess.run\n"
            "state = pathlib.Path(os.environ['FAKE_UV_STATE'])\n"
            "log = pathlib.Path(os.environ['FAKE_UV_LOG'])\n"
            "sentinel = pathlib.Path(os.environ['SENTINEL_MARKER'])\n"
            "mode = os.environ['FAKE_UV_MODE']\n"
            "def fake_run(cmd, *args, **kwargs):\n"
            "    if cmd and cmd[0] == 'sphinx-build':\n"
            "        sentinel.write_text('called')\n"
            "        return subprocess.CompletedProcess(cmd, 0, stdout='', stderr='')\n"
            "    if cmd and cmd[0] == 'uv':\n"
            "        count = (int(state.read_text()) if state.exists() else 0) + 1\n"
            "        state.write_text(str(count))\n"
            "        with log.open('a', encoding='utf-8') as f:\n"
            "            f.write(json.dumps(cmd) + '\\n')\n"
            "        if mode == 'missing':\n"
            "            raise FileNotFoundError('uv')\n"
            "        if mode == 'fail' or (mode == 'base_fail' and count == 2):\n"
            "            return subprocess.CompletedProcess(\n"
            "                cmd, 7, stdout='actual failure on stdout\\n', stderr='info line on stderr\\n'\n"
            "            )\n"
            "        out = pathlib.Path(os.environ['FAKE_NEEDS_OUT']) if os.environ.get('FAKE_NEEDS_OUT') else pathlib.Path(cmd[6])\n"
            "        out.mkdir(parents=True, exist_ok=True)\n"
            "        payload = {'current_version': '1', 'versions': {'1': {'needs': {'NODE_A': {'id': 'NODE_A', 'type': 'req', 'title': 'A', 'status': 'approved', 'docname': 'spec', 'links': [], 'links_back': []}}}}}\n"
            "        (out / 'needs.json').write_text(json.dumps(payload), encoding='utf-8')\n"
            "        needs_id = out / 'needs_id' if not os.environ.get('FAKE_NEEDS_OUT') else out\n"
            "        needs_id.mkdir(exist_ok=True)\n"
            "        (needs_id / 'NODE_A.json').write_text(json.dumps(payload), encoding='utf-8')\n"
            "        return subprocess.CompletedProcess(cmd, 0, stdout='', stderr='')\n"
            "    return real_run(cmd, *args, **kwargs)\n"
            "subprocess.run = fake_run\n"
            "runpy.run_path(target, run_name='__main__')\n"
        )

        ontology_toml = (
            "[needs]\n"
            "[[needs.types]]\ndirective = 'req'\nprefix = 'REQ_'\n"
            "[needs.fields.status.schema]\nenum = ['approved']\n"
            "[needs.links.implements]\nincoming = 'is implemented by'\noutgoing = 'implements'\n"
        )

        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            runner = base / "runner.py"
            runner.write_text(cli_runner, encoding="utf-8")

            # Minimal git repo for check_contract_needs default build path (head + base worktree)
            repo = base / "repo"
            docs = repo / "docs"
            docs.mkdir(parents=True)
            ont = docs / "ontology.toml"
            ont.write_text(ontology_toml, encoding="utf-8")
            (docs / "conf.py").write_text(
                "project = 'Demo'\nneeds_from_toml = 'ontology.toml'\n", encoding="utf-8"
            )
            contract = repo / "contract.md"
            contract.write_text(
                "# Change Contract: demo\n\n## Goals\n\n"
                "| Goal | Owner | Oracle | Checked by | Status |\n"
                "|---|---|---|---|---|\n"
                "| **Architecture & Specification** | Architect | — | Quality | open |\n",
                encoding="utf-8",
            )
            subprocess.run(["git", "init", "-b", "main"], cwd=repo, check=True, capture_output=True)
            subprocess.run(["git", "config", "user.email", "t@example.com"], cwd=repo, check=True, capture_output=True)
            subprocess.run(["git", "config", "user.name", "Test"], cwd=repo, check=True, capture_output=True)
            subprocess.run(["git", "add", "."], cwd=repo, check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "init"], cwd=repo, check=True, capture_output=True)
            base_ref = subprocess.run(
                ["git", "rev-parse", "HEAD"], cwd=repo, check=True, capture_output=True, text=True
            ).stdout.strip()
            (repo / "README.md").write_text("head\n", encoding="utf-8")
            subprocess.run(["git", "add", "README.md"], cwd=repo, check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "head"], cwd=repo, check=True, capture_output=True)

            sentinel = base / "sentinel-called.txt"

            def run_env(mode: str, state: Path, log: Path) -> dict[str, str]:
                env = os.environ.copy()
                env["FAKE_UV_MODE"] = mode
                env["FAKE_UV_STATE"] = str(state)
                env["FAKE_UV_LOG"] = str(log)
                env["SENTINEL_MARKER"] = str(sentinel)
                return env

            # Impact CLIs: succeed, missing uv, failing uv with split streams
            for idx, script_path in enumerate(self.IMPACT_SCRIPTS):
                for label, mode in (("succeed", "succeed"), ("missing", "missing"), ("fail", "fail")):
                    with self.subTest(script=str(script_path.relative_to(ROOT)), case=label):
                        if sentinel.exists():
                            sentinel.unlink()
                        tag = f"impact_{idx}_{label}"
                        state, log = base / f"{tag}.state", base / f"{tag}.log"
                        for f in (state, log):
                            if f.exists():
                                f.unlink()
                        target_needs_dir = base / f"{tag}_needs_id"
                        env = run_env(mode, state, log)
                        if mode == "succeed":
                            env["FAKE_NEEDS_OUT"] = str(target_needs_dir)
                        proc = subprocess.run(
                            [
                                sys.executable,
                                str(runner),
                                str(script_path),
                                "NODE_A",
                                "--ontology",
                                str(ont),
                                "--needs-dir",
                                str(target_needs_dir),
                            ],
                            capture_output=True,
                            text=True,
                            env=env,
                        )
                        self.assertFalse(sentinel.exists(), "bare sphinx-build sentinel was called")
                        called = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
                        self.assertEqual(called, [["uv", "run", "sphinx-build", "-b", "html", ".", "_build/html"]])
                        if mode == "succeed":
                            self.assertEqual(proc.returncode, 0, proc.stderr)
                            self.assertEqual(json.loads(proc.stdout)["id"], "NODE_A")
                        elif mode == "fail":
                            self.assertNotEqual(proc.returncode, 0)
                            self.assertIn("exit code 7", proc.stderr)
                            self.assertIn("info line on stderr", proc.stderr)
                            self.assertIn("actual failure on stdout", proc.stderr)
                        else:
                            self.assertNotEqual(proc.returncode, 0)
                            self.assertIn("'uv' not found", proc.stderr)

            # Needs-Check CLI default path: succeed, head fail, base fail, missing uv
            for label, mode, expect_rc in (
                ("succeed", "succeed", 0),
                ("head_fail", "fail", 2),
                ("base_fail", "base_fail", 2),
                ("missing_uv", "missing", 2),
            ):
                with self.subTest(script="check_contract_needs.py", case=label):
                    if sentinel.exists():
                        sentinel.unlink()
                    state, log = base / f"nc_{label}.state", base / f"nc_{label}.log"
                    for f in (state, log):
                        if f.exists():
                            f.unlink()
                    proc = subprocess.run(
                        [
                            sys.executable,
                            str(runner),
                            str(self.NEEDS_CHECK_SCRIPT),
                            "--project-root",
                            str(repo),
                            "--base",
                            base_ref,
                            "--contract",
                            str(contract),
                            "--ontology",
                            str(ont),
                        ],
                        capture_output=True,
                        text=True,
                        env=run_env(mode, state, log),
                    )
                    self.assertEqual(proc.returncode, expect_rc, proc.stdout + proc.stderr)
                    self.assertFalse(sentinel.exists(), "bare sphinx-build sentinel was called")
                    called = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
                    expected_calls = 1 if label in ("head_fail", "missing_uv") else 2
                    self.assertEqual(len(called), expected_calls)
                    for cmd in called:
                        self.assertEqual(cmd[:5], ["uv", "run", "sphinx-build", "-b", "html"])
                    if label in ("head_fail", "base_fail"):
                        self.assertIn("exit code 7", proc.stderr)
                        self.assertIn("info line on stderr", proc.stderr)
                        self.assertIn("actual failure on stdout", proc.stderr)
                    elif label == "missing_uv":
                        self.assertIn("'uv' not found", proc.stderr)


if __name__ == "__main__":
    unittest.main()
