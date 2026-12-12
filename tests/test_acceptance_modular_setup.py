"""Requirement tests for the modular-setup Change: Setup is split into the Bootstrap Contract (`setup.md`) and the
Admin Setup Contract (`setup-admin.md`). The checks are text-level on the shipped Contracts, requirements, guides and
role cards. They do not show that an executor obeys the Contracts and are not evidence of a live Setup, a live Jarvis
continuation or a tool provisioning."""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "docs" / "Syspilot Contracts"
BOOTSTRAP = ROOT / "bootstrap" / "setup.md"
ADMIN_SETUP = ROOT / "profiles" / "tool-dev" / "setup-admin.md"
REQ_SETUP = ROOT / "docs" / "syspilot" / "requirements" / "req_setup.rst"

BOOTSTRAP_VCS = {
    "SYSP_REQ_SETUP_JARVIS": ["SYSP_VC_SETUP_JARVIS_%d" % n for n in range(1, 7)],
    "SYSP_REQ_SETUP_CONTINUATION": ["SYSP_VC_SETUP_CONTINUATION_1"],
    "SYSP_REQ_SETUP_ADMIN_TRANSFER": ["SYSP_VC_SETUP_CONTINUATION_%d" % n for n in (2, 6, 7)],
    "SYSP_REQ_SETUP_AUTODELIVERY": ["SYSP_VC_SETUP_CONTINUATION_3"],
    "SYSP_REQ_SETUP_ADMIN_DELIVERY": ["SYSP_VC_SETUP_CONTINUATION_%d" % n for n in (8, 9)],
    "SYSP_REQ_SETUP_ADMIN_QUEUE": ["SYSP_VC_SETUP_CONTINUATION_10"],
    "SYSP_REQ_SETUP_CONTINUATION_REQUEST": ["SYSP_VC_SETUP_CONTINUATION_4"],
    "SYSP_REQ_SETUP_CONTINUATION_LANGUAGE": ["SYSP_VC_SETUP_CONTINUATION_11"],
    "SYSP_REQ_SETUP_CONTINUATION_FAILURE": ["SYSP_VC_SETUP_CONTINUATION_13"],
}
ADMIN_VCS = {
    "SYSP_REQ_SETUP_CONTINUATION_RECEIPT": ["SYSP_VC_SETUP_CONTINUATION_5", "SYSP_VC_SETUP_CONTINUATION_12"],
    "SYSP_REQ_SETUP_TOOLS": ["SYSP_VC_SETUP_TOOLS_%d" % n for n in (1, 2, 3)],
}


def read(path):
    return Path(path).read_text(encoding="utf-8").replace("\r\n", "\n")


def section(text, start, end=None):
    body = text.split(start, 1)[1]
    return body.split(end, 1)[0] if end else body


def numbered_step(text, number):
    """The text of one numbered step of a Phase list, up to the next step at the same level."""
    match = re.search(r"^%d\. (.*?)(?=^\d+\. |^## |\Z)" % number, text, re.S | re.M)
    return match.group(1)


def needs(path=REQ_SETUP):
    """Map of Need id to its directive block in an rst file."""
    text = read(path)
    blocks = re.split(r"(?m)^\.\. (?=req::|vc::)", text)[1:]
    return {re.search(r":id: (\S+)", b).group(1): b for b in blocks}


def flat(text):
    return re.sub(r"\s+", " ", text)


B = read(BOOTSTRAP)
A = read(ADMIN_SETUP)
P2 = section(B, "## Phase 2: Hand Off To The Admin", "## Failure And Resume Rules")
P1 = section(B, "## Phase 1: Establish Target And Prerequisites", "## Phase 2")


