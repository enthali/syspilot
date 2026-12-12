"""Acceptance of the Change process-change-and-release-notes.

SYSP_REQ_PROCESS_MAINTENANCE (SYSP_VC_PROCESS_MAINTENANCE_1): the optional example is named Process Change, lives at
profiles/tool-dev/contracts/process-change.md and names the instance pattern docs/changes/process-change-{name}.md.
SYSP_REQ_RELEASE_INVENTORY (SYSP_VC_RELEASE_INVENTORY_3): the inventory classifies every Change, archives all of them,
and only user-facing Changes belong in the release notes. The classification is protected after P by the release record
check, which is run through its command line on temporary git repositories.
tests/test_acceptance_setup_examples.py holds the Developer's wording assertions; this file does not repeat them.
"""
import re
import tempfile
import unittest
from pathlib import Path

from tests.test_acceptance_release_record import Repo, RELEASE_PROCESS, ROOT, template_record, with_p

DOCS = ROOT / "docs"
EXAMPLES = ROOT / "profiles" / "tool-dev" / "contracts"
SYSPILOT_CONTRACTS = DOCS / "Syspilot Contracts"
REQUIREMENTS = DOCS / "syspilot" / "requirements"
INVENTORY_ROWS = (
    "| change-a | abc1234 | yes | complete | user-facing |\n"
    "| process-change-b | def5678 | yes | no row | internal: renames a Contract process |\n"
)


def read(path):
    return Path(path).read_text(encoding="utf-8").replace("\r\n", "\n")


def inventory_table(text):
    section = text.split("## Change Inventory", 1)[1].split("\n## ", 1)[0]
    return [line for line in section.splitlines() if line.startswith("|")]


class ProcessChangeNamingTests(unittest.TestCase):
    def test_the_example_lives_at_the_new_path_and_the_old_path_is_gone(self):
        self.assertTrue((EXAMPLES / "process-change.md").is_file())
        self.assertFalse((EXAMPLES / "process-maintenance.md").exists())

    def test_the_example_names_its_title_and_the_instance_pattern(self):
        text = read(EXAMPLES / "process-change.md")
        self.assertTrue(text.startswith("# Process Change Example"))
        self.assertIn("# Process Change Contract: {NAME}", text)
        self.assertIn("docs/changes/process-change-{name}.md", text)

    def test_the_example_registry_links_the_new_file_only(self):
        registry = read(EXAMPLES / "index.md")
        entries = registry.split("```{toctree}", 1)[1].split("```", 1)[0].split("\n\n", 1)[1].split()
        self.assertIn("process-change", entries)
        self.assertNotIn("process-maintenance", registry)
        for entry in entries:
            self.assertTrue((EXAMPLES / f"{entry}.md").is_file(), entry)

    def test_the_requirement_is_realized_by_an_existing_file_and_names_the_instance_pattern(self):
        text = read(REQUIREMENTS / "req_process_maintenance.rst")
        realized = re.search(r":realized_by: (.+)", text).group(1).strip()
        self.assertEqual(realized, "profiles/tool-dev/contracts/process-change.md")
        self.assertTrue((ROOT / realized).is_file())
        flat = " ".join(text.split())
        self.assertIn("``docs/changes/process-change-{name}.md``", flat)

    def test_the_examples_requirement_inventory_lists_the_new_file(self):
        text = read(DOCS / "syspilot" / "profiles" / "tool-dev" / "index.rst")
        self.assertIn("process-change.md", text)
        self.assertNotIn("process-maintenance.md", text)

    def test_the_setup_selection_table_offers_the_new_file(self):
        text = read(ROOT / "profiles" / "tool-dev" / "setup-admin.md")
        self.assertIn("process-change.md", text)
        self.assertNotIn("process-maintenance", text)

    def test_the_admin_cards_name_process_change_as_a_domain(self):
        for path in (DOCS / "Syspilot Actors" / "Admin.md", EXAMPLES.parent / "actors" / "Admin.md"):
            domain = next(line for line in read(path).splitlines() if line.startswith("**Domain:**"))
            self.assertIn("process change", domain, path)
            self.assertNotIn("maintenance", domain, path)

    def test_no_active_document_or_specification_keeps_the_old_process_name(self):
        offenders = []
        for path in DOCS.rglob("*"):
            relative = path.relative_to(DOCS).parts
            if not path.is_file() or path.suffix not in {".md", ".rst"} or relative[0] in {"changes", "_build"}:
                continue
            if re.search(r"Process Maintenance|process-maintenance", read(path)):
                offenders.append(str(path.relative_to(ROOT)))
        self.assertEqual(offenders, [])


