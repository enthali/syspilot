"""Unit tests for the Setup Contract realization of SYSP_REQ_SETUP_CONTINUATION, _ACTORS, _GATES, and _DOCS."""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOTSTRAP = (ROOT / "bootstrap" / "setup.md").read_text(encoding="utf-8")
SETUP = (ROOT / "profiles" / "tool-dev" / "setup-admin.md").read_text(encoding="utf-8")


def section(heading, text=SETUP):
    return text.split(heading, 1)[1].split("\n## ", 1)[0]


class ToolsAndVersionTests(unittest.TestCase):
    def test_minimum_jarvis_version_and_no_removed_tool_as_instruction(self):
        self.assertIn("Jarvis Core 0.42.0 or newer", BOOTSTRAP)
        self.assertNotIn("0.25", BOOTSTRAP + SETUP)
        for line in (BOOTSTRAP + SETUP).splitlines():
            if "jarvis_listChatSessions" in line:
                self.assertIn("no longer offers", line)

    def test_each_tool_is_recorded_by_name_and_createactor_gates_target_writes(self):
        phase = section("## Phase 1", BOOTSTRAP)
        for tool in ("jarvis_createActor", "jarvis_listActors", "jarvis_sendMessage", "jarvis_receiveMessage"):
            self.assertIn(f"`{tool}`", phase)
        self.assertIn("before any write to the target other than this record", phase)
        self.assertIn("jarvis_core_createActor", phase)
        self.assertIn("manual path", phase)
        admin = section("## Phase 1")
        for tool in ("jarvis_createActor", "jarvis_listActors", "jarvis_sendMessage", "jarvis_receiveMessage"):
            self.assertIn(f"`{tool}`", admin)
        self.assertIn("before any write other than this record", admin)

    def test_before_state_is_a_scan_recorded_before_the_tool_check(self):
        phase = section("## Phase 1", BOOTSTRAP)
        self.assertIn("This is a scan and not a listing", phase)
        self.assertLess(phase.index("7. Record the Actors folder scan"), phase.index("9. Record, per tool name"))
        self.assertIn("A resumed Setup keeps this recorded scan", phase)


    def test_jarvis_core_is_established_in_the_hosting_instance_with_consent(self):
        phase = section("## Phase 1", BOOTSTRAP)
        step = phase.split("5. Verify VS Code", 1)[1].split("\n6. ", 1)[0]
        self.assertIn("from the shell's ancestry", step)
        self.assertIn("`--user-data-dir`", step)
        self.assertIn("`--extensions-dir`", step)
        self.assertIn("not from the first `code` command on the search path", step)
        self.assertIn("accept no version read anywhere else", step)
        self.assertIn("cannot be identified", step)
        self.assertIn("install nothing, claim no version", step)
        self.assertIn("ask for consent there. Install nothing without it", step)
        self.assertIn("the Marketplace as its source", step)
        self.assertIn("install only `enthali.jarvis-core`", step)
        self.assertIn("edit no User or project setting", step)
        self.assertIn("exit status", step)
        self.assertIn("Read the extension list again with the same tool and directories", step)
        self.assertLess(step.index("Identify the hosting instance"), step.index("Read the extension list with"))
        self.assertLess(step.index("ask for consent"), step.index("install only"))

    def test_reload_is_a_distinct_condition_asked_only_when_tools_are_missing_after_install(self):
        phase = section("## Phase 1", BOOTSTRAP)
        self.assertIn("installed extension whose tools the session does not offer as a distinct condition", phase)
        self.assertIn("ask the User to reload the window only then", phase)
        self.assertIn("keeps the recorded before scan", phase)
        self.assertIn("Record that the reload was requested and that the resume prompt was given", phase)
        self.assertIn("to continue the Pristine Syspilot Setup recorded in `.syspilot/setup-contract.md` and to read that record first", phase)
        self.assertIn("composed under the language rule of Phase 2 step 7", phase)
        self.assertIn("reads the Jarvis version and its tools again", phase)
        self.assertIn("| Jarvis Core instance and installation | pending | pending |", BOOTSTRAP)