class BootstrapScopeTests(unittest.TestCase):
    """SYSP_REQ_SETUP_CONTINUATION, SYSP_VC_SETUP_CONTINUATION_1."""

    def test_header_names_the_admin_and_the_concrete_next_contract(self):
        self.assertIn("**Flight Profile:** pending | {selected profile id or external profile}", B)
        self.assertIn("**Pinned Core revision:**", B)
        self.assertIn("**Profile source:**", B)
        self.assertIn("**Next Contract:** pending | `profiles/<id>/setup-admin.md` or {external profile entry path}", B)
        self.assertIn("**Current responsibility:** initiating Copilot session | Admin", B)

    def test_bootstrap_provisions_no_tools_project_or_crew(self):
        for word in ("Sphinx-Needs", "uv venv", "uv pip", "docs-build", "baseline_status", "Model Considerations", "Project name"):
            self.assertNotIn(word, B, word)
        self.assertIn("creates no Actor other than the Admin", B)

    def test_only_the_admin_is_ever_created(self):
        creations = re.findall(r"jarvis_createActor`[^.]*?name `(\w+)`", B)
        self.assertEqual(creations, ["Admin"])

    def test_missing_create_tool_blocks_with_both_alternatives(self):
        step = numbered_step(P1, 9)
        self.assertRegex(step, r"session lacks `jarvis_createActor`, stop with a recorded blocker before any write to the target other than this record")
        self.assertIn("enable `jarvis_core_createActor` in the Chat tool picker", step)
        self.assertIn("manual path of Phase 2 step 9", step)

    def test_tools_and_version_are_recorded_before_use_without_assuming_any(self):
        step = numbered_step(P1, 9)
        self.assertIn("without assuming any", step)
        for tool in ("jarvis_createActor", "jarvis_listActors", "jarvis_sendMessage", "jarvis_receiveMessage"):
            self.assertIn(tool, step)
        self.assertIn("record the Jarvis version", step)

    def test_bootstrap_never_waits_for_the_admin(self):
        self.assertIn("It never waits for the Admin", P2)
        for line in B.splitlines():
            if re.search(r"\bwait", line, re.I):
                self.assertRegex(line, r"never wait|does not wait|not wait|Does not wait|no wait|never waits|never waits for", line)
        self.assertNotRegex(B, r"\b120[- ]second")

    def test_bootstrap_ends_by_telling_the_user_to_switch_and_continue(self):
        step = numbered_step(P2, 10)
        self.assertIn("switch to the Admin chat", step)
        self.assertIn("enable the Jarvis tools there", step)
        self.assertIn("`jarvis_receiveMessage`", step)
        self.assertIn("play action of the MESSAGES view", step)
        self.assertIn("Bootstrap ends here", step)


class AdminTransferTests(unittest.TestCase):
    """SYSP_REQ_SETUP_ADMIN_TRANSFER, VC_CONTINUATION_2, _6, _7."""

    def test_the_header_is_committed_before_any_request_exists(self):
        step = numbered_step(P2, 4)
        self.assertIn("Set `Current responsibility` to `Admin`", step)
        self.assertIn("append the Handover-log entry", step)
        self.assertIn("commit this record before any request exists", step)
        # the request is created in the steps after the commit
        self.assertLess(P2.index("4. Set `Current responsibility`"), P2.index("5. When no Admin exists"))
        self.assertLess(P2.index("4. Set `Current responsibility`"), P2.index("6. When the Admin already exists"))

    def test_the_record_names_root_branch_sha_and_next_contract_before_the_commit(self):
        step = numbered_step(P2, 3)
        for item in ("target root", "Setup branch", "pinned Core SHA", "selected `Flight Profile`",
                     "recorded profile source", "concrete next Contract"):
            self.assertIn(item, step)
        self.assertLess(P2.index("3. Record in this record"), P2.index("4. Set `Current responsibility`"))

    def test_after_the_commit_only_a_queueing_blocker_may_change_the_record(self):
        self.assertIn("this session changes the record only to record the Admin bootstrap model evidence of step 5 and to note a model or queueing blocker", numbered_step(P2, 4))

    def test_existing_admin_is_shown_and_left_unchanged_and_refusal_stops_without_handoff(self):
        step = numbered_step(P2, 1)
        self.assertIn("Show the User whether an Admin Actor already exists", step)
        self.assertIn("An existing Admin's files stay unchanged", step)
        self.assertIn("when the User declines to use it, stop without a handoff", step)

    def test_admin_alone_owns_the_admin_record_and_the_installation(self):
        self.assertIn("**Executor:** Admin", A)
        self.assertIn("The Admin Actor is its only executor", A)
        self.assertIn("The Admin owns every gate in this table and alone records its evidence", A)
        self.assertIn("the User owns none of them", A)


class AutodeliveryTests(unittest.TestCase):
    """SYSP_REQ_SETUP_AUTODELIVERY, VC_CONTINUATION_3."""

    def test_autodelivery_json_is_only_named_to_say_it_is_not_edited(self):
        mentions = [line for line in B.splitlines() if "autodelivery.json" in line]
        self.assertTrue(mentions)
        for line in mentions:
            self.assertRegex(line, r"never edits `\.jarvis/messages/autodelivery\.json`")

    def test_open_session_on_create_is_disclosed_without_editing_settings(self):
        self.assertIn("`jarvis.actors.openSessionOnCreate`", numbered_step(P1, 7))
        self.assertIn("do not edit the User's or the project's settings", numbered_step(P1, 7))
        self.assertIn("stays untouched", numbered_step(P2, 2))

    def test_no_claim_that_omitting_the_edit_disables_an_existing_delivery(self):
        self.assertIn("Do not claim that omitting the edit disables an automatic delivery that already exists", numbered_step(P2, 2))


