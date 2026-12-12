"""Acceptance tests of the contract-statistics skill, black box through its command line with real Git worktrees.

Traces: SYSP_REQ_CONTRACT_STATISTICS_SKILL, SYSP_REQ_CONTRACT_STATISTICS_RECORD,
SYSP_VC_CONTRACT_STATISTICS_SKILL_4, SYSP_VC_CONTRACT_STATISTICS_SKILL_5,
SYSP_VC_CONTRACT_STATISTICS_RECORD_1. The tests do not read a real Copilot session store: the store is a fixture, and
the Jarvis worktree layout is imitated with temporary directories.
"""
import re
import sqlite3
import unittest
from pathlib import Path

from tests.test_acceptance_contract_statistics import CliCase
from tests.test_contract_statistics import GATE_APPROVED, git, commit, make_store

ROOT = Path(__file__).resolve().parents[1]
REQ = ROOT / "docs" / "syspilot" / "requirements" / "req_contract_statistics.rst"
GUIDE = ROOT / "docs" / "contract-statistics.md"
SKILL_MD = ROOT / ".github" / "skills" / "syspilot.contract-statistics" / "SKILL.md"
START = "2026-01-02T09:59:00Z"


def flat(path):
    return re.sub(r"\s+", " ", Path(path).read_text(encoding="utf-8"))


class WorktreeCase(CliCase):
    def setUp(self):
        super().setUp()
        commit(self.repo, "a.md", "x", "2026-01-01T00:00:00Z")
        make_store(self.store, self.repo, n_calls=2)
        self.base = self.repo.parent

    def add_session(self, sid, cwd, actor, calls=1, at="2026-01-02T10:00:30Z"):
        con = sqlite3.connect(self.store)
        con.execute("INSERT INTO sessions VALUES(?, ?, ?)", (sid, str(cwd), f'You are the Actor "{actor}"'))
        for i in range(calls):
            con.execute("INSERT INTO assistant_usage_events VALUES(?, ?, 1000, 1000000000, 1, 1, 1, 1, 1, 1, 'user', NULL, 'm', 'high')",
                        (sid, at))
        con.execute("INSERT INTO turns VALUES(?, ?)", (sid, at))
        con.execute("INSERT INTO session_files VALUES(?, ?)", (sid, at))
        con.commit()
        con.close()

    def worktree(self, path, branch):
        git(self.repo, "worktree", "add", "-q", str(path), "-b", branch)
        return path

    def text(self, *extra):
        result = self.run_cli("demo", "--start", START, *extra)
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        return self.record().read_text(encoding="utf-8")

    def rows(self, text, actor):
        return re.findall(rf"(?m)^\| {re.escape(actor)} \|.*$", text)


class ActiveWorktreeTests(WorktreeCase):
    """SYSP_VC_CONTRACT_STATISTICS_SKILL_4: active Git worktrees, anywhere on disk."""

    def test_active_worktree_outside_the_jarvis_folder_is_counted_with_its_own_row(self):
        wt = self.worktree(self.base / "somewhere-else", "wt1")
        self.add_session("w1", wt, "Tester@wt1", calls=3)
        text = self.text()
        self.assertIn("| Tester@wt1 | 3 |", text)
        self.assertIn("| **Total** | 5 |", text)

    def test_forward_slash_and_upper_case_cwd_still_match(self):
        wt = self.worktree(self.base / "somewhere-else", "wt1")
        self.add_session("w1", str(wt).replace("\\", "/").upper(), "Tester@wt1")
        self.assertEqual(len(self.rows(self.text(), "Tester@wt1")), 2)

    def test_worktree_actor_and_same_role_in_the_main_checkout_stay_separate_rows(self):
        wt = self.worktree(self.base / "somewhere-else", "wt1")
        self.add_session("w1", wt, "Developer@wt1", calls=4)
        text = self.text()
        self.assertIn("| Developer | 2 |", text)
        self.assertIn("| Developer@wt1 | 4 |", text)
        self.assertEqual(len(self.rows(text, "Developer@wt1")), 2, "usage and activity table")


