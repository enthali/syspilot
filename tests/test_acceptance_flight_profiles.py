"""Acceptance tests for the shipped Flight Profile package interface."""

import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

from tests.test_contract_statistics import GATE_APPROVED, commit, git, make_store


ROOT = Path(__file__).resolve().parents[1]
PROFILES = ROOT / "profiles"
BOOTSTRAP = ROOT / "bootstrap" / "setup.md"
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
CONTRACTS = {"index.md", "contract-documents.md", "change.md", "release.md", "process-change.md"}
SHARED = (
    "contracts/contract-documents.md",
    "instructions/syspilot.contract-handling.instructions.md",
    "skills/syspilot.contract-statistics",
)


def read(path):
    return path.read_text(encoding="utf-8")


def files_below(path):
    return {item.relative_to(path).as_posix() for item in path.rglob("*") if item.is_file()}


def flat(text):
    return re.sub(r"\s+", " ", text)


def numbered_step(text, number):
    match = re.search(rf"(?ms)^{number}\. (.*?)(?=^\d+\. |^## |\Z)", text)
    if not match:
        raise AssertionError(f"missing step {number}")
    return match.group(1)


class BootstrapSelectionTests(unittest.TestCase):
    """SYSP_AC_FLIGHT_PROFILES_1, SYSP_AC_FLIGHT_PROFILES_2, SYSP_VC_FLIGHT_PROFILE_PACKAGE_2."""

    @classmethod
    def setUpClass(cls):
        phase = read(BOOTSTRAP).split("## Phase 1: Establish Target And Prerequisites", 1)[1]
        cls.discovery = flat(numbered_step(phase, 8))

    def test_bootstrap_discovers_cards_and_selects_exactly_one_profile(self):
        for phrase in (
            "profiles/*/profile.toml",
            'schema_version = 1',
            'id',
            'title',
            'summary',
            'entry = "setup-admin.md"',
            'card = "profile.md"',
            "read the manifest's `card`",
            "Present every eligible Flight Profile Card and summary",
            "propose `tool-dev` as the default",
            "select exactly one",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.discovery)

    def test_bootstrap_records_source_and_entry_for_an_external_profile(self):
        for phrase in (
            "external local directory or repository profile source",
            "same interface",
            "reject a shipped manifest whose `id` does not match its directory name",
            "Record the selected `flight_profile`",
            "pinned Core commit for a shipped profile or the validated external local path/repository revision",
            "concrete next Contract",
            "the external manifest's entry path",
            "No profile-specific Stage 2 logic belongs in this Contract",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.discovery)


