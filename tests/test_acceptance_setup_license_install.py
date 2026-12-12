"""Acceptance tests for the Change setup-license-install.

They pin the agreement between the specification, the Admin Setup Contract and the user guides, and run the Git
commands that the Contract prescribes against a scratch repository. The Developer's unit tests in
test_setup_license_install.py are not repeated.
"""
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ADMIN = ROOT / "profiles" / "tool-dev" / "setup-admin.md"
SPEC = DOCS / "syspilot" / "requirements" / "req_setup.rst"
GUIDES = [DOCS / "getting-started.md", DOCS / "operations.md"]


def read(path):
    return Path(path).read_text(encoding="utf-8")


def flat(text):
    return re.sub(r"\s+", " ", text)


def inventory_rows():
    lines = read(ADMIN).splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("| Job |"))
    rows = []
    for line in lines[start:]:
        if not line.startswith("|"):
            break
        rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def requirement_block(rst, need_id):
    start = rst.index(f":id: {need_id}")
    end = rst.find("\n.. ", start)
    return flat(rst[start:end if end != -1 else None])


class InventoryAcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.rows = inventory_rows()
        self.by_name = {r[0]: r for r in self.rows}

    def test_the_new_rows_have_as_many_cells_as_the_inventory_header(self):
        width = len(self.rows[0])
        for name in ("Syspilot license", "Syspilot notice"):
            self.assertEqual(len(self.by_name[name]), width, name)

    def test_the_license_rows_sit_between_the_statistics_folder_and_the_instructions(self):
        names = [r[0] for r in self.rows]
        self.assertEqual(names.index("Syspilot license"), names.index("Statistics folder") + 1)
        self.assertEqual(names.index("Syspilot notice"), names.index("Syspilot license") + 1)
        self.assertEqual(names.index("Syspilot instructions"), names.index("Syspilot notice") + 1)

    def test_every_inventory_destination_stays_unique(self):
        destinations = [r[3] for r in self.rows[2:] if r[3].startswith("`")]
        self.assertEqual(len(destinations), len(set(destinations)))

    def test_no_destination_is_a_root_license_or_notice(self):
        for r in self.rows[2:]:
            self.assertNotIn(r[3], ("`LICENSE`", "`NOTICE`"), r[0])

    def test_both_rows_apply_the_retain_identical_block_on_differing_rule(self):
        for name in ("Syspilot license", "Syspilot notice"):
            cell = self.by_name[name][5]
            self.assertIn("an existing identical file is retained and a differing one blocks", cell, name)

    def test_the_destinations_are_exactly_the_two_files_under_syspilot(self):
        self.assertEqual(self.by_name["Syspilot license"][3], "`.syspilot/LICENSE`")
        self.assertEqual(self.by_name["Syspilot notice"][3], "`.syspilot/NOTICE`")

    def test_both_rows_source_the_root_file_of_the_verified_commit(self):
        self.assertEqual(self.by_name["Syspilot license"][2], "Root `LICENSE` of the verified commit")
        self.assertEqual(self.by_name["Syspilot notice"][2], "Root `NOTICE` of the verified commit")

    def test_only_the_notice_row_is_conditional(self):
        self.assertNotIn("only when", self.by_name["Syspilot license"][1])
        self.assertIn("only when", self.by_name["Syspilot notice"][1])


class ContractAgreementTests(unittest.TestCase):
    def setUp(self):
        self.admin = read(ADMIN)
        self.spec = read(SPEC)

    def test_persistence_check_compares_blobs_with_the_source(self):
        step = flat(next(l for l in self.admin.splitlines() if l.startswith("5. Verify committed persistence")))
        self.assertIn("each blob equals the source blob of the verified commit", step)
        self.assertIn("A missing or differing entry is a blocker", step)

    def test_persistence_check_follows_the_merge_into_the_integration_branch(self):
        phase6 = self.admin[self.admin.index("## Phase 6"):self.admin.index("## Phase 7")]
        self.assertLess(phase6.index("4. Stage only declared Setup outputs"), phase6.index("5. Verify committed persistence"))

    def test_ignore_check_runs_in_phase_1_before_any_write(self):
        phase1 = self.admin[self.admin.index("## Phase 1"):self.admin.index("## Phase 2")]
        self.assertIn("`.syspilot/LICENSE`", phase1)
        self.assertIn("Do not modify the target project in this phase", phase1)

    def test_the_stats_folder_exception_survives(self):
        step = next(l for l in self.admin.splitlines() if l.startswith("8. Run `git check-ignore`"))
        self.assertIn("`.syspilot/stats/` is meant to be ignored", step)

    def test_the_notice_conditionality_is_stated_in_every_place_that_names_the_notice(self):
        step = next(l for l in self.admin.splitlines() if l.startswith("8. Run `git check-ignore`"))
        persist = next(l for l in self.admin.splitlines() if l.startswith("5. Verify committed persistence"))
        for text in (step, persist):
            self.assertRegex(text, r"(only when|when) the (pinned|verified) commit (contains|has) a root `NOTICE`")
        spec = requirement_block(self.spec, "SYSP_REQ_SETUP_INSTALLATION")
        self.assertIn("when present in that commit", spec)

    def test_the_specification_and_the_contract_agree_on_the_two_destinations(self):
        for text in (flat(self.spec), flat(self.admin)):
            self.assertIn(".syspilot/LICENSE", text)
            self.assertIn(".syspilot/NOTICE", text)
        vc = requirement_block(self.spec, "SYSP_VC_SETUP_INSTALLATION_7")
        self.assertIn(":verifies: SYSP_REQ_SETUP_INSTALLATION", vc)
        self.assertIn(":status: approved", vc)

    def test_the_specification_never_allows_overriding_the_ignore_rules(self):
        text = requirement_block(self.spec, "SYSP_REQ_SETUP_INSTALLATION")
        self.assertIn("never silently overriding ``.gitignore`` or force-adding ignored files", text)


