import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

import yaml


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
    "update.md",
    "release.md",
    "process-change.md",
    "model-considerations.md",
}
MIGRATION_CONTRACT = "migration.md"
MODEL_CONSIDERATIONS = "model-considerations.md"
GENERIC_MIGRATION_SKILL = "syspilot.migration-map"
PARALLEL_INTEGRATION_SKILL = "syspilot.parallel-change-integration"
RETRO_SKILL = "syspilot.retro"
ROOT_CAUSE_SKILL = "syspilot.root-cause"
GENERIC = PROFILES / "generic"
MIGRATION_SCRIPT = GENERIC / "skills" / GENERIC_MIGRATION_SKILL / "scripts" / "migration_map.py"
CHECK_MIGRATION_SCRIPT = (
    GENERIC / "skills" / GENERIC_MIGRATION_SKILL / "scripts" / "check_migration_contract.py"
)
GENERIC_SETUP = GENERIC / "setup-admin.md"
GENERIC_MIGRATION = GENERIC / "contracts" / MIGRATION_CONTRACT
SHARED = (
    "contracts/contract-documents.md",
    "instructions/syspilot.contract-handling.instructions.md",
    "skills/syspilot.contract-statistics",
)


def files(path):
    return {item.relative_to(path).as_posix() for item in path.rglob("*") if item.is_file()}


def text(path):
    return path.read_text(encoding="utf-8")


def definition(value, name):
    marker = f"- **{name}:**"
    body = value.split(marker, 1)[1].split("\n- **", 1)[0]
    return " ".join(body.split())


def unescaped_pipes(value):
    count = 0
    for index, character in enumerate(value):
        if character != "|":
            continue
        preceding = 0
        cursor = index - 1
        while cursor >= 0 and value[cursor] == "\\":
            preceding += 1
            cursor -= 1
        if preceding % 2 == 0:
            count += 1
    return count