class JarvisNamespaceTests(WorktreeCase):
    """SYSP_VC_CONTRACT_STATISTICS_SKILL_4: removed Jarvis worktrees under <repo>.worktrees/."""

    def test_a_removed_worktree_in_the_jarvis_namespace_still_counts_but_not_an_unlisted_sibling(self):
        namespace = self.base / "repo.worktrees"
        wt = self.worktree(namespace / "gone", "gone")
        self.add_session("h1", wt, "Quality@gone", calls=2)
        self.assertIn("| Quality@gone | 2 |", self.text())
        git(self.repo, "worktree", "remove", "--force", str(wt))
        listed = self.run_cli("demo", "--start", START)
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertIn("| Quality@gone | 2 |", self.record().read_text(encoding="utf-8"))

    def test_a_path_below_a_namespace_worktree_counts(self):
        self.add_session("h1", self.base / "repo.worktrees" / "gone" / "docs" / "x", "Quality@gone")
        self.assertEqual(len(self.rows(self.text(), "Quality@gone")), 2)

    def test_prefix_sharing_siblings_and_the_bare_namespace_are_excluded(self):
        for n, name in enumerate(("repo-other", "repo.worktrees-other/gone", "repo.worktrees", "repo2", "repo.worktreesx/gone", "unrelated")):
            self.add_session(f"x{n}", self.base / name, f"Sibling{n}")
        text = self.text()
        self.assertNotIn("Sibling", text)
        self.assertIn("| **Total** | 2 |", text)

    def test_the_main_checkout_with_a_trailing_separator_and_a_namespace_of_another_repo_name(self):
        self.add_session("m1", str(self.repo) + "\\", "Architect")
        self.add_session("o1", self.base / "other.worktrees" / "gone", "Elsewhere")
        text = self.text()
        self.assertEqual(len(self.rows(text, "Architect")), 2)
        self.assertNotIn("Elsewhere", text)


class WindowAndTotalsTests(WorktreeCase):
    def test_the_window_bounds_apply_to_worktree_sessions(self):
        wt = self.worktree(self.base / "somewhere-else", "wt1")
        self.add_session("in", wt, "Tester@wt1", calls=2, at="2026-01-02T10:00:30Z")
        self.add_session("late", self.base / "repo.worktrees" / "late", "Quality@late", calls=3, at="2026-01-02T12:00:00Z")
        result = self.run_cli("demo", "--start", START, end="2026-01-02T11:00:00Z")
        self.assertEqual(result.returncode, 0, result.stderr)
        text = self.record().read_text(encoding="utf-8")
        self.assertIn("| Tester@wt1 | 2 |", text)
        self.assertNotIn("Quality@late", text)

    def test_total_is_the_sum_of_main_active_and_removed_sessions_and_excludes_siblings(self):
        wt = self.worktree(self.base / "somewhere-else", "wt1")
        self.add_session("w1", wt, "Tester@wt1", calls=3)
        self.add_session("h1", self.base / "repo.worktrees" / "gone", "Quality@gone", calls=4)
        self.add_session("x1", self.base / "repo-other", "Sibling", calls=9)
        text = self.text()
        self.assertIn("| **Total** | 9 |", text)
        self.assertIn("Developer", text)

    def test_the_record_limits_line_names_worktrees(self):
        text = self.text()
        self.assertRegex(text, r"(?i)worktree")


class CrewFilterCase(WorktreeCase):
    def add_contract(self, assigned="Crew1", *, path="docs/changes/demo.md",
                     when="2026-01-02T09:00:00Z", responsibility=None):
        text = GATE_APPROVED
        if assigned is not None:
            text += f"**Assigned crew:** {assigned}<br>\n"
        if responsibility is not None:
            text += f"**Current responsibility:** {responsibility}<br>\n"
        commit(self.repo, path, text, when)

    def crew_worktree(self, crew, branch):
        return self.worktree(self.base / crew, branch)

    def crew_record(self, *extra, contract="demo"):
        result = self.run_cli(contract, *extra)
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        return self.record(contract).read_text(encoding="utf-8")

    def assert_no_record(self, result):
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(result.stderr.strip() or result.stdout.strip())
        self.assertFalse(self.record().exists())


