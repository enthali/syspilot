import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / ".github" / "skills" / "syspilot.migration-check" / "scripts" / "migration_check.py"
)

PROBE3 = "| 2 | probe: gate 3 bypass refused | abc | passed | none |"
PROBE6 = "| 5 | probe: gate 6 bypass refused | abc | passed | none |"
GATES = ["Release", "Gate 0", "Gate 1", "Gate 2", "Gate 3", "Gate 4", "Gate 5", "Gate 6", "Gate 7"]


def instance(gates=None, phases=None, evidence=None, deviations=None):
    """A valid instance through Gate 7 with two probe rows; arguments replace parts."""
    gate_status = gates or {n: "approved" for n in range(8)}
    phase_status = phases or {n: "complete" for n in range(8)}
    rows = ["| Contract release | yes | User | text | approved |"]
    for n in range(8):
        rows.append(f"| Gate {n}: start | yes | User | text | {gate_status[n]} |")
        rows.append(f"| Phase {n}: work | yes | Actor | text | {phase_status[n]} |")
    if evidence is None:
        evidence = [PROBE3] + [f"| {n} | cmd | abc | passed | none |" for n in range(8)]
        evidence.insert(7, PROBE6)
    if deviations is None:
        deviations = ["| D1 | 2026-01-01 | skipped x | User |"]
    return "\n".join(
        ["# Migration Contract: x", "", "## Artifacts, Ownership And Process Gates", "",
         "| Artifact or gate | Included | Owner | Completion evidence | Status |", "|---|---|---|---|---|"]
        + rows
        + ["", "## Phase Evidence", "", "| Phase | Command or procedure | Commit | Status | Limits |", "|---|---|---|---|---|"]
        + evidence
        + ["", "## Deviation Log", "", "| ID | Date | Deviation | Sanctioned by |", "|---|---|---|---|"]
        + deviations
        + [""]
    )


def instance_evidence():
    return instance().split("## Phase Evidence")[1].split("## Deviation")[0].strip().splitlines()[2:]


class MigrationCheckTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.path = Path(self.temp_dir.name) / "contract.md"

    def run_check(self, text):
        self.path.write_text(text, encoding="utf-8")
        before = self.path.read_bytes()
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "check", "--contract", str(self.path)], capture_output=True, text=True
        )
        self.assertEqual(self.path.read_bytes(), before)
        return result

    def lines(self, text):
        return text.splitlines()

    def assert_violation(self, text, code, needle):
        result = self.run_check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        matches = [l for l in result.stdout.splitlines() if f": {code}: " in l and needle in l]
        self.assertEqual(len(matches), 1, result.stdout)
        number = int(matches[0].split(":")[0])
        return number

    def test_valid_instance_has_no_violation(self):
        result = self.run_check(instance())
        self.assertEqual((result.returncode, result.stdout), (0, ""))

    def test_gate_order_reports_the_gate_line(self):
        gates = {n: "approved" for n in range(8)}
        gates[2] = "pending"
        phases = {n: "complete" for n in range(8)}
        phases[2] = "pending"
        text = instance(gates=gates, phases=phases)
        number = self.assert_violation(text, "GATE-ORDER", "Gate 3 is approved but Phase 2")
        self.assertTrue(self.lines(text)[number - 1].startswith("| Gate 3"))

    def test_phase_complete_needs_its_gate(self):
        gates = {n: "approved" for n in range(8)}
        gates[5] = "pending"
        gates[6] = gates[7] = "pending"
        self.assert_violation(instance(gates=gates), "GATE-ORDER", "Phase 5 is complete but Gate 5")

    def test_status_values(self):
        phases = {n: "complete" for n in range(8)}
        phases[4] = "done"
        self.assert_violation(instance(phases=phases), "STATUS", "Phase 4: invalid status 'done'")
        phases[4] = "not applicable (no build)"
        self.assertEqual(self.run_check(instance(phases=phases)).returncode, 0)
        evidence = ["| 0 | cmd | abc | ok | none |"]
        self.assert_violation(instance(evidence=evidence), "STATUS", "'ok'")

    def test_evidence(self):
        base = instance_evidence()
        missing = [r for r in base if not r.startswith("| 5 | cmd")]
        self.assert_violation(instance(evidence=missing), "EVIDENCE", "Phase 5 is complete without")
        empty = [r.replace("| none |", "|  |") if r.startswith("| 5 | cmd") else r for r in base]
        self.assert_violation(instance(evidence=empty), "EVIDENCE", "Phase 5 is complete without")
        failed = base + ["| 5 | cmd | abc | failed | x |"]
        self.assert_violation(instance(evidence=failed), "EVIDENCE", "last evidence result is failed")
        unverified = base[:7] + ["| 5 | cmd | abc | not verified | x |"] + base[7:]
        self.assert_violation(instance(evidence=unverified), "EVIDENCE", "no Deviation Log row names phase 5")
        named = ["| D1 | 2026-01-01 | phase 5 not verified | User |"]
        self.assertEqual(self.run_check(instance(evidence=unverified, deviations=named)).returncode, 0)
        last_probe = base[:-1] + ["| 7 | cmd | abc | passed | x |", "| 7 | probe: gate 6 x | abc | failed | x |"]
        self.assertNotIn("EVIDENCE", self.run_check(instance(evidence=last_probe)).stdout)

    def probe_violation(self, evidence, needle, deviations=None):
        return self.assert_violation(instance(evidence=evidence, deviations=deviations), "PROBE", needle)

    def test_probe_rules(self):
        base = instance_evidence()
        self.assertEqual(self.run_check(instance(evidence=base)).returncode, 0)
        self.probe_violation([r for r in base if r != PROBE3], "Gate 3 is approved without a probe row")
        self.probe_violation([r.replace("gate 3", "gate 6") if r == PROBE3 else r for r in base], "Gate 3 is approved without")
        self.probe_violation(base + ["| 6 | cmd | abc | passed | x |", "| 6 | probe: gate 3 again | abc | passed | x |"][:0] + [PROBE3.replace("| 2 |", "| 6 |")], "must stand before every row of Phase 3")
        notverified = [PROBE3.replace("passed", "not verified")] + base[1:]
        self.probe_violation(notverified, "no Deviation Log row says 'rule 5 waiver gate 3'")
        other = ["| D1 | 2026-01-01 | rule 5 waiver gate 6 | User |"]
        self.probe_violation(notverified, "no Deviation Log row says", other)
        ok = ["| D1 | 2026-01-01 | rule 5 waiver gate 3 | User |"]
        self.assertEqual(self.run_check(instance(evidence=notverified, deviations=ok)).returncode, 0)
        self.probe_violation([r for r in base if r != PROBE3], "without a probe row", ok)
        failed = [PROBE3.replace("passed", "failed")] + base[1:]
        self.probe_violation(failed, "is failed")
        retry = [PROBE3.replace("passed", "failed").replace("abc", "c1"), PROBE3.replace("abc", "c2")] + base[1:]
        self.probe_violation(retry, "does not name its commit 'c1'")
        named = [PROBE3.replace("passed", "failed").replace("abc", "c1"), PROBE3.replace("abc", "c2").replace("none", "retry of c1")] + base[1:]
        self.assertEqual(self.run_check(instance(evidence=named)).returncode, 0)
        self.probe_violation([PROBE3.replace("| none |", "|  |")] + base[1:], "does not have all five fields")
        late6 = [r for r in base if r != PROBE6] + [PROBE6]
        self.probe_violation(late6, "Gate 6 (line")

    def test_gate_four_in_a_redesign(self):
        gates = {n: "approved" for n in range(8)}
        gates[3] = "not applicable"
        phases = {n: "complete" for n in range(8)}
        phases[3] = "not applicable"
        base = [PROBE3.replace("gate 3", "gate 4")] + [r for r in instance_evidence() if r != PROBE3 and not r.startswith("| 3 | cmd")]
        self.assertEqual(self.run_check(instance(gates=gates, phases=phases, evidence=base)).returncode, 0)
        text = instance(gates=gates, phases=phases, evidence=[r for r in base if "probe: gate 4" not in r])
        self.assert_violation(text, "PROBE", "Gate 4 is approved without a probe row")

    def test_missing_rows_are_status_violations(self):
        text = instance().replace("| Gate 5: start | yes | User | text | approved |\n", "")
        self.assert_violation(text, "STATUS", "row Gate 5 is missing")

    def test_duplicate_rows_escaped_bars_and_probe_form(self):
        text = instance().replace("| Gate 5: start", "| Gate 5: again | yes | User | text | approved |\n| Gate 5: start")
        self.assert_violation(text, "STATUS", "Gate 5 has a second row")
        escaped = instance(deviations=["| D1 | 2026-01-01 | a \\| b | User |"])
        self.assertEqual(self.run_check(escaped).returncode, 0)
        base = instance_evidence()
        marked = [PROBE3.replace("probe: gate 3", "`probe: gate 3`") if r == PROBE3 else r for r in base]
        self.probe_violation(marked, "plain text 'probe: gate 3'")
        wrong = [PROBE3.replace("| 2 |", "| 3 |") if r == PROBE3 else r for r in base]
        self.probe_violation(wrong, "must have Phase cell 2")

    def request(self, text, gate):
        self.path.write_text(text, encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(SCRIPT), "check", "--contract", str(self.path), "--request-gate", str(gate)],
            capture_output=True, text=True,
        )

    def pending_gate3(self, evidence):
        gates = {n: "approved" if n < 3 else "pending" for n in range(8)}
        phases = {n: "complete" if n < 3 else "pending" for n in range(8)}
        return instance(gates=gates, phases=phases, evidence=evidence)

    def test_request_gate(self):
        evidence = [f"| {n} | cmd | abc | passed | none |" for n in range(3)]
        text = self.pending_gate3(evidence)
        result = self.request(text, 3)
        self.assertEqual(result.returncode, 1, result.stdout)
        number = int(result.stdout.split(":")[0])
        self.assertIn(": PROBE: Gate 3 is approved without", result.stdout)
        self.assertTrue(text.splitlines()[number - 1].startswith("| Gate 3"))
        self.assertEqual(self.request(self.pending_gate3([PROBE3] + evidence), 3).returncode, 0)
        self.assertEqual(self.request(instance(), 3).returncode, 1)
        for bad in (8, -1):
            result = self.request(text, bad)
            self.assertEqual(result.returncode, 2)
            self.assertTrue(result.stderr)
        missing = text.replace("| Gate 3: start | yes | User | text | pending |\n", "")
        self.assertEqual(self.request(missing, 3).returncode, 2)

    def test_gate_zero_request_does_not_need_released_contract(self):
        gates = {n: "pending" for n in range(8)}
        phases = {n: "pending" for n in range(8)}
        text = instance(gates=gates, phases=phases).replace(
            "| Contract release | yes | User | text | approved |", "| Contract release | yes | User | text | pending |"
        )
        result = self.request(text, 0)
        self.assertEqual(result.returncode, 0, result.stdout)
        approved = text.replace("| Gate 0: start | yes | User | text | pending |", "| Gate 0: start | yes | User | text | approved |")
        self.assertIn("Contract release is not", self.run_check(approved).stdout)

    def test_unreduced_choice_list_gets_a_hint(self):
        text = instance().replace("| Gate 1: start | yes | User | text | approved |", "| Gate 1: start | yes | User | text | pending / approved |")
        self.assertIn("a list of choices", self.run_check(text).stdout)

    def test_deviation_log(self):
        rows = ["| D1 | 2026-01-01 | x | User |", "| D1 | 2026-01-02 | y | User |", "| D2 | 2026-01-02 |  | User |"]
        result = self.run_check(instance(deviations=rows))
        codes = [l.split(": ")[1] for l in result.stdout.splitlines()]
        self.assertEqual(codes, ["DEVIATION", "DEVIATION"])
        self.assertIn("repeats", result.stdout)
        self.assertIn("four filled fields", result.stdout)

    def test_unreadable_file_and_missing_section_exit_2(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "check", "--contract", str(self.path)], capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 2)
        self.assertTrue(result.stderr)
        result = self.run_check(instance().replace("## Deviation Log", "## Other"))
        self.assertEqual(result.returncode, 2)
        self.assertIn("Deviation Log", result.stderr)

    def test_example_template_is_checkable(self):
        template = Path(__file__).resolve().parents[1] / "docs" / "Example Contracts" / "migration.md"
        result = self.run_check(template.read_text(encoding="utf-8"))
        self.assertIn(result.returncode, (0, 1))
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