class ActorCreationTests(unittest.TestCase):
    def test_setup_writes_no_actor_files_and_uses_no_initial_message(self):
        text = SETUP.split("### Syspilot Actor Setup", 1)[1].split("\n## ", 1)[0]
        self.assertIn("Setup writes no `actor.yaml` or `context.md` itself", text)
        self.assertIn("without `initialMessage`", text)
        self.assertIn("the ninth, the root Admin, exists from Bootstrap", text)
        self.assertNotIn("Setup writes these files directly", SETUP)
        self.assertNotIn("does not call `jarvis_createActor`", SETUP)

    def test_repository_references_are_code_spans_and_skills_are_relative_links(self):
        text = SETUP.split("### Syspilot Actor Setup", 1)[1].split("\n## ", 1)[0]
        self.assertIn("project-root-relative", text)
        self.assertIn("context.md`-relative Markdown links", text)
        self.assertIn("`../skills` for root Actors", text)
        self.assertIn("`../../skills` for crew Actors", text)

    def test_pre_existing_actors_and_manual_path(self):
        text = SETUP.split("### Syspilot Actor Setup", 1)[1].split("\n## ", 1)[0]
        self.assertIn("`created: false`", text)
        self.assertIn("pre-existing", text)
        self.assertIn("`+` command of the Jarvis ACTORS view", text)
        self.assertIn("name by name", text)
        self.assertIn("any ambiguous or colliding state", text.replace("Any other Actor, and any", "any"))

    def test_model_lines_are_set_only_on_adoption_for_the_two_actors(self):
        text = SETUP.split("### Syspilot Actor Setup", 1)[1].split("\n## ", 1)[0]
        self.assertIn("immediately before creating `Technical Writer@Crew1`", text)
        self.assertIn("`<repo>.worktrees/Crew1/.github/agents/Technical Writer@Crew1.agent.md`", text)
        self.assertNotIn(".github/agents/Admin.agent.md", text)
        self.assertIn("Set no other `model:` line while creating Actors", text)
        self.assertIn("Leave the agent file of the Admin unchanged", text)
        self.assertIn("no `model:` line of the Admin is written here, whether the guide was adopted or declined", text)
        self.assertIn("never replace a `model:` line a file already carries", text)
        self.assertNotIn("Setup changes no `model:` line", SETUP)

    def test_bootstrap_selects_and_writes_the_model_of_a_new_admin_before_creating_it(self):
        step = " ".join(section("## Phase 2", BOOTSTRAP).split("\n5. When no Admin exists", 1)[1].split("\n6. ", 1)[0].split())
        for phrase in ("newest available Copilot Terra model by the numeric version", "never by lexical order",
                       "select Haiku 5.5", "create or start no Admin on the host default",
                       "confirm the exact `model:` value with the User", "differing `model:` line unmodified",
                       "write `.github/agents/Admin.agent.md` with the selected `model:` line", "read the file back",
                       "do not rely on the `model` argument of `jarvis_createActor`",
                       "Evidence Summary row `Admin bootstrap model`", "The agent file and the model of an existing Admin stay unchanged"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, step)
        self.assertIn("first select and write its bootstrap model, then create it through `jarvis_createActor`", step)

    def test_a_created_admin_gets_its_seed_and_an_existing_admin_is_untouched(self):
        text = SETUP.split("### Syspilot Actor Setup", 1)[1].split("\n## ", 1)[0]
        self.assertIn("When the Admin was created by Bootstrap, and not before, once `docs/<Project name> Actors/Admin.md` is installed, update the Admin's own `context.md` to its rendered seed", text)
        self.assertIn("A pre-existing Admin is not updated", text)
        self.assertIn("an existing Admin is left untouched", text)

    def test_eight_role_cards_are_named(self):
        for name in ("Project Manager", "Architect", "Developer", "Tester", "Quality",
                     "Research", "Technical Writer", "Admin"):
            self.assertIn(f"`docs/<Project name> Actors/{name}.md`", SETUP)


