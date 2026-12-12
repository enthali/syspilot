"""Acceptance tests for the Change two-part-contracts-and-compaction.

They pin, for the canonical and the Example multi-instance Contracts, that Part 1 carries each durable rule once,
that Part 2 carries a Process pointer and none of the moved prose, that the runtime structure the actors and
scripts rely on is unchanged, and that specification, guides, doc Needs and the handling instruction agree.
The Developer's unit tests in test_two_part_contracts.py are not repeated.
"""
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SYSPILOT = DOCS / "Syspilot Contracts"
EXAMPLE = ROOT / "profiles" / "tool-dev" / "contracts"
SPEC = DOCS / "syspilot" / "requirements" / "req_contract_documents.rst"
INDEX = DOCS / "syspilot" / "documentation" / "index.rst"
INSTRUCTION = ROOT / ".github" / "instructions" / "syspilot.contract-handling.instructions.md"
BASE = "ca824f2"

KINDS = {
    "canonical change": (SYSPILOT / "change.md", "Change"),
    "canonical release": (SYSPILOT / "release.md", "Release"),
    "example change": (EXAMPLE / "change.md", "Change"),
    "example release": (EXAMPLE / "release.md", "Release"),
    "example process-change": (EXAMPLE / "process-change.md", "Process Change"),
}

PART2_HEADINGS = {
    "canonical change": ["Canonical Change Contract Template", "Handover log", "Resources", "Intent And Outcome",
                         "Artifacts, Ownership And Process Gates", "Architecture And Specification",
                         "Infrastructure Impact", "User-Facing Documentation", "Example Sync",
                         "Implementation And Unit Verification", "Acceptance Testing", "Quality Review",
                         "User Validation And Approval", "Closure"],
    "example change": ["Canonical Change Contract Template", "Handover log", "Resources", "Intent And Outcome",
                       "Artifacts, Ownership And Process Gates", "Architecture And Specification",
                       "Infrastructure Impact", "User-Facing Documentation",
                       "Implementation And Unit Verification", "Acceptance Testing", "Quality Review",
                       "User Validation And Approval", "Closure"],
    "canonical release": ["Canonical Release Contract Template", "Handover log", "Resources", "Objective And Scope",
                          "Artifacts, Ownership And Process Gates", "Change Inventory", "Version", "Preflight",
                          "Release Notes", "User-Facing Documentation", "Infrastructure Impact",
                          "Release Verification", "Publication", "Closure"],
    "example process-change": ["Canonical Template", "Handover log", "Intent And Outcome",
                               "Artifacts, Ownership And Process Gates", "Version Control",
                               "Changed Process Documents", "Quality Review", "User Validation", "Closure"],
}
PART2_HEADINGS["example release"] = PART2_HEADINGS["canonical release"]

CLOSURE_ITEMS = {"canonical change": 10, "canonical release": 10, "example change": 10,
                 "example release": 10, "example process-change": 9}

# Part 2 word ceilings: the measured size plus about three percent.
PART2_WORDS = {"canonical change": 1680, "canonical release": 1340, "example change": 1550,
               "example release": 1310, "example process-change": 740}

# Prose that moved into Part 1, with the kinds whose Part 1 carries it.
MOVED_PROSE = {
    "The handing-over actor appends one line": ["canonical change", "canonical release"],
    "Verification is fully automated": ["canonical change", "example change"],
    "Keep the table synchronized": ["canonical change", "canonical release"],
    "Keep this table synchronized": ["example change", "example release"],
    "explicitly delegates validation": ["canonical change", "example change"],
    "When the approved intent widens": ["canonical change"],
    "only statement of artifact and gate ownership": ["canonical change", "canonical release"],
    "forwarded claim does not establish the User": ["canonical change", "example change"],
}


def read(path):
    return Path(path).read_text(encoding="utf-8").replace("\r\n", "\n")


def flat(text):
    return re.sub(r"\s+", " ", text)


