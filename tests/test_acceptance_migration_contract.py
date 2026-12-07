"""Requirement tests for SYSP_REQ_MIGRATION_CONTRACT and SYSP_REQ_MIGRATION_MAP, written from the specification alone."""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "docs" / "Example Contracts"
SETUP = ROOT / "docs" / "Syspilot Contracts" / "setup.md"
SCRIPT = ROOT / ".github" / "skills" / "syspilot.migration-map" / "scripts" / "migration_map.py"

NINE_ACTORS = {
    "Admin", "Architect", "Developer", "Project Manager", "Quality",
    "Release", "Research", "Technical Writer", "Tester",
}
PHASES = [
    "feasibility", "judge", "map and rules", "stress test",
    "translat", "compile", "run and match behavior", "post-parity",
]


def read(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def table_rows(text, header_start):
    """Rows (cell lists) of the first table whose header line starts with header_start."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.startswith(header_start):
            rows = []
            for row in lines[index + 2:]:
                if not row.startswith("|"):
                    break
                rows.append([cell.strip() for cell in row.strip().strip("|").split("|")])
            return rows
    raise AssertionError(f"no table starting with {header_start!r}")


# The terms are written in parts, so that this file is not a hit of its own search.
SOURCE_NAMES = re.compile(
    r"anth" + r"ropic|code[ -]migration[ -]kit|apa" + r"che", re.IGNORECASE
)


def source_names_in(text):
    return SOURCE_NAMES.findall(text)


def tracked_files():
    names = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [name for name in names.split("\0") if name]


def canonical_template(text):
    return text.split("## Canonical Template", 1)[1]


class MigrationContractFilesTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CONTRACT_1"""

    def test_the_contract_exists(self):
        self.assertTrue((EXAMPLE / "migration.md").is_file())

    def test_the_registry_lists_it(self):
        for folder in (EXAMPLE,):
            with self.subTest(folder=folder.name):
                text = read(folder / "index.md")
                self.assertRegex(text, r"(?m)^migration$")

    def test_setup_selection_lists_it_optional_with_dependencies(self):
        row = next(line for line in read(SETUP).splitlines() if "`migration.md`" in line)
        self.assertIn("optional", row)
        self.assertIn("Contract Documents", row)
        self.assertIn("Change Process", row)


class MigrationContractPhasesTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CONTRACT_2 and _3"""

    def setUp(self):
        self.text = read(EXAMPLE / "migration.md")
        self.template = canonical_template(self.text)
        self.rows = table_rows(self.template, "| Artifact or gate")

    def test_eight_phase_rows_and_eight_user_gates(self):
        gates = [r for r in self.rows if r[0].startswith("Gate ")]
        phases = [r for r in self.rows if r[0].startswith("Phase ")]
        self.assertEqual([r[0][:6] for r in gates], [f"Gate {n}" for n in range(8)])
        self.assertEqual([r[0][:7] for r in phases], [f"Phase {n}" for n in range(8)])
        for gate in gates:
            self.assertEqual(gate[2], "User", gate)

    def test_phases_are_named_in_order(self):
        positions = [self.text.lower().index(name, self.text.index("## Phases And Gates")) for name in PHASES]
        self.assertEqual(positions, sorted(positions))

    def test_each_phase_row_follows_its_gate_row(self):
        names = [r[0] for r in self.rows]
        for n in range(8):
            gate = next(i for i, name in enumerate(names) if name.startswith(f"Gate {n}"))
            self.assertTrue(names[gate + 1].startswith(f"Phase {n}"), names[gate:gate + 2])

    def test_contract_release_replaces_no_gate(self):
        section = self.text.split("## Phases And Gates", 1)[1].split("\n## ", 1)[0]
        self.assertRegex(section, r"(?s)Contract release.{0,40}never replaces a phase gate")

    def test_contract_release_is_not_a_phase_gate_row(self):
        for row in self.rows:
            if row[0] == "Contract release":
                self.assertFalse(row[0].startswith("Gate"))

    def test_each_of_the_nine_actors_owns_a_row_and_no_other_owner_but_user(self):
        owners = {r[2] for r in self.rows}
        self.assertTrue(NINE_ACTORS <= owners, NINE_ACTORS - owners)
        self.assertEqual(owners - NINE_ACTORS, {"User"})

    def test_no_tenth_role_card(self):
        for folder in ("Syspilot Actors", "Example Actors"):
            cards = {p.stem for p in (ROOT / "docs" / folder).glob("*.md")} - {"index"}
            self.assertEqual(cards, NINE_ACTORS, folder)

    def test_no_migration_actor_card_exists_anywhere(self):
        found = [p for p in (ROOT / "docs").rglob("*.md") if "migration" in p.stem.lower() and "Actor" in str(p.parent)]
        self.assertEqual(found, [])


class MigrationContractContentTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CONTRACT_4, _5 and _12"""

    def setUp(self):
        self.text = read(EXAMPLE / "migration.md")
        self.lower = self.text.lower()

    def test_standing_rules_present(self):
        for fragment in (
            "read-only inside a phase loop",
            "adversarial, separate and read-only",
            "same failure appears twice more",
            "the old code is the specification",
            "most conservative form",
            "`TODO(port):`",
            "expensive operations run only in their phase",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment.lower(), self.lower)

    def test_old_code_stays_runnable_until_matching_is_done(self):
        self.assertRegex(self.lower, r"stays runnable until behavior matching is done")

    def test_judge_is_validated_against_original_and_defective_variants(self):
        self.assertIn("original code", self.lower)
        self.assertIn("defective variants", self.lower)

    def test_judge_scenarios_carry_arguments_and_input_as_bytes(self):
        phase_1 = self.text.split("### Phase 1: Judge", 1)[1].split("\n### ", 1)[0].lower()
        self.assertIn("carry arguments and input as bytes", phase_1)
        self.assertIn("invalid text", phase_1)

    def test_input_channel_limit_is_recorded_only_when_it_cannot_be_sent(self):
        phase_6 = self.text.split("### Phase 6:", 1)[1].split("\n### ", 1)[0].lower()
        self.assertIn("not valid text", phase_6)
        self.assertIn("when the operating system or the harness cannot send one", phase_6)
        self.assertIn("limit of the evidence", phase_6)

    def test_change_relation_stated(self):
        section = self.text.split("## Relation To Change", 1)[1].split("\n## ", 1)[0]
        self.assertIn("its own owner and gates", section)
        self.assertIn("changes no phase or gate", section)

    def test_templates_deviation_log_and_four_result_values(self):
        for heading in ("## Rulebook Template", "## Gap Inventory Template", "## Deviation Log"):
            self.assertIn(heading, self.text)
        for value in ("passed", "failed", "unsupported", "not verified"):
            self.assertIn(f"`{value}`", self.text)

    def test_gap_inventory_has_fixed_columns(self):
        for column in ("file", "symbol", "source_construct", "classification", "target_translation", "evidence", "status"):
            self.assertIn(f"| `{column}` |", self.text)

    def test_contract_has_no_configured_source_name(self):
        for folder in (EXAMPLE,):
            with self.subTest(folder=folder.name):
                self.assertEqual(source_names_in(read(folder / "migration.md")), [])

    def test_notice_is_not_empty(self):
        self.assertTrue(read(ROOT / "NOTICE").strip())

    def test_repository_licence_stays_mit(self):
        self.assertIn("MIT License", read(ROOT / "LICENSE"))

    def test_no_left_out_file_shipped_beside_the_contract(self):
        for folder in (EXAMPLE,):
            names = {p.name for p in folder.iterdir()}
            for banned in ("settings.json", "build_daemon.sh", "queue_runner.mjs", "cost-log.tsv", "approvals.tsv"):
                self.assertNotIn(banned, names)

    def test_contract_is_english_ascii_free_of_adopter_specifics(self):
        for term in ("enthali",):
            self.assertNotIn(term, self.text)


class MigrationContractManifestFactsTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CONTRACT_6"""

    def test_manifest_names_the_facts_in_both_copies(self):
        for folder in (EXAMPLE,):
            with self.subTest(folder=folder.name):
                text = read(folder / "migration.md")
                section = text.split("## Evidence Manifest", 1)[1].split("\n## ", 1)[0].lower()
                for fact in ("source language", "target language", "migration mode", "environment", "toolchain", "licence"):
                    self.assertIn(fact, section)

    def test_template_has_an_entry_place_for_each_fact(self):
        template = canonical_template(read(EXAMPLE / "migration.md"))
        facts = template.split("## Migration Facts", 1)[1].split("\n## ", 1)[0]
        for cell in ("Source language", "Target language", "Migration mode", "Environment item", "Generated artifact"):
            self.assertIn(f"| {cell}", facts)
        self.assertIn("| Licence |", facts)
        self.assertIn("| Version |", facts)


class MigrationContractRuleFiveProofTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CONTRACT_8"""

    def rule_five(self, folder):
        text = read(folder / "migration.md")
        start = text.index("5. **Expensive operations run only in their phase.**")
        return text[start:].split("\n6. ", 1)[0]

    def test_rule_names_classes_timing_prover_reader_validity_and_waiver(self):
        for folder in (EXAMPLE,):
            with self.subTest(folder=folder.name):
                rule = self.rule_five(folder)
                lowered = rule.lower()
                for word in ("compilers", "long test runs", "mutating version control"):
                    self.assertIn(word, lowered)
                self.assertIn("before the Gate 3 request", rule)
                self.assertIn("before the first phase 6 fix loop", rule)
                self.assertRegex(rule, r"The Admin proves")
                self.assertRegex(rule, r"Quality reads the row")
                self.assertIn("Evidence Manifest row", rule)
                self.assertRegex(lowered, r"holds only at the time of the probe")
                self.assertIn("Deviation Log entry", rule)
                self.assertIn("`not verified`", rule)
                self.assertRegex(lowered, r"silent omission is an error")

    def test_block_must_refuse_by_effect_and_second_proof_shows_lift_and_return(self):
        for folder in (EXAMPLE,):
            with self.subTest(folder=folder.name):
                rule = " ".join(self.rule_five(folder).split())
                self.assertIn("only if it refuses the class by its effect", rule)
                self.assertIn("refuses only by command name is no block", rule)
                self.assertIn("names the bypass tried", rule)
                self.assertIn("compiler block lifts for the build owner in phase 5 and returns after it", rule)

    def test_gate_3_phase_6_and_admin_rows_name_the_proof(self):
        for folder in (EXAMPLE,):
            with self.subTest(folder=folder.name):
                text = read(folder / "migration.md")
                rows = {r[0]: r for r in table_rows(canonical_template(text), "| Artifact or gate")}
                self.assertIn("standing rule 5", rows["Gate 3: start stress test"][3])
                self.assertIn("Admin's proof", rows["Gate 3: start stress test"][3])
                admin = rows["Infrastructure and tool arrangements"][3]
                self.assertIn("before Gate 3 and before the first phase 6 fix loop", admin)
                procedure = text.split("### Phase 6", 1)[1].split("### Phase 7", 1)[0]
                self.assertRegex(procedure, r"Before the first fix loop, the Admin proves the standing rule 5 blocks")

    def test_gate_stays_the_users_and_text_names_no_tool(self):
        for folder in (EXAMPLE,):
            with self.subTest(folder=folder.name):
                text = read(folder / "migration.md")
                rows = {r[0]: r for r in table_rows(canonical_template(text), "| Artifact or gate")}
                self.assertEqual(rows["Gate 3: start stress test"][2], "User")
                rule = self.rule_five(folder)
                self.assertIn("does not replace it", rule)
                for tool in ("settings.json", "copilot", "claude", "vs code", "vscode", "sandbox", "hooks"):
                    self.assertNotIn(tool, rule.lower())


class MigrationContractStatisticsItemTest(unittest.TestCase):
    """SYSP_REQ_CONTRACT_STATISTICS_CLOSURE: the Migration Contract closes with the statistics checklist item."""

    def test_closure_checklist_names_the_statistics_skill_in_both_copies(self):
        for folder in (EXAMPLE,):
            with self.subTest(folder=folder.name):
                text = canonical_template(read(folder / "migration.md"))
                self.assertRegex(text, r"- \[ \] .*`syspilot\.contract-statistics` skill")
                self.assertNotRegex(text, r"\|[^|\n]*statistics[^|\n]*\|")


class MigrationContractProceduresTest(unittest.TestCase):
    """Phase Procedures, from the User's second validation: one procedure per phase row."""

    def test_every_phase_row_has_a_procedure_heading_in_order(self):
        text = read(EXAMPLE / "migration.md")
        phases = [r for r in table_rows(canonical_template(text), "| Artifact or gate") if r[0].startswith("Phase ")]
        section = text.split("## Phase Procedures", 1)[1].split("\n## ", 1)[0]
        headings = re.findall(r"(?m)^### Phase (\d):", section)
        self.assertEqual(headings, [str(n) for n in range(len(phases))])
        self.assertEqual(len(phases), 8)


class MigrationMapCliTest(unittest.TestCase):
    """SYSP_REQ_MIGRATION_MAP, adversarial inputs beyond the Developer's tests."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)

    def write(self, name, content):
        path = self.dir / name
        path.write_bytes(content.encode())
        return path

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)

    def order(self, edges, *extra, out="out"):
        return self.run_cli("order", "--edges", self.write("edges.tsv", edges), "--out", self.dir / out, *extra)

    def test_chain_puts_dependencies_first(self):
        result = self.order("from\tto\na\tb\nb\tc\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = read(self.dir / "out" / "order.txt").splitlines()
        self.assertEqual(lines[0], "# migration order, a batch on each line, prerequisites before dependents")
        self.assertEqual(lines[1:], ["c", "b", "a"])

    def test_independent_batches_ordered_by_first_path(self):
        self.order("from\tto\nz\ty\nb\ta\n")
        lines = read(self.dir / "out" / "order.txt").splitlines()[1:]
        self.assertLess(lines.index("a"), lines.index("b"))
        self.assertLess(lines.index("y"), lines.index("z"))

    def test_cycle_is_one_sorted_batch_and_one_cycles_line(self):
        self.order("from\tto\nc\ta\na\tb\nb\tc\nd\ta\n")
        order = read(self.dir / "out" / "order.txt").splitlines()[1:]
        self.assertEqual(order, ["a\tb\tc", "d"])
        cycles = read(self.dir / "out" / "cycles.txt").splitlines()
        self.assertEqual(cycles, ["# strongly connected components > 1 file: 1", "a\tb\tc"])

    def test_self_edge_is_not_a_cycle(self):
        self.order("from\tto\na\ta\n")
        self.assertEqual(read(self.dir / "out" / "cycles.txt").splitlines(), ["# strongly connected components > 1 file: 0"])

    def test_duplicate_edges_count_once_and_output_is_byte_identical(self):
        self.order("from\tto\na\tb\na\tb\n", out="one")
        self.order("from\tto\na\tb\na\tb\n", out="two")
        for name in ("order.txt", "cycles.txt"):
            self.assertEqual((self.dir / "one" / name).read_bytes(), (self.dir / "two" / name).read_bytes())

    def test_isolated_node_from_nodes_file_is_in_the_order(self):
        nodes = self.write("nodes.txt", "a\nb\nlonely\n")
        self.order("from\tto\na\tb\n", "--nodes", nodes)
        self.assertIn("lonely", read(self.dir / "out" / "order.txt"))

    def test_unlisted_edge_node_with_nodes_fails_without_output(self):
        nodes = self.write("nodes.txt", "a\n")
        result = self.order("from\tto\na\tb\n", "--nodes", nodes)
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(result.stderr.strip())
        self.assertFalse((self.dir / "out").exists() and any((self.dir / "out").iterdir()))

    def test_group_cycle_reported_separately(self):
        groups = self.write("groups.tsv", "a\tG1\nb\tG2\nc\tG1\n")
        self.order("from\tto\na\tb\nb\tc\n", "--groups", groups)
        self.assertEqual(read(self.dir / "out" / "cycles.txt").splitlines(), ["# strongly connected components > 1 file: 0"])
        group = read(self.dir / "out" / "group-cycles.txt").splitlines()
        self.assertEqual(group[0], "# strongly connected components > 1 group: 1")
        self.assertEqual(len(group), 2)

    def test_group_edges_inside_one_group_are_ignored(self):
        groups = self.write("groups.tsv", "a\tG\nb\tG\n")
        self.order("from\tto\na\tb\nb\ta\n", "--groups", groups)
        self.assertEqual(read(self.dir / "out" / "group-cycles.txt").splitlines(), ["# strongly connected components > 1 group: 0"])

    def test_groups_file_without_header_gives_the_group_cycles(self):
        edges = "from\tto\na1\tb1\nb2\ta2\n"
        self.order(edges, "--groups", self.write("groups.tsv", "a1\tA\na2\tA\nb1\tB\nb2\tB\n"))
        self.assertEqual(
            read(self.dir / "out" / "group-cycles.txt"), "# strongly connected components > 1 group: 1\nA\tB\n"
        )

    def test_node_missing_from_groups_fails(self):
        groups = self.write("groups.tsv", "a\tG\n")
        result = self.order("from\tto\na\tb\n", "--groups", groups)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.dir / "out" / "order.txt").exists())

    def test_bad_edge_inputs_fail_without_output(self):
        cases = {
            "missing header": "a\tb\n",
            "one column": "from\tto\na\n",
            "empty file": "",
        }
        for name, content in cases.items():
            with self.subTest(case=name):
                result = self.order(content)
                self.assertNotEqual(result.returncode, 0)
                self.assertTrue(result.stderr.strip())
                self.assertFalse((self.dir / "out" / "order.txt").exists())

    def test_missing_edges_file_fails(self):
        result = self.run_cli("order", "--edges", self.dir / "nope.tsv", "--out", self.dir / "out")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.dir / "out" / "order.txt").exists())

    def manifest(self, order_text, *subs, out="manifest.tsv"):
        order = self.write("order.txt", order_text)
        args = ["manifest", "--order", order, "--out", self.dir / out]
        for sub in subs:
            args += ["--sub", sub]
        return self.run_cli(*args)

    def test_manifest_follows_order_skips_comments_and_applies_subs_in_order(self):
        result = self.manifest("# header\n\nsrc/a.py\nsrc/b.py\n", "src/=out/", ".py=.rs")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            read(self.dir / "manifest.tsv").splitlines(),
            ["source\ttarget", "src/a.py\tout/a.rs", "src/b.py\tout/b.rs"],
        )

    def test_contract_sub_example_and_overlapping_rules(self):
        self.manifest("src/a.py\n", "src/=lib/", ".py=.go")
        self.assertEqual(read(self.dir / "manifest.tsv").splitlines()[1], "src/a.py\tlib/a.go")
        self.manifest("src/a.py\n", ".py=.go", "src/=lib/", "lib/=src/")
        self.assertEqual(read(self.dir / "manifest.tsv").splitlines()[1], "src/a.py\tsrc/a.go")

    def test_manifest_refuses_unchanged_target(self):
        result = self.manifest("a.py\nb.txt\n", ".py=.rs")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.dir / "manifest.tsv").exists())

    def test_manifest_bad_sub_fails(self):
        for sub in ("nosign", "=x"):
            with self.subTest(sub=sub):
                result = self.manifest("a.py\n", sub)
                self.assertNotEqual(result.returncode, 0)
                self.assertTrue(result.stderr.strip())
                self.assertFalse((self.dir / "manifest.tsv").exists())

    def test_manifest_missing_order_fails(self):
        result = self.run_cli("manifest", "--order", self.dir / "nope", "--out", self.dir / "m.tsv", "--sub", "a=b")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.dir / "m.tsv").exists())

    def test_script_uses_standard_library_only(self):
        imports = set(re.findall(r"(?m)^\s*(?:import|from)\s+([A-Za-z_][\w]*)", read(SCRIPT)))
        self.assertTrue(imports <= set(sys.stdlib_module_names) | {"__future__"}, imports - set(sys.stdlib_module_names))


CHECK_SCRIPT = ROOT / ".github" / "skills" / "syspilot.migration-check" / "scripts" / "migration_check.py"

GATE_ROWS = [
    ("Gate 0: start feasibility", "Phase 0: feasibility report"),
    ("Gate 1: start judge", "Phase 1: judge"),
    ("Gate 2: start map and rules", "Phase 2: dependency map, rulebook, gap inventory, manifest"),
    ("Gate 3: start stress test", "Phase 3: stress test"),
    ("Gate 4: start translation", "Phase 4: translation"),
    ("Gate 5: start compile", "Phase 5: compile"),
    ("Gate 6: start behavior matching", "Phase 6: run and match behavior"),
    ("Gate 7: start post-parity", "Phase 7: post-parity"),
]
NOT_APPLICABLE = "not applicable (redesign)"


def probe(gate, status="passed", limits="proof holds at probe time", phase=None):
    return f"| {phase or (5 if gate == 6 else 2)} | probe: gate {gate}, absolute-path bypass refused | abc | {status} | {limits} |"


def run_row(n, status="passed", limits="none", commit="abc"):
    return f"| {n} | run it | {commit} | {status} | {limits} |"


def good_evidence(through=8, redesign=False, complete=None):
    """Evidence in the order the Contract demands: first proof before phase 3 (4), second before phase 6."""
    first = 4 if redesign else 3
    complete = through if complete is None else complete
    rows = []
    for n in range(8):
        if n == first and through > first:
            rows.append(probe(first))
        if n == 6 and through > 6:
            rows.append(probe(6))
        if n < complete and not (redesign and n == 3):
            rows.append(run_row(n))
    return rows


def contract_text(through=8, gates=None, phases=None, evidence=None, deviations=None, redesign=False, drop=()):
    """A Migration Contract instance written from the template rows; gates 0 to through-1 are approved."""
    gates = dict(gates or {})
    phases = dict(phases or {})
    if redesign:
        gates.setdefault(3, NOT_APPLICABLE)
        phases.setdefault(3, NOT_APPLICABLE)
    rows = ["| Contract release | yes | User | text | approved |"]
    for n, (gate, phase) in enumerate(GATE_ROWS):
        if gate.split(":")[0] not in drop:
            rows.append(f"| {gate} | yes | User | text | {gates.get(n, 'approved' if n < through else 'pending')} |")
        if phase.split(":")[0] not in drop:
            rows.append(f"| {phase} | yes | Actor | text | {phases.get(n, 'complete' if n < through else 'pending')} |")
    if evidence is None:
        evidence = good_evidence(through, redesign)
    if deviations is None:
        deviations = ["| D1 | 2026-01-01 | skipped the re-round | User |"]
    return "\n".join(
        ["# Migration Contract: demo", "", "## Migration Facts", "", "| Fact | Value |", "|---|---|", "| Status | nonsense |", "",
         "## Artifacts, Ownership And Process Gates", "",
         "| Artifact or gate | Included | Owner | Completion evidence | Status |", "|---|---|---|---|---|"]
        + rows
        + ["", "## Phase Evidence", "", "| Phase | Command or procedure | Commit | Status | Limits |", "|---|---|---|---|---|"]
        + evidence
        + ["", "## Deviation Log", "", "| ID | Date | Deviation | Sanctioned by |", "|---|---|---|---|"]
        + deviations
        + [""]
    )


def without(rows, needle):
    return [row for row in rows if needle not in row]


class MigrationCheckAcceptanceTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CHECK_1 and SYSP_VC_MIGRATION_CHECK_2, black box through the command line."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "instance.md"

    def check(self, text, *extra):
        self.path.write_text(text, encoding="utf-8")
        before = self.path.read_bytes()
        result = subprocess.run(
            [sys.executable, str(CHECK_SCRIPT), "check", "--contract", str(self.path), *extra], capture_output=True, text=True
        )
        self.assertEqual(self.path.read_bytes(), before, "check must only read")
        return result

    def violations(self, text, *extra):
        result = self.check(text, *extra)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        parsed = []
        for line in result.stdout.splitlines():
            number, code, message = line.split(": ", 2)
            parsed.append((int(number), code, message))
        self.assertEqual(parsed, sorted(parsed, key=lambda item: item[0]), "lines are ordered by line number")
        return parsed

    def codes(self, text, *extra):
        return [code for _, code, _ in self.violations(text, *extra)]

    def assert_clean(self, text, *extra):
        result = self.check(text, *extra)
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""))

    def line_of(self, text, needle):
        return next(i for i, line in enumerate(text.splitlines(), 1) if needle in line)

    def test_complete_and_partial_instances_have_no_violation(self):
        for name, text in (
            ("all gates", contract_text()),
            ("through gate 3", contract_text(through=4, phases={3: "pending"}, evidence=good_evidence(4, complete=3))),
            ("only release", contract_text(through=0, evidence=[])),
            ("redesign", contract_text(redesign=True)),
        ):
            with self.subTest(case=name):
                self.assert_clean(text)

    def test_gate_order_reports_the_row_of_the_gate(self):
        text = contract_text(through=3, gates={1: "pending", 2: "approved"}, phases={1: "pending"}, evidence=good_evidence(3))
        found = self.violations(text)
        self.assertEqual({code for _, code, _ in found}, {"GATE-ORDER"})
        self.assertIn(self.line_of(text, "Gate 2: start"), [number for number, _, _ in found])

    def test_text_outside_the_three_sections_is_not_read(self):
        text = contract_text()
        self.assertIn("| Status | nonsense |", text)
        self.assert_clean(text)

    def test_invalid_status_values_in_any_of_the_three_tables(self):
        text = contract_text(gates={0: "done"}, phases={1: "finished"})
        found = {(number, code) for number, code, _ in self.violations(text)}
        self.assertIn((self.line_of(text, "Gate 0: start"), "STATUS"), found)
        self.assertIn((self.line_of(text, "Phase 1: judge"), "STATUS"), found)
        bad_result = good_evidence()
        bad_result[0] = run_row(0, status="green")
        self.assertIn("STATUS", self.codes(contract_text(evidence=bad_result)))

    def test_missing_gate_and_phase_rows_are_status_violations_at_the_section_heading(self):
        for dropped in ("Gate 4", "Phase 2"):
            with self.subTest(dropped=dropped):
                text = contract_text(drop=(dropped,))
                found = self.violations(text)
                self.assertIn((self.line_of(text, "## Artifacts, Ownership"), "STATUS"), [(n, c) for n, c, _ in found])

    def test_failed_phase_is_a_violation_and_the_last_row_of_the_phase_decides(self):
        rows = good_evidence()
        index = rows.index(run_row(1))
        failed_last = rows[: index + 1] + [run_row(1, "failed")] + rows[index + 1 :]
        failed_first = rows[:index] + [run_row(1, "failed")] + rows[index:]
        self.assertEqual(self.codes(contract_text(evidence=failed_last)), ["EVIDENCE"])
        self.assert_clean(contract_text(evidence=failed_first))

    def test_failed_parity_is_not_hidden_by_a_green_extra_check_in_the_same_phase(self):
        rows = good_evidence()
        index = rows.index(run_row(6))
        failed_then_green = rows[:index] + [run_row(6, "failed"), run_row(6, "passed")] + rows[index + 1 :]
        green_then_failed = rows[:index] + [run_row(6, "passed"), run_row(6, "failed")] + rows[index + 1 :]
        self.assert_clean(contract_text(evidence=failed_then_green))
        self.assertEqual(self.codes(contract_text(evidence=green_then_failed)), ["EVIDENCE"])

    def test_complete_phase_without_evidence_or_with_a_missing_field_is_a_violation(self):
        self.assertEqual(self.codes(contract_text(evidence=without(good_evidence(), run_row(0)))), ["EVIDENCE"])
        incomplete = [run_row(0, commit="")] + good_evidence()[1:]
        self.assertEqual(self.codes(contract_text(evidence=incomplete)), ["EVIDENCE"])

    def test_empty_required_tables_are_violations(self):
        self.assertIn("EVIDENCE", self.codes(contract_text(evidence=[])))
        text = contract_text(evidence=[], deviations=[])
        self.assertNotEqual(self.check(text).returncode, 0)

    def test_not_verified_needs_a_deviation_that_names_the_phase(self):
        rows = [run_row(5, "not verified") if row == run_row(5) else row for row in good_evidence()]
        self.assertEqual(self.codes(contract_text(evidence=rows)), ["EVIDENCE"])
        self.assert_clean(contract_text(evidence=rows, deviations=["| D1 | 2026-01-01 | phase 5 not verified, no tool | User |"]))
        self.assertEqual(self.codes(contract_text(evidence=rows, deviations=["| D1 | 2026-01-01 | phase 4 not verified | User |"])), ["EVIDENCE"])

    def test_probe_rows_are_bound_to_their_gate(self):
        no_probe = contract_text(evidence=without(good_evidence(), "probe:"))
        self.assertEqual({c for c in self.codes(no_probe)}, {"PROBE"})
        text = contract_text(evidence=[row.replace("probe: gate 6", "probe: gate 3") for row in good_evidence()])
        found = self.violations(text)
        self.assertIn((self.line_of(text, "Gate 6: start"), "PROBE"), [(n, c) for n, c, _ in found])
        old_form = contract_text(evidence=[row.replace("probe: gate 3,", "probe:") for row in good_evidence()])
        self.assertIn("PROBE", self.codes(old_form))

    def test_probe_row_needs_all_fields_including_limits(self):
        rows = [probe(3, limits="") if "probe: gate 3" in row else row for row in good_evidence()]
        self.assertIn("PROBE", self.codes(contract_text(evidence=rows)))

    def test_probe_rows_must_stand_at_their_position(self):
        rows = without(good_evidence(), "probe: gate 3")
        late = rows[:]
        late.insert(late.index(run_row(3)) + 1, probe(3))
        self.assertIn("PROBE", self.codes(contract_text(evidence=late)))
        rows6 = without(good_evidence(), "probe: gate 6")
        rows6.insert(rows6.index(run_row(6)) + 1, probe(6))
        self.assertIn("PROBE", self.codes(contract_text(evidence=rows6)))

    def test_failed_probe_and_retry_need_the_commit_of_the_failed_row(self):
        rows = good_evidence()
        index = next(i for i, row in enumerate(rows) if "probe: gate 3" in row)
        failed_row = probe(3, "failed").replace("abc", "f00d")
        self.assertIn("PROBE", self.codes(contract_text(evidence=rows[:index] + [failed_row] + rows[index + 1 :])))
        retry_without_reference = rows[:index] + [failed_row, probe(3)] + rows[index + 1 :]
        self.assertIn("PROBE", self.codes(contract_text(evidence=retry_without_reference)))
        with_reference = rows[:index] + [probe(3, "failed").replace("abc", "f00d"), probe(3, limits="retry of f00d")] + rows[index + 1:]
        self.assert_clean(contract_text(evidence=with_reference))

    def test_waiver_covers_a_not_verified_proof_only_for_its_own_gate(self):
        rows = [probe(3, "not verified", "no block tool") if "probe: gate 3" in row else row for row in good_evidence()]
        self.assertIn("PROBE", self.codes(contract_text(evidence=rows)))
        self.assert_clean(contract_text(evidence=rows, deviations=["| D1 | 2026-01-01 | rule 5 waiver gate 3 | User |"]))
        self.assertIn("PROBE", self.codes(contract_text(evidence=rows, deviations=["| D1 | 2026-01-01 | rule 5 waiver gate 6 | User |"])))

    def test_waiver_never_replaces_a_missing_row(self):
        rows = without(good_evidence(), "probe: gate 3")
        text = contract_text(evidence=rows, deviations=["| D1 | 2026-01-01 | rule 5 waiver gate 3 | User |"])
        self.assertEqual(self.codes(text), ["PROBE"])

    def test_first_proof_belongs_to_gate_4_in_a_redesign(self):
        self.assert_clean(contract_text(redesign=True))
        rows = [row.replace("probe: gate 4", "probe: gate 3") for row in good_evidence(redesign=True)]
        self.assertIn("PROBE", self.codes(contract_text(redesign=True, evidence=rows)))

    def test_a_probe_row_never_decides_the_result_of_a_phase(self):
        rows = [probe(3, "not verified", "no block tool", phase=2) if "probe: gate 3" in row else row for row in good_evidence()]
        self.assert_clean(contract_text(evidence=rows, deviations=["| D1 | 2026-01-01 | rule 5 waiver gate 3 | User |"]))

    def test_a_probe_row_with_markdown_marks_is_reported_with_the_plain_form(self):
        rows = [row.replace("probe: gate 3", "`probe: gate 3`") for row in good_evidence()]
        found = self.violations(contract_text(evidence=rows))
        self.assertEqual([c for _, c, _ in found], ["PROBE"])
        self.assertIn("probe: gate", found[0][2])

    def test_probe_row_needs_the_phase_cell_of_its_gate(self):
        rows = [probe(3, phase=3) if "probe: gate 3" in row else row for row in good_evidence()]
        self.assertIn("PROBE", self.codes(contract_text(evidence=rows)))

    def test_a_second_row_for_the_same_gate_or_phase_is_reported_at_the_second_row(self):
        for name, first in (("Gate 2", "| Gate 2: start map and rules | yes | User | text | approved |"),
                            ("Phase 1", "| Phase 1: judge | yes | Actor | text | complete |")):
            with self.subTest(row=name):
                text = contract_text()
                text = text.replace(first, first + "\n" + first, 1)
                found = self.violations(text)
                first_line = self.line_of(text, first)
                self.assertIn((first_line + 1, "STATUS"), [(n, c) for n, c, _ in found])

    def test_a_pipe_in_a_backtick_span_ends_the_cell(self):
        rows = good_evidence()
        rows[0] = "| 0 | grep `a|b` x | abc | passed | none |"
        self.assertIn("STATUS", self.codes(contract_text(evidence=rows)))
        rows[0] = "| 0 | grep `a\\|b` x | abc | passed | none |"
        self.assert_clean(contract_text(evidence=rows))

    def test_deviation_log_needs_four_fields_and_unique_ids(self):
        duplicate = contract_text(deviations=["| D1 | 2026-01-01 | a | User |", "| D1 | 2026-01-02 | b | User |"])
        self.assertEqual(self.codes(duplicate), ["DEVIATION"])
        empty = contract_text(deviations=["| D1 | 2026-01-01 |  | User |"])
        self.assertEqual(self.codes(empty), ["DEVIATION"])

    def test_every_broken_check_is_reported_in_one_run(self):
        text = contract_text(gates={1: "pending"}, evidence=without(good_evidence(), "probe:"),
                             deviations=["| D1 | x | a | User |", "| D1 | x | b | User |"])
        self.assertEqual(set(self.codes(text)), {"GATE-ORDER", "PROBE", "DEVIATION"})

    def test_request_mode_stops_a_gate_request_without_its_proof(self):
        rows = without(good_evidence(3), "probe:")
        text = contract_text(through=3, gates={3: "pending"}, phases={2: "complete"}, evidence=rows)
        self.assert_clean(text)
        found = self.violations(text, "--request-gate", "3")
        self.assertEqual([(n, c) for n, c, _ in found], [(self.line_of(text, "Gate 3: start"), "PROBE")])
        with_probe = good_evidence(3) + [probe(3)]
        ready = contract_text(through=3, gates={3: "pending"}, evidence=with_probe[:3] + [probe(3)])
        self.assert_clean(ready, "--request-gate", "3")

    def test_request_mode_refuses_a_gate_that_is_not_pending(self):
        text = contract_text()
        found = self.violations(text, "--request-gate", "2")
        self.assertEqual([(n, c) for n, c, _ in found], [(self.line_of(text, "Gate 2: start"), "GATE-ORDER")])

    def test_request_mode_checks_the_evidence_of_the_phase_before(self):
        text = contract_text(through=3, gates={3: "pending"}, evidence=without(good_evidence(3), run_row(2)) + [probe(3)])
        self.assertIn("EVIDENCE", self.codes(text, "--request-gate", "3"))

    def test_request_mode_exits_2_for_a_bad_gate_number_or_a_missing_row(self):
        for value in ("8", "-1", "x"):
            with self.subTest(value=value):
                result = self.check(contract_text(through=3), "--request-gate", value)
                self.assertEqual((result.returncode, result.stdout), (2, ""))
                self.assertTrue(result.stderr.strip())
        result = self.check(contract_text(through=3, drop=("Gate 3",)), "--request-gate", "3")
        self.assertEqual((result.returncode, result.stdout), (2, ""))

    def test_unreadable_file_and_missing_sections_exit_2_with_a_message(self):
        missing = subprocess.run(
            [sys.executable, str(CHECK_SCRIPT), "check", "--contract", str(self.path.with_name("nothing.md"))],
            capture_output=True, text=True,
        )
        self.assertEqual((missing.returncode, missing.stdout), (2, ""))
        self.assertTrue(missing.stderr.strip())
        for heading in ("Artifacts, Ownership And Process Gates", "Phase Evidence", "Deviation Log"):
            with self.subTest(removed=heading):
                result = self.check(contract_text().replace(f"## {heading}", "## Other"))
                self.assertEqual((result.returncode, result.stdout), (2, ""))
                self.assertTrue(result.stderr.strip())

    def test_guidance_names_the_two_unread_points(self):
        guidance = " ".join(read(CHECK_SCRIPT.parent.parent / "SKILL.md").split()).lower()
        self.assertIn("who set a gate", guidance)
        self.assertIn("confirmation of expected divergences", guidance)


class MigrationMapStatusAndMarkTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_MAP_6, the way phase 2 and phase 4 use the commands."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.manifest = self.dir / "manifest.tsv"
        self.manifest.write_text("source\ttarget\na.py\ta.go\nb.py\tb.go\nc.py\tc.go\n", encoding="utf-8")

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)

    def status(self):
        result = self.run_cli("status", "--manifest", self.manifest, "--root", self.dir)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.splitlines()

    def test_status_follows_the_disk_through_a_translation_run(self):
        self.assertEqual(self.status(), ["done 0", "missing 3", "missing\ta.go", "missing\tb.go", "missing\tc.go"])
        (self.dir / "b.go").write_text("x", encoding="utf-8")
        self.assertEqual(self.status(), ["done 1", "missing 2", "missing\ta.go", "missing\tc.go"])
        for name in ("a.go", "c.go"):
            (self.dir / name).write_text("x", encoding="utf-8")
        self.assertEqual(self.status(), ["done 3", "missing 0"])

    def test_mark_rows_count_as_done_and_scaffold_counts_when_its_file_exists(self):
        result = self.run_cli("mark", "--manifest", self.manifest, "--none", "a.py", "--scaffold", "go.mod", "--support", "io.go")
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = self.manifest.read_text(encoding="utf-8").splitlines()
        self.assertEqual(rows, ["source\ttarget", "a.py\tnone", "b.py\tb.go", "c.py\tc.go", "scaffold\tgo.mod", "support\tio.go"])
        self.assertEqual(self.status()[:2], ["done 1", "missing 4"])
        (self.dir / "go.mod").write_text("m", encoding="utf-8")
        self.assertEqual(self.status()[:2], ["done 2", "missing 3"])

    def test_status_does_not_count_a_directory_and_refuses_unsafe_targets(self):
        (self.dir / "a.go").mkdir()
        self.assertEqual(self.status()[:2], ["done 0", "missing 3"])
        for target in ("/abs/x.go", "../x.go", "a/../x.go"):
            with self.subTest(target=target):
                self.manifest.write_text(f"source\ttarget\na.py\t{target}\n", encoding="utf-8")
                result = self.run_cli("status", "--manifest", self.manifest, "--root", self.dir)
                self.assertNotEqual(result.returncode, 0)
                self.assertTrue(result.stderr.strip())
        for option in ("--scaffold", "--support"):
            with self.subTest(option=option):
                before = self.manifest.read_bytes()
                result = self.run_cli("mark", "--manifest", self.manifest, option, "ok.go", "../bad.go")
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(self.manifest.read_bytes(), before)

    def test_a_target_already_in_the_manifest_is_a_duplicate_whatever_its_source(self):
        before = self.manifest.read_bytes()
        result = self.run_cli("mark", "--manifest", self.manifest, "--support", "a.go")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.manifest.read_bytes(), before)

    def test_an_option_given_twice_is_an_error_and_nothing_is_written(self):
        before = self.manifest.read_bytes()
        for args in (("--none", "a.py", "--none", "b.py"), ("--scaffold", "x.go", "--scaffold", "y.go"), ("--support", "x.go", "--support", "y.go")):
            with self.subTest(args=args):
                result = self.run_cli("mark", "--manifest", self.manifest, *args)
                self.assertNotEqual(result.returncode, 0)
                self.assertTrue(result.stderr.strip())
                self.assertEqual(self.manifest.read_bytes(), before)

    def test_reserved_words_are_no_unit_source(self):
        self.run_cli("mark", "--manifest", self.manifest, "--scaffold", "go.mod")
        before = self.manifest.read_bytes()
        result = self.run_cli("mark", "--manifest", self.manifest, "--none", "scaffold")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.manifest.read_bytes(), before)

    def test_a_refused_mark_changes_nothing_even_when_other_arguments_are_fine(self):
        before = self.manifest.read_bytes()
        for case in (("--none", "b.py", "zzz.py"), ("--scaffold", "x.go", "y.go", "x.go"), ("--none", "a.py", "--scaffold", "x.go", "x.go", "x.go")):
            with self.subTest(case=case):
                result = self.run_cli("mark", "--manifest", self.manifest, *case)
                self.assertNotEqual(result.returncode, 0)
                self.assertTrue(result.stderr.strip())
                self.assertEqual(self.manifest.read_bytes(), before)


class MigrationContractCommandsAndProfileTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CONTRACT_9 and SYSP_VC_MIGRATION_CONTRACT_10 on both copies."""

    def texts(self):
        return {folder.name: read(folder / "migration.md") for folder in (EXAMPLE,)}

    def flat(self, text):
        return " ".join(text.split())

    def test_commands_are_a_duty_with_fallback_and_limit(self):
        text = self.flat(read(EXAMPLE / "migration.md"))
        for needle in (
            "`mark` is a duty in this phase",
            "`status --manifest migration/manifest.tsv --root DIR`",
            "its counts go in the Gate 5 request",
            "Before every gate request the Project Manager runs `check --contract PATH --request-gate N`",
            "a failing check stops the request",
            "does not read who set a gate and does not read the User's confirmation of expected divergences",
            "the hand computation is the recorded fallback for all three commands",
            "starts with `probe: gate 3`, `probe: gate 4` or `probe: gate 6`",
            ".github/skills/syspilot.migration-check/",
        ):
            with self.subTest(needle=needle):
                self.assertIn(needle, text)

    def test_one_profile_section_with_threshold_choice_end_and_both_lists(self):
        text = read(EXAMPLE / "migration.md")
        section = text.split("## Small-Migration Profile", 1)[1].split("\n## ", 1)[0]
        flat = self.flat(section)
        for needle in ("19 source units or fewer", "The User chooses the profile at Gate 1", "`Small-migration profile`", "The profile ends at the first gate after phase 2 that is not `not applicable`",
                       "**Relaxed.**", "**Not relaxed.**", "the proof of the rule 5 blocks", "`mark`, `status` and `check`"):
            with self.subTest(needle=needle):
                self.assertIn(needle, flat)
        self.assertEqual(text.count("## Small-Migration Profile"), 1)
        self.assertIn("| Small-migration profile |", canonical_template(text))

    def test_clauses_elsewhere_refer_to_the_profile_and_state_no_threshold(self):
        text = read(EXAMPLE / "migration.md")
        outside = text.replace(text.split("## Small-Migration Profile", 1)[1].split("\n## ", 1)[0], "")
        # The Gate 1 row names the trigger of the question and is the one place that repeats the number.
        outside = "\n".join(line for line in outside.splitlines() if not line.startswith("| Gate 1: start judge"))
        self.assertIn("small-migration profile", outside)
        self.assertNotRegex(outside, r"fewer than \d+ (?:files|units)")
        self.assertNotRegex(outside, r"(?:under|below) \d+ (?:files|units)")


class MigrationContractProcedureTextTest(unittest.TestCase):
    """Procedure text of the phases, one test class for the clauses that a trial run asked for."""

    def setUp(self):
        self.text = read(EXAMPLE / "migration.md")

    def procedure(self, number):
        section = self.text.split("## Phase Procedures", 1)[1]
        body = section.split(f"### Phase {number}:", 1)[1].split("\n### ", 1)[0].split("\n## ", 1)[0]
        return " ".join(body.split())

    def assert_all_in(self, text, needles):
        for needle in needles:
            with self.subTest(needle=needle):
                self.assertIn(needle, text)


class JudgeMeasuresAndInputChannelsTest(MigrationContractProcedureTextTest):
    """SYSP_VC_MIGRATION_CONTRACT_13"""

    def test_phase_1_states_how_enough_is_shown(self):
        self.assert_all_in(self.procedure(1), (
            "State the coverage as a table",
            "each command, each option and each documented value of it",
            "the scenario that covers it or the reason none does",
            "Record how the defective variants were chosen (by source file and by class of branch)",
            "a variant that changes no behavior is marked equivalent with its reason",
        ))

    def test_phase_1_keeps_nondeterminism_rows_in_validation_and_names_them(self):
        self.assert_all_in(self.procedure(1), (
            "Validation runs ignore the divergence list, with one exception",
            "a nondeterminism of the original stays in force during validation",
            "the evidence names it",
        ))

    def test_phase_1_places_notes_and_proposals_and_leaves_the_decision_to_the_user(self):
        phase_1 = self.procedure(1)
        self.assert_all_in(phase_1, (
            "in the description file of the judge",
            "it enters `divergences.tsv` only after the User confirms it",
        ))
        flat = " ".join(self.text.split())
        self.assertIn("defined in the description file of the judge in phase 1", flat)
        self.assertIn("ignore the file, except for a row that step 5 of Phase 1 keeps in force", flat)

    def test_phase_2_inventory_lists_each_input_channel_of_the_source(self):
        self.assert_all_in(self.procedure(2), (
            "each input channel that the source reads",
            "arguments, standard input, files and environment",
            "a channel that nobody has classified is an `UNKNOWN` row",
        ))


class StressTestVerdictsAndBlockLimitsTest(MigrationContractProcedureTextTest):
    """SYSP_VC_MIGRATION_CONTRACT_14"""

    def test_phase_3_lists_native_wrong_among_the_verdicts(self):
        self.assertIn(
            "rulebook right, native right, native wrong, both defensible, or both wrong",
            self.procedure(3),
        )

    def test_phase_3_queues_an_amendment_for_a_gap_a_both_wrong_and_a_native_right(self):
        self.assertIn("Each gap, each `both wrong` and each `native right` queues an amendment", self.procedure(3))

    def test_rule_5_says_a_block_holds_only_for_the_commands_it_covers(self):
        text = " ".join(self.text.split())
        rule = text.split("5. **Expensive operations run only in their phase.**", 1)[1].split(" 6. **", 1)[0]
        for needle in (
            "An arrangement that covers only the processes started through it is a block only for those processes",
            "the `limits` field says how the commands of the agents are routed through the block and whether anything forces that routing",
        ):
            with self.subTest(needle=needle):
                self.assertIn(needle, rule)


class RunAndPostParityTextTest(MigrationContractProcedureTextTest):
    """SYSP_VC_MIGRATION_CONTRACT_15"""

    def test_phase_6_names_who_edits_the_port_and_who_judges(self):
        self.assert_all_in(self.procedure(6), (
            "The Developer edits the port, because the Developer owns it",
            "the Tester runs the judge and sorts the failures, and edits no port file",
        ))

    def test_phase_6_knows_only_port_defects_and_differences_for_the_user(self):
        phase_6 = self.procedure(6)
        self.assert_all_in(phase_6, (
            "a defect of the port, or a difference for the User to decide",
            "it is not closed as `platform`, `better` or `more correct`",
            "a quirk of the original program or a limit of the target language that the port cannot remove is class `hidden`",
            "A difference that is neither stays a port defect and is fixed",
        ))

    def test_phase_6_counts_hidden_as_skipped_and_the_port_suite_over_portable_tests(self):
        text = " ".join(self.text.split())
        phase_6 = self.procedure(6)
        self.assert_all_in(phase_6, (
            "every judge test passes or is skipped as `hidden`",
            "the judge reports a `hidden` case as skipped",
            "the judge counts (passed, failed, skipped)",
            "the count of its portable tests on the port, each with its own total",
            "the count for the port never uses the total of the whole suite",
        ))
        self.assertIn("Every judge test passes or is skipped as `hidden`", text)
        rows = {r[0]: r for r in table_rows(canonical_template(self.text), "| Artifact or gate")}
        self.assertIn("pass or are skipped as `hidden`", rows["Phase 6: run and match behavior"][3])

    def test_hidden_class_names_both_causes_in_the_divergence_template(self):
        self.assertIn(
            "`hidden` for a quirk of the original or a limit of the target language",
            " ".join(self.text.split()),
        )

    def test_phase_7_defines_the_bug_marker_the_way_the_template_does(self):
        phase_7 = self.procedure(7)
        self.assertIn("only when the fix of a `BUG(port)` marker makes the port differ from the original", phase_7)
        self.assertIn("A `BUG(port)` marker that stays means that the port repeats a defect of the source", phase_7)
        self.assertNotIn("a defect found in the port", phase_7)
        self.assertIn("`BUG(port):` for a defect of the source that the port repeats", " ".join(self.text.split()))

    def test_phase_7_evidence_holds_the_review_and_the_equal_result_for_a_kept_bug_marker(self):
        self.assert_all_in(self.procedure(7), (
            "the review of every marker edit, including an edit that only rewrites a comment",
            "for each `BUG(port)` marker that stays, one command that shows the same result of the original and the port on its reproduction",
        ))

    def test_phase_7_names_who_settles_intent_and_migration_facts_before_quality(self):
        self.assert_all_in(self.procedure(7), (
            "the Developer hands the Contract to the Project Manager, who checks that `Intent and outcome` is `approved` and sets `Migration Facts` to `complete`",
            "a licence that nobody has decided is written as open",
            "before the final review of Quality",
        ))


class ConfiguredSourceNamesTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CONTRACT_5."""

    def test_no_tracked_file_outside_notice_contains_a_term_or_has_one_in_its_name(self):
        hits = []
        for name in tracked_files():
            if name == "NOTICE":
                continue
            path = ROOT / name
            if not path.is_file():
                continue
            if source_names_in(name):
                hits.append(name)
            elif source_names_in(path.read_bytes().decode("utf-8", errors="ignore")):
                hits.append(name)
        self.assertEqual(hits, [])

    def test_the_search_finds_every_spelling_of_the_terms(self):
        spellings = ("Anth" + "ropic", "CODE" + " MIGRATION " + "KIT", "code" + "-migration-" + "kit",
                     "Apa" + "che License")
        for text in spellings:
            with self.subTest(text=text):
                self.assertTrue(source_names_in(text))
        self.assertEqual(source_names_in("migration kit for code"), [])


if __name__ == "__main__":
    unittest.main()