class GuideAgreementTests(unittest.TestCase):
    def test_the_guides_keep_the_root_files_out_of_scope(self):
        text = flat(read(DOCS / "operations.md"))
        self.assertIn("`.syspilot/LICENSE`", text)
        self.assertIn("`.syspilot/NOTICE`", text)
        self.assertIn("separate from the project's own root `LICENSE` and `NOTICE`, which Setup neither creates nor changes", text)
        text = flat(read(DOCS / "getting-started.md"))
        self.assertIn("leaves your project's root `LICENSE` and `NOTICE` untouched", text)

    def test_the_operations_guide_matches_the_contract_on_collision_ignore_and_tree_check(self):
        text = flat(read(DOCS / "operations.md"))
        self.assertIn("retains identical files and stops if an applicable destination already contains different content", text.lower())
        self.assertIn("until the User approves an additive change to the ignore rules", text)
        self.assertIn("never force-adds the file", text)
        self.assertIn("committed tree", text)

    def test_the_guides_state_the_notice_as_conditional(self):
        self.assertIn("only if the selected release includes one", flat(read(DOCS / "getting-started.md")))
        self.assertIn("otherwise it creates no notice", flat(read(DOCS / "operations.md")))

    def test_the_getting_started_cross_link_resolves(self):
        text = read(DOCS / "getting-started.md")
        self.assertIn("(operations.md)", flat(text))
        self.assertTrue((DOCS / "operations.md").is_file())

    def test_the_guides_stay_linked_to_the_installation_requirement(self):
        index = read(DOCS / "syspilot" / "documentation" / "index.rst")
        for need in ("SYSP_DOC_GETTING_STARTED", "SYSP_DOC_OPERATIONS"):
            block = index[index.index(f":id: {need}"):]
            block = block[:block.find("\n.. ", 1)] if "\n.. " in block[1:] else block
            self.assertIn("SYSP_REQ_SETUP_INSTALLATION", block, need)


class PrescribedGitCommandTests(unittest.TestCase):
    """The commands named by Phase 1 step 8 and Phase 6 step 5, run in a scratch repository."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.git("init", "-q", "-b", "development")
        self.git("config", "user.email", "t@example.invalid")
        self.git("config", "user.name", "t")
        self.git("config", "core.autocrlf", "false")
        self.source = read(ROOT / "LICENSE")

    def committed_license(self):
        # The verified commit is the source, so its blob, not the working copy, is the reference.
        return subprocess.run(["git", "show", "HEAD:LICENSE"], cwd=ROOT, capture_output=True, check=True).stdout

    def git(self, *args, check=True):
        return subprocess.run(["git", *args], cwd=self.tmp, capture_output=True, text=True, check=check)

    def install(self):
        (self.tmp / ".syspilot").mkdir(exist_ok=True)
        (self.tmp / ".syspilot" / "LICENSE").write_bytes(self.committed_license())

    def test_the_source_license_exists_in_this_repository(self):
        self.assertTrue((ROOT / "LICENSE").is_file())
        self.assertIn("MIT License", self.source)

    def test_an_ignored_syspilot_folder_is_detected_before_any_write(self):
        (self.tmp / ".gitignore").write_text(".syspilot/\n", encoding="utf-8")
        for name in ("LICENSE", "NOTICE"):
            self.assertEqual(self.git("check-ignore", f".syspilot/{name}", check=False).returncode, 0, name)

    def test_a_stats_only_ignore_rule_does_not_block_the_destinations(self):
        (self.tmp / ".gitignore").write_text(".syspilot/stats/\n", encoding="utf-8")
        for name in ("LICENSE", "NOTICE"):
            self.assertEqual(self.git("check-ignore", f".syspilot/{name}", check=False).returncode, 1, name)

    def test_disk_readback_passes_but_the_committed_tree_lacks_an_ignored_license(self):
        (self.tmp / ".gitignore").write_text(".syspilot/\n", encoding="utf-8")
        self.install()
        self.assertEqual((self.tmp / ".syspilot" / "LICENSE").read_bytes(), self.committed_license())
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "setup")
        self.assertEqual(self.git("ls-tree", "-r", "HEAD", "--", ".syspilot/LICENSE").stdout.strip(), "")

    def test_the_committed_blob_equals_the_source_blob_when_not_ignored(self):
        (self.tmp / ".gitignore").write_text(".syspilot/stats/\n", encoding="utf-8")
        self.install()
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "setup")
        entry = self.git("ls-tree", "-r", "HEAD", "--", ".syspilot/LICENSE").stdout.split()
        source_blob = subprocess.run(["git", "rev-parse", "HEAD:LICENSE"], cwd=ROOT,
                                     capture_output=True, text=True, check=True).stdout.strip()
        self.assertEqual(entry[2], source_blob)

    def test_the_target_root_license_is_untouched_by_the_installation(self):
        (self.tmp / "LICENSE").write_text("project license\n", encoding="utf-8")
        self.install()
        self.assertEqual(read(self.tmp / "LICENSE"), "project license\n")
        self.assertFalse((self.tmp / "NOTICE").exists())
        self.assertFalse((self.tmp / ".syspilot" / "NOTICE").exists())


if __name__ == "__main__":
    unittest.main()