def split(path):
    part1, marker, part2 = read(path).partition("\n## Canonical")
    assert marker, path
    return part1, "## Canonical" + part2


def need_block(rst, need_id):
    start = rst.index(f":id: {need_id}")
    end = rst.find("\n.. ", start)
    return flat(rst[start:end if end != -1 else None])


class ProcessPointerTests(unittest.TestCase):
    def test_every_runtime_template_carries_exactly_one_read_first_pointer_in_its_header(self):
        for name, (path, _) in KINDS.items():
            with self.subTest(kind=name):
                part2 = split(path)[1]
                header = part2.split("## Handover log", 1)[0]
                self.assertEqual(part2.count("**Process:**"), 1)
                self.assertEqual(header.count("**Process:**"), 1)
                self.assertIn(". Read it first; its rules apply to this Contract.<br>", header)

    def test_canonical_pointers_name_their_own_existing_process_document(self):
        for name in ("canonical change", "canonical release"):
            path = KINDS[name][0]
            relative = path.relative_to(ROOT).as_posix()
            self.assertIn(f"**Process:** {relative}. Read it first", split(path)[1], name)
            self.assertTrue((ROOT / relative).is_file())

    def test_example_pointers_are_project_root_relative_placeholders_for_their_own_kind(self):
        for name, (path, kind) in KINDS.items():
            if name.startswith("canonical"):
                continue
            with self.subTest(kind=name):
                part2 = split(path)[1]
                self.assertIn(f"**Process:** {{project-root-relative path to the adopted {kind} process document}}.", part2)
                self.assertNotIn("docs/Syspilot Contracts", part2)

    def test_the_example_initialization_tells_the_project_to_fill_the_pointer(self):
        for name in ("example change", "example release", "example process-change"):
            part1 = split(KINDS[name][0])[0]
            self.assertRegex(flat(part1), r"[Ff]ill `Process` with the project-root-relative path to this adopted document", name)

    def test_part_one_says_it_has_two_parts_and_names_its_template(self):
        for name in ("canonical change", "canonical release", "example change", "example release"):
            text = flat(split(KINDS[name][0])[0])
            self.assertIn("Part 1", text, name)
            self.assertIn("Part 2", text, name)
            self.assertIn("docs/changes/" if "change" in name else "docs/releases/", text, name)

    def test_the_example_kinds_hardcode_no_syspilot_folder_name(self):
        for name, (path, _) in KINDS.items():
            if not name.startswith("canonical"):
                self.assertNotIn("Syspilot Contracts", read(path), name)


class SingleSourceTests(unittest.TestCase):
    def test_moved_prose_lives_once_in_part_one_and_never_in_part_two(self):
        for phrase, kinds in MOVED_PROSE.items():
            for name in kinds:
                with self.subTest(kind=name, phrase=phrase):
                    part1, part2 = (flat(p) for p in split(KINDS[name][0]))
                    self.assertEqual(part1.count(phrase), 1)
                    self.assertEqual(part2.count(phrase), 0)

    def test_no_kind_repeats_any_moved_prose_in_part_two(self):
        for name, (path, _) in KINDS.items():
            part2 = flat(split(path)[1])
            for phrase in MOVED_PROSE:
                with self.subTest(kind=name, phrase=phrase):
                    self.assertNotIn(phrase, part2)

    def test_the_canonical_change_part_one_keeps_every_rule_the_template_dropped(self):
        rules = flat(split(KINDS["canonical change"][0])[0].split("## Contract Rules", 1)[1])
        for label in ("**Handover log.**", "**Scope change.**", "**Ownership.**", "**Quality review.**",
                      "**Open Quality Issues.**", "**User validation.**", "**Impact and documentation.**",
                      "**Tailoring.**"):
            self.assertIn(label, rules)
        self.assertIn("In unattended mode, keep it `pending` until the User returns", rules)
        self.assertIn("do not make the Project Manager the validation owner", rules)

    def test_runtime_templates_stay_slim(self):
        for name, (path, _) in KINDS.items():
            words = len(split(path)[1].split())
            self.assertLessEqual(words, PART2_WORDS[name], name)


