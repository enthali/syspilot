"""Acceptance tests of the coding guidelines page and the Actor memory seeds, read from the shipped files.

Traces: SYSP_REQ_CODING_GUIDELINES (_1, _2), SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE (_1, _2),
SYSP_REQ_SETUP_ACTORS (_2, _4, _10), SYSP_REQ_SETUP_INSTALLATION (_6), SYSP_REQ_ACTOR_MODEL,
SYSP_VC_ACTOR_MODEL_2, SYSP_AC_SETUP_3, SYSP_VC_DEVELOPER_3, SYSP_VC_TESTER_4, SYSP_VC_QUALITY_4.
Setup is a procedure for an Actor, so its rules are checked as text and a render of the seeds that follows them.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SEEDS = ROOT / "profiles" / "tool-dev" / "seeds"
CARDS = ROOT / "profiles" / "tool-dev" / "actors"
GUIDELINES = DOCS / "coding-guidelines.md"
SETUP = (ROOT / "profiles" / "tool-dev" / "setup-admin.md")
ACTOR_INDEX = DOCS / "Syspilot Actors" / "index.md"
ACTOR_MODEL = DOCS / "syspilot" / "requirements" / "req_actor_model.rst"
SETUP_STORY = DOCS / "syspilot" / "userstories" / "us_setup.rst"

ROLES = ["Admin", "Architect", "Developer", "Project Manager", "Quality", "Research", "Technical Writer", "Tester"]
EXTRA = {
    "Project Manager": {"contract registry path", "skills relpath"},
    "Architect": {"skills relpath"},
    "Developer": {"coding guidelines path"},
    "Tester": {"coding guidelines path"},
    "Quality": {"coding guidelines path", "skills relpath"},
}


def read(path):
    return Path(path).read_text(encoding="utf-8")


def needs(path):
    blocks = re.split(r"(?m)^\.\. (?=(?:req|vc|ac)::)", read(path))[1:]
    return {re.search(r":id: (\S+)", block).group(1): " ".join(block.split()) for block in blocks}


def paragraph(role):
    """The seed without its title line and the blank line after it, as Setup defines the summary."""
    lines = read(SEEDS / f"{role}.md").split("\n")
    return "\n".join(lines[2:]).strip("\n")


def render(role, project="Acme", guidelines="docs/coding-guidelines.md"):
    values = {
        "role card path": f"docs/{project} Actors/{role}.md",
        "coding guidelines path": guidelines,
        "contract registry path": f"docs/{project} Contracts/index.md",
        "skills relpath": "../skills" if role == "Project Manager" else "../../skills",
    }
    return re.sub(r"\{([^}]+)\}", lambda m: values[m.group(1)], paragraph(role))


class ActorModelSpecificationTests(unittest.TestCase):
    NEEDS = needs(ACTOR_MODEL) | needs(SETUP_STORY)

    def test_actor_model_needs_defer_role_specific_paths_to_the_canonical_seed_requirement(self):
        distinct_obligations = (
            "SYSP_REQ_ACTOR_MODEL",
            "SYSP_VC_ACTOR_MODEL_2",
            "SYSP_AC_SETUP_3",
        )
        for need_id in distinct_obligations:
            with self.subTest(need_id=need_id):
                self.assertIn("Flight Profile", self.NEEDS[need_id])

        for need_id in distinct_obligations:
            text = self.NEEDS[need_id]
            with self.subTest(need_id=need_id):
                self.assertNotIn("role card and process registry", text)

    def test_trace_relationships_and_stale_blanket_rule_are_corrected(self):
        requirement = self.NEEDS["SYSP_REQ_ACTOR_MODEL"]
        verification = self.NEEDS["SYSP_VC_ACTOR_MODEL_2"]
        acceptance = self.NEEDS["SYSP_AC_SETUP_3"]
        self.assertIn(":verifies: SYSP_REQ_ACTOR_MODEL", verification)
        self.assertIn(":validates: SYSP_US_SETUP", acceptance)
        for text in (requirement, verification, acceptance):
            self.assertNotIn("role card and process registry", text)


class ActorStarterAcceptanceTests(unittest.TestCase):
    def test_rendered_starter_paths_are_exact_resolving_per_role_paths(self):
        expected_extra = {
            "Project Manager": "docs/Syspilot Contracts/index.md",
            "Developer": "docs/coding-guidelines.md",
            "Tester": "docs/coding-guidelines.md",
            "Quality": "docs/coding-guidelines.md",
        }
        for role in ROLES:
            with self.subTest(role=role):
                paths = set(re.findall(r"`([^`]+)`", render(role, project="Syspilot")))
                expected = {f"docs/Syspilot Actors/{role}.md"}
                if role in expected_extra:
                    expected.add(expected_extra[role])
                self.assertEqual(paths, expected)
                for path in paths:
                    self.assertTrue((ROOT / path).is_file(), path)

    def test_actor_guide_defers_to_the_canonical_starter_authority(self):
        text = read(ACTOR_INDEX)
        actor_model = text.split("## Actor Model", 1)[1].split("## Roster", 1)[0]
        self.assertIn(
            "Tool Development Actor Memory Seeds (`profiles/tool-dev/seeds/index.md`)",
            actor_model,
        )
        for competing_policy in ("Contract registry", "coding guidelines", "role card alone"):
            self.assertNotIn(competing_policy, actor_model)


class SeedShapeTests(unittest.TestCase):
    def test_eight_seeds_named_like_the_role_cards_plus_the_index(self):
        seeds = {p.stem for p in SEEDS.glob("*.md")}
        cards = {p.stem for p in CARDS.glob("*.md")}
        self.assertEqual(seeds, cards)
        self.assertEqual(seeds - {"index"}, set(ROLES))

    def test_title_blank_line_and_exactly_one_single_line_paragraph(self):
        for role in ROLES:
            with self.subTest(role=role):
                lines = read(SEEDS / f"{role}.md").rstrip("\n").split("\n")
                self.assertEqual(lines[0], f"# {role}")
                self.assertEqual(lines[1], "")
                self.assertEqual(len(lines), 3, lines)
                self.assertTrue(lines[2].strip())

    def test_each_seed_names_its_role_and_the_role_card_placeholder(self):
        for role in ROLES:
            with self.subTest(role=role):
                text = paragraph(role)
                self.assertRegex(text, rf"^You are (the )?{role}\.")
                self.assertIn("`{role card path}`", text)

    def test_placeholders_are_exactly_the_specified_set_and_sit_in_code_spans(self):
        for role in ROLES:
            with self.subTest(role=role):
                text = paragraph(role)
                names = set(re.findall(r"\{([^}]+)\}", text)) - {"role card path"}
                self.assertEqual(names, EXTRA.get(role, set()))
                code_span_placeholders = set(re.findall(r"`\{([^}`]+)\}`", text))
                self.assertTrue(code_span_placeholders <= names | {"role card path"})
                self.assertTrue(names - {"skills relpath"} <= code_span_placeholders)

    def test_seeds_hold_pointers_only(self):
        for role in ROLES:
            with self.subTest(role=role):
                text = read(SEEDS / f"{role}.md")
                self.assertNotRegex(text, r"<http|https?://", "external link")
                self.assertNotRegex(text, r"\{(req|vc|doc|story|need|ac)\}|\.\. (req|vc|doc)::|SYSP_|:id:", "Needs markup")
                self.assertNotRegex(text, r"Syspilot|docs/Example|Example Actors|Syspilot Contracts|Syspilot Actors", "Syspilot folder")
                for rule in ("bidirectional traceability", "one authoritative source", "non-obvious decisions"):
                    self.assertNotIn(rule, text.lower())

    def test_seed_instructions_per_role(self):
        self.assertEqual(
            paragraph("Project Manager"),
            "You are the Project Manager. Read your role card at `{role card path}`. "
            "Find the project's Contract templates in `{contract registry path}` when initializing a Contract. "
            "Use [syspilot.contract-statistics]({skills relpath}/syspilot.contract-statistics/SKILL.md).")
        for role in ("Admin", "Research", "Technical Writer"):
            self.assertRegex(paragraph(role), rf"^You are (the )?{role}\. Read your role card at `\{{role card path\}}`\.$")
        self.assertIn("[syspilot.impact-python]", paragraph("Architect"))
        self.assertIn("when changing code or tests", paragraph("Developer"))
        self.assertIn("when writing or changing tests", paragraph("Tester"))
        quality = paragraph("Quality")
        self.assertIn("Review code and test changes", quality)
        self.assertIn("Cite the applicable rule in findings.", quality)


class RenderedSeedTests(unittest.TestCase):
    def test_rendered_text_is_one_line_with_no_placeholder_left_and_code_span_paths(self):
        for role in ROLES:
            with self.subTest(role=role):
                text = render(role)
                self.assertNotIn("\n", text)
                self.assertNotIn("{", text)
                self.assertIn(f"`docs/Acme Actors/{role}.md`", text)
                self.assertEqual(text.count("`") % 2, 0)

    def test_only_the_project_manager_summary_names_the_registry(self):
        named = [r for r in ROLES if "Contracts/index.md" in render(r)]
        self.assertEqual(named, ["Project Manager"])

    def test_guidelines_path_reaches_exactly_developer_tester_and_quality(self):
        named = [r for r in ROLES if "`docs/coding-guidelines.md`" in render(r)]
        self.assertEqual(sorted(named), ["Developer", "Quality", "Tester"])
        self.assertIn("`docs/handbook/rules.md`", render("Quality", guidelines="docs/handbook/rules.md"))

    def test_role_card_paths_resolve_to_shipped_cards(self):
        for role in ROLES:
            with self.subTest(role=role):
                self.assertTrue((CARDS / f"{role}.md").is_file())

    def test_jarvis_context_body_equals_title_plus_summary(self):
        for role in ROLES:
            with self.subTest(role=role):
                context = f"# {role}\n\n{render(role)}\n"
                self.assertEqual(context.split("\n", 2)[2].strip(), render(role))


class SetupProcedureTextTests(unittest.TestCase):
    def setUp(self):
        self.text = read(SETUP)

    def test_summary_is_the_seed_paragraph_with_placeholders_replaced_and_nothing_else(self):
        for part in ("`{role card path}`", "`{coding guidelines path}`", "`{contract registry path}`",
                     "nothing added or removed", "one physical line", "Only the Project Manager seed names the registry"):
            self.assertIn(part, self.text)

    def test_existing_guidelines_are_used_unchanged_and_otherwise_the_example_is_installed(self):
        self.assertIn("use it unchanged, and edit nothing in it", self.text)
        self.assertIn("`docs/coding-guidelines.md`, installed as a seeded copy", self.text)
        self.assertIn("There is no decline", self.text)
        self.assertIn("Phase 1 step 6, before any crew `summary` is composed", self.text)
        self.assertRegex(self.text, r"any other existing file there is never overwritten")

    def test_paths_with_control_characters_or_backticks_are_rejected_never_altered(self):
        self.assertRegex(self.text, r"control character, a line break included, or a backtick is not accepted: ask again and never alter it")

    def test_unresolved_guidelines_path_blocks_the_actor_gate(self):
        self.assertIn("Without a resolving guidelines path the Actor gate stays blocked", self.text)

    def test_existing_actors_receive_no_seed_and_keep_their_context(self):
        self.assertIn("receives no seed; it keeps its own `context.md`", self.text)

    def test_seed_folder_is_read_from_the_release_and_not_installed(self):
        rows = [line for line in self.text.splitlines() if line.startswith("|") and "profiles/tool-dev/seeds/" in line]
        self.assertEqual(len(rows), 1, rows)
        self.assertIn("read and not installed", rows[0])
        self.assertNotRegex(rows[0], r"^\|\s*[^|]*\|\s*(copy|generate)")

    def test_setup_writes_no_actor_files_itself(self):
        self.assertIn("Setup writes no `actor.yaml` or `context.md` itself", self.text)


class GuidelinesPageTests(unittest.TestCase):
    def setUp(self):
        self.text = read(GUIDELINES)

    def test_opens_with_the_ownership_statement(self):
        lines = [line for line in self.text.splitlines() if line.strip()]
        self.assertEqual(lines[0], "# Coding Guidelines")
        owner = lines[1]
        self.assertTrue(owner.startswith("**Owner: Quality.**"))
        self.assertIn("only after agreement with the User", owner)
        self.assertIn("Anyone can propose a change", owner)

    def test_rules_are_numbered_so_a_finding_can_cite_them(self):
        numbers = re.findall(r"^(\d+)\. \*\*", self.text, re.M)
        self.assertEqual(numbers, ["1", "2", "3"])
        self.assertIn("names the rule by its number", self.text)

    def test_page_is_generic_and_free_of_needs_markup(self):
        self.assertNotRegex(self.text, r"\{(req|vc|doc|story|need|ac)\}|\.\. (req|vc|doc)::|SYSP_|:id:|```\{")
        self.assertNotRegex(self.text, r"(?i)syspilot|\bcontract\b|\bimpact\b|trace skill|ontology")
        self.assertNotRegex(self.text, r"\]\(")

    def test_initial_rules_carry_the_agreed_wording(self):
        for phrase in ("Verify bidirectional traceability between specifications and the code and tests that implement and verify them.",
                       "This does not require a requirement ID in every function.",
                       "Document interface behavior and non-obvious decisions.",
                       "Keep one authoritative source for each rule.",
                       "they are not competing statements of the rule."):
            self.assertIn(phrase, self.text)

    def test_page_is_in_the_navigation_and_the_guideline_is_stated_once(self):
        index = read(DOCS / "index.rst")
        self.assertRegex(index, re.compile(r"^[ \t]+coding-guidelines[ \t]*$", re.M))
        for other in list((DOCS / "Syspilot Actors").glob("*.md")) + list(CARDS.glob("*.md")) + list(SEEDS.glob("*.md")):
            self.assertNotIn("bidirectional traceability", read(other).lower(), other.name)

    def test_setup_example_is_this_one_file(self):
        self.assertIn("| Coding guidelines | copy one file, only when the User confirmed no existing guidelines | `profiles/tool-dev/scaffold/coding-guidelines.md` | `docs/coding-guidelines.md` | seeded copy |", read(SETUP))


class RoleCardTests(unittest.TestCase):
    SENTENCE = {
        "Developer": "When changing code or tests, the Developer follows the project's coding guidelines.",
        "Tester": "When writing or changing tests, the Tester follows the project's coding guidelines.",
        "Quality": "Reviews code and test changes against the project's coding guidelines and cites the rule a finding rests on.",
    }

    def test_cards_carry_the_duty_without_a_path_in_source_and_example(self):
        for role, sentence in self.SENTENCE.items():
            for path in (DOCS / "Syspilot Actors" / f"{role}.md", CARDS / f"{role}.md"):
                with self.subTest(role=role, folder=path.parent.name):
                    text = read(path)
                    self.assertIn(sentence, text)
                    line = next(l for l in text.splitlines() if "coding guidelines" in l)
                    self.assertNotRegex(line, r"docs/|\.md|`")

    def test_example_cards_are_identical_to_their_sources(self):
        for role in self.SENTENCE:
            with self.subTest(role=role):
                self.assertEqual(read(DOCS / "Syspilot Actors" / f"{role}.md"), read(CARDS / f"{role}.md"))

    def test_other_roles_carry_no_guidelines_duty(self):
        for role in set(ROLES) - set(self.SENTENCE):
            with self.subTest(role=role):
                self.assertNotIn("coding guidelines", read(CARDS / f"{role}.md"))


class BuiltGraphTests(unittest.TestCase):
    def test_documentation_needs_include_their_requirements(self):
        path = DOCS / "_build" / "html" / "needs.json"
        if not path.is_file():
            self.skipTest("documentation not built")
        data = json.loads(path.read_text(encoding="utf-8"))
        needs = data["versions"][data["current_version"]]["needs"]
        self.assertEqual(needs["SYSP_DOC_CODING_GUIDELINES"]["includes"], ["SYSP_REQ_CODING_GUIDELINES"])
        self.assertIn(
            "SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE",
            needs["SYSP_DOC_PROFILE_TOOL_DEV"]["includes"],
        )
        for vc in ("SYSP_VC_CODING_GUIDELINES_1", "SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_1",
                   "SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_2", "SYSP_VC_SETUP_ACTORS_10",
                   "SYSP_VC_SETUP_INSTALLATION_6"):
            self.assertIn(vc, needs)


if __name__ == "__main__":
    unittest.main()
