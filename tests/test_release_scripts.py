import runpy
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VERSION = runpy.run_path(str(ROOT / "scripts" / "check_release_version.py"))
RECORD = runpy.run_path(str(ROOT / "scripts" / "check_release_record.py"))


class ReleaseVersionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.notes = self.root / "releasenotes.md"
        self.conf = self.root / "conf.py"

    def test_extracts_one_bounded_newest_heading(self):
        self.notes.write_text(
            "# Notes\n\n## v2.0.0 - New\nNew body\n\n### Detail\nMore\n\n## v1.9.0 - Old\nOld\n",
            encoding="utf-8",
        )
        self.assertEqual(
            VERSION["extract_release_notes"]("v2.0.0", self.notes),
            "## v2.0.0 - New\nNew body\n\n### Detail\nMore\n",
        )
        self.assertEqual(VERSION["newest_release"](self.notes), "v2.0.0")

    def test_check_release_rejects_stale_or_mismatched_documentation(self):
        self.notes.write_text("## v2.0.0 - New\nNew\n\n## v1.9.0 - Old\nOld\n", encoding="utf-8")
        self.conf.write_text("release = '2.0.0'\n", encoding="utf-8")
        self.assertTrue(VERSION["check_release"]("v2.0.0", self.notes, self.conf))
        self.conf.write_text("release = '1.9.0'\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "differs"):
            VERSION["check_release"]("v2.0.0", self.notes, self.conf)
        with self.assertRaisesRegex(ValueError, "not the newest"):
            VERSION["check_release"]("v1.9.0", self.notes, self.conf)

    def test_malformed_or_duplicate_tag_fails(self):
        self.notes.write_text("## v1.2.3\nA\n## v1.2.3 - Again\nB\n", encoding="utf-8")
        for tag in ("1.2.3", "v01.2.3", "v1.2.3-rc.1"):
            with self.subTest(tag=tag), self.assertRaisesRegex(ValueError, "Invalid release tag"):
                VERSION["extract_release_notes"](tag, self.notes)
        with self.assertRaisesRegex(ValueError, "found 2"):
            VERSION["extract_release_notes"]("v1.2.3", self.notes)


class ReleaseRecordContentTests(unittest.TestCase):
    def record(self, mode="user-guided"):
        return f"""# Release

- **Operation Mode**: {mode}

## Objective And Scope

Objective

## Artifacts, Ownership And Process Gates

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Objective and scope | yes | Project Manager | done | approved |
| Release start | yes | User | authorized | approved |
| Version | yes | Project Manager | checked | complete |

## Version

**Version:** 1.2.3 - reason

## Change Inventory

| Change | Integrated | Closed |
|---|---|---|
| one | abc | yes |

## Preflight

1. `check`

## Release Verification

**Version and tag:** 1.2.3 / v1.2.3
"""

    def test_protected_content_detects_operation_mode_and_artifact_changes(self):
        before = RECORD["protected_content"](self.record(), "P")
        after = RECORD["protected_content"](self.record("autonomous"), "R")
        self.assertNotEqual(before["Operation Mode"], after["Operation Mode"])
        changed = self.record().replace(
            "| Release start | yes | User |",
            "| Release start | yes | Admin |",
        )
        after = RECORD["protected_content"](changed, "R")
        self.assertNotEqual(
            before["artifact row Release start"],
            after["artifact row Release start"],
        )

    def test_record_version_is_read_from_the_version_section(self):
        self.assertEqual(RECORD["record_version"](self.record()), "1.2.3")

    def test_protected_structure_names_missing_tables_and_headings(self):
        with self.assertRaisesRegex(RECORD["Failure"], "Operation Mode"):
            RECORD["protected_content"](self.record().replace("- **Operation Mode**", "- **Mode**"), "R")
        with self.assertRaisesRegex(RECORD["Failure"], "Change Inventory"):
            RECORD["protected_content"](
                self.record().replace("## Change Inventory", "## Inventory"),
                "R",
            )


if __name__ == "__main__":
    unittest.main()