class RuntimeStructureTests(unittest.TestCase):
    def test_part_two_headings_are_exactly_the_runtime_sections(self):
        for name, expected in PART2_HEADINGS.items():
            with self.subTest(kind=name):
                part2 = split(KINDS[name][0])[1]
                self.assertEqual(re.findall(r"(?m)^## (.*)$", part2), expected)

    def test_closure_checklists_keep_their_items(self):
        for name, count in CLOSURE_ITEMS.items():
            with self.subTest(kind=name):
                closure = split(KINDS[name][0])[1].rsplit("\n## Closure", 1)[1]
                self.assertEqual(len(re.findall(r"(?m)^- \[ \]", closure)), count)

    def test_handover_log_table_remains_in_every_template(self):
        for name, (path, _) in KINDS.items():
            log = split(path)[1].split("## Handover log", 1)[1].split("\n## ", 1)[0]
            self.assertIn("| Date | Time | From | To | Note |", log, name)

    def test_the_operation_mode_line_survives_in_every_template(self):
        for name, (path, _) in KINDS.items():
            self.assertRegex(split(path)[1], r"(?m)^(- )?\*\*Operation Mode(\*\*:|:\*\*)", name)

    def test_the_release_template_keeps_what_the_record_check_reads(self):
        for name in ("canonical release", "example release"):
            part2 = split(KINDS[name][0])[1]
            for needle in ("**Preflighted commit P:**", "**Version:**", "| Artifact or gate | Included | Owner |",
                           "| Objective and scope |", "| Release start |", "| Version |"):
                self.assertIn(needle, part2, name)

    def test_the_canonical_change_still_carries_the_push_closure_item(self):
        self.assertEqual(split(KINDS["canonical change"][0])[1].count("is pushed to its configured remote"), 2)

    def test_single_run_setup_contracts_stay_whole(self):
        for name in ("setup.md", "setup-admin.md"):
            path = ROOT / "bootstrap" / name if name == "setup.md" else ROOT / "profiles" / "tool-dev" / name
            text = read(path)
            self.assertNotIn("**Process:**", text)
            self.assertNotIn("\n## Canonical", text)


class SpecificationTests(unittest.TestCase):
    def setUp(self):
        self.rst = read(SPEC)

    def test_the_requirement_and_its_criteria_are_approved_and_linked(self):
        self.assertIn(":status: approved", need_block(self.rst, "SYSP_REQ_CONTRACT_TWO_PART"))
        for vc in ("SYSP_VC_CONTRACT_TWO_PART_1", "SYSP_VC_CONTRACT_TWO_PART_2"):
            block = need_block(self.rst, vc)
            self.assertIn(":verifies: SYSP_REQ_CONTRACT_TWO_PART", block)
            self.assertIn(":status: approved", block)

    def test_the_requirement_names_exactly_the_current_multi_instance_kinds(self):
        for need in ("SYSP_REQ_CONTRACT_TWO_PART", "SYSP_VC_CONTRACT_TWO_PART_1"):
            block = need_block(self.rst, need)
            for kind in ("change.md", "release.md", "process-change.md", "future multi-instance kind"):
                self.assertIn(kind, block, need)
            self.assertNotIn("migration.md", block, need)

    def test_single_run_kinds_are_excluded_and_the_release_record_check_is_protected(self):
        block = need_block(self.rst, "SYSP_REQ_CONTRACT_TWO_PART")
        self.assertIn("Single-run materialized Contracts (``setup.md``, ``setup-admin.md``) are not split", block)
        self.assertIn("scripts/check_release_record.py", block)
        self.assertIn("Jarvis-managed", block)

    def test_the_second_criterion_pins_the_instruction_invariants(self):
        block = need_block(self.rst, "SYSP_VC_CONTRACT_TWO_PART_2")
        self.assertIn('applyTo: "**"', block)
        self.assertIn("unchanged", block)
        self.assertIn("filenames remain stable", block)

    def test_inheritance_and_refresh_follow_the_two_part_structure(self):
        inheritance = need_block(self.rst, "SYSP_REQ_CONTRACT_INHERITANCE")
        self.assertIn("Part 1 for multi-instance kinds under ``SYSP_REQ_CONTRACT_TWO_PART``", inheritance)
        refresh = need_block(self.rst, "SYSP_REQ_CONTRACT_REFRESH")
        self.assertIn("Part 1", refresh)
        self.assertIn("``Process``", refresh)


