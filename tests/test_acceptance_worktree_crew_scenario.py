"""Scenario test for Setup Phases 4 to 6 of the Change worktree-crew-default-and-simple-setup.

It runs the specified crew mechanics against a temporary Git project with the tools that Setup uses (git and uv):
a detached crew worktree that starts without the not yet committed documentation, a crew `.venv` provisioned from the
requirements file, the post-merge detached sync, and the strict zero-warning documentation build inside the crew.
No Jarvis tool is involved. The test is skipped when git or uv is unavailable.
"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GIT = shutil.which("git")
UV = shutil.which("uv")
COPIED = ("docs", "scripts", "assets")


def run(args, cwd, check=True):
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and result.returncode:
        raise AssertionError(f"{args} failed in {cwd}:\n{result.stdout}\n{result.stderr}")
    return result


@unittest.skipUnless(GIT and UV, "git and uv are required")
class CrewWorktreeScenarioTests(unittest.TestCase):
    def test_crew_environment_sync_and_strict_build_in_a_pristine_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "proj"
            crew = Path(tmp) / "proj.worktrees" / "Crew1"
            project.mkdir()
            for command in (["init", "-q", "-b", "development"], ["config", "user.email", "t@example.com"],
                            ["config", "user.name", "Tester"], ["config", "core.autocrlf", "false"]):
                run([GIT, *command], project)
            (project / "README.md").write_text("pristine\n", encoding="utf-8")
            run([GIT, "add", "."], project)
            run([GIT, "commit", "-q", "-m", "init"], project)

            # Phase 4: the crew worktree is created detached at the current HEAD, before Setup commits anything.
            run([GIT, "worktree", "add", "--detach", str(crew)], project)
            for name in COPIED:
                shutil.copytree(ROOT / name, project / name,
                                ignore=shutil.ignore_patterns("_build", "__pycache__", ".venv", ".syspilot"))
            self.assertFalse((crew / "docs").exists(), "uncommitted documentation must not reach the crew worktree")
            self.assertEqual(run([GIT, "symbolic-ref", "-q", "HEAD"], crew, check=False).returncode, 1,
                             "the crew worktree is detached")

            run([UV, "venv", ".venv"], crew)
            run([UV, "pip", "install", "--python", ".venv", "-r", str(project / "docs" / "requirements.txt")], crew)
            python = crew / ".venv" / ("Scripts" if sys.platform == "win32" else "bin") / "python"
            probe = run([str(python), "-c", "import sys, sphinx_needs; print(sys.executable); print(sphinx_needs.__version__)"],
                        crew)
            executable, version = probe.stdout.split()
            self.assertTrue(Path(executable).resolve().is_relative_to(crew.resolve()))
            self.assertGreaterEqual(tuple(int(part) for part in version.split(".")[:2]), (4, 1))

            # Phase 5 and 6: Setup commits on the integration branch, then advances the detached crew HEAD.
            run([GIT, "add", "."], project)
            run([GIT, "commit", "-q", "-m", "Setup outputs"], project)
            sha = run([GIT, "rev-parse", "HEAD"], project).stdout.strip()
            self.assertEqual(run([GIT, "status", "--porcelain"], crew).stdout.strip().replace("?? .venv/", ""), "")
            run([GIT, "checkout", "--detach", sha], crew)
            self.assertEqual(run([GIT, "rev-parse", "HEAD"], crew).stdout.strip(), sha)
            self.assertEqual(run([GIT, "branch", "--show-current"], crew).stdout.strip(), "")
            self.assertTrue((crew / "docs" / "conf.py").is_file())

            build = run([str(python), "-m", "sphinx", "-W", "--keep-going", "-b", "html", "docs", "docs/_build/html"],
                        crew, check=False)
            self.assertEqual(build.returncode, 0, build.stdout[-1500:] + build.stderr[-1500:])
    def test_a_preserved_checkout_local_environment_stays_untouched_and_the_crew_builds_with_the_recorded_command(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "existing"
            crew = Path(tmp) / "existing.worktrees" / "Crew1"
            project.mkdir()
            for command in (["init", "-q", "-b", "development"], ["config", "user.email", "t@example.com"],
                            ["config", "user.name", "Tester"], ["config", "core.autocrlf", "false"]):
                run([GIT, *command], project)
            # The existing project declares its own build dependencies and builds with its own recorded command.
            (project / "requirements.txt").write_text("sphinx>=7\nsphinx-copybutton\n", encoding="utf-8")
            (project / ".gitignore").write_text(".venv/\n_build/\n", encoding="utf-8")
            (project / "docs").mkdir()
            (project / "docs" / "conf.py").write_text(
                "project = 'existing'\nextensions = ['sphinx_copybutton']\n", encoding="utf-8")
            (project / "docs" / "index.rst").write_text("Existing\n========\n\nBody.\n", encoding="utf-8")
            run([GIT, "add", "."], project)
            run([GIT, "commit", "-q", "-m", "existing project"], project)
            run([UV, "venv", ".venv"], project)
            run([UV, "pip", "install", "--python", ".venv", "-r", "requirements.txt"], project)
            preserved = (project / ".venv" / "pyvenv.cfg").read_bytes()
            main_python = project / ".venv" / ("Scripts" if sys.platform == "win32" else "bin") / "python"
            build = ["-m", "sphinx", "-W", "--keep-going", "-b", "html", "docs", "_build/html"]
            self.assertEqual(run([str(main_python), *build], project, check=False).returncode, 0)

            run([GIT, "worktree", "add", "--detach", str(crew)], project)
            self.assertFalse((crew / ".venv").exists(), "an ignored environment does not reach the worktree")

            # Pinned Syspilot requirements alone are not the target's dependency source: the recorded build fails.
            run([UV, "venv", ".venv"], crew)
            python = crew / ".venv" / ("Scripts" if sys.platform == "win32" else "bin") / "python"
            run([UV, "pip", "install", "--python", ".venv", "-r", str(ROOT / "docs" / "requirements.txt")], crew)
            self.assertNotEqual(run([str(python), *build], crew, check=False).returncode, 0)

            # Specified handling: the target's own dependency source plus the additive Syspilot requirements.
            run([UV, "pip", "install", "--python", ".venv", "-r", "requirements.txt",
                 "-r", str(ROOT / "docs" / "requirements.txt")], crew)
            probe = run([str(python), "-c", "import sys, sphinx_needs, sphinx_copybutton; print(sys.executable)"], crew)
            self.assertTrue(Path(probe.stdout.strip()).resolve().is_relative_to(crew.resolve()))
            result = run([str(python), *build], crew, check=False)
            self.assertEqual(result.returncode, 0, result.stdout[-1500:] + result.stderr[-1500:])
            self.assertEqual((project / ".venv" / "pyvenv.cfg").read_bytes(), preserved)
            self.assertEqual(run([str(main_python), "-c", "import sphinx_needs"], project, check=False).returncode, 1,
                             "the preserved main environment gained no Syspilot requirement")
    def test_the_enclosing_worktree_probe_separates_outside_git_from_another_worktree(self):
        with tempfile.TemporaryDirectory() as tmp:
            outside = Path(tmp) / "plain" / "actors"
            outside.mkdir(parents=True)
            other = Path(tmp) / "other"
            (other / "actors").mkdir(parents=True)
            run([GIT, "init", "-q"], other)
            (other / ".gitignore").write_text("actors/\n", encoding="utf-8")
            probe = run([GIT, "-C", str(outside), "rev-parse", "--show-toplevel"], Path(tmp), check=False)
            self.assertNotEqual(probe.returncode, 0, "outside every Git worktree")
            probe = run([GIT, "-C", str(other / "actors"), "rev-parse", "--show-toplevel"], Path(tmp))
            self.assertEqual(Path(probe.stdout.strip()).resolve(), other.resolve())
            ignored = run([GIT, "-C", str(other), "check-ignore", "-q", "actors"], Path(tmp), check=False)
            self.assertEqual(ignored.returncode, 0)
            (other / ".gitignore").write_text("", encoding="utf-8")
            ignored = run([GIT, "-C", str(other), "check-ignore", "-q", "actors"], Path(tmp), check=False)
            self.assertEqual(ignored.returncode, 1, "an unignored path in another worktree must be reported")

    def test_a_nested_repository_inside_the_main_checkout_owns_its_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            main = Path(tmp) / "main"
            nested_actors = main / "vendor" / "nested" / "actors"
            nested_actors.mkdir(parents=True)
            run([GIT, "init", "-q"], main)
            run([GIT, "init", "-q"], main / "vendor" / "nested")
            (main / ".gitignore").write_text(".jarvis/actors/\nvendor/nested/actors/\n", encoding="utf-8")
            probe = run([GIT, "-C", str(nested_actors), "rev-parse", "--show-toplevel"], main)
            self.assertEqual(Path(probe.stdout.strip()).resolve(), (main / "vendor" / "nested").resolve())
            # The main checkout's ignore rule does not cover a path owned by the nested repository.
            ignored = run([GIT, "-C", str(main / "vendor" / "nested"), "check-ignore", "-q", "actors"], main, check=False)
            self.assertEqual(ignored.returncode, 1)


if __name__ == "__main__":
    unittest.main()
