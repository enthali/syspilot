import runpy
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VERSION = runpy.run_path(str(ROOT / "scripts" / "check_release_version.py"))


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
        self.notes.write_text(
            "## v2.0.0 - New\nNew\n\n## v1.9.0 - Old\nOld\n",
            encoding="utf-8",
        )
        self.conf.write_text("release = '2.0.0'\n", encoding="utf-8")
        self.assertTrue(VERSION["check_release"]("v2.0.0", self.notes, self.conf))
        self.conf.write_text("release = '1.9.0'\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "differs"):
            VERSION["check_release"]("v2.0.0", self.notes, self.conf)
        with self.assertRaisesRegex(ValueError, "not the newest"):
            VERSION["check_release"]("v1.9.0", self.notes, self.conf)

    def test_malformed_or_duplicate_tag_fails(self):
        self.notes.write_text(
            "## v1.2.3\nA\n## v1.2.3 - Again\nB\n",
            encoding="utf-8",
        )
        for tag in ("1.2.3", "v01.2.3", "v1.2.3-rc.1"):
            with self.subTest(tag=tag), self.assertRaisesRegex(
                ValueError, "Invalid release tag"
            ):
                VERSION["extract_release_notes"](tag, self.notes)
        with self.assertRaisesRegex(ValueError, "found 2"):
            VERSION["extract_release_notes"]("v1.2.3", self.notes)


if __name__ == "__main__":
    unittest.main()