class BootstrapHandoffTests(unittest.TestCase):
    def setUp(self):
        self.text = section("## Phase 2", BOOTSTRAP)

    def test_header_commit_precedes_the_admin_creation_and_bootstrap_never_writes_the_queue_for_a_new_admin(self):
        self.assertLess(self.text.index("4. Set `Current responsibility` to `Admin`"), self.text.index("5. When no Admin exists"))
        self.assertIn("so that a request never exists for a record that does not name the Admin", self.text)
        self.assertIn("Bootstrap writes no queue file in this case", self.text)
        self.assertIn("the request text as `initialMessage`", self.text)
        self.assertIn("holds no project path that is not resolved yet", self.text)

    def test_autodelivery_is_never_edited_and_the_setting_is_disclosed(self):
        self.assertIn("Bootstrap never edits `.jarvis/messages/autodelivery.json`", self.text)
        self.assertIn("`jarvis.actors.openSessionOnCreate`", self.text)
        self.assertIn("Do not claim that omitting the edit disables", self.text)

    def test_existing_admin_gets_a_consented_direct_queue_append_after_the_commit(self):
        self.assertIn("ask the User in this step whether Setup may append the request", self.text)
        self.assertIn("no read back can show it", self.text)
        step = self.text.split("6. When the Admin already exists", 1)[1].split("\n7. ", 1)[0]
        self.assertIn("`created: false` never means queued", step)
        self.assertIn("after the commit of step 4", step)
        self.assertIn("every entry read before the write is unchanged", step)
        self.assertIn("not a JSON array", step)
        self.assertIn("When the User withholds the consent, write nothing to the queue", step)

    def test_request_language_receipt_and_no_wait(self):
        self.assertIn("in English when that language is ambiguous", self.text)
        self.assertIn("Only the Admin's committed acknowledgement in `.syspilot/setup-admin-contract.md` proves continuation", self.text)
        self.assertIn("this session does not wait for it", self.text)
        self.assertIn("never as absence", self.text)
        self.assertIn("No case is reported as delivered", self.text)
        self.assertIn("manual prompt", self.text)
        self.assertIn("concrete next Contract", self.text)

    def test_header_names_the_next_contract_and_the_responsibility_moves_to_the_admin(self):
        header = BOOTSTRAP.split("## Handover log", 1)[0]
        self.assertIn("**Pinned Core revision:**", header)
        self.assertIn("**Profile source:**", header)
        self.assertIn("**Next Contract:** pending | `profiles/<id>/setup-admin.md`", header)
        self.assertRegex(header, r"\*\*Current responsibility:\*\*[^\n]*Admin")

    def test_bootstrap_provisions_nothing_else(self):
        for word in ("Phase 5", "Installation Jobs", "Documentation Scaffold"):
            self.assertNotIn(word, BOOTSTRAP)
        self.assertIn("`enthali.jarvis-flow`", BOOTSTRAP)


class AdminContinuationTests(unittest.TestCase):
    def setUp(self):
        self.phase = section("## Phase 1")

    def test_the_acknowledgement_is_a_committed_record_row_before_any_other_step(self):
        self.assertIn("Verify that its committed header names the Admin", self.phase)
        self.assertIn(".syspilot/setup-admin-contract.md", self.phase)
        self.assertIn("The committed row is the only evidence of continuation", self.phase)
        self.assertLess(self.phase.index("3. Record the continuation acknowledgement"), self.phase.index("4. Record, per tool name"))
        self.assertIn("| Continuation acknowledgement | pending | pending |", SETUP)

    def test_prerequisites_are_reused_or_provisioned_only_with_authorization(self):
        step = self.phase.split("5. Verify Python 3.13", 1)[1].split("\n6. ", 1)[0]
        self.assertIn("fresh process", step)
        self.assertIn("Reuse what is suitable", step)
        self.assertIn("only after the User explicitly authorizes it", step)

