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
    "model-considerations.md",
}
MIGRATION_CONTRACT = "migration.md"
MODEL_CONSIDERATIONS = "model-considerations.md"
GENERIC_MIGRATION_SKILL = "syspilot.migration-map"
RETRO_SKILL = "syspilot.retro"
GENERIC = PROFILES / "generic"
MIGRATION_SCRIPT = GENERIC / "skills" / GENERIC_MIGRATION_SKILL / "scripts" / "migration_map.py"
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
                    "syspilot.ontology",
                    RETRO_SKILL,
                    "syspilot.trace",
                },
            },
            "generic": {
                "scaffold": {"coding-guidelines.md"},
                "skills": {"syspilot.contract-statistics", GENERIC_MIGRATION_SKILL, RETRO_SKILL},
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
                    "release.md",
                    "process-change.md",
                    *([MIGRATION_CONTRACT] if name == "generic" else []),
                    MODEL_CONSIDERATIONS,
                ],
            )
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
                "Project Manager": ("../skills", {"syspilot.contract-statistics", RETRO_SKILL}),
                "Architect": (
                    "../../skills",
                    {"syspilot.impact-python", "syspilot.ontology", "syspilot.mece", "syspilot.trace"},
                ),
                "Quality": ("../../skills", {"syspilot.mece", "syspilot.trace"}),
            },
            "generic": {
                "Project Manager": ("../skills", {"syspilot.contract-statistics", RETRO_SKILL}),
                "Architect": ("../../skills", {GENERIC_MIGRATION_SKILL}),
                "Developer": ("../../skills", {GENERIC_MIGRATION_SKILL}),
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
            self.assertIn("requirements: [SYSP_REQ_PROFILE_TOOL_DEV_RETRO, SYSP_REQ_PROFILE_GENERIC_RETRO]", value)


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


class GenericMigrationStructureTests(unittest.TestCase):
    def test_skill_frontmatter_and_script_exist(self):
        skill = GENERIC / "skills" / GENERIC_MIGRATION_SKILL / "SKILL.md"
        self.assertTrue(skill.is_file())
        self.assertTrue(MIGRATION_SCRIPT.is_file())
        value = text(skill)
        self.assertIn("name: syspilot.migration-map", value)
        self.assertIn("requirements: [SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP]", value)

    def test_profile_has_six_contracts_and_all_actor_skills(self):
        contracts = {path.name for path in (GENERIC / "contracts").glob("*.md")}
        self.assertEqual(contracts, {
            "change.md", "contract-documents.md", "index.md", "migration.md",
            "process-change.md", "release.md", MODEL_CONSIDERATIONS,
        })
        skills = {path.name for path in (GENERIC / "skills").iterdir() if path.is_dir()}
        self.assertEqual(skills, {
            "syspilot.contract-statistics",
            GENERIC_MIGRATION_SKILL,
            RETRO_SKILL,
        })
        self.assertEqual(sorted(path.stem for path in (GENERIC / "seeds").glob("*.md")), [
            "Admin", "Architect", "Developer", "Project Manager", "Quality",
            "Research", "Technical Writer", "Tester", "index",
        ])

    def test_setup_wires_optional_migration_and_all_actor_scoped_skills(self):
        value = text(GENERIC_SETUP)
        rows = {
            cells[0]: cells
            for line in value.splitlines()
            if line.startswith("| ")
            for cells in [[cell.strip() for cell in line.strip("|").split("|")]]
            if len(cells) == 5
        }
        contract_row = rows["Contracts"]
        self.assertIn(MIGRATION_CONTRACT, contract_row[4])
        self.assertIn("`{integration branch}`", contract_row[4])
        self.assertIn("`{release branch}`", contract_row[4])
        skills_row = rows["Profile skills"]
        self.assertEqual(skills_row[2], "`skills/`")
        self.assertEqual(skills_row[3], "`<jarvis-actors-folder>/skills/`")
        self.assertIn("zero profile skills", skills_row[4])
        self.assertIn(
            'installed_contracts = ["contract-documents.md", "change.md", '
            '"release.md", "process-change.md", "migration.md", '
            '"model-considerations.md"]',
            value,
        )

    def test_migration_contract_has_two_parts_and_required_structural_anchors(self):
        value = text(GENERIC_MIGRATION)
        part1, part2 = value.split("# Migration Contract: {NAME}", 1)
        self.assertIn("# Migration Process", part1)
        for anchor in (
            "**Process:**",
            "**Assigned crew:**",
            "## Handover log",
            "## Resources",
            "{integration branch}",
            "| Contract release |",
            "| User validation and approval |",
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
                and cells[0] not in {"Actor", "Model", "Artifact or gate"}
                and not set(cells[0]) <= {"-", ":"}
            ):
                rows.append(cells)
        return rows

    @staticmethod
    def markdown_headings(value):
        return re.findall(r"(?m)^#{1,3}\s+(.+)$", value)

    @staticmethod
    def metadata_fields(value):
        header = value.split("## Process Definition", 1)[0]
        return {
            name: content
            for name, content in re.findall(
                r"(?m)^\*\*([^*]+):\*\*\s*(.+?)(?:<br>)?$",
                header,
            )
        }

    @staticmethod
    def contract_rule_names(value):
        section = value.split("## Contract Rules", 1)[1].split("\n## ", 1)[0]
        return {name for name in re.findall(r"(?m)^- \*\*([^*]+):\*\*", section)}

    def test_profile_contracts_have_required_contract_shape(self):
        required_fields = {
            "Status",
            "Last reviewed",
            "Next monthly review",
            "Living location",
            "Process owner",
            "Current responsibility",
            "Current blocker",
        }
        required_rules = {
            "Handover log",
            "Scope change",
            "Single ownership",
            "Present for User-owned gate",
            "Refresh before acknowledgement",
        }
        required_headings = {
            "# Model Considerations",
            "## Process Definition",
            "## Handover Log",
            "## Artifacts, Ownership And Process Gates",
            "## Contract Rules",
            "## Selection Principles",
            "## Actor Model Mapping",
            "## Copilot Model Reference And Workload Cost",
            "## Monthly Refresh",
            "## Refresh Evidence",
            "## Cycle Closure",
        }
        expected_ownership = {
            "Dated model recommendations and pricing rationale": "Technical Writer",
            "Recommendation agreement": "User",
            "Agent model-line alignment": "Admin",
        }
        for profile in ("tool-dev", "generic"):
            with self.subTest(profile=profile):
                value = text(PROFILES / profile / "contracts" / MODEL_CONSIDERATIONS)
                self.assertTrue(required_fields <= set(self.metadata_fields(value)))
                self.assertTrue(
                    required_headings
                    <= set(
                        re.findall(
                            r"(?m)^#{1,2} .*?$",
                            value,
                        )
                    )
                )
                self.assertEqual(self.contract_rule_names(value), required_rules)
                rows = self.table_rows(value, "## Artifacts, Ownership And Process Gates")
                ownership = [ (row[0], row[2]) for row in rows ]
                self.assertEqual(dict(ownership), expected_ownership)
                self.assertEqual(len(ownership), len(expected_ownership))

    def test_profile_contract_inventory_and_setup_lists_match(self):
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

                setup = text(folder / "setup-admin.md")
                match = re.search(
                    r"(?ms)^installed_contracts = (\[.*?\])$",
                    setup,
                )
                self.assertIsNotNone(match)
                selected = tomllib.loads(f"installed_contracts = {match.group(1)}")[
                    "installed_contracts"
                ]
                self.assertEqual(selected, manifest["contracts"])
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
            role = text(PROFILES / profile / "actors" / "Technical Writer.md")
            self.assertIn("`Model Considerations` Contract", role)
            self.assertNotIn("docs/model-considerations.md", role)

    def test_profile_contracts_track_syspilot_recommendations_structurally(self):
        paths = [
            PROFILES / "tool-dev" / "contracts" / MODEL_CONSIDERATIONS,
            PROFILES / "generic" / "contracts" / MODEL_CONSIDERATIONS,
            ROOT / "docs" / MODEL_CONSIDERATIONS,
        ]
        values = [text(path) for path in paths]
        dates = [
            re.search(
                r"\*\*(?:Last reviewed|Considerations updated):\*\*\s*(\d{4}-\d{2}-\d{2})",
                value,
            ).group(1)
            for value in values
        ]
        self.assertEqual(len(set(dates)), 1)

        role_mappings = []
        for value in values:
            rows = self.table_rows(value, "## Actor Model Mapping")
            recommendations = [
                (
                    re.sub(r"[\*]", "", row[0]),
                    re.search(r"`([^`]+)`", row[2]).group(1),
                )
                for row in rows
                if row[0] and set(re.sub(r"[\* ]", "", row[0])) - set("Subagents")
            ]
            role_rows = [entry for entry in recommendations if entry[0] in ROLES]
            self.assertEqual(
                sorted(role for role, _ in role_rows),
                sorted(ROLES),
                "exactly one recommendation row is required for each Actor role",
            )
            role_mappings.append(dict(role_rows))
        self.assertEqual(role_mappings[0].keys(), ROLES)
        self.assertTrue(all(mapping == role_mappings[0] for mapping in role_mappings[1:]))

        pricing = [
            self.table_rows(value, "## Copilot Model Reference")
            for value in values
        ]
        self.assertGreater(len(pricing[0]), 0)
        self.assertTrue(all(rows == pricing[0] for rows in pricing[1:]))

    def test_profile_contract_shapes_and_ownership_match(self):
        tool_dev = text(PROFILES / "tool-dev" / "contracts" / MODEL_CONSIDERATIONS)
        generic = text(PROFILES / "generic" / "contracts" / MODEL_CONSIDERATIONS)
        self.assertEqual(self.markdown_headings(tool_dev), self.markdown_headings(generic))
        self.assertEqual(
            self.table_rows(tool_dev, "## Artifacts, Ownership And Process Gates"),
            self.table_rows(generic, "## Artifacts, Ownership And Process Gates"),
        )


if __name__ == "__main__":
    unittest.main()
