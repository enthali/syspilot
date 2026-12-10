"""Two-part Contract documents and the compact Contract-handling instruction."""

import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "docs" / "Syspilot Contracts"
INSTRUCTION = ROOT / ".github" / "instructions" / "syspilot.contract-handling.instructions.md"


def read(path):
    return path.read_text(encoding="utf-8")


def parts(name, marker):
    text = read(CONTRACTS / name)
    part1, part2 = text.split(marker, 1)
    return part1, part2


class TwoPartKindTests(unittest.TestCase):
    KINDS = {
        "change.md": "## Canonical Change Contract Template",
        "release.md": "## Canonical Release Contract Template",
    }

    def test_part_one_defines_the_rules_and_part_two_points_to_it(self):
        for name, marker in self.KINDS.items():
            with self.subTest(kind=name):
                part1, part2 = parts(name, marker)
                self.assertIn("## Contract Rules", part1)
                self.assertRegex(part2, rf"\*\*Process:\*\* docs/Syspilot Contracts/{re.escape(name)}\. Read it first")

    def test_the_slim_template_does_not_repeat_process_prose(self):
        _, part2 = parts("change.md", self.KINDS["change.md"])
        for prose in ("Verification is fully automated", "The handing-over actor appends one line"):
            self.assertNotIn(prose, part2)

    def test_the_release_template_keeps_what_the_record_check_reads(self):
        _, part2 = parts("release.md", self.KINDS["release.md"])
        for needle in ("**Version and tag:**", "**Version:**", "## Objective And Scope", "## Change Inventory"):
            self.assertIn(needle, part2)

    def test_the_method_states_the_two_part_structure_and_the_part_one_refresh(self):
        method = " ".join(read(CONTRACTS / "contract-documents.md").split())
        self.assertIn("Part 1 is the process definition", method)
        self.assertIn("Part 2 is a slim runtime template", method)
        self.assertIn("Part 1 document named by the instance's `Process` field", method)


class HandlingInstructionTests(unittest.TestCase):
    def setUp(self):
        self.text = read(INSTRUCTION)

    def test_it_stays_always_applicable_and_keeps_every_invariant(self):
        self.assertIn('applyTo: "**"', self.text)
        for needle in ("**HANDOFF**", "**ACK**", "**CONSULT**", "**CONSULTRESPOND**",
                       "never transfers `Current responsibility`", "actionable blocker and escalate",
                       "as one consistent state before sending"):
            with self.subTest(needle=needle):
                self.assertIn(needle, self.text)

    def test_the_acknowledgement_also_reads_the_part_one_process(self):
        ack = next(line for line in self.text.splitlines() if line.startswith("- **ACK**"))
        self.assertIn("`Process` header field", ack)

    def test_the_jarvis_instructions_are_untouched(self):
        result = subprocess.run(
            ["git", "status", "--porcelain", "--", ".github/instructions/jarvis-*"],
            cwd=ROOT, capture_output=True, text=True, check=True)
        self.assertEqual(result.stdout.strip(), "")


if __name__ == "__main__":
    unittest.main()
