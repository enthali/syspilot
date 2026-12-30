import re
import tomllib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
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
DOMAIN_TESTS = {
    "test_contract_statistics.py",
    "test_contracts_and_actors.py",
    "test_flight_profiles.py",
    "test_impact_query.py",
    "test_ontology_and_needs_graph.py",
    "test_quality_analyzers.py",
    "test_release_scripts.py",
}


def text(path):
    return path.read_text(encoding="utf-8")


class RoleCardStructureTests(unittest.TestCase):
    def test_role_cards_are_complete_and_project_neutral(self):
        for base in (
            ROOT / "docs" / "Syspilot Actors",
            ROOT / "profiles" / "tool-dev" / "actors",
            ROOT / "profiles" / "generic" / "actors",
        ):
            self.assertEqual({item.stem for item in base.glob("*.md")}, ROLES | {"index"})
            for role in ROLES:
                value = text(base / f"{role}.md")
                self.assertRegex(value, r"(?m)^# .+$")
                self.assertRegex(value, r"(?m)^\*\*Domain:\*\* .+$")
                self.assertRegex(value, r"(?m)^## Responsibilities$")
                self.assertNotRegex(
                    value,
                    r"docs/Syspilot|docs/Example|SYSP_|\b(?:US|REQ|AC|VC|DOC)_[A-Z0-9_]+|```\\{",
                )

    def test_changed_role_cards_and_guidelines_are_byte_identical_to_canonical(self):
        canonical_roles = ROOT / "docs" / "Syspilot Actors"
        canonical_guidelines = ROOT / "docs" / "coding-guidelines.md"
        for profile in ("tool-dev", "generic"):
            for role in ("Developer", "Tester"):
                with self.subTest(profile=profile, role=role):
                    self.assertEqual(
                        (ROOT / "profiles" / profile / "actors" / f"{role}.md").read_bytes(),
                        (canonical_roles / f"{role}.md").read_bytes(),
                    )
            self.assertEqual(
                (ROOT / "profiles" / profile / "scaffold" / "coding-guidelines.md").read_bytes(),
                canonical_guidelines.read_bytes(),
                profile,
            )

    def test_developer_tester_guideline_duty_is_path_free(self):
        for role in ("Developer", "Tester"):
            for base in (
                ROOT / "docs" / "Syspilot Actors",
                ROOT / "profiles" / "tool-dev" / "actors",
                ROOT / "profiles" / "generic" / "actors",
            ):
                value = text(base / f"{role}.md")
                line = next(line for line in value.splitlines() if "coding guidelines" in line.lower())
                self.assertNotRegex(line, r"`|docs/|\\.md")