class AdminDeliveryTests(unittest.TestCase):
    """SYSP_REQ_SETUP_ADMIN_DELIVERY, _ADMIN_QUEUE, VC_CONTINUATION_8, _9, _10."""

    def test_new_admin_is_created_with_a_one_line_summary_without_project_path_and_the_request(self):
        step = numbered_step(P2, 5)
        summary = re.search(r"The summary reads: `([^`]*)`", step).group(1)
        self.assertNotIn("\n", summary)
        self.assertTrue(summary.startswith("Admin of this project."))
        self.assertNotIn("docs/", summary)
        self.assertNotIn("<Project", summary)
        self.assertIn("request text as `initialMessage`", step)

    def test_the_new_admin_route_writes_no_queue_file(self):
        step = numbered_step(P2, 5)
        self.assertIn("Jarvis itself appends the request to `.jarvis/messages/queue.json` within its own process", step)
        self.assertIn("Bootstrap writes no queue file in this case", step)

    def test_created_false_is_never_a_queued_claim(self):
        self.assertIn("`created: false` never means queued", numbered_step(P2, 6))
        self.assertIn("it is not queued", numbered_step(P2, 5))

    def test_existing_admin_append_needs_consent_that_names_the_race(self):
        step1 = numbered_step(P2, 1)
        self.assertIn("ask the User in this step whether Setup may append the request", step1)
        self.assertIn("without a lock", step1)
        self.assertIn("overwritten and no read back can show it", step1)

    def test_the_append_is_read_add_write_whole_file_once_and_read_back(self):
        step = flat(numbered_step(P2, 6))
        self.assertIn("read the existing content once, add the entry, write the whole content once, and read it back", step)
        self.assertIn("every entry read before the write is unchanged", step)
        for field in ("destination `Admin`", "sender `Setup`", "ISO 8601 UTC timestamp"):
            self.assertIn(field, step)

    def test_a_non_array_queue_blocks_without_a_rewrite(self):
        self.assertIn("When the file exists and is not a JSON array, stop with a recorded blocker and do not rewrite it", numbered_step(P2, 6))

    def test_withheld_consent_writes_nothing_and_gives_the_manual_prompt(self):
        step = numbered_step(P2, 6)
        self.assertIn("When the User withholds the consent, write nothing to the queue, claim no queued request", step)
        self.assertIn("manual path of step 9 with the manual prompt", step)


class ContinuationRequestTests(unittest.TestCase):
    """SYSP_REQ_SETUP_CONTINUATION_REQUEST, _LANGUAGE, VC_CONTINUATION_4, _11."""

    def test_request_holds_exactly_the_declared_elements(self):
        step = flat(numbered_step(P2, 7))
        self.assertIn("contains these elements and no other instruction", step)
        for element in (
            "continues a Pristine Syspilot Setup",
            "absolute paths of the target project root and of `.syspilot/setup-contract.md`",
            "selected `Flight Profile`, the concrete next Contract, the pinned Core SHA and the recorded profile source",
            "read its own `context.md` and the Bootstrap record",
            "verify that the record names the Admin, the next Contract and the profile source",
            "materialize `.syspilot/setup-admin-contract.md` from that recorded profile source",
            "record its continuation acknowledgement there before it executes anything",
        ):
            self.assertIn(element, step)

    def test_language_rule_and_its_record(self):
        step = flat(numbered_step(P2, 7))
        self.assertIn("in the language the User used with this session, and in English when that language is ambiguous", step)
        self.assertIn("paths, tool names, and file names unchanged", step)
        self.assertIn("Record the language chosen and why", step)

    def test_the_manual_prompt_is_the_request_text(self):
        self.assertIn("This record holds the manual prompt, which is the request text", numbered_step(P2, 7))


