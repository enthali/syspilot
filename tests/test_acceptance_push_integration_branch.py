"""Acceptance tests for the Change push-integration-branch-at-closure.

They pin that the canonical and the example Change Contract carry the same closure push obligation, that the
specification, the Contracts and the guides state the same rules, and that nothing grants a push of `main` or of the
feature branch. The Developer's unit tests in test_change_closure_push.py are not repeated.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CANONICAL = DOCS / "Syspilot Contracts" / "change.md"
EXAMPLE = ROOT / "profiles" / "tool-dev" / "contracts" / "change.md"
SPEC = DOCS / "syspilot" / "requirements" / "req_change_contract.rst"
BRANCHING = DOCS / "branching.md"
CHANGE_GUIDE = DOCS / "change-contract.md"
INDEX = DOCS / "syspilot" / "documentation" / "index.rst"


def read(path):
    return Path(path).read_text(encoding="utf-8")


def flat(text):
    return re.sub(r"\s+", " ", text)


def closure_items(path):
    closure = read(path).split("\n## Closure", 1)[1]
    return [l for l in closure.splitlines() if l.startswith("- [ ]")]


def version_control_row(path):
    return next(l for l in read(path).splitlines() if l.startswith("| Version control |"))


def need_block(rst, need_id):
    start = rst.index(f":id: {need_id}")
    end = rst.find("\n.. ", start)
    return flat(rst[start:end if end != -1 else None])


class ContractMirrorTests(unittest.TestCase):
    def test_each_closure_checklist_has_exactly_one_push_item(self):
        for path in (CANONICAL, EXAMPLE):
            items = [i for i in closure_items(path) if "pushed to its configured remote" in i]
            self.assertEqual(len(items), 1, path.name)

    def test_the_push_item_sits_between_integration_and_current_blocker(self):
        for path in (CANONICAL, EXAMPLE):
            items = closure_items(path)
            push = next(i for i, l in enumerate(items) if "pushed to its configured remote" in l)
            self.assertIn("squash-integrated into", items[push - 1], path.name)
            self.assertIn("Current blocker is `none`", items[push + 1], path.name)

    def test_the_example_closure_checklist_mirrors_the_canonical_one_with_the_placeholder(self):
        canonical = "\n".join(closure_items(CANONICAL)).replace("`development`", "`{integration branch}`")
        self.assertEqual("\n".join(closure_items(EXAMPLE)), canonical)

    def test_the_example_version_control_row_mirrors_the_canonical_one_with_the_placeholder(self):
        self.assertEqual(version_control_row(EXAMPLE), version_control_row(CANONICAL).replace("`development`", "`{integration branch}`"))

    def test_the_example_keeps_no_hardcoded_development_in_its_push_text(self):
        for text in (closure_items(EXAMPLE)[6], version_control_row(EXAMPLE)):
            self.assertNotIn("`development`", text)
            self.assertIn("`{integration branch}`", text)

    def test_the_push_item_is_unchecked_in_both_templates(self):
        for path in (CANONICAL, EXAMPLE):
            self.assertTrue(all(l.startswith("- [ ]") for l in closure_items(path)))
            self.assertEqual(sum("pushed to its configured remote" in l for l in read(path).splitlines()), 2, path.name)

    def test_the_push_item_has_both_exits(self):
        for path in (CANONICAL, EXAMPLE):
            item = next(l for l in closure_items(path) if "pushed to its configured remote" in l)
            self.assertIn("a local-only repository records that no remote is configured", item)
            self.assertIn("a failed push leaves this item open", item)

    def test_neither_contract_grants_a_push_of_main_or_the_feature_branch_at_closure(self):
        for path in (CANONICAL, EXAMPLE):
            item = next(l for l in closure_items(path) if "pushed to its configured remote" in l)
            self.assertNotIn("main", item)
            self.assertNotIn("feature branch", item)
            row = version_control_row(path)
            self.assertNotRegex(row, r"pushed to its configured remote.*feature")


class SpecificationTests(unittest.TestCase):
    def setUp(self):
        self.spec = read(SPEC)

    def test_the_new_criterion_verifies_the_closure_requirement_and_is_approved(self):
        block = need_block(self.spec, "SYSP_VC_CHANGE_INTEGRATION_2")
        self.assertIn(":verifies: SYSP_REQ_CHANGE_CLOSURE", block)
        self.assertIn(":status: approved", block)

    def test_the_closure_requirement_keeps_the_exits_and_the_local_feature_branches(self):
        block = need_block(self.spec, "SYSP_REQ_CHANGE_CLOSURE")
        for part in ("recording that no remote is configured satisfies that item",
                     "a failed push when a remote is configured leaves the item open and blocks closure",
                     "Feature branches remain local"):
            self.assertIn(part, block)

    def test_the_version_control_requirement_extends_the_authority_but_not_to_main(self):
        block = need_block(self.spec, "SYSP_REQ_CHANGE_VERSION_CONTROL")
        self.assertIn("pushing ``development``", block)
        self.assertIn("leaving promotion to ``main`` to a Release Contract", block)
        self.assertIn("grants no promotion to ``main``", need_block(self.spec, "SYSP_VC_CHANGE_VERSION_CONTROL_1"))

    def test_the_criterion_text_names_both_templates(self):
        block = need_block(self.spec, "SYSP_VC_CHANGE_INTEGRATION_2")
        self.assertIn("``development`` in the canonical template", block)
        self.assertIn("``{integration branch}`` in the example", block)


class GuideTests(unittest.TestCase):
    def test_branching_states_who_pushes_what_and_when(self):
        text = flat(read(BRANCHING))
        for part in ("After committing the closure record, the Project Manager pushes `development` to its configured remote",
                     "If no remote is configured, the Project Manager records that fact",
                     "A failed push blocks closure",
                     "Promoting `development` to `main` is release"):
            self.assertIn(part, text)

    def test_branching_still_says_feature_branches_stay_local(self):
        self.assertIn("Feature branches stay local and are not pushed", flat(read(BRANCHING)))

    def test_the_change_guide_names_the_integration_branch_only(self):
        text = flat(read(CHANGE_GUIDE))
        self.assertIn("pushes only the integration branch to its configured remote, not the feature branch", text)
        self.assertIn("If the push fails, the checklist item stays open and blocks closure", text)
        self.assertIn("A local-only repository satisfies this step by recording that no remote is configured", text)

    def test_the_branching_need_includes_the_closure_requirement(self):
        index = read(INDEX)
        block = index[index.index(":id: SYSP_DOC_BRANCHING"):]
        block = block[:block.index("\n.. ", 1)]
        for need in ("SYSP_REQ_CHANGE_VERSION_CONTROL", "SYSP_REQ_CHANGE_CLOSURE"):
            self.assertRegex(block, rf"{need}\b")

    def test_the_guides_and_contract_agree_on_the_failure_consequence(self):
        for text in (read(BRANCHING), read(CHANGE_GUIDE)):
            self.assertIn("blocks closure", flat(text))
        self.assertIn("leaves this item open", read(CANONICAL))


if __name__ == "__main__":
    unittest.main()
