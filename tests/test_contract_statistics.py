"""Tests of the contract-statistics skill against a fixture store and temporary git repositories."""
import importlib.util
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".github" / "skills" / "syspilot.contract-statistics" / "scripts" / "contract_stats.py"
spec = importlib.util.spec_from_file_location("contract_stats", SKILL)
cs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)

GATE_PENDING = "| Contract release | User | pending |\n"
GATE_APPROVED = "| Contract release | User | approved: the User released it |\n"
GOAL_CHECKED = "| **Intent & Release** | Project Manager | ready | User | checked @ abc1234 |\n"
ENV = {"GIT_AUTHOR_NAME": "t", "GIT_COMMITTER_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_EMAIL": "t@t"}


def git(repo, *args, when=None):
    env = dict(**ENV)
    if when:
        env.update(GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
    import os
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, env={**os.environ, **env})


def commit(repo, rel, text, when, message="m"):
    path = repo / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-m", message, when=when)


def make_store(path, repo, n_calls=3, start="2026-01-02T10:00:00Z"):
    con = sqlite3.connect(path)
    con.executescript(
        """
        CREATE TABLE sessions(id TEXT, cwd TEXT, summary TEXT);
        CREATE TABLE turns(session_id TEXT, timestamp TEXT);
        CREATE TABLE session_files(session_id TEXT, first_seen_at TEXT);
        CREATE TABLE assistant_usage_events(session_id TEXT, created_at TEXT, duration_ms INT, total_nano_aiu INT,
          request_multiplier REAL, input_tokens INT, cache_read_tokens INT, cache_write_tokens INT, output_tokens INT,
          reasoning_tokens INT, initiator TEXT, parent_tool_call_id TEXT, model TEXT, reasoning_effort TEXT);
        """
    )
    con.execute("INSERT INTO sessions VALUES('s1', ?, 'You are the Actor \"Developer\"')", (str(repo),))
    con.execute("INSERT INTO sessions VALUES('s2', 'C:\\\\elsewhere', 'Actor \"Other\"')")
    base = int(cs.parse_ts(start).timestamp())
    for i in range(n_calls):
        ts = cs.datetime.fromtimestamp(base + 60 * i, cs.timezone.utc).isoformat()
        con.execute(
            "INSERT INTO assistant_usage_events VALUES('s1', ?, 2000, 2000000000, 1, 100, 50, 10, 20, 5, 'user', NULL, 'm', 'high')",
            (ts,),
        )
    con.execute("INSERT INTO assistant_usage_events VALUES('s2', ?, 1, 1000000000, 1, 1, 1, 1, 1, 1, 'user', NULL, 'm', 'high')", (start,))
    con.execute("INSERT INTO turns VALUES('s1', ?)", (start,))
    con.execute("INSERT INTO session_files VALUES('s1', ?)", (start,))
    con.commit()
    con.close()


class StatsCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name) / "repo"
        self.repo.mkdir()
        git(self.repo, "init", "-q")
        self.store = Path(self.tmp.name) / "store.db"

    def args(self, contract="demo", **kw):
        values = dict(contract=contract, repo=str(self.repo), start=None, end="2026-01-03T00:00:00Z",
                      contract_file=None, store=str(self.store), crew=None, all_crews=False)
        values.update(kw)
        return type("A", (), values)

    def record(self, contract="demo"):
        return self.repo / ".syspilot" / "stats" / f"{contract}-stat.md"


