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
    def assert_change_template_shape(self, path):
        value = text(path)
        self.assertIn("## Canonical Change Contract Template", value)
        template = value.split("## Canonical Change Contract Template", 1)[1]
        for heading in (
            "## Handover log",
            "## Intent And Outcome",
            "## Artifacts, Ownership And Process Gates",
            "## Implementation And Unit Verification",
            "## Acceptance Testing",
            "## Quality Review",
            "## Closure",
        ):
            self.assertIn(heading, template)
        rows = [
            line for line in template.splitlines()
            if line.startswith("| Implementation and unit verification")
            or line.startswith("| Acceptance test design and results")
        ]
        self.assertEqual(len(rows), 2)
        self.assertTrue(all(line.split("|")[3].strip() in {"Developer", "Tester"} for line in rows))
        self.assertRegex(value, r"\{integration branch\}|development")

    def test_canonical_and_profile_change_templates_keep_owner_and_verification_shape(self):
        for path in (
            ROOT / "docs" / "Syspilot Contracts" / "change.md",
            ROOT / "profiles" / "tool-dev" / "contracts" / "change.md",
            ROOT / "profiles" / "generic" / "contracts" / "change.md",
        ):
            with self.subTest(path=path):
                self.assert_change_template_shape(path)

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
