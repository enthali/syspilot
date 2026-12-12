"""Acceptance tests for the Change worktree-crew-default-and-simple-setup.

They pin the always-worktree crew topology in Setup, the Assigned crew and Resources runtime items of the Change and
Release templates (canonical and Example), the Jarvis Core 0.42.0 floor, and the Actors-folder ignore default.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CANON = DOCS / "Syspilot Contracts"
EXAMPLE = ROOT / "profiles" / "tool-dev" / "contracts"
SETUP = ROOT / "bootstrap" / "setup.md"
SETUP_ADMIN = ROOT / "profiles" / "tool-dev" / "setup-admin.md"
SPEC = DOCS / "syspilot" / "requirements" / "req_actor_model.rst"


def read(path):
    return Path(path).read_text(encoding="utf-8").replace("\r\n", "\n")


def flat(text):
    return " ".join(text.split())


def section(text, heading):
    match = re.search(rf"^{re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    assert match, heading
    return match.group(1)


class SpecificationTests(unittest.TestCase):
    def test_the_requirement_names_root_actors_crew_actors_mutex_and_single_window(self):
        text = flat(read(SPEC))
        block = text[text.index(":id: SYSP_REQ_ACTOR_WORKTREES"):text.index(":id: SYSP_VC_ACTOR_WORKTREES_1")]
        for part in ("no separate Single Flight Crew mode", "``Project Manager``, ``Research`` and root ``Admin``",
                     "``<repo>.worktrees/<crew>``", "``Crew1`` installed by default", "``Architect@<crew>``",
                     "``Quality@<crew>``", "``{integration branch}``", "``release-slot``", "``jarvis_createResource``",
                     "``jarvis_acquireResource``", "``jarvis_releaseResource``", "every hold belongs strictly to the calling Actor",
                     "crew Actors never acquire or release Project Manager's holds", "one main VS Code window",
                     "stale editor buffers"):
            self.assertIn(part, block)

    def test_both_verification_criteria_verify_the_requirement(self):
        text = read(SPEC)
        for vc in ("SYSP_VC_ACTOR_WORKTREES_1", "SYSP_VC_ACTOR_WORKTREES_2"):
            block = text[text.index(f":id: {vc}"):]
            self.assertIn(":verifies: SYSP_REQ_ACTOR_WORKTREES", block[:200], vc)


class TemplateTests(unittest.TestCase):
    def test_change_and_release_templates_carry_assigned_crew_and_resources_in_both_folders(self):
        for folder in (CANON, EXAMPLE):
            for name in ("change.md", "release.md"):
                text = read(folder / name)
                self.assertEqual(text.count("**Assigned crew:**"), 1, (folder.name, name))
                self.assertEqual(text.count("\n## Resources\n"), 1, (folder.name, name))
                self.assertIn("| Resource | Held by | Status |", text, (folder.name, name))

    def test_the_release_resources_rows_hold_slot_crew_and_both_branches(self):
        for folder in (CANON, EXAMPLE):
            rows = section(read(folder / "release.md"), "## Resources").replace("`", "")
            for resource in ("| release-slot | Project Manager |", "{crew, e.g. Crew1} | Project Manager |",
                             "{integration branch} | Project Manager at two-branch closure",
                             "{release branch} (omit"):
                self.assertIn(resource, rows, folder.name)

    def test_the_change_closure_takes_the_integration_lock_then_releases_it_and_then_the_crew_lock(self):
        canonical = flat(read(CANON / "change.md"))
        self.assertRegex(canonical, r"takes the `\w+` resource lock for the squash integration, pushes, "
                                    r"releases the `\w+` lock and then the crew lock")
        self.assertIn("never open a crew worktree as a separate window", canonical)
        example = flat(read(EXAMPLE / "change.md"))
        self.assertIn("takes the `{integration branch}` lock for squash integration and the push, "
                      "releases it and then the crew lock", example)
        self.assertIn("not a separate crew window", example)

    def test_the_contract_documents_name_assigned_crew_and_resources_as_runtime_state(self):
        self.assertIn("`**Assigned crew:**` header field and a `## Resources` table",
                      flat(read(CANON / "contract-documents.md")))
        example = flat(read(EXAMPLE / "contract-documents.md"))
        self.assertIn("record `Assigned crew` in the header and current Jarvis Resource Mutex holds under `Resources`",
                      example)
        self.assertIn("runtime state, not copies of process rules", example)


class SetupTests(unittest.TestCase):
    def test_the_jarvis_floor_is_0_40_0_and_no_older_floor_remains(self):
        text = flat(read(SETUP))
        self.assertIn("Jarvis Core 0.42.0 or newer", text)
        self.assertIn("older than 0.42.0", text)
        for path in (SETUP, SETUP_ADMIN):
            self.assertNotRegex(read(path), r"0\.32\.0 or newer|older than 0\.32\.0|`?0\.32\.0`? floor", path.name)

    def test_setup_always_forms_crew1_and_offers_no_single_flight_mode(self):
        text = flat(read(SETUP_ADMIN))
        self.assertIn("Setup always forms one default crew, `Crew1`, and offers no Single Flight Crew mode", text)
        self.assertIn("`<repo>.worktrees/Crew1`", text)
        self.assertIn("`Role@Crew1`", text)

    def test_resources_are_declared_reused_and_a_disabled_mutex_blocks(self):
        text = flat(read(SETUP_ADMIN))
        for part in ("`Crew1`, `{integration branch}`, `{release branch}` and `release-slot`",
                     "inspect `jarvis_listResources`", "`jarvis_createResource`",
                     "declared once", "Reuse a compatible existing resource",
                     "`jarvis.resources.enabled` is disabled", "never edit User settings"):
            self.assertIn(part, text)

    def test_the_crew_environment_is_provisioned_and_the_worktree_synced_without_discarding(self):
        text = flat(read(SETUP_ADMIN))
        for part in ("must provision `<repo>.worktrees/Crew1/.venv`", "never reuse the main checkout's `.venv`".capitalize(),
                     "`git checkout --detach <sha>`", "never stashing, resetting or discarding",
                     "Never check out `{integration branch}` inside `Crew1`"):
            self.assertIn(part, text)

    def test_the_crew_documentation_build_runs_after_the_sync_and_phase_five_checks_the_main_checkout_only(self):
        text = flat(read(SETUP_ADMIN))
        for part in ("`uv pip install -r` of the recorded profile source's `profiles/tool-dev/scaffold/requirements.txt`",
                     "record the exact Python executable path and the Sphinx-Needs version",
                     "The strict documentation build in `Crew1` runs in Phase 6",
                     "with the prepared crew environment and require zero warnings, using the actual build command recorded for the target in Phase 5",
                     "a failure blocks the Phase 7 handoff and is not a Phase 5 gate",
                     "The Phase 5 `Documentation` gate verifies the build in the main checkout only"):
            self.assertIn(part, text)

    def test_the_crew_environment_depends_on_the_target_kind(self):
        text = flat(read(SETUP_ADMIN))
        for part in ("A pristine target must provision",
                     "A preserved shared or external environment that is directly usable from `Crew1` is reused unchanged",
                     "A preserved checkout-local environment, such as the main checkout's `.venv/`, stays untouched",
                     "from the target's own declared dependency source",
                     "plus the User-approved additive profile requirements",
                     "when no reproducible dependency source exists or provisioning fails, record a concrete blocker"):
            self.assertIn(part, text)
        spec = flat(read(DOCS / "syspilot" / "requirements" / "req_setup.rst"))
        for part in ("reuses it unchanged", "Setup leaves that existing environment untouched",
                     "stops with a concrete blocker for User guidance",
                     "run the actual recorded target documentation build command"):
            self.assertIn(part, spec)

    def test_the_guides_and_spec_state_the_ignore_scope_and_root_only_manual_creation(self):
        upgrade = flat(read(DOCS / "upgrade.md"))
        for part in ("in its actual enclosing Git worktree, even if it is physically inside the main checkout",
                     "If it is outside all Git worktrees, add no entry",
                     "If it is inside another worktree, including a nested repository or `Crew1`, verify it is already ignored there",
                     "do not silently change another worktree's ignore policy",
                     "**ACTORS** `+` can create only root Actors",
                     "Enable `jarvis_core_createActor` in the tool picker before creating crew Actors"):
            self.assertIn(part, upgrade)
        spec = flat(read(DOCS / "syspilot" / "requirements" / "req_setup.rst"))
        for part in ("jarvis_core_createActor", "git worktree list --porcelain", "for **every** recorded Actor"):
            self.assertIn(part, spec)
        self.assertIn("After Setup, the main checkout stays on the integration branch", flat(read(DOCS / "product-model.md")))

    def test_the_technical_writer_agent_file_goes_into_the_crew_worktree_and_listings_are_registration_evidence_only(self):
        text = flat(read(SETUP_ADMIN))
        for part in ("`Technical Writer@Crew1.agent.md`",
                     "`name: \"Technical Writer@Crew1\"`",
                     "check only the canonical path `<repo>.worktrees/Crew1/.github/agents/Technical Writer@Crew1.agent.md`",
                     "Setup does not replicate the agent discovery of Jarvis Core",
                     "when it exists without a `model:` line, add only `model: Claude Sonnet 5.5`",
                     "when it carries a `model:` line, leave it unchanged",
                     "a known limit that the User accepted on 2026-12-11, not a blocker",
                     "Never fall back to the main checkout",
                     "`git worktree list --porcelain` must show `<repo>.worktrees/Crew1` as a registered worktree",
                     "confirm metadata and registration only, not a live session working directory"):
            self.assertIn(part, text)
        self.assertIn("Technical Writer@Crew1.agent.md", flat(read(DOCS / "syspilot" / "requirements" / "req_setup.rst")))
        ops = flat(read(DOCS / "upgrade.md"))
        for part in ("check only the canonical path `<repo>.worktrees/Crew1/.github/agents/Technical Writer@Crew1.agent.md`",
                     "If absent, create it with `name: \"Technical Writer@Crew1\"`",
                     "If present without a `model:` line, add only that line",
                     "If it already has a `model:` line, leave it unchanged",
                     "Do not use the main checkout as a fallback",
                     "Neither listing shows a live session's working directory"):
            self.assertIn(part, ops)

    def test_the_guides_describe_the_three_environment_cases_and_the_recorded_build(self):
        start = flat(read(DOCS / "getting-started.md"))
        for part in ("Setup reuses it unchanged", "Setup leaves it untouched and creates `Crew1/.venv`",
                     "verifies the recorded documentation build there"):
            self.assertIn(part, start)
        ops = flat(read(DOCS / "operations.md"))
        for part in ("Setup reuses it unchanged", "Setup leaves it untouched and creates `Crew1/.venv`",
                     "runs the project's recorded documentation build there",
                     "A build failure or warning blocks the handoff"):
            self.assertIn(part, ops)

    def test_the_actors_folder_is_always_ignored_without_a_question(self):
        text = flat(read(SETUP_ADMIN))
        self.assertIn("including a path physically inside the main checkout", text)
        self.assertIn("git -C <dir> rev-parse --show-toplevel", text)
        self.assertIn("never altering that worktree's ignore policy silently", text)
        self.assertIn("stop with a concrete blocker for the User", text)
        self.assertIn("never offer a versioned alternative", text)
        self.assertIn("no versioned-or-private question was asked", text)

    def test_manual_actor_creation_covers_root_actors_only_and_the_branch_lifecycle_is_stated(self):
        text = flat(read(SETUP_ADMIN))
        for part in ("for the root Actors only", "enable `jarvis_core_createActor` in the Admin chat tool picker",
                     "Setup never offers it for `Role@Crew1`", "rejects `@` in names",
                     "crew Actors `Role@Crew1`, with metadata paths under the configured Actors folder",
                     "`git worktree list --porcelain` must show `<repo>.worktrees/Crew1` as a registered worktree",
                     "create the other five crew Actors first",
                     "runs Setup on the dedicated Setup branch and is on `{integration branch}` after the Phase 6 integration"):
            self.assertIn(part, text)


if __name__ == "__main__":
    unittest.main()
