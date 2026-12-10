import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ADMIN = (ROOT / "docs" / "Syspilot Contracts" / "setup-admin.md").read_text(encoding="utf-8")
SPEC = (ROOT / "docs" / "syspilot" / "requirements" / "req_setup.rst").read_text(encoding="utf-8")


def row(name):
    return next(line for line in ADMIN.splitlines() if line.startswith(f"| {name} |"))


class LicenseInstallationTests(unittest.TestCase):
    def test_license_is_a_release_owned_file_under_syspilot(self):
        cells = [c.strip() for c in row("Syspilot license").strip("|").split("|")]
        self.assertEqual(cells[3], "`.syspilot/LICENSE`")
        self.assertEqual(cells[4], "release-owned")
        self.assertIn("no `LICENSE` at the target root is created, modified or overwritten", cells[5])

    def test_notice_is_conditional_on_the_verified_commit(self):
        cells = [c.strip() for c in row("Syspilot notice").strip("|").split("|")]
        self.assertEqual(cells[3], "`.syspilot/NOTICE`")
        self.assertEqual(cells[4], "release-owned")
        self.assertIn("only when the verified commit has a root `NOTICE`", cells[1])
        self.assertIn("without one no `.syspilot/NOTICE` is created and Setup does not fail", cells[5])

    def test_ignored_destinations_are_checked_before_any_write(self):
        step = next(line for line in ADMIN.splitlines() if line.startswith("8. Run `git check-ignore`"))
        self.assertIn("`.syspilot/LICENSE`", step)
        self.assertIn("`.syspilot/NOTICE`", step)
        self.assertIn("never overriding `.gitignore` silently and never force-adding", step)

    def test_persistence_is_verified_in_the_integrated_tree(self):
        step = next(line for line in ADMIN.splitlines() if line.startswith("5. Verify committed persistence"))
        self.assertIn("tree of `{integration branch}`", step)
        self.assertIn("not on disk", step)
        self.assertIn("git ls-tree", step)

    def test_the_specification_verifies_the_same_behaviour(self):
        self.assertIn("SYSP_VC_SETUP_INSTALLATION_7", SPEC)


if __name__ == "__main__":
    unittest.main()