class GateTests(unittest.TestCase):
    def setUp(self):
        self.phase = section("## Phase 5: Verify Installed Outcome")

    def test_every_gate_row_has_one_of_three_statuses(self):
        rows = [line for line in self.phase.splitlines() if line.startswith("|")][2:]
        self.assertEqual(len(rows), 8)
        for row in rows:
            self.assertEqual(row.split("|")[2].strip(), "pending", row)

    def test_no_conditional_status_and_blocking_rule(self):
        self.assertIn("exactly one status: `pending`, `passed`, or `failed`", self.phase)
        self.assertIn("No other status exists, such as `conditional`", self.phase)
        self.assertIn('`baseline_status` stays `"preparing"`', self.phase)
        self.assertIn("warning count above zero", self.phase)
        self.assertNotIn("jarvis_listChatSessions", self.phase)

    def test_verified_and_handed_off_conditions_and_final_reread(self):
        seal = section("## Phase 6")
        self.assertIn("Re-read this record, the Bootstrap record, and `.syspilot/project.toml`", seal)
        self.assertIn("only after every gate is `passed`", seal)
        handoff = section("## Phase 7")
        self.assertIn("Otherwise keep Contract status `verified`, set `Current responsibility` to `Project Manager`", handoff)
        self.assertIn("record the Evidence Summary row `PM handoff` as `pending`", handoff)
        self.assertIn("in one commit, which Contract handling requires before the message is sent", handoff)
        self.assertIn("the Project Manager's own first commit on the record sets Contract status `handed off`", handoff)
        self.assertIn("reports completion to the User only after that acknowledgement", handoff)
        self.assertIn("If sending the message fails, leave the record unchanged", handoff)
        self.assertIn("`PM handoff` is a delivery row and not a Phase 5 gate", handoff)
        self.assertIn("The mandatory gates are exactly the rows of the table above", self.phase)
        self.assertIn("The row `PM handoff` is a delivery row outside them", section("## Evidence Summary"))
        self.assertNotIn("record the delivery blocker in the Evidence Summary", handoff)
        self.assertLess(handoff.index("Complete the Git integration"), handoff.index("Send `Installation complete"))
        self.assertNotIn("keeping Contract status `verified`", handoff)

    def test_manual_route_paths_come_from_the_second_scan(self):
        text = SETUP.split("### Syspilot Actor Setup", 1)[1].split("\n## ", 1)[0]
        self.assertIn("skip an Actor that the manual creation path below has created", text)
        self.assertIn("the path the second folder scan finds for an Actor the User created", text)


class ProjectNameTests(unittest.TestCase):
    def setUp(self):
        self.step = section("## Phase 1").split("\n6. Confirm the project name", 1)[1].split("\n7. ", 1)[0]

    def test_name_is_confirmed_in_phase_1_recorded_in_the_header_and_validated_not_altered(self):
        header = SETUP.split("## Handover log", 1)[0]
        self.assertIn("**Project name:** pending | {confirmed project name}", header)
        self.assertIn("before any destination is verified or written", self.step)
        self.assertIn("Propose the name of the target project folder", self.step)
        self.assertIn("letters, digits, spaces, hyphens, underscores, and dots that are neither leading nor trailing", self.step)
        self.assertIn("no name that consists of dots only", self.step)
        for device in ("CON", "PRN", "AUX", "NUL", "COM1", "LPT9"):
            self.assertIn(device, self.step)
        self.assertIn("asked for again and never altered", self.step)
        self.assertIn("A later change is a widened scope", self.step)
        self.assertIn("before any crew `summary` is composed", self.step)
        self.assertIn("A resumed Setup keeps the recorded name", self.step)
        self.assertIn("the first write to an installed destination in Phase 4", self.step)
        self.assertIn("the branch, the header of this record, and the dry run are not such a write", self.step)
        self.assertIn("a changed project name", SETUP)

    def test_every_installed_path_carries_the_project_name_and_none_names_syspilot(self):
        inventory = SETUP.split("| Job | Mode |", 1)[1].split("\n\nGenerate `.syspilot/project.toml`", 1)[0]
        for destination in ("docs/<Project name> Actors/index.md", "docs/<Project name> Contracts/index.md"):
            self.assertIn(destination, inventory)
        for line in inventory.splitlines():
            if line.startswith(("| Actor", "| Contract registry", "| Contract processes")):
                self.assertNotIn("`docs/Syspilot Actors/", line)
        self.assertNotIn("at the start of every session", SETUP)
        self.assertIn("with the recorded name", SETUP)
        self.assertIn("`docs/<Project name> Contracts/`", section("## Phase 7"))
        self.assertIn("no folder named after Syspilot", section("## Phase 5"))

    def test_the_seeded_copies_are_not_substituted(self):
        self.assertIn("neither the project name nor any other value is substituted", SETUP)
        self.assertNotIn("project name is substituted", SETUP.lower())


