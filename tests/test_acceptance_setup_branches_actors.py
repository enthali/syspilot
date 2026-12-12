"""Acceptance of the Change setup-branches-and-existing-actors (GitHub #63 and #64).

SYSP_REQ_SETUP_BRANCHES (SYSP_VC_SETUP_BRANCHES_1, _2) and SYSP_REQ_SETUP_ACTORS (SYSP_VC_SETUP_ACTORS_5, _11) with their
neighbours SYSP_REQ_SETUP_HANDOFF, _INSTALLATION, _NAMING and _CONTINUATION_REQUEST.
A Setup Contract is a Markdown process that an Admin executes, so no program runs it. These tests check what can be
checked: the binding rule applied to the real example sources, the role-specific references against the real seeds, and
that the specification, both Setup Contracts, the Evidence Summary and the guides state the same rules.
tests/test_acceptance_modular_setup.py holds the Developer's wording assertions; this file does not repeat them.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CONTRACTS = DOCS / "Syspilot Contracts"
BOOTSTRAP_PATH = ROOT / "bootstrap" / "setup.md"
ADMIN_SETUP = ROOT / "profiles" / "tool-dev" / "setup-admin.md"
EXAMPLES = ROOT / "profiles" / "tool-dev" / "contracts"
SEEDS = ROOT / "profiles" / "tool-dev" / "seeds"
REQ_SETUP = DOCS / "syspilot" / "requirements" / "req_setup.rst"
ROLES = ("Project Manager", "Architect", "Developer", "Tester", "Quality", "Research", "Technical Writer", "Admin")
INTEGRATION = "{integration branch}"
RELEASE = "{release branch}"


def read(path):
    return Path(path).read_text(encoding="utf-8").replace("\r\n", "\n")


def flat(text):
    return re.sub(r"\s+", " ", text)


def needs():
    blocks = re.split(r"(?m)^\.\. (?=req::|vc::)", read(REQ_SETUP))[1:]
    return {re.search(r":id: (\S+)", b).group(1): flat(b) for b in blocks}


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def bind(text, release, integration):
    return text.replace(INTEGRATION, integration).replace(RELEASE, release)


ADMIN = read(ADMIN_SETUP)
BOOTSTRAP = read(BOOTSTRAP_PATH)
NEEDS = needs()


class SpecificationTraceTests(unittest.TestCase):
    def test_the_branch_requirement_is_approved_realized_and_verified(self):
        need = NEEDS["SYSP_REQ_SETUP_BRANCHES"]
        self.assertIn(":status: approved", need)
        self.assertIn(":implements: SYSP_US_SETUP", need)
        self.assertIn(":realized_by: profiles/tool-dev/setup-admin.md", need)
        self.assertTrue(ADMIN_SETUP.is_file())
        for vc in ("SYSP_VC_SETUP_BRANCHES_1", "SYSP_VC_SETUP_BRANCHES_2"):
            self.assertIn(":verifies: SYSP_REQ_SETUP_BRANCHES", NEEDS[vc])
            self.assertIn(":status: approved", NEEDS[vc])

    def test_the_onboarding_criterion_verifies_the_actors_requirement(self):
        self.assertIn(":verifies: SYSP_REQ_SETUP_ACTORS", NEEDS["SYSP_VC_SETUP_ACTORS_11"])
        self.assertIn(":status: approved", NEEDS["SYSP_VC_SETUP_ACTORS_11"])

    def test_the_three_guides_include_the_branch_requirement(self):
        index = read(DOCS / "syspilot" / "documentation" / "index.rst")
        for need in ("SYSP_DOC_GETTING_STARTED", "SYSP_DOC_OPERATIONS", "SYSP_DOC_BRANCHING"):
            block = re.split(r"(?m)^\.\. (?=doc::)", index)
            block = next(b for b in block if f":id: {need}" in b)
            self.assertIn("SYSP_REQ_SETUP_BRANCHES", block, need)

    def test_the_stale_seeded_identity_sentences_are_gone_from_the_specification(self):
        text = flat(read(REQ_SETUP))
        self.assertNotIn("Seeded files shall remain byte-identical to their examples with no substitution.", text)
        self.assertNotIn("a pre-existing Admin's ``context.md`` shall remain untouched", text)
        self.assertNotIn("Only the declared Admin continuation request is sent", text)


class PlaceholderBindingTests(unittest.TestCase):
    """SYSP_VC_SETUP_BRANCHES_2 applied to the real seeded Contracts."""

    def test_only_change_and_release_carry_the_branch_placeholders(self):
        carriers = sorted(p.name for p in EXAMPLES.glob("*.md") if INTEGRATION in read(p) or RELEASE in read(p))
        self.assertEqual(carriers, ["change.md", "release.md"])

    def test_the_two_names_are_the_only_branch_placeholders_in_the_examples(self):
        found = set()
        for name in ("change.md", "release.md"):
            found |= set(re.findall(r"\{[^{}\n]*branch[^{}\n]*\}", read(EXAMPLES / name)))
        self.assertEqual(found, {INTEGRATION, RELEASE})

    def test_binding_leaves_no_placeholder_and_changes_no_other_text(self):
        for name in ("change.md", "release.md"):
            source = read(EXAMPLES / name)
            bound = bind(source, "rel-x", "int-y")
            self.assertNotIn(INTEGRATION, bound, name)
            self.assertNotIn(RELEASE, bound, name)
            self.assertNotIn("rel-x", source)
            self.assertNotIn("int-y", source)
            self.assertEqual(bound.replace("rel-x", RELEASE).replace("int-y", INTEGRATION), source, name)

    def test_single_branch_mode_binds_both_placeholders_to_one_name(self):
        bound = bind(read(EXAMPLES / "release.md"), "main", "main")
        self.assertNotIn("{", "".join(re.findall(r"\{[^{}\n]*branch[^{}\n]*\}", bound)))

    def test_every_other_seeded_contract_is_free_of_substitution_targets(self):
        for path in EXAMPLES.glob("*.md"):
            if path.name in ("change.md", "release.md"):
                continue
            text = read(path)
            self.assertNotIn(INTEGRATION, text, path.name)
            self.assertNotIn(RELEASE, text, path.name)

    def test_the_contract_binds_exactly_the_placeholder_spellings_of_the_examples(self):
        text = ADMIN
        self.assertIn("replaces every occurrence of each placeholder with the branch name confirmed in Branch Topology and changes no other byte", flat(text))
        self.assertIn(INTEGRATION, text)
        self.assertIn(RELEASE, text)
        self.assertIn("A selection without `release.md` binds the placeholders of `change.md` only.", flat(text))

    def test_integrity_inventory_and_naming_requirements_carry_the_same_exception(self):
        for need in ("SYSP_REQ_SETUP_INSTALLATION", "SYSP_REQ_SETUP_NAMING", "SYSP_VC_SETUP_NAMING_4", "SYSP_VC_SETUP_BRANCHES_2"):
            self.assertIn("SYSP_REQ_SETUP_BRANCHES" if "REQ" in need else "change.md", NEEDS[need], need)
        integrity = next(l for l in ADMIN.splitlines() if l.startswith("| Integrity |"))
        inventory = next(l for l in ADMIN.splitlines() if l.startswith("| Contract processes |"))
        for line in (integrity, inventory):
            self.assertIn("`change.md` and `release.md`", line)
            self.assertIn("branch placeholders", line)


class BranchTopologyTests(unittest.TestCase):
    TOPOLOGY = flat(section(ADMIN, "### Branch Topology", "### Contract Selection"))
    PHASE6 = flat(section(ADMIN, "## Phase 6", "## Phase 7"))

    def test_every_state_of_the_integration_branch_has_a_phase_6_action(self):
        for action in ("use the local branch", "create a local tracking branch from the remote reference for a remote-only branch",
                       "create it from `{release branch}` when it is absent"):
            self.assertIn(action, self.PHASE6)

    def test_each_blocker_is_recorded_for_the_user_instead_of_resolved_by_setup(self):
        self.assertIn("when two remotes carry it at different commits, stop with a recorded blocker", self.TOPOLOGY)
        self.assertIn("When `{release branch}` itself does not exist, stop with a recorded blocker", self.TOPOLOGY)
        self.assertIn("never altered", self.TOPOLOGY)
        self.assertIn("git check-ref-format --branch", self.TOPOLOGY)

    def test_inspection_is_read_only_and_names_its_evidence_source(self):
        self.assertIn("read-only", self.TOPOLOGY)
        self.assertIn("git ls-remote --heads", self.TOPOLOGY)
        self.assertIn("recording which of the two was used", self.TOPOLOGY)
        step9 = flat(section(ADMIN, "\n9. Confirm the branch topology", "\n## Phase 2"))
        self.assertIn("no branch is created here", step9)

    def test_single_branch_mode_is_never_chosen_by_setup(self):
        self.assertIn("It defaults to `development`", self.TOPOLOGY)
        self.assertIn("Setup never selects that mode on its own", self.TOPOLOGY)
        self.assertIn("integration branch}` equals `{release branch}`", self.TOPOLOGY)

    def test_the_merge_target_and_the_untouched_release_branch_agree_with_the_specification(self):
        handoff = NEEDS["SYSP_REQ_SETUP_HANDOFF"]
        self.assertIn("integration into the confirmed ``{integration branch}``", handoff)
        self.assertIn("keeping ``{release branch}`` untouched when distinct", handoff)
        self.assertIn("`{release branch}` stays untouched when it differs from `{integration branch}`", self.PHASE6)
        self.assertNotIn("User-selected target branch", ADMIN)

    def test_the_names_are_persisted_in_every_place_the_specification_lists(self):
        toml = section(ADMIN, "```toml", "```")
        self.assertIn('release_branch = "{confirmed release branch}"', toml)
        self.assertIn('integration_branch = "{confirmed integration branch}"', toml)
        self.assertIn("integration_branch", NEEDS["SYSP_REQ_SETUP_INSTALLATION"])
        evidence = section(ADMIN, "## Evidence Summary", "\n\n\n") if "\n\n\n" in ADMIN else ADMIN.split("## Evidence Summary", 1)[1]
        self.assertRegex(evidence, r"(?m)^\| Branch topology \| pending \| pending \|$")
        baseline = next(l for l in ADMIN.splitlines() if l.startswith("| Baseline |"))
        self.assertIn("`release_branch` and `integration_branch`", baseline)

    def test_the_pm_handoff_names_both_branches_in_contract_and_specification(self):
        phase7 = section(ADMIN, "## Phase 7", "## Failure")
        self.assertIn("the confirmed `{release branch}` and `{integration branch}`", phase7)
        self.assertIn("confirmed ``{release branch}`` and ``{integration branch}``", NEEDS["SYSP_REQ_SETUP_HANDOFF"])
        self.assertIn("commit the Setup record on `{integration branch}`", flat(phase7))

    def test_a_later_change_of_a_branch_name_reopens_the_gates(self):
        self.assertIn("A later change of either name is a widened scope after which the affected gates are set back to `pending`", self.TOPOLOGY)


class PreExistingActorTests(unittest.TestCase):
    def test_the_roles_and_references_of_the_contract_match_the_real_seeds(self):
        card, registry, guidelines = set(), set(), set()
        for role in ROLES:
            seed = read(SEEDS / f"{role}.md")
            if "{role card path}" in seed:
                card.add(role)
            if "{contract registry path}" in seed:
                registry.add(role)
            if "{coding guidelines path}" in seed:
                guidelines.add(role)
        self.assertEqual(card, set(ROLES))
        self.assertEqual(registry, {"Project Manager"})
        self.assertEqual(guidelines, {"Developer", "Tester", "Quality"})

    def test_the_contract_and_the_specification_state_that_mapping(self):
        step = flat(section(ADMIN, "\n7. Inspect every pre-existing target Actor", "\n8. Record the paths"))
        self.assertIn("the role card path for all eight, the Contract registry path for the Project Manager only, and the guidelines path for the Developer, the Tester and Quality only", step)
        spec = NEEDS["SYSP_REQ_SETUP_ACTORS"]
        self.assertIn("role card for all eight; Contract registry for Project Manager only; coding guidelines for Developer, Tester and Quality only", spec)
        self.assertIn("coding guidelines for Developer, Tester and Quality only", NEEDS["SYSP_VC_SETUP_ACTORS_11"])

    def test_the_inspection_covers_both_ways_an_actor_counts_as_pre_existing(self):
        step = flat(section(ADMIN, "\n7. Inspect every pre-existing target Actor", "\n8. Record the paths"))
        self.assertIn("`created: false` or present in the before scan", step)
        self.assertIn("once the target paths are resolved", step)

    def test_setup_never_writes_another_actors_memory_in_any_document(self):
        step = flat(section(ADMIN, "\n7. Inspect every pre-existing target Actor", "\n8. Record the paths"))
        self.assertIn("Never write or edit the `context.md` of another Actor", step)
        self.assertIn("Read its `context.md` only", step)
        self.assertIn("never directly overwrite or edit another Actor's ``context.md``", NEEDS["SYSP_REQ_SETUP_ACTORS"])
        self.assertIn("Bootstrap does not compare the path itself", flat(BOOTSTRAP))
        self.assertIn("never edits the Admin's `context.md`", flat(BOOTSTRAP))

    def test_a_message_needs_consent_and_each_non_consent_path_sends_nothing(self):
        step = flat(section(ADMIN, "\n7. Inspect every pre-existing target Actor", "\n8. Record the paths"))
        self.assertLess(step.index("ask the User whether Admin Setup may send"), step.index("send it with `jarvis_sendMessage` only after that consent"))
        self.assertIn("Without consent, or when the send fails, send nothing more, record the failure, and give the User the missing paths", step)
        self.assertIn("A pre-existing Actor that carries every expected reference receives no message", step)
        self.assertIn("The pre-existing Admin is covered by step 5 and receives no message from itself", step)

    def test_a_send_is_recorded_as_delivery_and_never_as_completion(self):
        step = flat(section(ADMIN, "\n7. Inspect every pre-existing target Actor", "\n8. Record the paths"))
        self.assertIn("Record a send as `queued` or `sent`", step)
        self.assertIn("never as proof that the Actor has applied the update", step)
        self.assertIn("recorded only as queued/sent and never claimed as proof that the receiving Actor has already applied the self-update", NEEDS["SYSP_REQ_SETUP_ACTORS"])

    def test_the_admin_path_comparison_is_deferred_until_the_role_card_path_exists(self):
        request = flat(section(BOOTSTRAP, "7. The request text contains", "\n8. "))
        self.assertIn("only when the Admin already existed before Bootstrap", request)
        self.assertIn("once Admin Setup has confirmed the project and installed the Admin role card", request)
        step5 = flat(section(ADMIN, "\n5. When the Admin was created by Bootstrap", "\n6. "))
        self.assertIn("A pre-existing Admin is not updated by this step", step5)
        self.assertIn("Setup does not edit its `context.md`", step5)
        self.assertIn("deferring the actual path comparison", NEEDS["SYSP_REQ_SETUP_CONTINUATION_REQUEST"])

    def test_the_inspection_evidence_and_the_message_allowance_are_consistent_across_gates(self):
        self.assertRegex(ADMIN, r"(?m)^\| Pre-existing Actors \| pending \| pending \|$")
        self.assertIn("Admin Setup opens no Actor session itself. Its only messages are the consented onboarding messages of step 7", flat(ADMIN))
        discovery = next(l for l in ADMIN.splitlines() if l.startswith("| Jarvis actor discovery |"))
        self.assertIn("no message except the consented onboarding messages", discovery)
        actor_files = next(l for l in ADMIN.splitlines() if l.startswith("| Actor files |"))
        self.assertIn("its `context.md` was not edited by Setup", actor_files)
        self.assertNotIn("wrote no message to any queue", ADMIN)
        self.assertNotIn("writes no message to any queue", ADMIN)

    def test_the_actor_steps_stay_numbered_without_gaps(self):
        steps = re.findall(r"(?m)^(\d+)\. ", section(ADMIN, "### Syspilot Actor Setup", "## Phase 4"))
        self.assertEqual([int(s) for s in steps], list(range(1, len(steps) + 1)))


class GuideTests(unittest.TestCase):
    def test_getting_started_states_defaults_consent_and_the_delivery_limit(self):
        text = flat(read(DOCS / "getting-started.md"))
        self.assertIn("The integration branch defaults to `development`", text)
        self.assertIn("requires your explicit choice", text)
        self.assertIn("only with your consent", text)
        self.assertIn("A queued request does not mean the Actor has already updated its memory", text)

    def test_branching_guide_names_the_three_states_and_both_stops(self):
        text = flat(read(DOCS / "branching.md"))
        for part in ("reuses an existing local branch", "tracks a remote-only branch from its remote reference", "creates an absent branch from the release branch",
                     "If remotes disagree", "confirmed release branch is missing", "A separate release branch stays untouched"):
            self.assertIn(part, text)
        self.assertNotIn("merges into the branch the User selected", text)

    def test_operations_guide_lists_the_records_and_the_role_mapping(self):
        text = flat(read(DOCS / "operations.md"))
        for part in ("`release_branch` and `integration_branch`", "the role card for every Actor, the Contract registry for the Project Manager, and coding guidelines for Developer, Tester, and Quality",
                     "It reports missing paths without editing another Actor's memory", "not whether a recipient applied the update"):
            self.assertIn(part, text)


if __name__ == "__main__":
    unittest.main()