class ReleaseNotesClassificationTests(unittest.TestCase):
    def test_both_release_templates_classify_every_inventory_row_with_the_same_choices(self):
        for path in (SYSPILOT_CONTRACTS / "release.md", EXAMPLES / "release.md"):
            table = inventory_table(read(path))
            self.assertEqual(table[0].split("|")[-2].strip(), "Release notes", path.name)
            self.assertEqual(table[2].split("|")[-2].strip(), "user-facing / internal: {reason}", path.name)
            self.assertEqual(len({line.count("|") for line in table}), 1, path.name)

    def test_the_gate_rows_of_both_templates_scope_the_notes_to_user_facing_changes(self):
        for path in (SYSPILOT_CONTRACTS / "release.md", EXAMPLES / "release.md"):
            text = read(path)
            rows = {line.split("|")[1].strip(): line for line in text.splitlines() if line.startswith("| Release notes |") or line.startswith("| Change inventory |")}
            self.assertIn("release-notes classification is recorded", rows["Change inventory"], path.name)
            self.assertIn("every included user-facing Change and no Process Change or purely internal Change", rows["Release notes"], path.name)

    def test_the_specification_binds_both_templates_and_the_quality_check_to_the_rule(self):
        text = " ".join(read(REQUIREMENTS / "req_release_contract.rst").split())
        self.assertIn("SYSP_VC_RELEASE_INVENTORY_3", text)
        self.assertIn("Quality's independent release verification shall check release-notes coverage only for user-facing entries", text)
        self.assertIn("All included Changes stay in ``Change Inventory`` and are archived", text)

    def test_the_guides_state_that_the_archive_keeps_every_change_while_the_notes_do_not(self):
        operations = " ".join(read(DOCS / "operations.md").split())
        branching = " ".join(read(DOCS / "branching.md").split())
        self.assertIn("The Project Manager lists and classifies every included Change, and Admin archives them all, including Process Change Contracts and purely internal Changes", operations)
        self.assertIn("release notes cover only included user-facing Changes", operations)
        self.assertIn("The archive retains every included Change; the release notes cover only user-facing Changes.", branching)


class ClassificationIsProtectedAfterPreflightTests(unittest.TestCase):
    """The classification lives in the inventory, which the release record check freezes at P."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Repo(temp.name)
        table = inventory_table(RELEASE_PROCESS.read_text(encoding="utf-8").replace("\r\n", "\n"))
        self.placeholder = table[2]
        record = template_record()
        self.assertIn(self.placeholder, record)
        self.base = record.replace(self.placeholder + "\n", INVENTORY_ROWS, 1)
        self.p = self.repo.preflighted(self.base)

    def test_a_filled_classification_is_accepted_when_nothing_else_changed(self):
        self.repo.release(with_p(self.base, self.p))
        result = self.repo.run()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_reclassifying_a_change_after_p_is_rejected(self):
        changed = self.base.replace("| internal: renames a Contract process |", "| user-facing |", 1)
        self.repo.release(with_p(changed, self.p))
        result = self.repo.run()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_dropping_an_internal_change_from_the_inventory_after_p_is_rejected(self):
        changed = self.base.replace(INVENTORY_ROWS.splitlines()[1] + "\n", "", 1)
        self.repo.release(with_p(changed, self.p))
        result = self.repo.run()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