class ActorSeedAndGuidelinesTests(unittest.TestCase):
    def test_summary_is_the_rendered_seed_and_only_the_project_manager_names_the_registry(self):
        for text in ("the paragraph of its seed in `profiles/tool-dev/seeds/`",
                     "`{coding guidelines path}`", "`{contract registry path}`",
                     "Only the Project Manager seed names the registry",
                     "receives no seed", "equal the rendered seed as one physical line"):
            self.assertIn(text, SETUP)

    def test_guidelines_path_has_no_decline_and_blocks_the_actor_gate(self):
        text = SETUP.split("### Coding Guidelines Path", 1)[1].split("\n### ", 1)[0]
        self.assertIn("There is no decline", text)
        self.assertIn("`docs/coding-guidelines.md`", text)
        self.assertIn("ask again and never alter it", text)
        self.assertIn("the Actor gate stays blocked", text)
        self.assertIn("`coding-guidelines`", SETUP.split("## Phase 3", 1)[1])


class DocumentationScaffoldTests(unittest.TestCase):
    def setUp(self):
        text = SETUP.split("### Documentation Scaffold", 1)[1].split("\n### ", 1)[0]
        self.text = text
        self.conf = re.search(r"```python\n(.*?)```", text, re.S).group(1)

    def test_conf_binds_the_ontology_as_a_literal_string(self):
        self.assertRegex(self.conf, r'(?m)^needs_from_toml = "[^"\n]+"$')
        self.assertIn("without executing `conf.py`", self.text)

    def test_conf_is_neutral(self):
        for forbidden in ("syspilot", "templates_path", "html_static_path", "html_logo", "intersphinx",
                          "ontology-reference", "builder-inited", "tomllib"):
            self.assertNotIn(forbidden, self.conf)
        self.assertIn('"changes/*"', self.conf)
        self.assertIn('suppress_warnings = ["needs.deprecated"]', self.conf)
        self.assertIn('extensions = ["myst_parser", "sphinx_needs", "sphinxcontrib.mermaid"]', self.conf)

    def test_index_lists_only_the_registries_and_registries_hide_a_toctree(self):
        self.assertIn("`<Project name> Actors/index`, `<Project name> Contracts/index` and, when Setup installed the ontology, `<Project name> Ontology/ontology`", self.text)
        self.assertIn(":hidden:", self.text)
        self.assertIn("Install no `docs/Syspilot Ontology/ontology.md`", self.text)


class SphinxNeedsVersionTests(unittest.TestCase):
    def test_version_is_recorded_and_older_than_4_1_0_blocks_only_a_setup_binding(self):
        self.assertIn("Record the Sphinx-Needs version of the environment in use", SETUP)
        self.assertIn("older than 4.1.0", SETUP)
        self.assertIn("bind nothing against that environment", SETUP)
        self.assertIn("An existing configured ontology and its environment stay untouched whatever the version", SETUP)

    def test_shipped_requirements_meet_the_minimum(self):
        text = (ROOT / "docs" / "requirements.txt").read_text(encoding="utf-8")
        self.assertIn("sphinx-needs>=4.1.0", text)


if __name__ == "__main__":
    unittest.main()