class CrewFilteringTests(CrewFilterCase):
    """SYSP_VC_CONTRACT_STATISTICS_SKILL_5: crew precedence and exact session scope."""

    def test_assigned_crew_keeps_root_active_and_removed_matching_worktrees_only(self):
        self.add_contract("Crew1")
        crew1 = self.crew_worktree("Crew1", "active-crew1")
        self.crew_worktree("Crew2", "active-crew2")
        self.crew_worktree("Crew10", "active-crew10")

        namespace = self.base / "repo.worktrees"
        historical = namespace / "Crew1"
        namespace.mkdir(exist_ok=True)
        self.worktree(historical, "historical-crew1")

        self.add_session("root-pm", self.repo, "Project Manager", calls=2)
        self.add_session("active-1", crew1, "Developer@Crew1", calls=3)
        self.add_session("historical-1", historical / "docs", "Tester@Crew1", calls=4)
        self.add_session("active-2", self.base / "Crew2", "Developer@Crew2", calls=8)
        self.add_session("prefix-active", self.base / "Crew10", "Developer@Crew10", calls=9)
        self.add_session("prefix-historical", namespace / "Crew10", "Tester@Crew10", calls=10)
        git(self.repo, "worktree", "remove", "--force", str(historical))

        text = self.crew_record()

        for actor, calls in (
            ("Developer", 2),
            ("Project Manager", 2),
            ("Developer@Crew1", 3),
            ("Tester@Crew1", 4),
        ):
            with self.subTest(actor=actor):
                self.assertIn(f"| {actor} | {calls} |", text)
                self.assertEqual(len(self.rows(text, actor)), 2, "usage and activity tables")
        self.assertNotIn("Crew2", text)
        self.assertNotIn("Crew10", text)
        self.assertIn("| **Total** | 11 |", text)
        self.assertIn("**Crew filter:** Crew1 (from Assigned crew;", text)
        self.assertIn("Session selection is restricted", text)
        self.assertIn("crew `Crew1`", text)
        self.assertIn("other worktrees are excluded", text)

    def test_explicit_crew_overrides_assignment_and_matches_active_path_case_insensitively(self):
        self.add_contract("Crew2")
        crew1 = self.crew_worktree("cReW1", "mixed-case-crew1")
        self.add_session("active-1", str(crew1).replace("\\", "/").upper(), "Developer@Crew1")
        self.add_session("historical-2", self.base / "repo.worktrees" / "Crew2", "Developer@Crew2")

        text = self.crew_record("--crew", "Crew1")

        self.assertIn("| Developer@Crew1 | 1 |", text)
        self.assertNotIn("Developer@Crew2", text)
        self.assertIn("**Crew filter:** Crew1 (from --crew;", text)

    def test_all_crews_overrides_assignment_and_records_unfiltered_scope(self):
        self.add_contract("Crew1")
        self.add_session("historical-1", self.base / "repo.worktrees" / "Crew1", "Developer@Crew1")
        self.add_session("historical-2", self.base / "repo.worktrees" / "Crew2", "Developer@Crew2")

        text = self.crew_record("--all-crews")

        self.assertIn("| Developer@Crew1 | 1 |", text)
        self.assertIn("| Developer@Crew2 | 1 |", text)
        self.assertIn("**Crew filter:** none (from --all-crews;", text)
        self.assertIn("Session selection is unfiltered", text)
        self.assertIn("all active Git worktrees", text)

    def test_newest_committed_assignment_is_read_across_branches(self):
        self.add_contract("Crew1")
        self.add_session("crew-1", self.base / "repo.worktrees" / "Crew1", "Developer@Crew1")
        self.add_session("crew-2", self.base / "repo.worktrees" / "Crew2", "Developer@Crew2")
        git(self.repo, "switch", "-q", "-c", "newer-contract")
        self.add_contract("Crew2", when="2026-01-02T09:30:00Z")
        git(self.repo, "switch", "-q", "-")

        text = self.crew_record()

        self.assertIn("Developer@Crew2", text)
        self.assertNotIn("Developer@Crew1", text)
        self.assertIn("**Crew filter:** Crew2 (from Assigned crew;", text)

    def test_newest_existing_contract_version_survives_a_delete_on_another_branch(self):
        self.add_contract("Crew1")
        self.add_session("crew-1", self.base / "repo.worktrees" / "Crew1", "Developer@Crew1")
        self.add_session("crew-2", self.base / "repo.worktrees" / "Crew2", "Developer@Crew2")
        git(self.repo, "switch", "-q", "-c", "archive-delete")
        (self.repo / "docs" / "archive").mkdir()
        git(
            self.repo,
            "mv",
            "docs/changes/demo.md",
            "docs/archive/demo.md",
        )
        git(self.repo, "commit", "-q", "-m", "archive Contract")
        git(self.repo, "rm", "-q", "docs/archive/demo.md")
        git(self.repo, "commit", "-q", "-m", "delete archived Contract")
        git(self.repo, "switch", "-q", "-")

        text = self.crew_record()

        self.assertIn("Developer@Crew1", text)
        self.assertNotIn("Developer@Crew2", text)
        self.assertIn("**Crew filter:** Crew1 (from Assigned crew;", text)

    def test_body_only_assigned_crew_does_not_filter_sessions(self):
        commit(
            self.repo,
            "docs/changes/demo.md",
            GATE_APPROVED + "## Notes\n\n**Assigned crew:** Crew1<br>\n",
            "2026-01-02T09:00:00Z",
        )
        self.add_session("crew-1", self.base / "repo.worktrees" / "Crew1", "Developer@Crew1")
        self.add_session("crew-2", self.base / "repo.worktrees" / "Crew2", "Developer@Crew2")

        text = self.crew_record()

        self.assertIn("Developer@Crew1", text)
        self.assertIn("Developer@Crew2", text)
        self.assertIn("**Crew filter:** none (from no Assigned crew;", text)

    def test_contract_file_argument_supplies_the_assignment(self):
        self.add_contract("Crew1", path="docs/contracts/source.md")
        self.add_session("crew-1", self.base / "repo.worktrees" / "Crew1", "Developer@Crew1")
        self.add_session("crew-2", self.base / "repo.worktrees" / "Crew2", "Developer@Crew2")

        text = self.crew_record(
            "--start", START, "--contract-file", "docs/contracts/source.md"
        )

        self.assertIn("Developer@Crew1", text)
        self.assertNotIn("Developer@Crew2", text)
        self.assertIn("**Crew filter:** Crew1 (from Assigned crew;", text)

    def test_missing_placeholder_and_none_assignments_are_unfiltered(self):
        self.add_session("crew-1", self.base / "repo.worktrees" / "Crew1", "Developer@Crew1")
        self.add_session("crew-2", self.base / "repo.worktrees" / "Crew2", "Developer@Crew2")

        for assigned, minute in ((None, 0), ("{crew}", 1), ("none", 2)):
            with self.subTest(assigned=assigned):
                self.add_contract(
                    assigned,
                    when=f"2026-01-02T09:{minute:02d}:00Z",
                )
                text = self.crew_record()
                self.assertIn("Developer@Crew1", text)
                self.assertIn("Developer@Crew2", text)
                self.assertIn("**Crew filter:** none (from no Assigned crew;", text)
                self.assertIn("Session selection is unfiltered", text)

    def test_explicit_start_without_a_contract_file_is_unfiltered(self):
        self.add_session("crew-1", self.base / "repo.worktrees" / "Crew1", "Developer@Crew1")
        self.add_session("crew-2", self.base / "repo.worktrees" / "Crew2", "Developer@Crew2")

        text = self.crew_record("--start", START)

        self.assertIn("Developer@Crew1", text)
        self.assertIn("Developer@Crew2", text)
        self.assertIn("**Crew filter:** none (from no Contract file;", text)

    def test_conflicting_and_unsafe_explicit_crews_fail_without_record(self):
        self.add_contract("Crew1")

        for name in ("", "../Crew1", "Crew/1", "Crew\\1", "Crew 1", "Crew@1", "Crew..1"):
            with self.subTest(name=name):
                self.record().unlink(missing_ok=True)
                result = self.run_cli("demo", "--crew", name)
                self.assert_no_record(result)

        self.record().unlink(missing_ok=True)
        result = self.run_cli("demo", "--crew", "Crew1", "--all-crews")
        self.assert_no_record(result)

    def test_unsafe_assigned_crew_fails_without_record(self):
        self.add_contract("Crew/1")

        result = self.run_cli("demo")

        self.assert_no_record(result)
        self.assertIn("crew name", (result.stderr + result.stdout).lower())