class ContractStructureTests(unittest.TestCase):
    @staticmethod
    def goals(value):
        section = value.split("## Goals", 1)[1].split("\n## ", 1)[0]
        return {
            cells[0]: cells
            for line in section.splitlines()
            if line.startswith("| ")
            for cells in [[cell.strip() for cell in line.strip("|").split("|")]]
            if len(cells) == 5 and cells[0] not in {"Goal"}
            and not set(cells[0]) <= {"-"}
        }

    def assert_change_template_shape(self, path, expected_count):
        value = text(path)
        self.assertIn("## Definitions", value)
        self.assertIn("## Template (Part 2)", value)
        self.assertIn("**Definitions:**", value)
        for heading in (
            "## Handover log",
            "## Intent",
            "## Goals",
            "## Records",
        ):
            self.assertIn(heading, value)
        self.assertLess(value.index("## Intent"), value.index("## Goals"))
        goals = self.goals(value)
        self.assertEqual(len(goals), expected_count)
        self.assertEqual(goals["**Intent & Release**"][1:4], [
            "Project Manager", goals["**Intent & Release**"][2], "User",
        ])
        intent_oracle = goals["**Intent & Release**"][2]
        for token in ("Intent", "Oracle", "mode", "feature branch"):
            self.assertIn(token, intent_oracle)
        self.assertNotIn("Goal, Value, Scope", intent_oracle)
        self.assertNotIn("Observable Outcome", intent_oracle)
        self.assertEqual(goals["**Design Review**"][1], "Developer")
        self.assertEqual(goals["**Design Review**"][3], "Architect")
        self.assertEqual(goals["**Implementation**"][1], "Developer")
        self.assertEqual(goals["**Implementation**"][3], "Quality")
        self.assertEqual(goals["**Acceptance Testing**"][1], "Tester")
        self.assertEqual(goals["**User Validation**"][1:4:2], ["Quality", "User"])
        self.assertTrue(all(row[4] in {"open", "open / n/a (reason)"} for row in goals.values()))
        for record in (
            "### Architecture Decision Records (ADR)",
            "### Design Decision Records (DDR)",
            "### Design Review",
            "### Infrastructure & Tooling",
            "### Verification",
            "### Findings & Final Approval",
        ):
            self.assertIn(record, value)
        design_review = value.split("\n### Design Review\n", 1)[1]
        self.assertIn(
            "| Suggestion | Drops | Architect decision | Reason | Commit |",
            design_review.split("\n### ", 1)[0],
        )
        tooling = value.split("\n### Infrastructure & Tooling\n", 1)[1]
        self.assertIn(
            "| Surface | Change or assessment | Rationale | Commit |",
            tooling.split("\n### ", 1)[0],
        )
        self.assertNotIn("## Process Definition", value)
        self.assertNotIn("## Contract Rules", value)

    def test_canonical_and_profile_change_templates_keep_goals_and_records_shape(self):
        cases = (
            (ROOT / "docs" / "Syspilot Contracts" / "change.md", 10),
            (ROOT / "profiles" / "tool-dev" / "contracts" / "change.md", 9),
            (ROOT / "profiles" / "generic" / "contracts" / "change.md", 9),
        )
        for path, expected_count in cases:
            with self.subTest(path=path):
                self.assert_change_template_shape(path, expected_count)
        canonical = self.goals(text(ROOT / "docs" / "Syspilot Contracts" / "change.md"))
        self.assertIn("**Example Sync**", canonical)
        for profile in ("tool-dev", "generic"):
            value = text(ROOT / "profiles" / profile / "contracts" / "change.md")
            self.assertNotIn("**Example Sync**", self.goals(value))
            if profile == "generic":
                self.assertNotIn("### Impact", value)
            else:
                self.assertIn("### Impact", value)

    def test_profile_update_contracts_expose_review_gates_and_delta_records(self):
        expected_goals = {
            "**Intent & Release**": ("Project Manager", "User"),
            "**Delta and Pin Check**": ("Admin", "User"),
            "**Apply Update**": ("Developer", "Quality"),
            "**Revalidation**": ("Tester", "Quality"),
            "**Verified Baseline**": ("Admin", "Quality"),
            "**Integration & Closure**": ("Project Manager", "—"),
        }
        headings = []
        paths = [
            ROOT / "profiles" / "tool-dev" / "contracts" / "update.md",
            ROOT / "profiles" / "generic" / "contracts" / "update.md",
            ROOT / "docs" / "Syspilot Contracts" / "update.md",
        ]
        for path in paths:
            with self.subTest(path=path):
                value = text(path)
                part1, part2 = value.split("## Template (Part 2)", 1)
                self.assertIn("[Contract Documents](contract-documents.md)", part1)
                self.assertIn("## Definitions", part1)
                for marker in (
                    "`git show` / `git archive`",
                    "configured trusted",
                    '`source_tag = ""`',
                    "`git diff --stat <baseline> <target> -- profiles/<id>`",
                    "`project-owned equivalent`",
                    "`Delta and Pin Check` = `checked @ <sha>`",
                    "`Min Index`",
                    "in chat",
                ):
                    self.assertIn(marker, part1)
                self.assertIn("# Update Contract: {NAME}", part2)
                self.assertRegex(
                    part2,
                    r"(?m)^\*\*Definitions:\*\*.*docs/<Project name> Contracts/update\.md.*\[Governing References\]\(#governing-references\)",
                )
                for heading in ("## Handover log", "## Intent", "## Goals", "## Records"):
                    self.assertIn(heading, part2)
                self.assertLess(part2.index("## Intent"), part2.index("## Goals"))
                goals = self.goals(part2)
                self.assertEqual(list(goals), list(expected_goals))
                for name, (owner, checker) in expected_goals.items():
                    self.assertEqual((goals[name][1], goals[name][3], goals[name][4]),
                                     (owner, checker, "open"))
                binding = part2.split("\n### Governing References\n", 1)[1].split(
                    "\n### ", 1
                )[0]
                self.assertIn(
                    "| Target repository | Tag | Resolved commit | update.md source path | "
                    "contract-documents.md source path | User approval |",
                    binding,
                )
                self.assertIn(
                    "| Artifact / destination | Installed upstream state | Current state | "
                    "Target upstream state | Impact / dependent checks | Recommendation | "
                    "User decision / deviation reason |",
                    part2,
                )
                self.assertIn(
                    "| Failure / check | Exact branch base and comparable conditions | "
                    "Base result / evidence | Classification | Project Manager disposition |",
                    part2,
                )
                headings.append(re.findall(r"(?m)^#{2,3} .+$", value))
        self.assertEqual(headings[0], headings[1])
        self.assertEqual(headings[0], headings[2])
        self.assertEqual(paths[0].read_bytes(), paths[1].read_bytes())
        self.assertEqual(paths[0].read_bytes(), paths[2].read_bytes())

    def test_setup_contracts_are_single_run_and_not_installed_as_contracts(self):
        bootstrap = text(ROOT / "profiles" / "bootstrap.md")
        expected = {
            "**Continuation**": ("Admin", "—"),
            "**Setup Plan**": ("Admin", "User"),
            "**Project Installation**": ("Admin", "—"),
            "**Actors, Crew & Resources**": ("Admin", "—"),
            "**Verification & Baseline**": ("Admin", "—"),
            "**Integration & Crew1 Sync**": ("Admin", "—"),
            "**Handoff Readiness**": ("Admin", "Project Manager"),
        }
        expected_records = [
            "Continuation acknowledgement",
            "Setup Plan",
            "Project Installation",
            "Actors, Crew & Resources",
            "Verification & Baseline",
            "Integration & Crew1 Sync",
            "Handoff Readiness",
        ]
        for profile in ("tool-dev", "generic"):
            with self.subTest(profile=profile):
                path = ROOT / "profiles" / profile / "setup-admin.md"
                setup = text(path)
                self.assertNotIn("**Process:**", setup)
                for heading in (
                    "## Definitions", "## Handover log", "## Intent",
                    "## Goals", "## Records",
                ):
                    self.assertIn(heading, setup)
                self.assertIn("**Status:** active", setup)
                self.assertIn("**Definitions:** inline", setup)
                self.assertIn("**Current responsibility:** Admin", setup)
                self.assertIn(f"**Flight profile:** `{profile}`", setup)
                self.assertIn("`profile.toml`", setup)
                self.assertEqual(
                    setup.count("| Goal | Owner | Oracle | Checked by | Status |"),
                    1,
                )
                goals = self.goals(setup)
                self.assertEqual(list(goals), list(expected))
                for name, (owner, checker) in expected.items():
                    self.assertEqual((goals[name][1], goals[name][3]), (owner, checker))
                    self.assertTrue(goals[name][2])
                    self.assertEqual(goals[name][4], "open")
                self.assertNotRegex(setup, r"(?m)^\| (?:Gate|Delivery) \|")
                self.assertEqual(
                    re.findall(
                        r"(?m)^### (.+)$",
                        setup.split("\n## Records\n", 1)[1],
                    ),
                    expected_records,
                )
                self.assertNotRegex(setup, r"(?m)^## Phase \d")

                definitions = setup.split("\n## Definitions\n", 1)[1].split(
                    "\n## Handover log\n", 1
                )[0]
                plan = " ".join(
                    definitions.split("- **Plan:**", 1)[1]
                    .split("\n- **", 1)[0]
                    .split()
                )
                actor_rules = " ".join(
                    definitions.split("- **Actors and resources:**", 1)[1]
                    .split("\n- **", 1)[0]
                    .split()
                )
                handoff = " ".join(
                    definitions.split("- **Handoff:**", 1)[1].split()
                )

                self.assertIn("`--dry-run`", plan)
                self.assertIn("`checked @ <plan-sha>`", definitions)
                creation_rule = next(
                    part for part in actor_rules.split(". ")
                    if "`jarvis_core_createActor`" in part
                )
                for marker in ("without", "`initialMessage`", "opening chats"):
                    self.assertIn(marker, creation_rule)
                setting_rule = next(
                    part for part in actor_rules.split(". ")
                    if "`jarvis.actors.openSessionOnCreate`" in part
                )
                for marker in ("unchanged", "does not block Setup"):
                    self.assertIn(marker, setting_rule)
                self.assertIn("pre-transfer commit", handoff)
                self.assertIn("`done @ <sha>`", handoff)
                self.assertIn("`Current responsibility` to Project Manager", handoff)
                self.assertIn("`checked @ <sha>`", handoff)
                self.assertIn("closes the Contract", handoff)
        self.assertNotIn("Current responsibility", bootstrap)
        self.assertNotIn("Checked by", bootstrap)
        self.assertNotIn("no separate verifier", bootstrap)
        for heading in (
            "## Intent",
            "## Goals",
            "## Handover log",
            "## Setup Decision Records",
        ):
            self.assertIn(heading, bootstrap)
        self.assertNotIn("## Rules", bootstrap)
        goal_rows = [
            line
            for line in bootstrap.split("\n## Goals\n", 1)[1]
            .split("\n## ", 1)[0]
            .splitlines()
            if line.startswith("| **")
        ]
        self.assertEqual([line.split("|")[1].strip() for line in goal_rows], [
            "**Git Workspace**",
            "**Setup Branch**",
            "**Jarvis Core and Jarvis Flow Installation**",
            "**User Selects Flight Profile**",
            "**Admin Setup Contract**",
            "**Admin Handoff**",
        ])
        self.assertTrue(all(line.endswith("| open |") for line in goal_rows))
        bootstrap_goals = {
            cells[0]: cells
            for line in goal_rows
            for cells in [[cell.strip() for cell in line.strip("|").split("|")]]
        }
        workspace_oracle = bootstrap_goals["**Git Workspace**"][1]
        for invariant in (
            "`main`",
            "`.syspilot/project.toml`",
            "`.gitignore`",
            "separately",
            "before Setup records",
        ):
            self.assertIn(invariant, workspace_oracle)
        facts = bootstrap.split("\n## Setup Decision Records\n", 1)[1]
        for fact in (
            "Source repo",
            "Core tag & full SHA",
            "Setup branch",
            "Flight Profile",
            "Profile source",
            "Next Contract",
            "Existing actors before",
        ):
            self.assertIn(f"| {fact} |", facts)
        self.assertNotIn("Admin path & model", facts)
        handover = bootstrap.split("\n## Handover log\n", 1)[1].split(
            "\n## ", 1
        )[0]
        self.assertEqual(handover.count("| Initiator | Admin |"), 1)
        self.assertNotIn("| Commit |", handover)
        prompt = handover.split("\n### Initial prompt\n", 1)[1]
        for value in (
            "<project-root>",
            "<handover-commit>",
            ".syspilot/bootstrap.md",
            ".syspilot/setup-admin-contract.md",
        ):
            self.assertIn(value, prompt)
        self.assertFalse((ROOT / "bootstrap" / "setup.md").exists())
        registry = text(ROOT / "docs" / "Syspilot Contracts" / "index.md")
        self.assertNotRegex(registry, r"(?m)^setup(?:-admin)?$")

    def test_setup_bootstrap_entry_surfaces_and_profile_handoff_stay_aligned(self):
        def setup_prompt(path):
            match = re.search(
                r"```text\n(Install Syspilot.*?\n)```",
                text(path),
                re.DOTALL,
            )
            self.assertIsNotNone(match, path)
            return match.group(1)

        readme_prompt = setup_prompt(ROOT / "README.md")
        self.assertEqual(
            readme_prompt,
            setup_prompt(ROOT / "docs" / "getting-started.md"),
        )
        self.assertIn("profiles/bootstrap.md", readme_prompt)
        self.assertIn(".syspilot/bootstrap.md", readme_prompt)

        bootstrap = text(ROOT / "profiles" / "bootstrap.md")
        self.assertIn("`enthali.jarvis-core >= 0.42.0`", bootstrap)
        self.assertIn("`enthali.jarvis-flow`", bootstrap)
        records = bootstrap.split("\n## Setup Decision Records\n", 1)[1]
        fact_rows = {
            cells[0]: cells[1]
            for line in records.splitlines()
            if line.startswith("| ")
            for cells in [[cell.strip() for cell in line.strip("|").split("|")]]
            if len(cells) == 2 and cells[0] not in {"Record"}
        }
        self.assertIn("`.syspilot/setup-admin-contract.md`", fact_rows["Next Contract"])

        for profile in ("tool-dev", "generic"):
            with self.subTest(profile=profile):
                profile_dir = ROOT / "profiles" / profile
                manifest = tomllib.loads(text(profile_dir / "profile.toml"))
                entry = profile_dir / manifest["entry"]
                self.assertTrue(entry.is_file())
                self.assertIn(
                    ".syspilot/setup-admin-contract.md",
                    text(entry),
                )
                self.assertIn(
                    "Setup Decision Records",
                    text(entry),
                )
                self.assertIn("### Continuation acknowledgement", text(entry))

        for base in (
            ROOT / "docs" / "Syspilot Actors",
            ROOT / "profiles" / "tool-dev" / "actors",
            ROOT / "profiles" / "generic" / "actors",
        ):
            with self.subTest(role_dir=base):
                admin = text(base / "Admin.md")
                self.assertIn("Setup Decision Records", admin)

        live_sources = [ROOT / "README.md"]
        for directory in (ROOT / "docs", ROOT / "profiles"):
            live_sources.extend(directory.rglob("*.md"))
            live_sources.extend(directory.rglob("*.rst"))
        for path in live_sources:
            if any(part in {"changes", "releases", "_build"} for part in path.parts):
                continue
            with self.subTest(path=path):
                value = text(path)
                self.assertNotIn("bootstrap/setup.md", value)
                self.assertNotIn(".syspilot/setup-contract.md", value)

    def test_shared_contract_method_and_handling_preserve_goal_invariants(self):
        canonical = ROOT / "docs" / "Syspilot Contracts" / "contract-documents.md"
        method = text(canonical)
        for profile in ("tool-dev", "generic"):
            copied = ROOT / "profiles" / profile / "contracts" / "contract-documents.md"
            self.assertEqual(copied.read_bytes(), canonical.read_bytes())
        self.assertIn("## Definitions", method)
        self.assertIn("## Intent", method)
        self.assertIn("## Goals", method)
        self.assertIn("## Records", method)
        self.assertLess(method.index("\n## Intent\n"), method.index("\n## Goals\n"))
        self.assertIn("Goal | Owner | Oracle | Checked by | Status", method)
        for state in ("open", "done @ <sha>", "checked @ <sha>", "reopened", "n/a"):
            self.assertIn(state, method)
        self.assertIn("every non-`n/a` Goal with an assigned checker", method)
        self.assertIn("administrative closure Goal (`Checked by: —`)", method)

        instruction = text(
            ROOT / ".github" / "instructions"
            / "syspilot.contract-handling.instructions.md"
        )
        for invariant in (
            'applyTo: "**"',
            "HANDOFF (SEND)",
            "ACK (RESPOND)",
            "CONSULT (SEND)",
            "CONSULTRESPOND (RESPOND)",
            "Current responsibility",
            "Definitions",
            "reopened",
        ):
            self.assertIn(invariant, instruction)

    def test_role_cards_assign_model_considerations_to_admin_only(self):
        for base in (
            ROOT / "docs" / "Syspilot Actors",
            ROOT / "profiles" / "tool-dev" / "actors",
            ROOT / "profiles" / "generic" / "actors",
        ):
            admin = text(base / "Admin.md")
            writer = text(base / "Technical Writer.md")
            self.assertIn("`Decision` and `Agent files` Goals", admin)
            self.assertIn("after the User checks the Decision", admin)
            self.assertNotIn("Model Considerations", writer)

    def test_role_cards_keep_release_and_validation_ownership_aligned(self):
        for role_dir in (
            ROOT / "docs" / "Syspilot Actors",
            ROOT / "profiles" / "tool-dev" / "actors",
            ROOT / "profiles" / "generic" / "actors",
        ):
            with self.subTest(role_dir=role_dir):
                admin = text(role_dir / "Admin.md")
                manager = text(role_dir / "Project Manager.md")

                self.assertIn("after the User checks `Release start`", admin)
                self.assertIn("Owns `Change inventory` preparation, `Version`", admin)
                self.assertIn("scope, open-Change inclusion authority, and closure", admin)
                self.assertNotIn(
                    "inventory, version and closure to the Project Manager", admin
                )

                self.assertIn("after the User checks `Release start`", manager)
                self.assertIn("In Process Change", manager)
                self.assertIn("In a Change, Quality owns `User Validation`", manager)
                self.assertIn(
                    "Admin prepares `Change inventory` and owns `Version`", manager
                )
                self.assertNotIn("change inventory, version, and closure", manager)

    def test_release_templates_keep_authorization_and_required_evidence(self):
        expected_goals = {
            "**Release start**": ("Project Manager", "User"),
            "**Change inventory**": ("Admin", "Quality"),
            "**Version**": ("Admin", "Quality"),
            "**Archive**": ("Admin", "Quality"),
            "**Infrastructure**": ("Admin", "Quality"),
            "**Preflight**": ("Admin", "Quality"),
            "**Release notes**": ("Technical Writer", "User"),
            "**Documentation**": ("Technical Writer", "Quality"),
            "**Release verification**": ("Quality", "Admin"),
            "**Publication**": ("Admin@<crew>", "Project Manager"),
            "**Closure**": ("Project Manager", "—"),
        }
        paths = [
            ROOT / "docs" / "Syspilot Contracts" / "release.md",
            ROOT / "profiles" / "tool-dev" / "contracts" / "release.md",
            ROOT / "profiles" / "generic" / "contracts" / "release.md",
        ]
        for path in paths:
            with self.subTest(path=path):
                value = text(path)
                goals = self.goals(value)
                self.assertEqual(
                    {(name, row[1], row[3]) for name, row in goals.items()},
                    {(name, owner, checked_by)
                     for name, (owner, checked_by) in expected_goals.items()},
                )
                self.assertLess(value.index("\n## Intent\n"), value.index("\n## Goals\n"))
                self.assertIn("**Definitions:**", value)
                for subsection in (
                    "### Version",
                    "### Change Inventory",
                    "### Preflight",
                    "### Release Verification",
                    "### Findings & Final Approval",
                    "### Publication",
                    "### Closure",
                ):
                    self.assertIn(subsection, value.split("## Records", 1)[1])
                version = value.split("### Version", 1)[1].split("\n### ", 1)[0]
                preflight = value.split("### Preflight", 1)[1].split("\n### ", 1)[0]
                publication = value.split("\n### Publication\n", 1)[1].split(
                    "\n### ", 1
                )[0]
                self.assertNotIn("Preflighted commit P", version)
                self.assertIn("Preflighted commit P", preflight)
                self.assertIn("after P exists and before R", preflight)
                self.assertIn("Admin full-diff review", publication)
                self.assertIn("Quality full-diff review", publication)
                self.assertNotIn("checker", publication.lower())

    def test_process_change_templates_keep_four_goal_structure(self):
        for profile in ("tool-dev", "generic"):
            with self.subTest(profile=profile):
                value = text(
                    ROOT / "profiles" / profile / "contracts" / "process-change.md"
                )
                goals = self.goals(value)
                self.assertEqual(
                    {(name, row[1], row[3]) for name, row in goals.items()},
                    {
                        ("**Intent & Release**", "Project Manager", "User"),
                        ("**Changed process documents**", "Admin", "Quality"),
                        ("**User Validation**", "Project Manager", "User"),
                        ("**Integration & Closure**", "Project Manager", "—"),
                    },
                )
                self.assertLess(value.index("\n## Intent\n"), value.index("\n## Goals\n"))
                for section in (
                    "### Integration",
                    "### Changed Process Documents",
                    "### Quality Review",
                    "### Supporting Checks",
                    "### Findings & Final Approval",
                ):
                    self.assertIn(section, value.split("## Records", 1)[1])
                self.assertIn(
                    "| Round | Severity | Goal / artifact | Owner | "
                    "Finding or final approval | Commit |",
                    value,
                )

    def test_no_contract_template_contains_contract_owner_header(self):
        templates = sorted({
            *(ROOT / "docs" / "Syspilot Contracts").glob("*.md"),
            *(ROOT / "profiles").glob("*/contracts/*.md"),
            *(ROOT / "profiles").glob("*/setup-admin.md"),
            ROOT / "profiles" / "bootstrap.md",
        })
        self.assertTrue(templates)
        for path in templates:
            with self.subTest(template=path.relative_to(ROOT).as_posix()):
                self.assertNotIn("**Contract owner:**", text(path))

    def test_all_contract_templates_use_intent_and_oracle_only(self):
        templates = [
            ROOT / "docs" / "Syspilot Contracts" / name
            for name in ("change.md", "release.md", "update.md", "process-change.md", "model-considerations.md")
        ] + [
            ROOT / "profiles" / "tool-dev" / "contracts" / name
            for name in ("change.md", "release.md", "update.md", "process-change.md", "model-considerations.md")
        ] + [
            ROOT / "profiles" / "generic" / "contracts" / name
            for name in (
                "change.md", "release.md", "update.md", "process-change.md",
                "model-considerations.md", "migration.md",
            )
        ] + [
            ROOT / "profiles" / "bootstrap.md",
            ROOT / "profiles" / "tool-dev" / "setup-admin.md",
            ROOT / "profiles" / "generic" / "setup-admin.md",
        ]
        for path in templates:
            with self.subTest(template=path.relative_to(ROOT).as_posix()):
                value = text(path)
                section = value.split("\n## Intent\n", 1)[1].split("\n## ", 1)[0].strip()
                lines = [line.strip() for line in section.splitlines() if line.strip()]
                self.assertEqual(len(lines), 2, f"Expected exactly Intent and Oracle lines in {path}: {lines}")
                self.assertTrue(lines[0].startswith("**Intent:** "), lines[0])
                self.assertTrue(lines[0].endswith("<br>"), lines[0])
                self.assertTrue(lines[1].startswith("**Oracle:** "), lines[1])
                for forbidden in (
                    "**User story:**",
                    "**Scope:**",
                    "**Observable outcome:**",
                    "**Release outcome:**",
                    "**Included scope:**",
                    "**Known limitations:**",
                    "**Installed profile:**",
                    "**Target release:**",
                    "**Source baseline and target stack:**",
                    "**External interface boundary:**",
                    "**Approved intentional drops:**",
                    "**Observable parity outcome:**",
                ):
                    self.assertNotIn(forbidden, section)

        for path in (
            ROOT / "docs" / "Syspilot Contracts" / "contract-documents.md",
            ROOT / "profiles" / "tool-dev" / "contracts" / "contract-documents.md",
            ROOT / "profiles" / "generic" / "contracts" / "contract-documents.md",
        ):
            with self.subTest(method=path.relative_to(ROOT).as_posix()):
                section = text(path).split("\n## Intent\n", 1)[1].split("\n## ", 1)[0]
                self.assertIn("`**Intent:**`", section)
                self.assertIn("`**Oracle:**`", section)

        for path in (
            ROOT / "docs" / "Syspilot Contracts" / "release.md",
            ROOT / "profiles" / "tool-dev" / "contracts" / "release.md",
            ROOT / "profiles" / "generic" / "contracts" / "release.md",
        ):
            records = text(path).split("\n### Change Inventory\n", 1)[1].split("\n### ", 1)[0]
            self.assertIn("**Included Changes and publication target:**", records)
            self.assertIn("**Known limitations:**", records)

        migration_records = text(ROOT / "profiles" / "generic" / "contracts" / "migration.md").split(
            "\n### Baseline And Decisions\n", 1
        )[1].split("\n### ", 1)[0]
        for label in (
            "**Source baseline and target stack:**",
            "**External interface boundary:**",
            "**Approved intentional drops:**",
        ):
            self.assertIn(label, migration_records)