class ReceiptTests(unittest.TestCase):
    """SYSP_REQ_SETUP_CONTINUATION_RECEIPT, VC_CONTINUATION_5, _12."""

    def test_only_the_admins_committed_acknowledgement_proves_continuation(self):
        self.assertIn("Only the Admin's committed acknowledgement in `.syspilot/setup-admin-contract.md` proves continuation", numbered_step(P2, 8))
        self.assertIn("this session does not wait for it", numbered_step(P2, 8))

    def test_each_queue_state_has_only_its_declared_diagnostic_meaning(self):
        step = flat(numbered_step(P2, 8))
        self.assertIn("present and `notified` means announced to the host and not yet consumed or deleted at observation", step)
        self.assertIn("present and not `notified` means waiting in the queue", step)
        self.assertIn("absent from a valid queue means consumed, deleted, or overwritten, which cannot be told apart", step)
        self.assertIn("unreadable or invalid is reported as such and never as absence", step)

    def test_no_queue_state_is_reported_as_delivery_or_failed_delivery(self):
        self.assertIn("No case is reported as delivered or as a failed delivery", numbered_step(P2, 8))
        # the removed wording must not return in either Contract
        for stale in ("consumed means delivered", "delivered once", "delivery failed"):
            self.assertNotIn(stale, B + A)

    def test_the_acknowledgement_is_a_committed_row_before_any_other_step_and_no_message(self):
        step = numbered_step(section(A, "## Phase 1", "## Phase 2"), 3)
        self.assertIn("`Continuation acknowledgement`", step)
        self.assertIn("commit this record before any other step", step)
        self.assertIn("The committed row is the only evidence of continuation; Admin Setup sends no message for it", step)

    def test_the_admin_record_has_a_continuation_row_and_bootstrap_a_receipt_row(self):
        self.assertIn("| Continuation acknowledgement | pending | pending |", A)
        self.assertIn("| Continuation receipt | pending | pending |", B)


class ContinuationFailureTests(unittest.TestCase):
    """SYSP_REQ_SETUP_CONTINUATION_FAILURE, VC_CONTINUATION_13."""

    def test_manual_path_is_offered_with_a_blocker_and_the_header_kept(self):
        step = flat(numbered_step(P2, 9))
        self.assertIn("When `jarvis_createActor` is missing or the queueing fails, record a blocker in this record, keep the committed header", step)
        self.assertIn("open the chat of the Admin Actor from the ACTORS view", step)
        self.assertIn("enable the Jarvis tools in its Chat tool picker", step)
        self.assertIn("paste the manual prompt that this record holds", step)

    def test_failures_are_never_reported_as_done(self):
        self.assertIn("is never reported as done", section(B, "## Failure And Resume Rules", "## Evidence Summary"))

    def test_cleanup_removes_only_demonstrably_created_actor_paths(self):
        rules = section(B, "## Failure And Resume Rules", "## Evidence Summary")
        self.assertIn("never deletes pre-existing or user-owned content", rules)


class JarvisFlowTests(unittest.TestCase):
    """SYSP_REQ_SETUP_JARVIS (optional Jarvis Flow), VC_JARVIS_6."""

    def test_present_flow_is_reused_and_absent_flow_needs_consent_with_the_declared_facts(self):
        step = flat(numbered_step(P1, 6))
        self.assertIn("`enthali.jarvis-flow`", step)
        self.assertIn("Reuse an installed one and record its version", step)
        for fact in ("optional purpose", "Marketplace as its source", "instance and profile that receive it", "ask for consent there"):
            self.assertIn(fact, step)
        self.assertIn("Install it only after consent", step)
        self.assertIn("no edit of any User or project setting", step)

    def test_refusal_or_failed_installation_never_blocks_bootstrap(self):
        step = flat(numbered_step(P1, 6))
        self.assertIn("never blocks Bootstrap", step)
        self.assertIn("exit status and output", step)

    def test_flow_is_handled_in_the_same_hosting_instance_as_core(self):
        self.assertIn("In the same hosting instance and profile", numbered_step(P1, 6))

    def test_core_and_flow_are_separate_evidence_rows(self):
        self.assertIn("| Jarvis Core instance and installation |", B)
        self.assertIn("| Jarvis Flow |", B)


