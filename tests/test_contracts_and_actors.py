import re
import tomllib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ROLES = {
    "Admin",
    "Architect",
    "Developer",
    "Project Manager",
    "Quality",
    "Research",
    "Technical Writer",
    "Tester",
}
DOMAIN_TESTS = {
    "test_contract_statistics.py",
    "test_contracts_and_actors.py",
    "test_flight_profiles.py",
    "test_impact_query.py",
    "test_ontology_and_needs_graph.py",
    "test_quality_analyzers.py",
    "test_release_scripts.py",
}


def text(path):
    return path.read_text(encoding="utf-8")


class RoleCardStructureTests(unittest.TestCase):
    def test_role_cards_are_complete_and_project_neutral(self):
        for base in (
            ROOT / "docs" / "Syspilot Actors",
            ROOT / "profiles" / "tool-dev" / "actors",
            ROOT / "profiles" / "generic" / "actors",
        ):
            self.assertEqual({item.stem for item in base.glob("*.md")}, ROLES | {"index"})
            for role in ROLES:
                value = text(base / f"{role}.md")
                self.assertRegex(value, r"(?m)^# .+$")
                self.assertRegex(value, r"(?m)^\*\*Domain:\*\* .+$")
                self.assertRegex(value, r"(?m)^## Responsibilities$")
                self.assertNotRegex(value, r"docs/Syspilot|docs/Example|SYSP_REQ_|```\\{")

    def test_changed_role_cards_and_guidelines_are_byte_identical_to_canonical(self):
        canonical_roles = ROOT / "docs" / "Syspilot Actors"
        canonical_guidelines = ROOT / "docs" / "coding-guidelines.md"
        for profile in ("tool-dev", "generic"):
            for role in ("Developer", "Tester"):
                with self.subTest(profile=profile, role=role):
                    self.assertEqual(
                        (ROOT / "profiles" / profile / "actors" / f"{role}.md").read_bytes(),
                        (canonical_roles / f"{role}.md").read_bytes(),
                    )
            self.assertEqual(
                (ROOT / "profiles" / profile / "scaffold" / "coding-guidelines.md").read_bytes(),
                canonical_guidelines.read_bytes(),
                profile,
            )

    def test_developer_tester_guideline_duty_is_path_free(self):
        for role in ("Developer", "Tester"):
            for base in (
                ROOT / "docs" / "Syspilot Actors",
                ROOT / "profiles" / "tool-dev" / "actors",
                ROOT / "profiles" / "generic" / "actors",
            ):
                value = text(base / f"{role}.md")
                line = next(line for line in value.splitlines() if "coding guidelines" in line.lower())
                self.assertNotRegex(line, r"`|docs/|\\.md")