class PackageInterfaceTests(unittest.TestCase):
    def test_shipped_profiles_have_valid_manifests_and_cards(self):
        for profile in ("tool-dev", "generic"):
            with self.subTest(profile=profile):
                folder = PROFILES / profile
                manifest = tomllib.loads(read(folder / "profile.toml"))
                self.assertEqual(manifest["schema_version"], 1)
                self.assertEqual(manifest["id"], profile)
                self.assertEqual(manifest["entry"], "setup-admin.md")
                self.assertEqual(manifest["card"], "profile.md")
                self.assertTrue(manifest["title"].strip())
                self.assertTrue(manifest["summary"].strip())
                self.assertTrue((folder / manifest["entry"]).is_file())
                self.assertTrue(read(folder / manifest["card"]).strip())

    def test_profile_cards_state_method_roles_artifacts_prerequisites_and_boundaries(self):
        expected = {
            "tool-dev": (
                "developer tools",
                "VS Code extensions",
                "Sphinx-Needs",
                "eight project-owned role cards",
                "Contract",
                "ontology",
                "Actor-Skills",
                "Python 3.13",
                "clone-and-own",
                "select `generic` instead",
            ),
            "generic": (
                "audits",
                "reports",
                "migrations",
                "ontology-free Contract-Driven Development",
                "eight neutral role cards",
                "Contract Statistics Actor-Skill",
                "Python, `uv`,",
                "Jarvis Core",
                "own and can adapt",
                "Select `tool-dev`",
            ),
        }
        for profile, phrases in expected.items():
            with self.subTest(profile=profile):
                text = flat(read(PROFILES / profile / "profile.md"))
                for phrase in phrases:
                    self.assertIn(phrase, text)

    def test_tool_dev_layout_is_complete_and_examples_are_gone(self):
        folder = PROFILES / "tool-dev"
        self.assertEqual(files_below(folder / "actors") - {"index.md"}, {f"{role}.md" for role in ROLES})
        self.assertEqual(files_below(folder / "seeds") - {"index.md"}, {f"{role}.md" for role in ROLES})
        self.assertEqual(files_below(folder / "contracts"), CONTRACTS)
        self.assertEqual(
            {path.name for path in (folder / "scaffold").iterdir()},
            {"coding-guidelines.md", "docs-build.py", "model-considerations.md", "requirements.txt"},
        )
        self.assertEqual(
            {path.name for path in (folder / "skills").iterdir()},
            {
                "syspilot.contract-statistics",
                "syspilot.impact-python",
                "syspilot.mece",
                "syspilot.ontology",
                "syspilot.trace",
            },
        )
        self.assertTrue((folder / "ontology" / "ontology.toml").is_file())
        for retired in ("Example Actors", "Example Contracts", "Example Ontology", "Example Actor Memory Seeds"):
            self.assertFalse((ROOT / "docs" / retired).exists())

    def test_generic_layout_is_lean(self):
        folder = PROFILES / "generic"
        self.assertEqual(files_below(folder / "actors") - {"index.md"}, {f"{role}.md" for role in ROLES})
        self.assertEqual(files_below(folder / "seeds") - {"index.md"}, {f"{role}.md" for role in ROLES})
        self.assertEqual(files_below(folder / "contracts"), CONTRACTS)
        self.assertEqual(
            {path.name for path in (folder / "scaffold").iterdir()},
            {"coding-guidelines.md", "model-considerations.md"},
        )
        self.assertEqual({path.name for path in (folder / "skills").iterdir()}, {"syspilot.contract-statistics"})
        self.assertFalse((folder / "ontology").exists())

    def test_declared_shared_files_are_byte_identical(self):
        for relative in SHARED:
            first = PROFILES / "tool-dev" / relative
            second = PROFILES / "generic" / relative
            if first.is_dir():
                left = files_below(first)
                right = files_below(second)
                self.assertEqual(left, right)
                for name in left:
                    self.assertEqual((first / name).read_bytes(), (second / name).read_bytes(), name)
            else:
                self.assertEqual(first.read_bytes(), second.read_bytes())