class AdminToolTests(unittest.TestCase):
    """SYSP_REQ_SETUP_TOOLS, VC_SETUP_TOOLS_1..3."""

    P1A = section(A, "## Phase 1: Continue From The Bootstrap Record", "## Phase 2")

    def test_missing_admin_session_tools_stop_with_a_blocker_and_enablement_guidance(self):
        step = flat(numbered_step(self.P1A, 4))
        self.assertIn("When one is missing, stop with a recorded blocker before any write other than this record", step)
        self.assertIn("enable the tools of the Jarvis group in the Chat tool picker of the Admin chat", step)

    def test_python_uv_and_sphinx_needs_are_verified_in_a_fresh_process_and_reused(self):
        step = flat(numbered_step(self.P1A, 5))
        self.assertIn("Python 3.13 or newer, `uv`, and Sphinx-Needs in a fresh process", step)
        self.assertIn("Reuse what is suitable", step)

    def test_provisioning_needs_explicit_authorization_naming_tool_method_and_location(self):
        step = flat(numbered_step(self.P1A, 5))
        self.assertIn("what would be provisioned, with which tool and into which location", step)
        self.assertIn("only after the User explicitly authorizes it", step)
        self.assertIn("with no authorization record a blocker and the manual path", step)

    def test_provisioning_is_verified_again_and_failures_are_never_success(self):
        step = flat(numbered_step(self.P1A, 5))
        self.assertIn("After provisioning, verify the result again in a fresh process and record the observed versions", step)
        self.assertIn("exit status and output and is never reported as success", step)

    def test_tool_work_happens_before_any_installation_and_has_evidence_rows(self):
        self.assertLess(A.index("## Phase 1"), A.index("## Phase 3"))
        self.assertIn("| Admin tool check | pending | pending |", A)
        self.assertIn("| Python, uv, and Sphinx-Needs | pending | pending |", A)

    def test_the_tool_step_precedes_the_project_name_and_the_dry_run(self):
        p1 = self.P1A
        self.assertLess(p1.index("5. Verify Python"), p1.index("6. Confirm the project name"))


class InstallationBoundaryTests(unittest.TestCase):
    """Neither Setup Contract is installed; both records stay; one project, one crew."""

    def test_the_contract_processes_job_excludes_both_setup_contracts(self):
        row = next(l for l in A.splitlines() if l.startswith("| Contract processes |"))
        self.assertIn("`index.md`, `setup.md`, and `setup-admin.md` of `docs/Syspilot Contracts/` are not among them", row)

    def test_the_records_job_retains_both_records(self):
        row = next(l for l in A.splitlines() if l.startswith("| Setup records |"))
        self.assertIn("`.syspilot/setup-contract.md` and `.syspilot/setup-admin-contract.md`", row)
        self.assertIn("neither Setup Contract is installed as a Contract", row)

    def test_the_admin_exists_from_bootstrap_and_only_the_eight_crew_actors_are_created_by_admin_setup(self):
        self.assertIn("Admin Setup creates eight Actors through Jarvis and the ninth, the root Admin, exists from Bootstrap", A)
        self.assertIn("create eight Actors through Jarvis, two root Actors and six in the worktree crew `Crew1`; the root Admin exists from Bootstrap", A)

    def test_admin_setup_writes_no_message_except_the_two_declared_ones(self):
        self.assertIn("Admin Setup opens no Actor session itself", A)
        self.assertIn("Its only messages are the consented onboarding messages of step 7, the Technical Writer's task and the handoff to the Project Manager", A)

    def test_the_handoff_to_the_project_manager_is_logged_and_committed_before_the_message(self):
        step = flat(numbered_step(section(A, "## Phase 7: Hand Off To Project Manager"), 1))
        self.assertIn("set `Current responsibility` to `Project Manager`, append the Handover-log entry", step)
        self.assertIn("commit the Setup record on `{integration branch}` in one commit", step)

    def test_a_pre_existing_admin_keeps_its_context_and_agent_file(self):
        self.assertIn("A pre-existing Admin is not updated", A)
        self.assertIn("an existing Admin is left untouched, with its `context.md` and agent file unchanged", A)

    def test_phase_one_verifies_the_bootstrap_header_and_stops_without_an_acknowledgement_on_a_mismatch(self):
        step = flat(numbered_step(section(A, "## Phase 1", "## Phase 2"), 1))
        self.assertIn("committed header names the Admin as `Current responsibility`", step)
        self.assertIn("records the next Contract `profiles/tool-dev/setup-admin.md`", step)
        self.assertIn("pinned Core commit", step)
        self.assertIn("recorded profile source", step)
        self.assertIn("stop without an acknowledgement", step)

    def test_the_admin_record_is_materialized_from_the_recorded_profile_source(self):
        step = flat(numbered_step(section(A, "## Phase 1", "## Phase 2"), 2))
        self.assertIn("from the recorded profile source as `.syspilot/setup-admin-contract.md`", step)
        self.assertIn("provided release tag identifies that Core commit", step)