class CrewRecordTests(CrewFilterCase):
    """SYSP_VC_CONTRACT_STATISTICS_RECORD_1: crew-aware record content."""

    def test_quality_at_crew_phase_marker_splits_the_window(self):
        self.add_contract("Crew1", responsibility="Tester@Crew1")
        self.add_session(
            "after-quality",
            self.base / "repo.worktrees" / "Crew1",
            "Quality@Crew1",
            at="2026-01-02T10:02:00Z",
        )
        self.add_contract(
            "Crew1",
            when="2026-01-02T10:01:30Z",
            responsibility="Quality@Crew1",
        )

        text = self.crew_record()

        self.assertIn("| Before first handover to Quality | 2 |", text)
        self.assertIn("| From first handover to Quality | 1 |", text)
        self.assertIn("**Crew filter:** Crew1 (from Assigned crew;", text)
        self.assertIn("`Current responsibility` is `Quality` or `Quality@<crew>`", text)


class SpecificationAndGuideTests(unittest.TestCase):
    def test_vc_4_verifies_the_skill_requirement_and_names_all_four_groups(self):
        text = REQ.read_text(encoding="utf-8")
        block = re.sub(r"\s+", " ", text.split(":id: SYSP_VC_CONTRACT_STATISTICS_SKILL_4", 1)[1].split(".. ", 1)[0])
        self.assertIn(":verifies: SYSP_REQ_CONTRACT_STATISTICS_SKILL", block)
        self.assertIn(":status: approved", block)
        for phrase in ("main-checkout", "git worktree list --porcelain", "whose worktree was removed", "<repo>-other", "<repo>.worktrees-other", "<Role>@<worktree>"):
            self.assertIn(phrase, block)

    def test_requirement_states_the_path_segment_boundary(self):
        text = flat(REQ)
        self.assertIn("matched by path-segment boundary under ``<repo>.worktrees/``", text)
        self.assertIn("git worktree list --porcelain", text)

    def test_guide_describes_worktrees_exclusion_and_attribution(self):
        text = flat(GUIDE)
        self.assertIn("an active Git worktree listed by `git worktree list --porcelain`", text)
        self.assertIn("path inside the repository's Jarvis worktree directory (`<repo>.worktrees/`)", text)
        self.assertIn("historical sessions even after a Jarvis worktree is removed", text)
        self.assertIn("Sibling repositories whose names merely share a prefix, such as `<repo>.worktrees-other`, are excluded.", text)
        self.assertIn("unrelated work in an included checkout or worktree also counts", text)
        self.assertIn("A worktree-qualified name such as `Developer@<worktree>` stays separate from `Developer` in the per-actor tables.", text)

    def test_skill_guidance_matches_the_guide(self):
        text = flat(SKILL_MD)
        self.assertIn("in an active Git worktree reported by `git worktree list --porcelain`", text)
        self.assertIn("below `<repo>.worktrees/` next to the repository, which also holds removed Jarvis worktrees", text)
        self.assertIn("Sibling repositories whose names merely share a prefix do not count.", text)
        self.assertIn("so a worktree Actor appears as its own row, for example `Developer@<worktree>`", text)


if __name__ == "__main__":
    unittest.main()