class DocumentationTests(unittest.TestCase):
    NEEDS = (
        "SYSP_DOC_METHODOLOGY",
        "SYSP_DOC_CHANGE_CONTRACT",
        "SYSP_DOC_CUSTOMIZATION",
        "SYSP_DOC_PROFILE_TOOL_DEV",
    )
    UNTOUCHED = ("SYSP_DOC_PRODUCT_MODEL", "SYSP_DOC_GETTING_STARTED", "SYSP_DOC_PORTAL", "SYSP_DOC_UPGRADE")

    def includes(self, need):
        index = read(INDEX)
        block = index[index.index(f":id: {need}"):]
        end = block.find("\n.. ", 1)
        return flat(block[:end if end != -1 else None])

    def test_the_four_surfaces_that_explain_the_structure_include_the_requirement(self):
        for need in self.NEEDS:
            self.assertRegex(self.includes(need), r"SYSP_REQ_CONTRACT_TWO_PART\b", need)

    def test_the_surfaces_that_do_not_explain_it_do_not_claim_it(self):
        for need in self.UNTOUCHED:
            self.assertNotIn("SYSP_REQ_CONTRACT_TWO_PART", self.includes(need), need)

    def test_the_guides_explain_part_one_part_two_and_the_process_field(self):
        methodology = flat(read(DOCS / "methodology.md"))
        self.assertIn("A recurring Contract has two parts", methodology)
        self.assertIn("Its `Process` header points to Part 1", methodology)
        self.assertIn("Part 1 document named by `Process` when present", methodology)
        self.assertIn("`Process` header points to Part 1", flat(read(DOCS / "change-contract.md")))
        self.assertIn("put durable rules in Part 1 and copy only the Part 2", flat(read(DOCS / "customization.md")))


class HandlingInstructionTests(unittest.TestCase):
    def test_the_acknowledgement_reads_part_one_before_verifying_responsibility(self):
        ack = next(l for l in read(INSTRUCTION).splitlines() if l.startswith("- **ACK**"))
        self.assertLess(ack.index("`Process` header field"), ack.index("Verify that the named commit"))
        self.assertIn("escalate the discrepancy", ack)

    def test_the_instruction_applies_to_every_file(self):
        self.assertIn('applyTo: "**"', read(INSTRUCTION).split("---")[1])

    def test_the_instruction_keeps_every_handoff_rule(self):
        text = flat(read(INSTRUCTION))
        for needle in ("pick the next included artifact owner", "commit the Contract with its related artifacts as one consistent state before sending",
                       "The message names the Contract path and the commit", "no instruction to a receiver who owns the next artifact",
                       "the consulting actor stays read-only for the Contract and versioned work artifacts",
                       "Questions and escalation do not transfer `Current responsibility`"):
            self.assertIn(needle, text)

    @unittest.skipUnless(
        subprocess.run(["git", "merge-base", "--is-ancestor", BASE, "HEAD"], cwd=ROOT).returncode == 0,
        "base commit not in history")
    def test_jarvis_instructions_are_unchanged_since_the_base_of_the_change(self):
        out = subprocess.run(["git", "diff", "--name-only", BASE, "HEAD", "--", ".github/instructions/jarvis-*"],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout
        self.assertEqual(out.strip(), "")


if __name__ == "__main__":
    unittest.main()