class RequirementTraceTests(unittest.TestCase):
    """The specification names the Contract that realizes each requirement, and every VC verifies a requirement."""

    def test_every_requirement_and_vc_exists_and_is_approved(self):
        n = needs()
        for req, vcs in {**BOOTSTRAP_VCS, **ADMIN_VCS}.items():
            self.assertIn(req, n)
            self.assertIn(":status: approved", n[req], req)
            for vc in vcs:
                self.assertIn(vc, n, vc)
                self.assertIn(f":verifies: {req}", n[vc], vc)
                self.assertIn(":status: approved", n[vc], vc)

    def test_bootstrap_requirements_are_realized_by_setup_and_admin_requirements_by_setup_admin(self):
        n = needs()
        for req in BOOTSTRAP_VCS:
            self.assertIn(":realized_by: bootstrap/setup.md", n[req], req)
        for req in ADMIN_VCS:
            self.assertIn(":realized_by: profiles/tool-dev/setup-admin.md", n[req], req)

    def test_installation_requirements_are_realized_by_the_admin_setup_contract(self):
        n = needs()
        for req in ("SYSP_REQ_SETUP_INSTALLATION", "SYSP_REQ_SETUP_ACTORS", "SYSP_REQ_SETUP_GATES", "SYSP_REQ_SETUP_HANDOFF"):
            self.assertIn(req, n)
            self.assertIn("profiles/tool-dev/setup-admin.md", n[req], req)

    def test_every_realized_by_path_exists(self):
        for need_id, block in needs().items():
            for path in re.findall(r":realized_by: (docs/[^\n]+)", block):
                self.assertTrue((ROOT / path.strip()).exists(), f"{need_id}: {path}")

    def test_bootstrap_and_profile_setup_are_not_installed_as_project_contracts(self):
        index = read(CONTRACTS / "index.md")
        self.assertNotRegex(index, r"(?m)^setup$")
        self.assertNotRegex(index, r"(?m)^setup-admin$")

    def test_requirements_state_that_neither_setup_contract_is_installed_as_a_contract(self):
        text = flat(read(REQ_SETUP))
        self.assertIn("Neither source index nor Setup Contracts", text)
        self.assertIn("``bootstrap/setup.md``, ``setup-admin.md``", text)


class UserFacingTests(unittest.TestCase):
    """The entry point stays `setup.md`; the guides explain Bootstrap, the User's switch to Admin and the two records."""

    def test_both_entry_prompts_still_fetch_setup_md_and_not_the_admin_contract(self):
        for page in (ROOT / "README.md", ROOT / "docs" / "getting-started.md"):
            text = read(page)
            self.assertIn("Fetch `bootstrap/setup.md` from that exact tag.", text, page.name)
            self.assertNotIn("Fetch `profiles/tool-dev/setup-admin.md`", text, page.name)

    def test_the_two_prompts_are_identical(self):
        def prompt(page):
            return re.search(r"```text\n(Install Syspilot into this project\..*?)```", read(page), re.S).group(1)
        self.assertEqual(prompt(ROOT / "README.md"), prompt(ROOT / "docs" / "getting-started.md"))

    def test_getting_started_explains_the_switch_the_tool_grant_and_the_evidence(self):
        text = flat(read(ROOT / "docs" / "getting-started.md"))
        self.assertIn("ends without", text)
        self.assertIn("switch", text.lower())
        self.assertIn("`jarvis_receiveMessage`", text)
        self.assertIn("`.syspilot/setup-admin-contract.md`", text)
        self.assertIn("Bootstrap does not change automatic delivery", text)
        self.assertIn("not a queue entry", text)

    def test_getting_started_and_operations_name_both_contracts_and_both_records(self):
        for page in ("getting-started.md", "operations.md"):
            text = read(ROOT / "docs" / page)
            self.assertIn("bootstrap/setup.md", text, page)
            self.assertIn("profiles/<selected-id>/setup-admin.md", text, page)
            self.assertIn(".syspilot/setup-admin-contract.md", text, page)

    def test_operations_states_tool_provisioning_only_with_authorization(self):
        text = flat(read(ROOT / "docs" / "operations.md"))
        self.assertIn("installs missing tools only with authorization", text)
        self.assertIn("Admin reports missing chat tools as blockers", text)

    def test_the_documentation_needs_include_the_tools_requirement(self):
        docs = read(ROOT / "docs" / "syspilot" / "documentation" / "index.rst")
        for doc_id in ("SYSP_DOC_GETTING_STARTED", "SYSP_DOC_OPERATIONS"):
            block = docs.split(f":id: {doc_id}", 1)[1].split(".. ", 1)[0]
            self.assertIn("SYSP_REQ_SETUP_TOOLS", block, doc_id)

    def test_no_guide_still_describes_the_removed_wait_or_single_contract_sequence(self):
        for page in ("getting-started.md", "operations.md", "upgrade.md", "methodology.md", "product-model.md"):
            text = read(ROOT / "docs" / page)
            self.assertNotRegex(text, r"\b120[- ]second", page)
            self.assertNotRegex(text, r"Setup Contract[^.]*\bPhase [3-7]\b", page)