class CodingGuidelineStructureTests(unittest.TestCase):
    def test_guideline_copies_keep_numbered_structure_and_canonical_genericity(self):
        canonical = text(ROOT / "docs" / "coding-guidelines.md")
        self.assertEqual(re.findall(r"(?m)^(\d+)\. \*\*", canonical), ["1", "2", "3"])
        self.assertRegex(
            next(line for line in canonical.splitlines() if line.strip()),
            r"^# Coding Guidelines$",
        )
        self.assertRegex(
            next(line for line in canonical.splitlines() if line.startswith("**Owner:")),
            r"^\*\*Owner: Quality\.\*\*",
        )
        self.assertNotRegex(
            canonical,
            r"SYSP_|\b(?:US|REQ|AC|VC|DOC)_[A-Z0-9_]+|needs_from_toml|\.github/|profiles/",
        )
        for profile in ("tool-dev", "generic"):
            copied = ROOT / "profiles" / profile / "scaffold" / "coding-guidelines.md"
            self.assertEqual(
                re.findall(r"(?m)^(\d+)\. \*\*", copied.read_text(encoding="utf-8")),
                ["1", "2", "3"],
            )

    def test_profile_instruction_copies_are_identical(self):
        source = (ROOT / ".github" / "instructions" / "syspilot.contract-handling.instructions.md").read_bytes()
        for profile in ("tool-dev", "generic"):
            installed = (
                ROOT / "profiles" / profile / "instructions"
                / "syspilot.contract-handling.instructions.md"
            )
            self.assertEqual(installed.read_bytes(), source)


class SuiteBoundaryTests(unittest.TestCase):
    def test_tests_directory_contains_only_the_seven_durable_domains(self):
        self.assertEqual(
            {path.name for path in (ROOT / "tests").glob("*.py")},
            DOMAIN_TESTS,
        )


if __name__ == "__main__":
    unittest.main()