class ProfilePackageTests(unittest.TestCase):
    def test_manifest_and_required_layout_are_machine_valid(self):
        expected = {
            "tool-dev": {
                "scaffold": {"coding-guidelines.md", "docs-build.py", "requirements.txt"},
                "skills": {
                    "syspilot.contract-statistics",
                    "syspilot.impact-python",
                    "syspilot.mece",
                    "syspilot.naming-conventions",
                    "syspilot.need-authoring",
                    "syspilot.needs-check",
                    "syspilot.ontology",
                    PARALLEL_INTEGRATION_SKILL,
                    RETRO_SKILL,
                    ROOT_CAUSE_SKILL,
                    "syspilot.trace",
                },
            },
            "generic": {
                "scaffold": {"coding-guidelines.md"},
                "skills": {
                    "syspilot.contract-statistics",
                    GENERIC_MIGRATION_SKILL,
                    PARALLEL_INTEGRATION_SKILL,
                    RETRO_SKILL,
                    ROOT_CAUSE_SKILL,
                },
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
            expected_contracts = CONTRACTS | {MIGRATION_CONTRACT} if name == "generic" else CONTRACTS
            self.assertEqual(files(folder / "contracts"), expected_contracts)
            self.assertEqual(
                manifest["contracts"],
                [
                    "contract-documents.md",
                    "change.md",
                    "update.md",
                    "release.md",
                    "process-change.md",
                    *([MIGRATION_CONTRACT] if name == "generic" else []),
                    MODEL_CONSIDERATIONS,
                ],
            )
            registry = text(folder / "contracts" / "index.md")
            toctree = re.search(r"(?ms)^```\{toctree\}\s*\n(.*?)^```", registry)
            self.assertIsNotNone(toctree)
            entries = [
                line.strip() for line in toctree.group(1).splitlines()
                if line.strip() and not line.strip().startswith(":")
            ]
            self.assertEqual(entries, [Path(contract).stem for contract in manifest["contracts"]])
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

    def test_setup_admin_installation_and_baseline_match_profile_sources(self):
        for profile in ("tool-dev", "generic"):
            with self.subTest(profile=profile):
                folder = PROFILES / profile
                manifest = tomllib.loads(text(folder / "profile.toml"))
                setup = text(folder / "setup-admin.md")
                installation = definition(setup, "Installation")
                baseline = definition(setup, "Baseline")

                sentences = re.split(r"(?<=\.)\s+", installation)
                actor_skill_sentence = next(
                    (
                        sentence for sentence in sentences
                        if "`<jarvis-actors-folder>/skills/`" in sentence
                    ),
                    "",
                )
                workspace_skill_sentence = next(
                    (
                        sentence for sentence in sentences
                        if "`.github/skills/`" in sentence
                    ),
                    "",
                )
                self.assertRegex(
                    actor_skill_sentence,
                    r"(?i)\binstall\b.*\ball profile skills\b",
                )
                self.assertRegex(
                    workspace_skill_sentence,
                    r"(?i)\b(?:no|zero)\b.*\bprofile skills\b",
                )

                baseline_tokens = set(re.findall(r"`([^`]+)`", baseline))
                self.assertIn(".syspilot/project.toml", baseline_tokens)
                self.assertIn(f'flight_profile = "{profile}"', baseline_tokens)
                self.assertIn("baseline_status", baseline_tokens)

                if profile != "generic":
                    continue

                for placeholder in (
                    "{integration branch}",
                    "{release branch}",
                ):
                    expected = {
                        contract
                        for contract in manifest["contracts"]
                        if placeholder in text(folder / "contracts" / contract)
                    }
                    marker = f"`{placeholder}`"
                    self.assertIn(marker, installation)
                    remainder = installation.split(marker, 1)[1]
                    boundary = re.search(r"\s+and `\{|\;", remainder)
                    declaration = (
                        remainder[:boundary.start()]
                        if boundary
                        else remainder
                    )
                    actual = set(re.findall(r"`([^`]+\.md)`", declaration))
                    self.assertEqual(actual, expected, placeholder)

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
                "Project Manager": (
                    "../skills",
                    {
                        "syspilot.contract-statistics",
                        PARALLEL_INTEGRATION_SKILL,
                        RETRO_SKILL,
                        ROOT_CAUSE_SKILL,
                    },
                ),
                "Architect": (
                    "../../skills",
                    {
                        "syspilot.impact-python",
                        "syspilot.ontology",
                        "syspilot.mece",
                        "syspilot.trace",
                        "syspilot.need-authoring",
                        "syspilot.naming-conventions",
                        ROOT_CAUSE_SKILL,
                    },
                ),
                "Developer": ("../../skills", {ROOT_CAUSE_SKILL}),
                "Quality": (
                    "../../skills",
                    {
                        "syspilot.mece",
                        "syspilot.trace",
                        "syspilot.need-authoring",
                        "syspilot.naming-conventions",
                    },
                ),
            },
            "generic": {
                "Project Manager": (
                    "../skills",
                    {
                        "syspilot.contract-statistics",
                        PARALLEL_INTEGRATION_SKILL,
                        RETRO_SKILL,
                        ROOT_CAUSE_SKILL,
                    },
                ),
                "Architect": ("../../skills", {GENERIC_MIGRATION_SKILL, ROOT_CAUSE_SKILL}),
                "Developer": ("../../skills", {GENERIC_MIGRATION_SKILL, ROOT_CAUSE_SKILL}),
                "Quality": ("../../skills", {GENERIC_MIGRATION_SKILL}),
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

    def test_retro_skill_is_markdown_only_and_identical_across_profiles(self):
        skills = [
            PROFILES / profile / "skills" / RETRO_SKILL / "SKILL.md"
            for profile in ("tool-dev", "generic")
        ]
        self.assertEqual(skills[0].read_bytes(), skills[1].read_bytes())
        for skill in skills:
            self.assertEqual(
                {path.relative_to(skill.parent).as_posix() for path in skill.parent.rglob("*") if path.is_file()},
                {"SKILL.md"},
            )
            value = text(skill)
            self.assertRegex(value, r"(?m)^name: syspilot\.retro$")

    def test_parallel_change_integration_skill_is_markdown_only_and_identical_across_profiles(self):
        skills = [
            PROFILES / profile / "skills" / PARALLEL_INTEGRATION_SKILL / "SKILL.md"
            for profile in ("tool-dev", "generic")
        ]
        self.assertEqual(skills[0].read_bytes(), skills[1].read_bytes())
        for skill in skills:
            self.assertEqual(
                {path.relative_to(skill.parent).as_posix() for path in skill.parent.rglob("*") if path.is_file()},
                {"SKILL.md"},
            )
            value = text(skill)
            match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", value, re.S)
            self.assertIsNotNone(match, f"missing leading YAML frontmatter in {skill}")
            frontmatter = yaml.safe_load(match.group(1))
            self.assertIsInstance(frontmatter, dict, skill)
            self.assertEqual(frontmatter.get("name"), PARALLEL_INTEGRATION_SKILL)
            self.assertIsInstance(frontmatter.get("description"), str)
            self.assertTrue(frontmatter["description"].strip())

    def test_shipped_skill_frontmatter_excludes_internal_ids(self):
        internal_id = re.compile(r"\b(?:REQ|DES)_[A-Z0-9_]+")
        forbidden_keys = {"requirements", "design"}

        def assert_clean(node, skill):
            if isinstance(node, dict):
                for key, val in node.items():
                    key_str = str(key)
                    self.assertNotIn(key_str, forbidden_keys, f"forbidden key {key_str!r} in {skill}")
                    self.assertIsNone(
                        internal_id.search(key_str),
                        f"internal ID in frontmatter key {key_str!r} in {skill}",
                    )
                    assert_clean(val, skill)
            elif isinstance(node, list):
                for item in node:
                    assert_clean(item, skill)
            elif isinstance(node, str):
                self.assertIsNone(
                    internal_id.search(node),
                    f"internal ID in frontmatter value {node!r} in {skill}",
                )

        skill_files = sorted(
            [
                *PROFILES.rglob("SKILL.md"),
                *(ROOT / ".github" / "skills").rglob("SKILL.md"),
            ]
        )
        self.assertTrue(skill_files)
        for skill in skill_files:
            value = text(skill)
            match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", value, re.S)
            self.assertIsNotNone(match, f"missing leading YAML frontmatter in {skill}")
            frontmatter = yaml.safe_load(match.group(1))
            self.assertIsInstance(frontmatter, dict, skill)
            assert_clean(frontmatter, skill)

    def test_root_cause_skill_is_markdown_only_and_identical_across_profiles(self):
        skills = [
            PROFILES / profile / "skills" / ROOT_CAUSE_SKILL / "SKILL.md"
            for profile in ("tool-dev", "generic")
        ]
        self.assertEqual(skills[0].read_bytes(), skills[1].read_bytes())
        self.assertFalse((ROOT / ".github" / "skills" / ROOT_CAUSE_SKILL).exists())
        for skill in skills:
            self.assertEqual(
                {path.relative_to(skill.parent).as_posix() for path in skill.parent.rglob("*") if path.is_file()},
                {"SKILL.md"},
            )
            value = text(skill)
            match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", value, re.S)
            self.assertIsNotNone(match, f"missing leading YAML frontmatter in {skill}")
            frontmatter = yaml.safe_load(match.group(1))
            self.assertIsInstance(frontmatter, dict, skill)
            self.assertEqual(frontmatter.get("name"), ROOT_CAUSE_SKILL)
            self.assertIsInstance(frontmatter.get("description"), str)
            self.assertTrue(frontmatter["description"].strip())

    def test_need_authoring_skill_is_markdown_only_and_tool_dev_scoped(self):
        skill_dir = PROFILES / "tool-dev" / "skills" / "syspilot.need-authoring"
        self.assertEqual(
            {path.relative_to(skill_dir).as_posix() for path in skill_dir.rglob("*") if path.is_file()},
            {"SKILL.md"},
        )
        self.assertFalse((PROFILES / "generic" / "skills" / "syspilot.need-authoring").exists())
        self.assertFalse((ROOT / ".github" / "skills" / "syspilot.need-authoring").exists())
        value = text(skill_dir / "SKILL.md")
        self.assertRegex(value, r"(?m)^name: syspilot\.need-authoring$")
        self.assertRegex(value, r"(?m)^group: authoring$")
        for need_type in ("`story`", "`req`", "`design`", "`ac`", "`vc`", "`doc`"):
            self.assertIn(need_type, value)
        for role in ("Quality", "Tester"):
            seed = text(PROFILES / "tool-dev" / "seeds" / f"{role}.md")
            self.assertIn("`syspilot.needs-check`", seed)
            self.assertIn("`{skills relpath}/syspilot.needs-check/SKILL.md`", seed)
            self.assertNotIn("[syspilot.needs-check](", seed)

    def test_naming_conventions_skill_is_markdown_only_and_tool_dev_scoped(self):
        skill_dir = PROFILES / "tool-dev" / "skills" / "syspilot.naming-conventions"
        self.assertEqual(
            {path.relative_to(skill_dir).as_posix() for path in skill_dir.rglob("*") if path.is_file()},
            {"SKILL.md"},
        )
        self.assertFalse((PROFILES / "generic" / "skills" / "syspilot.naming-conventions").exists())
        self.assertFalse((ROOT / ".github" / "skills" / "syspilot.naming-conventions").exists())
        value = text(skill_dir / "SKILL.md")
        self.assertRegex(value, r"(?m)^name: syspilot\.naming-conventions$")
        self.assertRegex(value, r"(?m)^group: authoring$")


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


class GenericMigrationMapCliTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def write(self, relative, content=b"content"):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, str):
            content = content.encode("utf-8")
        path.write_bytes(content)
        return path

    def run_map(self, data, *args, project_root=None, cwd=None):
        map_path = self.write("map.json", json.dumps(data).encode("utf-8"))
        command = [sys.executable, str(MIGRATION_SCRIPT), str(map_path)]
        if project_root is not None:
            command.extend(["--project-root", str(project_root)])
        command.extend(args)
        return subprocess.run(
            command,
            cwd=cwd or self.root,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )

    def test_dag_waves_lexical_ties_status_and_ready_are_deterministic(self):
        self.write("src/a.c")
        self.write("src/b.c")
        self.write("src/c.c")
        self.write("target/a.c", b"\xff\x00")
        self.write("target/b.c", b"")
        self.write("target/c.c", b" \n")
        data = {
            "units": [
                {"id": "c", "source": "src/c.c", "target": "target/c.c", "deps": ["a"]},
                {"id": "b", "source": "src/b.c", "target": "target/b.c", "deps": ["a"]},
                {"id": "a", "source": "src/a.c", "target": "target/a.c"},
            ]
        }
        result = self.run_map(data, "--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["batches"], [
            {"cyclic": False, "units": ["a"], "wave": 0},
            {"cyclic": False, "units": ["b"], "wave": 1},
            {"cyclic": False, "units": ["c"], "wave": 1},
        ])
        self.assertEqual(
            [(item["id"], item["wave"], item["status"], item["ready"]) for item in report["manifest"]],
            [("a", 0, "done", False), ("b", 1, "empty", True), ("c", 1, "empty", True)],
        )
        self.assertEqual(report["summary"]["done"], 1)
        self.assertEqual(report["summary"]["ready"], 2)

    def test_cycles_are_tarjan_components_and_external_dependencies_gate_ready(self):
        for name in ("root", "left", "right"):
            self.write(f"src/{name}.c")
        self.write("target/root.c")
        units = {
            "units": [
                {"id": "right", "source": "src/right.c", "target": "target/right.c", "deps": ["left"]},
                {"id": "left", "source": "src/left.c", "target": "target/left.c", "deps": ["right", "root"]},
                {"id": "root", "source": "src/root.c", "target": "target/root.c"},
            ]
        }
        first = self.run_map(units, "--format", "json")
        self.assertEqual(first.returncode, 0, first.stderr)
        report = json.loads(first.stdout)
        self.assertEqual(report["batches"][1], {"cyclic": True, "units": ["left", "right"], "wave": 1})
        self.assertEqual([item["cyclic"] for item in report["manifest"][:2]], [True, True])
        self.assertEqual([item["ready"] for item in report["manifest"][:2]], [True, True])
        second = self.run_map(units, "--format", "json")
        self.assertEqual(first.stdout, second.stdout)
        (self.root / "target" / "root.c").unlink()
        blocked = self.run_map(units, "--format", "json")
        self.assertEqual([item["ready"] for item in json.loads(blocked.stdout)["manifest"][:2]], [False, False])

    def test_status_uses_all_targets_and_reports_missing_empty_and_done(self):
        for unit in ("done", "empty", "missing"):
            self.write(f"src/{unit}.c")
        self.write("out/done-a", b"\x80")
        self.write("out/done-b", b"ok")
        self.write("out/empty-a", b"ok")
        self.write("out/empty-b", b"\t\n")
        data = {
            "units": [
                {"id": "done", "source": "src/done.c", "target": ["out/done-a", "out/done-b"]},
                {"id": "empty", "source": "src/empty.c", "target": ["out/empty-a", "out/empty-b"]},
                {"id": "missing", "source": "src/missing.c", "target": "out/missing"},
            ]
        }
        result = self.run_map(data, "--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        manifest = {item["id"]: item for item in json.loads(result.stdout)["manifest"]}
        self.assertEqual({key: item["status"] for key, item in manifest.items()}, {
            "done": "done",
            "empty": "empty",
            "missing": "missing",
        })

    def test_markdown_and_require_done_contract(self):
        self.write("src/a.c")
        data = {"units": [{"id": "a", "source": "src/a.c", "target": "out/a.c"}]}
        markdown = self.run_map(data)
        self.assertEqual(markdown.returncode, 0, markdown.stderr)
        self.assertIn("| Wave | Units | Cyclic |", markdown.stdout)
        self.assertIn("| a | src/a.c | out/a.c |", markdown.stdout)
        incomplete = self.run_map(data, "--require-done")
        self.assertEqual(incomplete.returncode, 1)
        self.write("out/a.c")
        complete = self.run_map(data, "--require-done", "--format", "json")
        self.assertEqual(complete.returncode, 0, complete.stderr)

    def test_markdown_escapes_supported_table_delimiters_without_extra_cells(self):
        unit_id = "module|adapter\nversion"
        source = "src/module.c"
        target = r"out\module.c"
        self.write(source)
        result = self.run_map(
            {"units": [{"id": unit_id, "source": source, "target": target}]},
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        manifest_line = next(
            line for line in result.stdout.splitlines()
            if line.startswith("| module\\|adapter<br>version |")
        )
        batch_line = next(line for line in result.stdout.splitlines() if line.endswith("| no |"))
        self.assertEqual(unescaped_pipes(manifest_line), 8)
        self.assertEqual(unescaped_pipes(batch_line), 4)
        self.assertIn("module\\|adapter<br>version", manifest_line)
        self.assertIn("src/module.c", manifest_line)
        self.assertIn(r"out\\module.c", manifest_line)

    def test_deep_valid_dependency_chain_does_not_recurse(self):
        count = 1100
        units = []
        for index in range(count):
            self.write(f"src/{index}.c")
            unit = {"id": f"u{index:04d}", "source": f"src/{index}.c", "target": f"out/{index}.c"}
            if index:
                unit["deps"] = [f"u{index - 1:04d}"]
            units.append(unit)
        result = self.run_map({"units": units}, "--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["manifest"][-1]["wave"], count - 1)
        self.assertEqual(report["summary"]["batches"], count)

    def test_project_root_defaults_to_cwd_and_can_be_overridden(self):
        other = self.root / "other"
        other.mkdir()
        self.write("src/from-cwd.c")
        (other / "src").mkdir()
        (other / "src" / "from-option.c").write_text("source", encoding="utf-8")
        cwd_result = self.run_map(
            {"units": [{"id": "cwd", "source": "src/from-cwd.c", "target": "out/cwd"}]},
            "--format", "json",
        )
        option_result = self.run_map(
            {"units": [{"id": "option", "source": "src/from-option.c", "target": "out/option"}]},
            "--format", "json", project_root=other,
        )
        self.assertEqual(json.loads(cwd_result.stdout)["project_root"], str(self.root.resolve()))
        self.assertEqual(json.loads(option_result.stdout)["project_root"], str(other.resolve()))

    def test_invalid_inputs_fail_with_stderr(self):
        self.write("src/a.c")
        valid = {"id": "a", "source": "src/a.c", "target": "out/a.c"}
        cases = [
            ("malformed", "{", None),
            ("empty units", {"units": []}, None),
            ("duplicate id", {"units": [valid, valid]}, "duplicate unit id"),
            ("unknown dependency", {"units": [{**valid, "deps": ["missing"]}]}, "unknown dependency"),
            ("self dependency", {"units": [{**valid, "deps": ["a"]}]}, "itself"),
            ("missing source", {"units": [{**valid, "source": "missing.c"}]}, "source file does not exist"),
            ("absolute path", {"units": [{**valid, "target": str(self.root / "out")}]}, "absolute path"),
            ("escaping path", {"units": [{**valid, "target": "../out"}]}, "escapes project root"),
        ]
        for label, data, diagnostic in cases:
            with self.subTest(label=label):
                if label == "malformed":
                    map_path = self.write("map.json", data)
                    result = subprocess.run(
                        [sys.executable, str(MIGRATION_SCRIPT), str(map_path), "--project-root", str(self.root)],
                        capture_output=True, text=True, encoding="utf-8",
                    )
                else:
                    result = self.run_map(data, "--format", "json")
                self.assertNotEqual(result.returncode, 0)
                self.assertTrue(result.stderr.strip())
                if diagnostic:
                    self.assertIn(diagnostic, result.stderr)

    def test_allow_empty_controls_done_missing_empty_and_validation(self):
        self.write("src/pkg.py")
        self.write("src/other.py")
        self.write("out/pkg/__init__.py", b"")
        self.write("out/pkg/py.typed", b" \n")
        self.write("out/pkg/mod.py", b"x = 1\n")
        self.write("out/other.py", b"")

        # Declared empty targets mark unit done and allow --require-done exit 0
        ok_data = {
            "units": [
                {
                    "id": "pkg",
                    "source": "src/pkg.py",
                    "target": ["out/pkg/__init__.py", "out/pkg/py.typed", "out/pkg/mod.py"],
                    "allow_empty": ["out/pkg/py.typed", "out/pkg/__init__.py"],
                }
            ]
        }
        ok = self.run_map(ok_data, "--format", "json", "--require-done")
        self.assertEqual(ok.returncode, 0, ok.stderr)
        manifest = json.loads(ok.stdout)["manifest"][0]
        self.assertEqual(manifest["status"], "done")
        self.assertEqual(manifest["allow_empty"], ["out/pkg/__init__.py", "out/pkg/py.typed"])

        # Missing declared-empty target still reports missing and blocks --require-done
        (self.root / "out" / "pkg" / "py.typed").unlink()
        missing = self.run_map(ok_data, "--format", "json", "--require-done")
        self.assertEqual(missing.returncode, 1)
        self.assertEqual(json.loads(missing.stdout)["manifest"][0]["status"], "missing")
        self.write("out/pkg/py.typed", b"")

        # Undeclared empty target still reports empty and blocks --require-done
        undeclared = {
            "units": [
                {
                    "id": "other",
                    "source": "src/other.py",
                    "target": "out/other.py",
                    "allow_empty": [],
                }
            ]
        }
        emp = self.run_map(undeclared, "--format", "json", "--require-done")
        self.assertEqual(emp.returncode, 1)
        self.assertEqual(json.loads(emp.stdout)["manifest"][0]["status"], "empty")

        # Invalid allow_empty declarations fail with exit 2
        bad_cases = [
            ("out-of-unit", {"allow_empty": "out/other.py"}, "not a declared target"),
            ("duplicate", {"allow_empty": ["out/pkg/py.typed", "out/pkg/py.typed"]}, "duplicate path"),
            ("escaping", {"allow_empty": "../escape.py"}, "escapes project root"),
            ("absolute", {"allow_empty": str(self.root / "out/pkg/py.typed")}, "absolute path"),
            ("non-string", {"allow_empty": [123]}, "string or string list"),
            ("explicit-null", {"allow_empty": None}, "string or string list"),
        ]
        base = {
            "id": "pkg",
            "source": "src/pkg.py",
            "target": ["out/pkg/__init__.py", "out/pkg/py.typed"],
        }
        for label, extra, expected_msg in bad_cases:
            with self.subTest(allow_empty_case=label):
                res = self.run_map({"units": [{**base, **extra}]})
                self.assertEqual(res.returncode, 2, res.stdout + res.stderr)
                self.assertIn(expected_msg, res.stderr)


class CheckMigrationContractCliTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.installed = self.root / "actors" / "skills" / GENERIC_MIGRATION_SKILL
        shutil.copytree(GENERIC / "skills" / GENERIC_MIGRATION_SKILL, self.installed)
        self.script = self.installed / "scripts" / "check_migration_contract.py"
        self.project = self.root / "repo"
        self.project.mkdir()

    def tearDown(self):
        self.temp.cleanup()

    def write_contract(self, rel, *, current_resp="Quality@Crew1", last_to="Quality@Crew1", goals=None):
        rows = goals or [
            ("Intent & Release", "User", "checked @ 1234567"),
            ("Port", "Quality", "done @ abcdef1"),
            ("Closure", "—", "open"),
        ]
        lines = [
            "# Migration Contract: Demo",
            "",
            f"**Current responsibility:** {current_resp}<br>",
            "",
            "## Handover log",
            "",
            "| Date-Time | From Actor | To Actor | Note |",
            "|---|---|---|---|",
            f"| 2026-12-23 10:00 | Developer@Crew1 | {last_to} | Handing over. |",
            "",
            "## Goals",
            "",
            "| Goal | Owner | Oracle | Checked by | Status |",
            "|---|---|---|---|---|",
        ]
        for goal, checker, status in rows:
            lines.append(f"| **{goal}** | Owner | Oracle | {checker} | {status} |")
        path = self.project / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return path

    def run_check(self, contract_path, *args, cwd=None):
        return subprocess.run(
            [sys.executable, str(self.script), str(contract_path), *args],
            cwd=cwd or self.project,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )

    def test_valid_handoff_reopened_na_and_consult(self):
        contract = self.write_contract(
            "docs/changes/migration-demo.md",
            goals=[
                ("Intent & Release", "User", "checked @ 1234567"),
                ("Port", "Quality", "reopened"),
                ("Docs", "Quality", "n/a (internal only)"),
                ("Closure", "—", "done @ abcdef1"),
            ],
        )
        ok = self.run_check(contract, "--recipient", "Quality@Crew1")
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)

        # consult ignores mismatched recipient and Handover log To Actor
        consult_contract = self.write_contract(
            "docs/changes/migration-consult.md",
            current_resp="Developer@Crew1",
            last_to="Architect@Crew1",
        )
        consult = self.run_check(consult_contract, "--kind", "consult", "--recipient", "Research@")
        self.assertEqual(consult.returncode, 0, consult.stdout + consult.stderr)

    def test_handoff_and_status_violations_report_field_and_action(self):
        contract = self.write_contract(
            "docs/changes/migration-bad.md",
            current_resp="Developer@Crew1",
            last_to="Tester@Crew1",
            goals=[
                ("Port", "Quality", "done @ short"),
                ("Review", "Quality", "checked"),
                ("Closure", "—", "checked @ abcdef1"),
            ],
        )
        res = self.run_check(contract, "--recipient", "Quality@Crew1")
        self.assertEqual(res.returncode, 1)
        self.assertIn("Current responsibility", res.stdout)
        self.assertIn("Handover log To Actor", res.stdout)
        self.assertIn("Goal 'Port' Status", res.stdout)
        self.assertIn("Goal 'Review' Status", res.stdout)
        self.assertIn("Goal 'Closure' Checked by", res.stdout)

    def test_transitions_with_previous_and_base_git_ref(self):
        prev = self.write_contract(
            "prev.md",
            goals=[
                ("Alpha", "Quality", "open"),
                ("Beta", "Quality", "reopened"),
                ("Gamma", "Quality", "done @ 1111111"),
            ],
        )
        curr = self.write_contract(
            "docs/changes/migration-demo.md",
            goals=[
                ("Alpha", "Quality", "checked @ 2222222"),
                ("Beta", "Quality", "checked @ 2222222"),
                ("Gamma", "Quality", "checked @ 2222222"),
            ],
        )
        res_prev = self.run_check(curr, "--previous", str(prev))
        self.assertEqual(res_prev.returncode, 1)
        self.assertIn("Goal 'Alpha' Status transition", res_prev.stdout)
        self.assertIn("Goal 'Beta' Status transition", res_prev.stdout)
        self.assertNotIn("Goal 'Gamma'", res_prev.stdout)

        # --base <git-ref> against a committed snapshot in a temp git repo
        subprocess.run(["git", "init", "-b", "main"], cwd=self.project, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.email", "t@example.com"], cwd=self.project, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.name", "Tester"], cwd=self.project, check=True, capture_output=True)
        self.write_contract(
            "docs/changes/migration-git.md",
            goals=[("Gamma", "Quality", "done @ 1111111")],
        )
        subprocess.run(["git", "add", "."], cwd=self.project, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "base"], cwd=self.project, check=True, capture_output=True)
        updated = self.write_contract(
            "docs/changes/migration-git.md",
            goals=[("Gamma", "Quality", "checked @ 2222222")],
        )
        res_base_ok = self.run_check(
            "docs/changes/migration-git.md",
            "--project-root", str(self.project),
            "--base", "HEAD",
            cwd=self.root,
        )
        self.assertEqual(res_base_ok.returncode, 0, res_base_ok.stdout + res_base_ok.stderr)

        # Invalid jump open -> checked against HEAD fails with exit 1
        self.write_contract(
            "docs/changes/migration-git.md",
            goals=[("Gamma", "Quality", "open")],
        )
        subprocess.run(["git", "add", "."], cwd=self.project, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "reopen"], cwd=self.project, check=True, capture_output=True)
        self.write_contract(
            "docs/changes/migration-git.md",
            goals=[("Gamma", "Quality", "checked @ 3333333")],
        )
        res_base_bad = self.run_check(updated, "--base", "HEAD")
        self.assertEqual(res_base_bad.returncode, 1)
        self.assertIn("Status transition", res_base_bad.stdout)

    def test_operational_errors_exit_2_with_stderr(self):
        missing = self.run_check(self.project / "does-not-exist.md")
        self.assertEqual(missing.returncode, 2)
        self.assertTrue(missing.stderr.strip())

        valid = self.write_contract("docs/changes/migration-ok.md")
        both = self.run_check(valid, "--previous", str(valid), "--base", "HEAD")
        self.assertEqual(both.returncode, 2)
        self.assertIn("mutually exclusive", both.stderr)

        no_goals = self.project / "no-goals.md"
        no_goals.write_text("# Migration Contract: Bad\n\n**Current responsibility:** Quality@Crew1\n", encoding="utf-8")
        res_bad = self.run_check(no_goals)
        self.assertEqual(res_bad.returncode, 2)
        self.assertIn("## Goals", res_bad.stderr)

        # Populated but unparseable Handover log fails exit 2; valid empty table passes
        broken_log = self.project / "broken-log.md"
        broken_log.write_text(
            "\n".join([
                "# Migration Contract: Broken Log",
                "",
                "**Current responsibility:** Quality@Crew1",
                "",
                "## Handover log",
                "",
                "| Date-Time | From Actor | To Actor | Note |",
                "BROKEN",
                "| 2026-12-23 10:00 | Developer@Crew1 | Tester@Crew1 | Mismatch |",
                "",
                "## Goals",
                "",
                "| Goal | Owner | Oracle | Checked by | Status |",
                "|---|---|---|---|---|",
                "| **Port** | Developer | Oracle | Quality | open |",
            ]) + "\n",
            encoding="utf-8",
        )
        res_broken = self.run_check(broken_log)
        self.assertEqual(res_broken.returncode, 2)
        self.assertIn("Handover log", res_broken.stderr)

        empty_log = self.project / "empty-log.md"
        empty_log.write_text(
            "\n".join([
                "# Migration Contract: Empty Log",
                "",
                "**Current responsibility:** Quality@Crew1",
                "",
                "## Handover log",
                "",
                "| Date-Time | From Actor | To Actor | Note |",
                "|---|---|---|---|",
                "",
                "## Goals",
                "",
                "| Goal | Owner | Oracle | Checked by | Status |",
                "|---|---|---|---|---|",
                "| **Port** | Developer | Oracle | Quality | open |",
            ]) + "\n",
            encoding="utf-8",
        )
        res_empty = self.run_check(empty_log)
        self.assertEqual(res_empty.returncode, 0, res_empty.stdout + res_empty.stderr)

        # Duplicate Goal names in prior Contract fail exit 2 instead of overwriting
        dup_prev = self.write_contract(
            "dup-prev.md",
            goals=[
                ("Gamma", "Quality", "open"),
                ("Gamma", "Quality", "done @ 1111111"),
            ],
        )
        curr = self.write_contract(
            "curr-after-dup.md",
            goals=[("Gamma", "Quality", "checked @ 2222222")],
        )
        res_dup = self.run_check(curr, "--previous", str(dup_prev))
        self.assertEqual(res_dup.returncode, 2)
        self.assertIn("duplicate Goal", res_dup.stderr)

        # Invalid UTF-8 bytes in --base prior Contract fail exit 2 without traceback
        bin_repo = self.root / "bin-repo"
        (bin_repo / "docs" / "changes").mkdir(parents=True)
        subprocess.run(["git", "init", "-b", "main"], cwd=bin_repo, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.email", "t@example.com"], cwd=bin_repo, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.name", "Tester"], cwd=bin_repo, check=True, capture_output=True)
        bin_contract = bin_repo / "docs" / "changes" / "migration-bin.md"
        bin_contract.write_bytes(b"# Migration Contract: Bin\n\xff\xfe\n")
        subprocess.run(["git", "add", "."], cwd=bin_repo, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "bad-utf8"], cwd=bin_repo, check=True, capture_output=True)
        bin_contract.write_text(
            "\n".join([
                "# Migration Contract: Bin",
                "",
                "**Current responsibility:** Quality@Crew1",
                "",
                "## Goals",
                "",
                "| Goal | Owner | Oracle | Checked by | Status |",
                "|---|---|---|---|---|",
                "| **Port** | Developer | Oracle | Quality | checked @ 2222222 |",
            ]) + "\n",
            encoding="utf-8",
        )
        res_utf8 = self.run_check(
            "docs/changes/migration-bin.md",
            "--project-root", str(bin_repo),
            "--base", "HEAD",
            cwd=bin_repo,
        )
        self.assertEqual(res_utf8.returncode, 2)
        self.assertIn("not valid UTF-8", res_utf8.stderr)
        self.assertNotIn("Traceback", res_utf8.stderr)

        # Duplicate Current responsibility field fails exit 2 in handoff mode, ignored in consult
        dup_resp = self.project / "dup-resp.md"
        dup_resp.write_text(
            "\n".join([
                "# Migration Contract: Dup Resp",
                "",
                "**Current responsibility:** Quality@Crew1",
                "**Current responsibility:** Tester@Crew1",
                "",
                "## Goals",
                "",
                "| Goal | Owner | Oracle | Checked by | Status |",
                "|---|---|---|---|---|",
                "| **Port** | Developer | Oracle | Quality | open |",
            ]) + "\n",
            encoding="utf-8",
        )
        res_dup_resp = self.run_check(dup_resp, "--recipient", "Quality@Crew1")
        self.assertEqual(res_dup_resp.returncode, 2)
        self.assertIn("duplicate", res_dup_resp.stderr.lower())
        res_dup_resp_consult = self.run_check(dup_resp, "--kind", "consult")
        self.assertEqual(res_dup_resp_consult.returncode, 0, res_dup_resp_consult.stdout + res_dup_resp_consult.stderr)

        # Duplicate Handover log section fails exit 2 in handoff mode, ignored in consult
        dup_log = self.project / "dup-log.md"
        dup_log.write_text(
            "\n".join([
                "# Migration Contract: Dup Log",
                "",
                "**Current responsibility:** Quality@Crew1",
                "",
                "## Handover log",
                "",
                "| Date-Time | From Actor | To Actor | Note |",
                "|---|---|---|---|",
                "| 2026-12-23 10:00 | Developer@Crew1 | Tester@Crew1 | Conflict |",
                "",
                "## Handover log",
                "",
                "| Date-Time | From Actor | To Actor | Note |",
                "|---|---|---|---|",
                "",
                "## Goals",
                "",
                "| Goal | Owner | Oracle | Checked by | Status |",
                "|---|---|---|---|---|",
                "| **Port** | Developer | Oracle | Quality | open |",
            ]) + "\n",
            encoding="utf-8",
        )
        res_dup_log = self.run_check(dup_log, "--recipient", "Quality@Crew1")
        self.assertEqual(res_dup_log.returncode, 2)
        self.assertIn("Handover log", res_dup_log.stderr)
        res_dup_log_consult = self.run_check(dup_log, "--kind", "consult")
        self.assertEqual(res_dup_log_consult.returncode, 0, res_dup_log_consult.stdout + res_dup_log_consult.stderr)

        # Duplicate Goals section fails exit 2 in both current and baseline snapshots
        dup_goals = self.project / "dup-goals.md"
        dup_goals.write_text(
            "\n".join([
                "# Migration Contract: Dup Goals",
                "",
                "**Current responsibility:** Quality@Crew1",
                "",
                "## Goals",
                "",
                "| Goal | Owner | Oracle | Checked by | Status |",
                "|---|---|---|---|---|",
                "| **Port** | Developer | Oracle | Quality | INVALID |",
                "",
                "## Goals",
                "",
                "| Goal | Owner | Oracle | Checked by | Status |",
                "|---|---|---|---|---|",
                "| **Port** | Developer | Oracle | Quality | open |",
            ]) + "\n",
            encoding="utf-8",
        )
        res_dup_goals = self.run_check(dup_goals)
        self.assertEqual(res_dup_goals.returncode, 2)
        self.assertIn("duplicate '## Goals'", res_dup_goals.stderr)
        res_dup_prev_goals = self.run_check(empty_log, "--previous", str(dup_goals))
        self.assertEqual(res_dup_prev_goals.returncode, 2)
        self.assertIn("Previous Contract", res_dup_prev_goals.stderr)

        # Fenced **Current responsibility:** example in Records must not trigger duplicate error
        fenced_example = self.project / "fenced-example.md"
        fenced_example.write_text(
            "\n".join([
                "# Migration Contract: Fenced Example",
                "",
                "**Current responsibility:** Quality@Crew1",
                "",
                "## Handover log",
                "",
                "| Date-Time | From Actor | To Actor | Note |",
                "|---|---|---|---|",
                "| 2026-12-23 10:00 | Developer@Crew1 | Quality@Crew1 | Ready |",
                "",
                "## Goals",
                "",
                "| Goal | Owner | Oracle | Checked by | Status |",
                "|---|---|---|---|---|",
                "| **Port** | Developer | Oracle | Quality | open |",
                "",
                "## Records",
                "",
                "```markdown",
                "**Current responsibility:** ExampleActor",
                "```",
            ]) + "\n",
            encoding="utf-8",
        )
        res_fenced = self.run_check(fenced_example, "--recipient", "Quality@Crew1")
        self.assertEqual(res_fenced.returncode, 0, res_fenced.stdout + res_fenced.stderr)

        # Duplicate To Actor header fails exit 2 in handoff, ignored in consult
        dup_to_header = self.project / "dup-to-header.md"
        dup_to_header.write_text(
            "\n".join([
                "# Migration Contract: Dup To Header",
                "",
                "**Current responsibility:** Quality@Crew1",
                "",
                "## Handover log",
                "",
                "| Date-Time | From Actor | To Actor | to actor |",
                "|---|---|---|---|",
                "| 2026-12-23 10:00 | Developer@Crew1 | Tester@Crew1 | Quality@Crew1 |",
                "",
                "## Goals",
                "",
                "| Goal | Owner | Oracle | Checked by | Status |",
                "|---|---|---|---|---|",
                "| **Port** | Developer | Oracle | Quality | open |",
            ]) + "\n",
            encoding="utf-8",
        )
        res_dup_to = self.run_check(dup_to_header, "--recipient", "Quality@Crew1")
        self.assertEqual(res_dup_to.returncode, 2)
        self.assertIn("Duplicate column header", res_dup_to.stderr)
        res_dup_to_consult = self.run_check(dup_to_header, "--kind", "consult")
        self.assertEqual(res_dup_to_consult.returncode, 0, res_dup_to_consult.stdout + res_dup_to_consult.stderr)

        # Duplicate Status header in ## Goals fails exit 2 in current and baseline snapshots
        dup_status_header = self.project / "dup-status-header.md"
        dup_status_header.write_text(
            "\n".join([
                "# Migration Contract: Dup Status Header",
                "",
                "**Current responsibility:** Quality@Crew1",
                "",
                "## Goals",
                "",
                "| Goal | Owner | Oracle | Checked by | Status | status |",
                "|---|---|---|---|---|---|",
                "| **Port** | Developer | Oracle | Quality | INVALID | open |",
            ]) + "\n",
            encoding="utf-8",
        )
        res_dup_status = self.run_check(dup_status_header)
        self.assertEqual(res_dup_status.returncode, 2)
        self.assertIn("Duplicate column header", res_dup_status.stderr)
        res_dup_status_prev = self.run_check(empty_log, "--previous", str(dup_status_header))
        self.assertEqual(res_dup_status_prev.returncode, 2)
        self.assertIn("Duplicate column header", res_dup_status_prev.stderr)