class AdminRoleCardTests(unittest.TestCase):
    def test_the_admin_cards_are_identical_and_describe_the_two_contract_handoff(self):
        syspilot = read(ROOT / "docs" / "Syspilot Actors" / "Admin.md")
        example = read(ROOT / "profiles" / "tool-dev" / "actors" / "Admin.md")
        # The only declared deviation is the release branch name.
        self.assertEqual(
            syspilot.replace("to `main` under the `main` lock", "to the release branch under its lock"),
            example)
        self.assertNotIn("`main`", example)
        text = flat(syspilot)
        self.assertIn("Bootstrap Contract hands it off", text)
        self.assertIn("queued request or a manual prompt", text)
        self.assertIn("materializes the Admin Setup record from the pinned revision", text)
        self.assertIn("records its continuation acknowledgement there before it executes anything", text)
        self.assertIn("sole executor of the Admin Setup Contract", text)

    def test_the_cards_carry_no_path_into_the_installed_project(self):
        text = read(ROOT / "profiles" / "tool-dev" / "actors" / "Admin.md")
        self.assertNotIn("docs/<Project", text)


class AdminBootstrapModelTests(unittest.TestCase):
    """SYSP_REQ_SETUP_ADMIN_DELIVERY and SYSP_VC_SETUP_CONTINUATION_14: the model of a new Admin is chosen by Bootstrap."""

    def step5(self):
        return flat(numbered_step(P2, 5))

    def test_the_model_is_written_before_the_creation_call(self):
        s = self.step5()
        self.assertIn("first select and write its bootstrap model, then create it through `jarvis_createActor`", s)
        self.assertIn("done before the creation call so that neither the creation nor an automatic opening", s)
        self.assertIn("independent of any later model decision of Admin Setup", s)

    def test_selection_is_terra_by_numeric_version_then_haiku(self):
        s = self.step5()
        self.assertIn("newest available Copilot Terra model by the numeric version parsed from its name, never by lexical order", s)
        self.assertIn("stop with a recorded blocker when two models tie or the order is ambiguous", s)
        self.assertIn("when no Copilot Terra model is available and Haiku 5.5 is offered, select Haiku 5.5", s)

    def test_no_model_means_a_blocker_not_the_host_default(self):
        s = self.step5()
        self.assertIn("when neither is available or the availability cannot be determined, stop with a recorded blocker and create or start no Admin on the host default", s)

    def test_raw_catalog_ids_need_user_confirmation(self):
        s = self.step5()
        self.assertIn("a catalog tool exposes raw IDs and not the front-matter model name", s)
        self.assertIn("confirm the exact `model:` value with the User", s)
        self.assertIn("stop with a recorded blocker when it stays unresolved", s)

    def test_agent_folder_is_checked_and_a_differing_line_is_never_replaced_silently(self):
        s = self.step5()
        self.assertIn("inspect `.github/agents/` for duplicate or conflicting Admin agent definitions", s)
        self.assertIn("an existing `.github/agents/Admin.agent.md` that carries a different `model:` line", s)
        self.assertIn("leave a differing `model:` line unmodified, and ask the User to resolve it or to approve replacing it explicitly", s)

    def test_file_is_written_read_back_and_not_claimed_as_proof(self):
        s = self.step5()
        self.assertIn("write `.github/agents/Admin.agent.md` with the selected `model:` line, keep an existing matching line unchanged, read the file back", s)
        self.assertIn("do not rely on the `model` argument of `jarvis_createActor`", s)
        self.assertIn("without claiming that the file on disk proves that `ensureActorAgent` succeeded or that the first session of the Admin ran on that model", s)
        self.assertIn("The agent file and the model of an existing Admin stay unchanged.", s)

    def test_evidence_row_exists_and_bootstrap_may_record_it_after_the_handoff_commit(self):
        self.assertIn("| Admin bootstrap model | pending | pending |", B)
        self.assertIn("record the Admin bootstrap model evidence of step 5", numbered_step(P2, 4))

    def test_admin_setup_leaves_the_admin_model_alone(self):
        a = flat(A)
        self.assertIn("Leave the agent file of the Admin unchanged", a)
        self.assertIn("no `model:` line of the Admin is written here, whether the guide was adopted or declined", a)
        self.assertIn("keeps the Admin's agent file and the model that Bootstrap wrote for a new Admin", a)
        self.assertNotIn("add the line `model: Claude Sonnet 5.5` only when it is missing, before the Technical Writer", a)

    def test_vc_14_verifies_the_delivery_requirement(self):
        n = needs()
        vc = flat(n["SYSP_VC_SETUP_CONTINUATION_14"])
        self.assertIn(":verifies: SYSP_REQ_SETUP_ADMIN_DELIVERY", vc)
        self.assertIn(":status: approved", vc)
        self.assertIn("blocking on ambiguity/tie", vc)
        self.assertIn("without claiming that the file on disk alone proves live first-session model selection", vc)
        req = flat(n["SYSP_REQ_SETUP_ADMIN_DELIVERY"])
        self.assertIn("Haiku 5.5", req)
        self.assertIn("not rely on Core 0.36.0's catalog-ID ``model`` creation argument", req.replace("without relying on", "not rely on"))

    def test_the_tools_requirement_preserves_the_bootstrap_model(self):
        t = flat(next(b for b in needs().values() if "is preserved by Admin Setup" in flat(b)))
        self.assertIn("is preserved by Admin Setup", t)
        self.assertIn("including the Bootstrap-configured Admin model", t)
        vc = flat(next(b for b in needs().values() if "Setup sets the Technical Writer model only on adoption" in flat(b)))
        self.assertIn("Admin.agent.md`` carries its Bootstrap-selected model, ``<repo>.worktrees/Crew1/.github/agents/Technical Writer@Crew1.agent.md`` carries ``name: \"Technical Writer@Crew1\"`` and ``model: Claude Sonnet 5.5``", vc)
        self.assertIn("Technical Writer@Crew1.agent.md", vc)

    def test_guides_describe_the_bootstrap_model_and_the_unchanged_admin(self):
        gs = flat(read(ROOT / "docs" / "getting-started.md"))
        self.assertIn("newest Copilot Terra model offered by your host, or Haiku 5.5", gs)
        self.assertIn("instead of starting Admin on the host default", gs)
        self.assertIn("It does not change Admin's model.", gs)
        op = flat(read(ROOT / "docs" / "operations.md"))
        self.assertIn("Readback verifies the file, not the model actually used in the first Admin session. An existing Admin's model is unchanged.", op)
        self.assertIn("`Admin bootstrap model` row", op)
        self.assertIn("it never changes Admin's model", op)
        mc = flat(read(ROOT / "docs" / "model-considerations.md"))
        self.assertIn("This choice is independent of adopting this guide.", mc)
        self.assertNotIn("For an Admin created by Bootstrap, Admin adds", mc)


