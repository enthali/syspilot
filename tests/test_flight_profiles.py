import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROFILES = ROOT / "profiles"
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
CONTRACTS = {
    "index.md",
    "contract-documents.md",
    "change.md",
    "release.md",
    "process-change.md",
}
SHARED = (
    "contracts/contract-documents.md",
    "instructions/syspilot.contract-handling.instructions.md",
    "skills/syspilot.contract-statistics",
)


def files(path):
    return {item.relative_to(path).as_posix() for item in path.rglob("*") if item.is_file()}


def text(path):
    return path.read_text(encoding="utf-8")


class ProfilePackageTests(unittest.TestCase):
    def test_manifest_and_required_layout_are_machine_valid(self):
        expected = {
            "tool-dev": {
                "scaffold": {"coding-guidelines.md", "docs-build.py", "model-considerations.md", "requirements.txt"},
                "skills": {
                    "syspilot.contract-statistics",
                    "syspilot.impact-python",
                    "syspilot.mece",
                    "syspilot.ontology",
                    "syspilot.trace",
                },
            },
            "generic": {
                "scaffold": {"coding-guidelines.md", "model-considerations.md"},
                "skills": {"syspilot.contract-statistics"},
            },
        }
        for name, layout in expected.items():
            folder = PROFILES / name
            manifest = tomllib.loads(text(folder / "profile.toml"))
            self.assertEqual(
                {key: manifest[key] for key in ("schema_version", "id", "entry", "card")},
                {
                    "schema_version": 1,
                    "id": name,
                    "entry": "setup-admin.md",
                    "card": "profile.md",
                },
            )
            self.assertTrue(manifest["title"] and manifest["summary"])
            self.assertTrue((folder / manifest["card"]).is_file())
            self.assertTrue((folder / manifest["entry"]).is_file())
            self.assertEqual(files(folder / "actors") - {"index.md"}, {f"{role}.md" for role in ROLES})
            self.assertEqual(files(folder / "seeds") - {"index.md"}, {f"{role}.md" for role in ROLES})
            self.assertEqual(files(folder / "contracts"), CONTRACTS)
            self.assertEqual({item.name for item in (folder / "scaffold").iterdir()}, layout["scaffold"])
            self.assertEqual({item.name for item in (folder / "skills").iterdir()}, layout["skills"])
        self.assertTrue((PROFILES / "tool-dev" / "ontology" / "ontology.toml").is_file())
        self.assertFalse((PROFILES / "generic" / "ontology").exists())

    def test_declared_shared_core_files_are_byte_identical(self):
        for relative in SHARED:
            left, right = PROFILES / "tool-dev" / relative, PROFILES / "generic" / relative
            if left.is_dir():
                self.assertEqual(files(left), files(right))
                for path in files(left):
                    self.assertEqual((left / path).read_bytes(), (right / path).read_bytes(), path)
            else:
                self.assertEqual(left.read_bytes(), right.read_bytes())

    def test_generic_has_no_sdd_obligations_or_runtime_gates(self):
        forbidden = (
            "Sphinx-Needs",
            "ontology.toml",
            "needs_from_toml",
            "syspilot.impact-python",
            "syspilot.mece",
            "syspilot.trace",
            "python ",
            " uv ",
            "docs-build.py",
            ".venv",
            "sphinx-build",
        )
        selected = [
            text(path)
            for folder in ("actors", "seeds", "contracts")
            for path in (PROFILES / "generic" / folder).glob("*.md")
        ]
        selected.append(text(PROFILES / "generic" / "setup-admin.md").lower())
        joined = "\n".join(selected)
        for token in forbidden:
            self.assertNotIn(token.lower(), joined.lower(), token)

    def test_seed_skill_links_are_role_scoped_and_resolvable(self):
        expected = {
            "tool-dev": {
                "Project Manager": ("../skills", {"syspilot.contract-statistics"}),
                "Architect": (
                    "../../skills",
                    {"syspilot.impact-python", "syspilot.ontology", "syspilot.mece", "syspilot.trace"},
                ),
                "Quality": ("../../skills", {"syspilot.mece", "syspilot.trace"}),
            },
            "generic": {
                "Project Manager": ("../skills", {"syspilot.contract-statistics"}),
            },
        }
        for profile, role_expectations in expected.items():
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as tmp:
                actors = Path(tmp) / "actor context" / "actors"
                skills = actors / "skills"
                shutil.copytree(PROFILES / profile / "skills", skills)
                linked_roles = set()
                for role in ROLES:
                    links = re.findall(
                        r"\[([^\]]+)\]\(([^)]+)\)",
                        text(PROFILES / profile / "seeds" / f"{role}.md"),
                    )
                    if not links:
                        continue
                    linked_roles.add(role)
                    relpath, names = role_expectations[role]
                    context_parent = (
                        actors / "Crew1" / role
                        if relpath == "../../skills"
                        else actors / role
                    )
                    self.assertEqual({name for name, _ in links}, names)
                    for name, target in links:
                        self.assertEqual(target, f"{{skills relpath}}/{name}/SKILL.md")
                        rendered = target.replace("{skills relpath}", relpath)
                        self.assertEqual(
                            (context_parent / rendered).resolve(),
                            (skills / name / "SKILL.md").resolve(),
                        )
                self.assertEqual(linked_roles, set(role_expectations))

    def test_profile_skill_commands_never_target_workspace_global_paths(self):
        for profile in ("tool-dev", "generic"):
            for skill_file in (PROFILES / profile / "skills").rglob("SKILL.md"):
                scripts = list(skill_file.parent.glob("scripts/*.py"))
                if not scripts:
                    continue
                blocks = "\n".join(
                    re.findall(r"```(?:powershell|text)?\n(.*?)```", text(skill_file), re.S)
                ).replace("\\", "/")
                self.assertNotIn(".github/skills/", blocks, skill_file)
                self.assertTrue(all(script.name in blocks for script in scripts), skill_file)
                self.assertIn("<jarvis-actors-folder>/skills/", blocks, skill_file)