class ContractStructureTests(unittest.TestCase):
    @staticmethod
    def goals(value):
        section = value.split("## Goals", 1)[1].split("\n## ", 1)[0]
        return {
            cells[0]: cells
            for line in section.splitlines()
            if line.startswith("| ")
            for cells in [[cell.strip() for cell in line.strip("|").split("|")]]
            if len(cells) == 5 and cells[0] not in {"Goal"}
            and not set(cells[0]) <= {"-"}
        }

    def assert_change_template_shape(self, path, expected_count):
        value = text(path)
        self.assertIn("## Definitions", value)
        self.assertIn("## Template (Part 2)", value)
        self.assertIn("**Definitions:**", value)
        self.assertIn("**Contract owner:** Project Manager", value)
        for heading in (
            "## Handover log",
            "## Intent",
            "## Goals",
            "## Records",
        ):
            self.assertIn(heading, value)
        self.assertLess(value.index("## Intent"), value.index("## Goals"))
        goals = self.goals(value)
        self.assertEqual(len(goals), expected_count)
        self.assertEqual(goals["**Intent & Release**"][1:4], [
            "Project Manager", goals["**Intent & Release**"][2], "User",
        ])
        self.assertEqual(goals["**Implementation**"][1], "Developer")
        self.assertEqual(goals["**Implementation**"][3], "Quality")
        self.assertEqual(goals["**Acceptance Testing**"][1], "Tester")
        self.assertEqual(goals["**User Validation**"][1:4:2], ["Quality", "User"])
        self.assertTrue(all(row[4] in {"open", "open / n/a (reason)"} for row in goals.values()))
        for record in (
            "### Architecture Decision Records (ADR)",
            "### Design Decision Records (DDR)",
            "### Infrastructure & Tooling",
            "### Verification",
            "### Findings & Final Approval",
        ):
            self.assertIn(record, value)
        tooling = value.split("\n### Infrastructure & Tooling\n", 1)[1]
        self.assertIn(
            "| Surface | Change or assessment | Rationale | Commit |",
            tooling.split("\n### ", 1)[0],
        )
        self.assertNotIn("## Process Definition", value)
        self.assertNotIn("## Contract Rules", value)

    def test_canonical_and_profile_change_templates_keep_goals_and_records_shape(self):
        cases = (
            (ROOT / "docs" / "Syspilot Contracts" / "change.md", 9),
            (ROOT / "profiles" / "tool-dev" / "contracts" / "change.md", 8),
            (ROOT / "profiles" / "generic" / "contracts" / "change.md", 8),
        )
        for path, expected_count in cases:
            with self.subTest(path=path):
                self.assert_change_template_shape(path, expected_count)
        canonical = self.goals(text(ROOT / "docs" / "Syspilot Contracts" / "change.md"))
        self.assertIn("**Example Sync**", canonical)
        for profile in ("tool-dev", "generic"):
            value = text(ROOT / "profiles" / profile / "contracts" / "change.md")
            self.assertNotIn("**Example Sync**", self.goals(value))
            if profile == "generic":
                self.assertNotIn("### Impact", value)
            else:
                self.assertIn("### Impact", value)

    def test_setup_contracts_are_single_run_and_not_installed_as_contracts(self):
        bootstrap = text(ROOT / "bootstrap" / "setup.md")
        for path in (
            ROOT / "profiles" / "tool-dev" / "setup-admin.md",
            ROOT / "profiles" / "generic" / "setup-admin.md",
        ):
            self.assertNotIn("**Process:**", text(path))
            self.assertNotIn("## Canonical", text(path))
        self.assertRegex(bootstrap, r"\\*\\*Pinned Core revision:\\*\\*")
        self.assertRegex(bootstrap, r"\\*\\*Profile source:\\*\\*")
        registry = text(ROOT / "docs" / "Syspilot Contracts" / "index.md")
        self.assertNotRegex(registry, r"(?m)^setup(?:-admin)?$")

    def test_shared_contract_method_and_handling_preserve_goal_invariants(self):
        canonical = ROOT / "docs" / "Syspilot Contracts" / "contract-documents.md"
        method = text(canonical)
        for profile in ("tool-dev", "generic"):
            copied = ROOT / "profiles" / profile / "contracts" / "contract-documents.md"
            self.assertEqual(copied.read_bytes(), canonical.read_bytes())
        self.assertIn("## Definitions", method)
        self.assertIn("## Intent", method)
        self.assertIn("## Goals", method)
        self.assertIn("## Records", method)
        self.assertLess(method.index("\n## Intent\n"), method.index("\n## Goals\n"))
        self.assertIn("Goal | Owner | Oracle | Checked by | Status", method)
        for state in ("open", "done @ <sha>", "checked @ <sha>", "reopened", "n/a"):
            self.assertIn(state, method)
        self.assertIn("every non-`n/a` Goal with an assigned checker", method)
        self.assertIn("administrative closure Goal (`Checked by: —`)", method)

        instruction = text(
            ROOT / ".github" / "instructions"
            / "syspilot.contract-handling.instructions.md"
        )
        for invariant in (
            'applyTo: "**"',
            "HANDOFF (SEND)",
            "ACK (RESPOND)",
            "CONSULT (SEND)",
            "CONSULTRESPOND (RESPOND)",
            "Current responsibility",
            "Definitions",
            "reopened",
        ):
            self.assertIn(invariant, instruction)

    def test_role_cards_assign_model_considerations_to_admin_only(self):
        for base in (
            ROOT / "docs" / "Syspilot Actors",
            ROOT / "profiles" / "tool-dev" / "actors",
            ROOT / "profiles" / "generic" / "actors",
        ):
            admin = text(base / "Admin.md")
            writer = text(base / "Technical Writer.md")
            self.assertIn("`Decision` and `Agent files` Goals", admin)
            self.assertIn("after the User checks the Decision", admin)
            self.assertNotIn("Model Considerations", writer)

    def test_role_cards_keep_release_and_validation_ownership_aligned(self):
        for role_dir in (
            ROOT / "docs" / "Syspilot Actors",
            ROOT / "profiles" / "tool-dev" / "actors",
            ROOT / "profiles" / "generic" / "actors",
        ):
            with self.subTest(role_dir=role_dir):
                admin = text(role_dir / "Admin.md")
                manager = text(role_dir / "Project Manager.md")

                self.assertIn("after the User checks `Release start`", admin)
                self.assertIn("Owns `Change inventory` preparation, `Version`", admin)
                self.assertIn("scope, open-Change inclusion authority, and closure", admin)
                self.assertNotIn(
                    "inventory, version and closure to the Project Manager", admin
                )

                self.assertIn("after the User checks `Release start`", manager)
                self.assertIn("In Process Change", manager)
                self.assertIn("In a Change, Quality owns `User Validation`", manager)
                self.assertIn(
                    "Admin prepares `Change inventory` and owns `Version`", manager
                )
                self.assertNotIn("change inventory, version, and closure", manager)

    def test_release_templates_keep_authorization_and_required_evidence(self):
        expected_goals = {
            "**Release start**": ("Project Manager", "User"),
            "**Change inventory**": ("Admin", "Quality"),
            "**Version**": ("Admin", "Quality"),
            "**Archive**": ("Admin", "Quality"),
            "**Infrastructure**": ("Admin", "Quality"),
            "**Preflight**": ("Admin", "Quality"),
            "**Release notes**": ("Technical Writer", "User"),
            "**Documentation**": ("Technical Writer", "Quality"),
            "**Release verification**": ("Quality", "Admin"),
            "**Publication**": ("Admin@<crew>", "Project Manager"),
            "**Closure**": ("Project Manager", "—"),
        }
        paths = [
            ROOT / "docs" / "Syspilot Contracts" / "release.md",
            ROOT / "profiles" / "tool-dev" / "contracts" / "release.md",
            ROOT / "profiles" / "generic" / "contracts" / "release.md",
        ]
        for path in paths:
            with self.subTest(path=path):
                value = text(path)
                goals = self.goals(value)
                self.assertEqual(
                    {(name, row[1], row[3]) for name, row in goals.items()},
                    {(name, owner, checked_by)
                     for name, (owner, checked_by) in expected_goals.items()},
                )
                self.assertLess(value.index("\n## Intent\n"), value.index("\n## Goals\n"))
                self.assertIn("**Definitions:**", value)
                for subsection in (
                    "### Version",
                    "### Change Inventory",
                    "### Preflight",
                    "### Release Verification",
                    "### Findings & Final Approval",
                    "### Publication",
                    "### Closure",
                ):
                    self.assertIn(subsection, value.split("## Records", 1)[1])
                version = value.split("### Version", 1)[1].split("\n### ", 1)[0]
                preflight = value.split("### Preflight", 1)[1].split("\n### ", 1)[0]
                publication = value.split("\n### Publication\n", 1)[1].split(
                    "\n### ", 1
                )[0]
                self.assertNotIn("Preflighted commit P", version)
                self.assertIn("Preflighted commit P", preflight)
                self.assertIn("after P exists and before R", preflight)
                self.assertIn("Admin full-diff review", publication)
                self.assertIn("Quality full-diff review", publication)
                self.assertNotIn("checker", publication.lower())

    def test_process_change_templates_keep_four_goal_structure(self):
        for profile in ("tool-dev", "generic"):
            with self.subTest(profile=profile):
                value = text(
                    ROOT / "profiles" / profile / "contracts" / "process-change.md"
                )
                goals = self.goals(value)
                self.assertEqual(
                    {(name, row[1], row[3]) for name, row in goals.items()},
                    {
                        ("**Intent & Release**", "Project Manager", "User"),
                        ("**Changed process documents**", "Admin", "Quality"),
                        ("**User Validation**", "Project Manager", "User"),
                        ("**Integration & Closure**", "Project Manager", "—"),
                    },
                )
                self.assertLess(value.index("\n## Intent\n"), value.index("\n## Goals\n"))
                for section in (
                    "### Integration",
                    "### Changed Process Documents",
                    "### Quality Review",
                    "### Supporting Checks",
                    "### Findings & Final Approval",
                ):
                    self.assertIn(section, value.split("## Records", 1)[1])
                self.assertIn(
                    "| Round | Severity | Goal / artifact | Owner | "
                    "Finding or final approval | Commit |",
                    value,
                )