class BranchTopologyAndExistingActorTests(unittest.TestCase):
    def test_branches_are_confirmed_with_three_integration_states(self):
        text = flat(section(A, "### Branch Topology", "### Contract Selection"))
        for part in ("defaults to `development`", "explicitly select single-branch mode", "**local**",
                     "**remote-only**", "local tracking branch from that remote reference", "**absent**",
                     "from `{release branch}`", "`release_branch` and `integration_branch`"):
            self.assertIn(part, text)

    def test_only_the_branch_placeholders_are_substituted_in_seeded_contracts(self):
        text = flat(A)
        self.assertIn("changes no other byte", text)
        self.assertIn("neither the project name nor any other value is substituted", text)

    def test_the_setup_branch_merges_into_the_integration_branch_only(self):
        step = flat(numbered_step(section(A, "## Phase 6", "## Phase 7"), 4))
        self.assertIn("Merge the Setup branch into `{integration branch}`", step)
        self.assertIn("`{release branch}` stays untouched", step)

    def test_pre_existing_actors_are_inspected_and_onboarded_only_with_consent(self):
        text = flat(A)
        for part in ("Inspect every pre-existing target Actor", "Read its `context.md` only",
                     "Never write or edit the `context.md` of another Actor",
                     "only after that consent", "never as proof that the Actor has applied the update",
                     "receives no message"):
            self.assertIn(part, text)

    def test_a_pre_existing_admin_self_checks_through_the_continuation_request(self):
        step = flat(numbered_step(section(B, "## Phase 2", "## Failure"), 7))
        self.assertIn("only when the Admin already existed before Bootstrap", step)
        self.assertIn("adds the path when missing, preserving its existing memory", step)


if __name__ == "__main__":
    unittest.main()