class RunTests(StatsCase):
    def test_window_record_and_failure_boundaries(self):
        make_store(self.store, self.repo, n_calls=5)
        cs.run(self.args(start="2026-01-02T09:59:00Z"))
        text = self.record().read_text(encoding="utf-8")
        self.assertIn("| **Total** | 5 |", text)
        self.assertIn("10.0", text)
        self.assertNotIn("Other", text)

        commit(self.repo, "docs/changes/demo.md", GATE_APPROVED, "2026-01-02T09:00:00Z")
        commit(
            self.repo,
            "docs/changes/demo.md",
            GATE_APPROVED + "**Current responsibility:** Quality<br>\n",
            "2026-01-02T10:01:30Z",
        )
        cs.run(self.args())
        text = self.record().read_text(encoding="utf-8")
        for part in ("# Contract statistics: demo", "**Window:**", "**Window start:**", "## Usage per actor",
                     "## Activity per actor", "## AIU by phase", "## Limits", "| **Total** |"):
            self.assertIn(part, text)
        self.assertEqual(text.count("**Summary:**"), 3)
        self.assertIn("Before first handover to Quality", text)
        self.assertIn("From first handover to Quality", text)

        for name in ("../../x", "a/b", "a\\b", "..", "", "/abs"):
            with self.assertRaises(cs.StatsError, msg=name):
                cs.run(self.args(contract=name, start="2026-01-02T09:59:00Z"))
        self.assertFalse((Path(self.tmp.name) / "x-stat.md").exists())

        self.record().unlink()
        self.store.unlink()
        with self.assertRaises(cs.StatsError):
            cs.run(self.args(start="2026-01-02T00:00:00Z"))
        self.assertFalse(self.record().exists())

        make_store(self.store, self.repo)
        commit(self.repo, "docs/changes/pending.md", GATE_PENDING, "2026-01-02T09:00:00Z")
        with self.assertRaises(cs.StatsError):
            cs.run(self.args(contract="pending"))
        self.assertFalse(self.record("pending").exists())

        with self.assertRaises(cs.StatsError):
            cs.run(self.args(start="2026-02-01T00:00:00Z", end="2026-02-02T00:00:00Z"))
        self.assertFalse(self.record().exists())

    def test_sessions_stored_under_a_symbolic_link_are_found(self):
        link = Path(self.tmp.name) / "via-link"
        try:
            link.symlink_to(Path(self.tmp.name).resolve(), target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links are not available")
        make_store(self.store, link / "repo", n_calls=2)
        con = sqlite3.connect(self.store)
        con.execute("INSERT INTO sessions VALUES('s3', ?, 'Actor \"Quality\"')", (str(link / "repo.worktrees" / "Crew1"),))
        con.execute(
            "INSERT INTO assistant_usage_events VALUES('s3', '2026-01-02T10:00:30+00:00', 1, 1000000000, 1, 1, 1, 1, 1, 1, 'user', NULL, 'm', 'high')"
        )
        con.commit()
        con.close()
        cs.run(self.args(start="2026-01-02T09:59:00Z"))
        text = self.record().read_text(encoding="utf-8")
        self.assertIn("| **Total** | 3 |", text)
        self.assertIn("Quality", text)
        self.assertNotIn("Other", text)


class CrewScopeTests(StatsCase):
    def setUp(self):
        super().setUp()
        commit(
            self.repo,
            "docs/changes/demo.md",
            GATE_APPROVED
            + "**Assigned crew:** Crew1<br>\n"
            + "**Current responsibility:** Quality@Crew1<br>\n",
            "2026-01-02T09:00:00Z",
        )
        make_store(self.store, self.repo, n_calls=2)
        self.base = self.repo.parent

    def add_session(self, sid, cwd, actor):
        con = sqlite3.connect(self.store)
        con.execute("INSERT INTO sessions VALUES(?, ?, ?)", (sid, str(cwd), f'Actor "{actor}"'))
        con.execute(
            "INSERT INTO assistant_usage_events VALUES(?, ?, 1000, 1000000000, 1, 1, 1, 1, 1, 1, "
            "'user', NULL, 'm', 'high')",
            (sid, "2026-01-02T10:00:30Z"),
        )
        con.commit()
        con.close()

    def add_crew_worktree(self, crew):
        worktree = self.base / crew
        git(self.repo, "worktree", "add", "-q", str(worktree), "-b", crew)
        return worktree

    def text(self):
        return self.record().read_text(encoding="utf-8")

    def test_crew_precedence_and_scope_boundaries(self):
        active_crew1 = self.add_crew_worktree("Crew1")
        self.add_session("root-admin", self.repo, "Admin")
        self.add_session("active-1", active_crew1, "Developer@Crew1")
        self.add_session("active-2", self.base / "repo.worktrees" / "Crew2", "Developer@Crew2")
        self.add_session("historical-1", self.base / "repo.worktrees" / "Crew1" / "docs", "Tester@Crew1")
        self.add_session("prefix", self.base / "repo.worktrees" / "Crew10", "Tester@Crew10")
        self.add_session("sibling", self.base / "repo.worktrees-other" / "Crew1", "Unrelated")

        cs.run(self.args())
        text = self.text()

        self.assertIn("| Developer | 2 |", text)
        self.assertIn("| Admin | 1 |", text)
        self.assertIn("| Developer@Crew1 | 1 |", text)
        self.assertIn("| Tester@Crew1 | 1 |", text)
        self.assertNotIn("Developer@Crew2", text)
        self.assertNotIn("Tester@Crew10", text)
        self.assertNotIn("Unrelated", text)
        self.assertIn("**Crew filter:** Crew1 (from Assigned crew;", text)
        self.assertIn("restricted to the main repository checkout and crew `Crew1`", text)
        self.assertIn("From first handover to Quality", text)

        self.assertEqual(cs.crew_filter(self.repo, self.args(crew="Crew2"), "docs/changes/demo.md"), ("Crew2", "--crew"))
        self.assertEqual(cs.crew_filter(self.repo, self.args(all_crews=True), "docs/changes/demo.md"), (None, "--all-crews"))

        roots = cs.worktree_roots(self.repo)
        self.assertTrue(cs.in_crew_scope(str(active_crew1), roots, "repo.worktrees\\", "Crew1"))
        self.assertFalse(cs.in_crew_scope(
            str(self.base / "repo.worktrees" / "Crew2"),
            roots,
            "repo.worktrees\\",
            "Crew1",
        ))

        with mock.patch.object(cs, "worktree_roots", return_value=roots[:1]):
            cs.run(self.args())
        self.assertNotIn("Developer@Crew1", self.text())
        self.assertNotIn("Developer@Crew2", self.text())

        for values in (
            {"crew": "Crew1", "all_crews": True},
            {"crew": ""},
            {"crew": "../Crew1"},
            {"crew": "Crew 1"},
            {"crew": "Crew@1"},
            {"crew": "Crew..1"},
        ):
            self.record().unlink(missing_ok=True)
            with self.subTest(values=values):
                with self.assertRaises(cs.StatsError):
                    cs.run(self.args(**values))
                self.assertFalse(self.record().exists())

        for value in ("{crew}", "none"):
            with self.subTest(value=value):
                self.assertIsNone(cs.assigned_crew(f"**Assigned crew:** {value}<br>\n"))

        self.assertEqual(cs.assigned_crew("**Assigned crew:** Crew1<br>\n"), "Crew1")

        path = "docs/changes/demo.md"
        history = [
            ("old123", cs.parse_ts("2026-01-02T08:00:00Z"), path),
            ("new456", cs.parse_ts("2026-01-02T09:00:00Z"), path),
        ]
        responses = [
            subprocess.CompletedProcess([], 0, "100644 blob abc\\t" + path, ""),
            subprocess.CompletedProcess([], 128, "", "fatal: bad object"),
            subprocess.CompletedProcess([], 0, "100644 blob def\\t" + path, ""),
            subprocess.CompletedProcess([], 0, "**Assigned crew:** Crew1<br>\n", ""),
        ]
        with mock.patch.object(cs, "file_history", return_value=history), \
                mock.patch.object(cs, "_run_git", side_effect=responses) as run_git:
            with self.assertRaisesRegex(cs.StatsError, "Cannot read.*new456.*bad object"):
                cs.crew_filter(self.repo, self.args(), path)
            self.assertEqual(run_git.call_count, 2)

        path = "docs/changes/demo.md"
        history = [("delete123", cs.parse_ts("2026-01-02T09:00:00Z"), path)]
        absent = subprocess.CompletedProcess([], 0, "", "")
        with mock.patch.object(cs, "file_history", return_value=history), \
                mock.patch.object(cs, "_run_git", return_value=absent):
            with self.assertRaisesRegex(cs.StatsError, "No committed version.*could be read"):
                cs.crew_filter(self.repo, self.args(), path)

        self.record().unlink(missing_ok=True)
        (self.repo / "docs" / "archive").mkdir()
        git(self.repo, "mv", "docs/changes/demo.md", "docs/archive/demo.md")
        git(self.repo, "commit", "-q", "-m", "archive Contract")
        git(self.repo, "rm", "-q", "docs/archive/demo.md")
        git(self.repo, "commit", "-q", "-m", "delete archived Contract")
        cs.run(self.args())
        text = self.record().read_text(encoding="utf-8")
        self.assertIn("Developer@Crew1", text)
        self.assertNotIn("Developer@Crew2", text)

        commit(
            self.repo,
            "docs/changes/body-only.md",
            GATE_APPROVED + "## Notes\n\n**Assigned crew:** Crew1<br>\n",
            "2026-01-02T09:30:00Z",
        )
        cs.run(self.args(contract="body-only"))
        text = self.record("body-only").read_text(encoding="utf-8")
        self.assertIn("Developer@Crew1", text)
        self.assertIn("Developer@Crew2", text)
        self.assertIn("**Crew filter:** none (from no Assigned crew;", text)

        self.record("body-only").unlink()
        history = [
            ("pending123", cs.parse_ts("2026-01-02T08:00:00Z"), "old/demo.md"),
            ("approved456", cs.parse_ts("2026-01-02T09:00:00Z"), "new/demo.md"),
            ("quality789", cs.parse_ts("2026-01-02T10:00:00Z"), "new/demo.md"),
        ]
        versions = {
            "pending123": GATE_PENDING,
            "approved456": GATE_APPROVED,
            "quality789": "**Current responsibility:** Quality@Crew1<br>\n",
        }
        with mock.patch.object(cs, "file_history", return_value=history), \
                mock.patch.object(cs, "version_text", side_effect=lambda _repo, sha, _path: versions[sha]):
            self.assertEqual(
                cs.find_marker(Path("repo"), "demo.md", cs.gate_approved)[0],
                "approved456",
            )
            self.assertEqual(
                cs.find_marker(Path("repo"), "demo.md", cs.holds_quality)[0],
                "quality789",
            )
            self.assertTrue(cs.gate_approved("| Contract release | User | approved |\n"))
            self.assertTrue(cs.gate_approved("| Release start | User | approved |\n"))
            self.assertTrue(
                cs.gate_approved(
                    "| Contract release | yes | User | release intent | approved |\n"
                )
            )
            self.assertTrue(cs.gate_approved(GOAL_CHECKED))
            self.assertFalse(
                cs.gate_approved(
                    "| **Intent & Release** | Project Manager | ready | "
                    "Quality | checked @ abc1234 |"
                )
            )
            self.assertFalse(
                cs.gate_approved(
                    "| **Intent & Release** | Project Manager | ready | "
                    "User | checked @ not-a-sha |"
                )
            )
            self.assertFalse(
                cs.gate_approved(
                    "| **Architecture & Specification** | Architect | ready | "
                    "User | checked @ abc1234 |"
                )
            )
            self.assertFalse(cs.gate_approved("| Contract release | Admin | approved |"))
            self.assertFalse(
                cs.gate_approved(
                    "| Contract release | User | checked @ abc1234 |"
                )
            )
            self.assertFalse(
                cs.gate_approved(
                    "| **Contract release** | Project Manager | ready | "
                    "User | checked @ abc1234 |"
                )
            )

        tool_dev = ROOT / "profiles" / "tool-dev" / "skills" / "syspilot.contract-statistics"
        generic = ROOT / "profiles" / "generic" / "skills" / "syspilot.contract-statistics"
        self.assertEqual(
            (tool_dev / "scripts" / "contract_stats.py").read_bytes(),
            (generic / "scripts" / "contract_stats.py").read_bytes(),
        )
        installed = (
            self.repo.parent
            / "external actors"
            / "skills"
            / "syspilot.contract-statistics"
        )
        shutil.copytree(tool_dev, installed)
        script = installed / "scripts" / "contract_stats.py"
        store = self.repo.parent / "cli-store.db"
        make_store(store, self.repo, n_calls=2)
        command = [
            sys.executable,
            str(script),
            "demo",
            "--store",
            str(store),
            "--start",
            "2026-01-02T09:59:00Z",
            "--end",
            "2026-01-03T00:00:00Z",
        ]
        from_cwd = subprocess.run(command, cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(from_cwd.returncode, 0, from_cwd.stderr + from_cwd.stdout)
        self.record().unlink()
        from_override = subprocess.run(
            [*command, "--project-root", str(self.repo)],
            cwd=installed,
            capture_output=True,
            text=True,
        )
        self.assertEqual(from_override.returncode, 0, from_override.stderr + from_override.stdout)
        self.assertIn("| **Total** | 2 |", self.record().read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