class PackageContentTests(unittest.TestCase):
    def test_setup_distinguishes_core_commit_and_profile_source(self):
        bootstrap = read(ROOT / "bootstrap" / "setup.md")
        self.assertIn("pinned Core revision", bootstrap)
        self.assertIn("recorded profile source", bootstrap)
        self.assertNotIn("use only that commit tree as the source of the next Contract", bootstrap)
        for profile in ("tool-dev", "generic"):
            setup = read(PROFILES / profile / "setup-admin.md")
            self.assertIn("Pinned Core commit", setup)
            self.assertIn("Profile source", setup)
            self.assertIn("recorded profile source", " ".join(setup.split()))

    def test_generic_setup_seals_baseline_and_handles_admin_context_cases(self):
        setup = read(PROFILES / "generic" / "setup-admin.md")
        self.assertIn('baseline_status = "verified"', setup)
        self.assertIn("verify those states agree before any integration", " ".join(setup.split()))
        self.assertIn("Bootstrap record proves", setup)
        self.assertIn("replace the temporary Bootstrap context", " ".join(setup.split()))
        self.assertIn("Admin pre-existed", setup)
        self.assertIn("do not overwrite its `context.md`", " ".join(setup.split()))

    def test_tool_dev_pristine_crew_uses_profile_owned_requirements(self):
        setup = read(PROFILES / "tool-dev" / "setup-admin.md")
        self.assertIn(
            "profiles/tool-dev/scaffold/requirements.txt",
            setup.split("A pristine target must provision", 1)[1].split("\n", 1)[0],
        )
        self.assertNotIn(
            "pinned release's `docs/requirements.txt`",
            setup,
        )

    def test_generic_roles_seeds_and_contracts_are_free_of_sdd_obligations(self):
        text = ""
        for folder in ("actors", "seeds", "contracts"):
            text += "\n".join(read(path) for path in (PROFILES / "generic" / folder).glob("*.md"))
        forbidden = (
            "Sphinx-Needs",
            "ontology.toml",
            "needs_from_toml",
            "syspilot.impact-python",
            "syspilot.ontology",
            "syspilot.mece",
            "syspilot.trace",
        )
        for phrase in forbidden:
            self.assertNotIn(phrase, text)

    def test_only_using_roles_link_actor_skills(self):
        tool_dev = PROFILES / "tool-dev" / "seeds"
        linked = {}
        for role in ROLES:
            links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", read(tool_dev / f"{role}.md"))
            if links:
                linked[role] = links
        self.assertEqual(
            set(linked),
            {"Project Manager", "Architect", "Quality"},
        )
        self.assertIn(
            ("syspilot.contract-statistics", "{skills relpath}/syspilot.contract-statistics/SKILL.md"),
            linked["Project Manager"],
        )
        self.assertEqual(len(linked["Architect"]), 4)
        self.assertEqual(len(linked["Quality"]), 2)

        generic_links = {
            role: re.findall(r"\[([^\]]+)\]\(([^)]+)\)", read(PROFILES / "generic" / "seeds" / f"{role}.md"))
            for role in ROLES
        }
        self.assertEqual([role for role, links in generic_links.items() if links], ["Project Manager"])
        self.assertEqual(
            generic_links["Project Manager"],
            [("syspilot.contract-statistics", "{skills relpath}/syspilot.contract-statistics/SKILL.md")],
        )

    def test_setup_contracts_install_profile_skills_only_under_actor_folder(self):
        for profile in ("tool-dev", "generic"):
            text = read(PROFILES / profile / "setup-admin.md")
            self.assertIn("<jarvis-actors-folder>/skills/", text)
            self.assertIn("zero profile skills", text.lower())
            self.assertIn('flight_profile = "', text)
            self.assertIn(f'flight_profile = "{profile}"', text)

    def test_generic_setup_has_no_sdd_runtime_gate(self):
        text = read(PROFILES / "generic" / "setup-admin.md").lower()
        for phrase in ("python", " uv ", "sphinx-needs", "sphinx-build", "docs-build.py", ".venv", "docs/conf.py"):
            self.assertNotIn(phrase, text)

    def test_installed_skill_guidance_never_invokes_a_workspace_global_copy(self):
        for profile in ("tool-dev", "generic"):
            for skill_file in (PROFILES / profile / "skills").rglob("SKILL.md"):
                scripts = list(skill_file.parent.glob("scripts/*.py"))
                if not scripts:
                    continue
                commands = "\n".join(
                    re.findall(r"```(?:powershell|text)?\n(.*?)```", read(skill_file), re.S)
                ).replace("\\", "/")
                with self.subTest(profile=profile, skill=skill_file.parent.name):
                    self.assertIn("installed", read(skill_file).lower())
                    for script in scripts:
                        self.assertIn(script.name, commands)
                    self.assertNotIn(".github/skills/", commands)


class SeedInstallationAcceptanceTests(unittest.TestCase):
    """SYSP_VC_ACTOR_SKILLS_PLACEMENT_1, SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_2."""

    def render(self, profile, role, skills_relpath):
        lines = read(PROFILES / profile / "seeds" / f"{role}.md").splitlines()
        values = {
            "role card path": f"docs/Acme Actors/{role}.md",
            "contract registry path": "docs/Acme Contracts/index.md",
            "coding guidelines path": "docs/coding-guidelines.md",
            "skills relpath": skills_relpath,
        }
        return re.sub(r"\{([^}]+)\}", lambda match: values[match.group(1)], lines[2])

    def test_rendered_links_resolve_from_root_and_crew_actor_contexts(self):
        expected = {
            "tool-dev": {
                "Project Manager": ("Project Manager", "../skills"),
                "Architect": ("Crew1/Architect", "../../skills"),
                "Quality": ("Crew1/Quality", "../../skills"),
            },
            "generic": {
                "Project Manager": ("Project Manager", "../skills"),
            },
        }
        for profile, roles in expected.items():
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as tmp:
                actors = Path(tmp) / "external actor context" / "actors"
                shutil.copytree(PROFILES / profile / "skills", actors / "skills")
                for role, (actor_path, relpath) in roles.items():
                    context = actors / actor_path / "context.md"
                    context.parent.mkdir(parents=True)
                    context.write_text(self.render(profile, role, relpath), encoding="utf-8")
                    links = re.findall(r"\[[^\]]+\]\(([^)]+)\)", read(context))
                    self.assertTrue(links, role)
                    for link in links:
                        resolved = (context.parent / link).resolve()
                        self.assertTrue(resolved.is_relative_to((actors / "skills").resolve()), link)
                        self.assertTrue(resolved.is_file(), link)


class InstalledSkillResolutionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.target = Path(self.temp.name) / "project"
        self.runtime = Path(self.temp.name) / "actors" / "skills"
        self.target.mkdir()
        self.runtime.mkdir(parents=True)
        shutil.copytree(PROFILES / "tool-dev" / "skills", self.runtime, dirs_exist_ok=True)
        (self.target / "docs" / "_build" / "html" / "needs_id").mkdir(parents=True)
        (self.target / "docs" / "conf.py").write_text(
            'needs_from_toml = "../model/ontology.toml"\n', encoding="utf-8"
        )
        (self.target / "model").mkdir()
        (self.target / "model" / "ontology.toml").write_text(
            '[[needs.types]]\ndirective = "capability"\ntitle = "Capability"\nprefix = "C_"\n'
            'color = "#fff"\nstyle = "node"\n', encoding="utf-8"
        )
        need = '{"versions":{"":{"needs":{"ROOT":{"id":"ROOT","type":"capability","title":"Root","links":[],"links_back":[]}}}}}'
        (self.target / "docs" / "_build" / "html" / "needs_id" / "ROOT.json").write_text(need, encoding="utf-8")

    def run_script(self, skill, script, *args, project_root=None, cwd=None):
        command = [sys.executable, str(self.runtime / skill / "scripts" / script), *args]
        if project_root is not None:
            command.extend(["--project-root", str(project_root)])
        return subprocess.run(command, cwd=cwd or self.target, capture_output=True, text=True)

    def test_analysis_skills_resolve_cwd_and_explicit_override(self):
        commands = (
            ("syspilot.impact-python", "get_need_links.py", ("ROOT", "--flat", "--no-build")),
            ("syspilot.mece", "analyze_mece.py", ("ROOT", "--scope", "same-document")),
            ("syspilot.trace", "analyze_trace.py", ("ROOT", "--depth", "1")),
        )
        for skill, script, args in commands:
            with self.subTest(skill=skill):
                result = self.run_script(skill, script, *args)
                self.assertEqual(result.returncode, 0, result.stderr)
                outside = self.run_script(skill, script, *args, project_root=self.target, cwd=self.runtime)
                self.assertEqual(outside.returncode, 0, outside.stderr)

    def test_analysis_skills_fall_back_to_the_targets_workspace_skill(self):
        fallback_root = Path(self.temp.name) / "fallback-runtime"
        fallback_root.mkdir()
        impact_target = self.target / ".github" / "skills" / "syspilot.impact-python"
        shutil.copytree(PROFILES / "tool-dev" / "skills" / "syspilot.impact-python", impact_target)
        commands = (
            ("syspilot.mece", "analyze_mece.py", ("ROOT", "--scope", "same-document")),
            ("syspilot.trace", "analyze_trace.py", ("ROOT", "--depth", "1")),
        )
        for skill, script, args in commands:
            with self.subTest(skill=skill):
                shutil.copytree(PROFILES / "tool-dev" / "skills" / skill, fallback_root / skill)
                result = subprocess.run(
                    [sys.executable, str(fallback_root / skill / "scripts" / script), *args],
                    cwd=self.target,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(result.returncode, 0, result.stderr)


class InstalledStatisticsSkillTests(unittest.TestCase):
    """SYSP_VC_ACTOR_SKILLS_PLACEMENT_2 for both shipped profile packages."""

    def run_from_installed_skill(self, script, target, store):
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
        default = subprocess.run(command, cwd=target, capture_output=True, text=True)
        override = subprocess.run(
            command + ["--project-root", str(target)],
            cwd=script.parents[2],
            capture_output=True,
            text=True,
        )
        return default, override

    def test_statistics_script_uses_cwd_and_explicit_override_from_both_profiles(self):
        for profile in ("tool-dev", "generic"):
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as tmp:
                base = Path(tmp)
                target = base / "target project"
                runtime = base / "external actors" / "skills"
                target.mkdir()
                git(target, "init", "-q")
                commit(target, "seed.txt", "seed", "2026-01-02T09:00:00Z")
                store = base / "store.db"
                make_store(store, target, n_calls=2)
                installed = runtime / "syspilot.contract-statistics"
                shutil.copytree(
                    PROFILES / profile / "skills" / "syspilot.contract-statistics",
                    installed,
                )

                default, override = self.run_from_installed_skill(
                    installed / "scripts" / "contract_stats.py",
                    target,
                    store,
                )

                self.assertEqual(default.returncode, 0, default.stderr + default.stdout)
                self.assertEqual(override.returncode, 0, override.stderr + override.stdout)
                record = target / ".syspilot" / "stats" / "demo-stat.md"
                self.assertIn("| **Total** | 2 |", read(record))


if __name__ == "__main__":
    unittest.main()