class InstalledSkillTests(unittest.TestCase):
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
        need = {
            "id": "ROOT",
            "type": "capability",
            "title": "Root",
            "links": [],
            "links_back": [],
        }
        (self.target / "docs" / "_build" / "html" / "needs_id" / "ROOT.json").write_text(
            json.dumps({"versions": {"": {"needs": {"ROOT": need}}}}),
            encoding="utf-8",
        )

    def run_skill(self, skill, script, args, override=False):
        command = [sys.executable, str(self.runtime / skill / "scripts" / script), *args]
        cwd = self.target
        if override:
            command.extend(["--project-root", str(self.target)])
            cwd = self.runtime
        return subprocess.run(command, cwd=cwd, capture_output=True, text=True)

    def test_analysis_skills_resolve_cwd_and_explicit_override(self):
        commands = (
            ("syspilot.impact-python", "get_need_links.py", ("ROOT", "--flat", "--no-build")),
            ("syspilot.mece", "analyze_mece.py", ("ROOT", "--scope", "same-document")),
            ("syspilot.trace", "analyze_trace.py", ("ROOT", "--depth", "1")),
        )
        for skill, script, args in commands:
            with self.subTest(skill=skill):
                self.assertEqual(self.run_skill(skill, script, args).returncode, 0)
                self.assertEqual(self.run_skill(skill, script, args, override=True).returncode, 0)

    def test_workspace_fallback_is_used_only_when_sibling_is_absent(self):
        fallback = self.target / ".github" / "skills" / "syspilot.impact-python"
        fallback.parent.mkdir(parents=True)
        shutil.copytree(
            PROFILES / "tool-dev" / "skills" / "syspilot.impact-python",
            fallback,
        )
        isolated = Path(self.temp.name) / "isolated"
        isolated.mkdir()
        for skill, script, args in (
            ("syspilot.mece", "analyze_mece.py", ("ROOT", "--scope", "same-document")),
            ("syspilot.trace", "analyze_trace.py", ("ROOT", "--depth", "1")),
        ):
            installed = isolated / skill
            shutil.copytree(PROFILES / "tool-dev" / "skills" / skill, installed)
            result = subprocess.run(
                [sys.executable, str(installed / "scripts" / script), *args],
                cwd=self.target,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