class GenericMigrationStructureTests(unittest.TestCase):
    def test_skill_frontmatter_and_script_exist(self):
        skill = GENERIC / "skills" / GENERIC_MIGRATION_SKILL / "SKILL.md"
        self.assertTrue(skill.is_file())
        self.assertTrue(MIGRATION_SCRIPT.is_file())
        self.assertTrue(CHECK_MIGRATION_SCRIPT.is_file())
        value = text(skill)
        self.assertIn("name: syspilot.migration-map", value)

    def test_profile_has_seven_contracts_and_all_actor_skills(self):
        contracts = {path.name for path in (GENERIC / "contracts").glob("*.md")}
        self.assertEqual(contracts, {
            "change.md", "contract-documents.md", "index.md", "migration.md",
            "process-change.md", "release.md", "update.md", MODEL_CONSIDERATIONS,
        })
        skills = {path.name for path in (GENERIC / "skills").iterdir() if path.is_dir()}
        self.assertEqual(skills, {
            "syspilot.contract-statistics",
            GENERIC_MIGRATION_SKILL,
            PARALLEL_INTEGRATION_SKILL,
            RETRO_SKILL,
            ROOT_CAUSE_SKILL,
        })
        self.assertEqual(sorted(path.stem for path in (GENERIC / "seeds").glob("*.md")), [
            "Admin", "Architect", "Developer", "Project Manager", "Quality",
            "Research", "Technical Writer", "Tester", "index",
        ])

    def test_migration_contract_has_two_parts_and_required_structural_anchors(self):
        value = text(GENERIC_MIGRATION)
        part1, part2 = value.split("# Migration Contract: {NAME}", 1)
        self.assertIn("# Migration Contract", part1)
        for anchor in (
            "**Assigned crew:**",
            "**Definitions:**",
            "## Handover log",
            "## Resources",
            "{integration branch}",
            "## Intent",
            "## Goals",
            "## Records",
            "| **Intent & Release** |",
            "| **User Validation** |",
            "syspilot.contract-statistics",
        ):
            self.assertIn(anchor, part2, anchor)
        headings = re.findall(r"(?m)^#{2,6}\s+(.+)$", part2)
        for role in ("Project Manager", "Research", "Tester", "Architect", "Developer",
                     "Technical Writer", "Quality", "User", "Admin"):
            self.assertNotIn(role, headings)
            self.assertFalse(any(re.match(rf"^{role}(?:@|:| - )", heading) for heading in headings))
        forbidden = (
            "sphinx-needs", "ontology.toml", "needs_from_toml", "syspilot.impact-python",
            "syspilot.ontology", "syspilot.mece", "syspilot.trace",
        )
        for term in forbidden:
            self.assertNotIn(term, value.lower())
        goals = value.split("## Goals", 1)[1].split("\n## ", 1)[0]
        self.assertIn("| Goal | Owner | Oracle | Checked by | Status |", goals)
        self.assertLess(value.index("## Intent"), value.index("## Goals"))
        goals = value.split("## Goals", 1)[1].split("\n## ", 1)[0]
        self.assertIn(
            "| **Feasibility assessment** | Architect |", goals
        )
        self.assertIn(
            "| **Integration & Closure** | Project Manager |", goals
        )
        self.assertIn(
            "| — | open |", goals
        )
        self.assertIn(
            "| Round | Severity | Goal | Owner | Finding or final approval | Commit |",
            value,
        )
        self.assertIn("### Evidence Matrix", part2)
        matrix = part2.split("### Evidence Matrix", 1)[1].split("\n### ", 1)[0]
        for expected in (
            "Original-side oracle",
            "Target-side interface",
            "Acceptance",
            "`exact`",
            "`shape-only`",
            "`error-only`",
            "normalization",
            "Test environment",
            "Approved divergences",
            "Decision owner",
        ):
            self.assertIn(expected, matrix, expected)

    def test_setup_remains_free_of_runtime_and_sphinx_tooling_terms(self):
        value = text(GENERIC_SETUP).lower()
        for forbidden in (
            "python", " uv ", "sphinx-needs", "sphinx-build", "docs-build.py",
            ".venv", "docs/conf.py",
        ):
            self.assertNotIn(forbidden, value)

    def test_profile_toml_contracts_match_installed_files(self):
        manifest = tomllib.loads(text(GENERIC / "profile.toml"))
        installed = {path.name for path in (GENERIC / "contracts").glob("*.md")}
        self.assertEqual(set(manifest["contracts"]), installed - {"index.md"})