class CodingGuidelineStructureTests(unittest.TestCase):
    def test_guideline_copies_keep_numbered_structure_and_canonical_genericity(self):
        canonical = text(ROOT / "docs" / "coding-guidelines.md")
        self.assertEqual(re.findall(r"(?m)^(\d+)\. \*\*", canonical), ["1", "2", "3"])
        self.assertRegex(
            next(line for line in canonical.splitlines() if line.strip()),
            r"^# Coding Guidelines$",
        )
        self.assertRegex(
            next(line for line in canonical.splitlines() if line.startswith("**Owner:")),
            r"^\*\*Owner: Quality\.\*\*",
        )
        self.assertNotRegex(canonical, r"SYSP_|needs_from_toml|\.github/|profiles/")
        for profile in ("tool-dev", "generic"):
            copied = ROOT / "profiles" / profile / "scaffold" / "coding-guidelines.md"
            self.assertEqual(
                re.findall(r"(?m)^(\d+)\. \*\*", copied.read_text(encoding="utf-8")),
                ["1", "2", "3"],
            )

    def test_profile_instruction_copies_are_identical(self):
        source = (ROOT / ".github" / "instructions" / "syspilot.contract-handling.instructions.md").read_bytes()
        for profile in ("tool-dev", "generic"):
            installed = (
                ROOT / "profiles" / profile / "instructions"
                / "syspilot.contract-handling.instructions.md"
            )
            self.assertEqual(installed.read_bytes(), source)


class SuiteBoundaryTests(unittest.TestCase):
    def test_tests_directory_contains_only_the_seven_durable_domains(self):
        self.assertEqual(
            {path.name for path in (ROOT / "tests").glob("*.py")},
            DOMAIN_TESTS,
        )


if __name__ == "__main__":
    unittest.main()