class ModelConsiderationsStructureTests(unittest.TestCase):
    @staticmethod
    def table_rows(value, heading):
        section = value.split(heading, 1)[1].split("\n## ", 1)[0]
        rows = []
        for line in section.splitlines():
            if not line.startswith("| "):
                continue
            cells = tuple(cell.strip() for cell in line.strip("|").split("|"))
            if (
                cells
                and cells[0] not in {
                    "Actor",
                    "Model",
                    "Artifact or gate",
                    "Goal",
                    "Agent file",
                }
                and not set(cells[0]) <= {"-", ":"}
            ):
                rows.append(cells)
        return rows

    @staticmethod
    def markdown_headings(value):
        return re.findall(r"(?m)^#{1,3}\s+(.+)$", value)

    def test_canonical_and_profile_contracts_match_the_compact_reference(self):
        paths = [
            ROOT / "docs" / "Syspilot Contracts" / MODEL_CONSIDERATIONS,
            PROFILES / "tool-dev" / "contracts" / MODEL_CONSIDERATIONS,
            PROFILES / "generic" / "contracts" / MODEL_CONSIDERATIONS,
        ]
        required_headings = {
            "Model Considerations Contract",
            "Definitions",
            "Template (Part 2)",
            "Handover log",
            "Intent",
            "Goals",
            "Records",
            "Decision",
            "Applied",
        }
        for path in paths:
            with self.subTest(path=path):
                value = text(path)
                self.assertTrue(required_headings <= set(self.markdown_headings(value)))
                self.assertIn("[Contract Documents](contract-documents.md)", value)
                self.assertIn("**Definitions:**", value)
                self.assertLess(value.index("## Intent"), value.index("## Goals"))
                self.assertIn("| Goal | Owner | Oracle | Checked by | Status |", value)
                self.assertNotIn("## Process Definition", value)
                self.assertNotIn("## Contract Rules", value)
        self.assertFalse((ROOT / "docs" / MODEL_CONSIDERATIONS).exists())
        self.assertEqual(
            self.markdown_headings(text(paths[0])),
            self.markdown_headings(text(paths[1])),
        )

    def test_profile_contract_goals_have_exact_owner_and_oracle_shape(self):
        expected = {
            "**Decision:** every actor has the eligible lowest-cost Recommendation with index and prices.": (
                "Admin",
                "User",
            ),
            "**Agent files:** every `<actor>.agent.md` holds its Decision model and Applied records each edit; Subagents are set via `/subagents`.": (
                "Admin",
                "User",
            ),
        }
        for profile in ("tool-dev", "generic"):
            with self.subTest(profile=profile):
                value = text(PROFILES / profile / "contracts" / MODEL_CONSIDERATIONS)
                rows = self.table_rows(value, "## Goals")
                self.assertEqual(len(rows), 2)
                self.assertEqual(
                    {(row[0], row[1], row[3]) for row in rows},
                    {(goal, owner, checked_by)
                     for goal, (owner, checked_by) in expected.items()},
                )
                self.assertTrue(all(row[4] == "open" for row in rows))

    def test_profile_contract_inventory_matches_manifest(self):
        for profile in ("tool-dev", "generic"):
            with self.subTest(profile=profile):
                folder = PROFILES / profile
                manifest = tomllib.loads(text(folder / "profile.toml"))
                installed = {path.name for path in (folder / "contracts").glob("*.md")}
                self.assertEqual(set(manifest["contracts"]), installed - {"index.md"})
                self.assertIn(MODEL_CONSIDERATIONS, manifest["contracts"])

                index = text(folder / "contracts" / "index.md")
                for contract in manifest["contracts"]:
                    self.assertRegex(index, rf"(?m)^\s*{re.escape(Path(contract).stem)}$")

                contract = text(folder / "contracts" / MODEL_CONSIDERATIONS)
                self.assertNotIn("{integration branch}", contract)
                self.assertNotIn("{release branch}", contract)

    def test_generic_contract_and_role_references_stay_profile_neutral(self):
        contract = text(
            PROFILES / "generic" / "contracts" / MODEL_CONSIDERATIONS
        ).lower()
        for forbidden in (
            "sphinx-needs",
            "ontology.toml",
            "needs_from_toml",
            "syspilot.impact-python",
            "syspilot.ontology",
            "syspilot.mece",
            "syspilot.trace",
        ):
            self.assertNotIn(forbidden, contract)

        for profile in ("tool-dev", "generic"):
            admin = text(PROFILES / profile / "actors" / "Admin.md")
            writer = text(PROFILES / profile / "actors" / "Technical Writer.md")
            self.assertIn("`Decision` and `Agent files` Goals", admin)
            self.assertIn("after the User checks the Decision", admin)
            self.assertNotIn("Model Considerations", writer)

    def test_profile_contract_minimum_index_and_record_shapes_match(self):
        tool_dev = text(PROFILES / "tool-dev" / "contracts" / MODEL_CONSIDERATIONS)
        generic = text(PROFILES / "generic" / "contracts" / MODEL_CONSIDERATIONS)
        for value in (tool_dev, generic):
            min_index = self.table_rows(value, "## Definitions")
            self.assertEqual({row[0] for row in min_index}, ROLES | {"Subagents"})
            self.assertEqual(self.table_rows(value, "### Decision"), [])
            self.assertEqual(self.table_rows(value, "### Applied"), [])
        self.assertEqual(self.markdown_headings(tool_dev), self.markdown_headings(generic))
        self.assertEqual(self.table_rows(tool_dev, "## Goals"), self.table_rows(generic, "## Goals"))
        self.assertEqual(self.table_rows(tool_dev, "### Decision"), self.table_rows(generic, "### Decision"))
        self.assertEqual(self.table_rows(tool_dev, "### Applied"), self.table_rows(generic, "### Applied"))


if __name__ == "__main__":
    unittest.main()
