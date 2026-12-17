# Change Contract: Setup Contract Format

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-16<br>
**Assigned crew:** Crew1<br>
**Branch:** `setup-contract-format`<br>
**Operation Mode:** user-guided<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-16 21:18 | Project Manager | Project Manager | Opened k35 for User release. User direction: Bootstrap states only the Goals to reach, has no separate verifier, and ends with profile selection as its only choice. |
| 2026-12-16 21:20 | Project Manager | Architect@Crew1 | User released `a59bb14` in chat in user-guided mode: "let's go user guided let's go". |
| 2026-12-16 21:51 | Architect@Crew1 | Developer@Crew1 | Phase 1 (Bootstrap) specification completed at `49e8d9c` (`profiles/bootstrap.md` -> `.syspilot/bootstrap.md`, compact 5-Goal format, no verifier). Implement `profiles/bootstrap.md`, retire `bootstrap/setup.md`, and update `tests/test_contracts_and_actors.py`; route `Developer -> Technical Writer -> Admin -> Tester -> Quality`. Per ADR-1, `Quality@Crew1` hands back to `Architect@Crew1` after Phase 1 check for Phase 2 (Stage 2 Admin Setup). |
| 2026-12-16 21:55 | Developer@Crew1 | Technical Writer@Crew1 | Implemented Phase 1 Bootstrap at `profiles/bootstrap.md`, retired `bootstrap/setup.md`, and added compact 5-Goal/no-verifier and Facts assertions. Focused Contract tests pass 13/13, ontology/Needs tests pass 7/7, and `git diff --check` is clean. Reconcile documented source/materialization paths next. |
| 2026-12-16 21:56 | Technical Writer@Crew1 | Architect@Crew1 | Reconciled Phase 1 guides and profile Bootstrap interfaces; Architect reviewed the diff and requested two corrections, applied and confirmed. Align the specification for the unborn HEAD and pre-creation evidence gaps recorded below, then route to Developer to repair Bootstrap and the canonical Admin card before Admin verification. Phase 2 documentation and profile sync remain open. |
| 2026-12-16 21:58 | Architect@Crew1 | Developer@Crew1 | Aligned Phase 1 requirements for unborn HEAD, transfer evidence and Admin acknowledgement. Repair the Bootstrap template and canonical Admin card; then hand off to Technical Writer for branch guide alignment before Admin, Tester and Quality. Architecture & Specification remains reopened for Phase 2; Quality returns to Architect after Phase 1. |
| 2026-12-16 22:02 | Developer@Crew1 | Technical Writer@Crew1 | Repaired Bootstrap for unborn `HEAD`, first-commit-only transfer, Git-history handover evidence, and post-creation Admin evidence outside the pre-transfer record. Canonical Admin now verifies the committed Handover and matching Facts, preserving Stage 2 authority. Focused tests pass 13/13 and 7/7; `git diff --check` is clean. |
| 2026-12-16 22:00 | Technical Writer@Crew1 | Architect@Crew1 | Reconciled Getting Started, Operations, and Branching with existing and unborn `HEAD` behavior; Architect reviewed and confirmed the precision edit. Strict docs and 40 focused tests pass. User challenged duplicative Bootstrap Rules and lists of negative settings instructions; align Phase 1 simplification before Admin verification. Documentation and profile Goals remain open for Phase 2. |
| 2026-12-16 22:03 | Architect@Crew1 | Developer@Crew1 | Specified Oracles as the only Goal criteria. Remove the Bootstrap Rules section rather than moving its procedures into Oracles; align the focused shape test. Keep the pinned source, both Git branch paths and the committed Admin handover. Route through Technical Writer for Getting Started and Operations alignment, then Admin, Tester and Quality. Phase 2 stays deferred. |
| 2026-12-16 22:05 | Developer@Crew1 | Technical Writer@Crew1 | Removed the Bootstrap Rules section and condensed the five Goals to observable Oracles only, retaining pinned source, existing/unborn branch outcomes, committed Admin handover, and Facts. Focused Contract tests pass 13/13, ontology/Needs tests 7/7, and diff check is clean. |
| 2026-12-16 22:06 | Technical Writer@Crew1 | Developer@Crew1 | Aligned README, Getting Started, Operations, and both profile Admin cards with initial-message versus manual-prompt delivery; Architect reviewed without blocking findings. Remove the User-flagged verifier sentence, align the canonical Admin card, and correct the Admin & Handoff Oracle as recorded below before Admin verification. Documentation and profile Goals remain open for Phase 2. |
| 2026-12-16 22:52 | Developer@Crew1 | Architect@Crew1 | User reviewed the Bootstrap draft and authorized handoff. Reconcile the Phase 1 specification with the six-Goal draft and resolve the boundary questions in the DDR before routing downstream. Implementation remains reopened. |
| 2026-12-16 23:03 | Architect@Crew1 | Developer@Crew1 | Reconciled the six-Goal draft with the User's Git, baseline and Jarvis decisions and the committed Admin record boundary. Align the draft, canonical Admin card and focused test, then hand off to Technical Writer for guides and profile continuation. Phase 2 stays deferred. |
| 2026-12-16 23:14 | Developer@Crew1 | Technical Writer@Crew1 | Aligned Bootstrap, canonical Admin, focused tests and specification. User confirmed the Setup Branch name-only Oracle; reconcile guides and profile continuation with that decision and the six-Goal handoff, then route to Admin, Tester and Quality. Phase 2 remains deferred. |
| 2026-12-16 23:18 | Technical Writer@Crew1 | Admin@Crew1 | Reconciled guides, both profile Admin cards and Stage 2 continuation with the six-Goal Bootstrap and committed Admin record. Architect reviewed the amended diff without findings; 40 focused tests and strict docs pass. Verify infrastructure, then route to Tester and Quality for Phase 1. Phase 2 documentation and profile sync remain open; the dirty-tree boundary is recorded below. |
| 2026-12-16 23:21 | Admin@Crew1 | Technical Writer@Crew1 | Phase 1 infrastructure assessment identified one confirmed guide mismatch: Core and Flow are separate extensions and Bootstrap requires both, while README and the prerequisites omit or call Flow optional. Align the guides without adding a User decision or prescribing who installs Flow, then route to Tester and Quality. Phase 2 and its dirty-tree boundary remain deferred. |
| 2026-12-16 23:24 | Technical Writer@Crew1 | Tester@Crew1 | Aligned Flow prerequisites and the Admin creation evidence boundary in the guides; Architect and Admin reviewed. Test Phase 1, then route to Quality. The open `SYSP_AC_SETUP_2` contradiction and `SYSP_VC_SETUP_CONTINUATION_14` title alignment go to Architect after Phase 1 review; Phase 2 and the dirty-tree boundary remain deferred. |
| 2026-12-16 23:30 | Tester@Crew1 | Quality@Crew1 | Phase 1 acceptance is complete at `c8f8c0e`: prompts, profile entry/receipt, mandatory Core and Flow, Git staging boundaries, empty-repository first Setup commit, retired paths and Admin acknowledgement pass; focused 41/41, graph 7/7, strict docs, prompt mutation and full 72/72 gate pass. Review Phase 1, then hand back to Architect for the recorded `SYSP_AC_SETUP_2`/VC title and Phase 2 Stage 2 Setup work; User Validation remains deferred. |
| 2026-12-16 23:34 | Quality@Crew1 | Architect@Crew1 | Phase 1 Quality review completed at `a890809` (MECE 86/86 and Trace 43/43 structurally clean; Tester 72/72 full suite verified on `c8f8c0e`). Recorded three Round 1 findings (`Implementation` / `Architecture & Specification` Major: condense `profiles/bootstrap.md` Goals/Oracles to short KISS bullets without self-evident prose per User guidance; `Architecture & Specification` Major: resolve `SYSP_AC_SETUP_2`, `SYSP_AC_SETUP_1`, `SYSP_VC_SETUP_CONTINUATION_14` title, and `SYSP_REQ_SETUP_ACTORS` continuation-request mismatches; `Acceptance Testing` Minor, Coding Guideline #3: replace literal prose-clause pinning in `tests/test_contracts_and_actors.py`). `Acceptance Testing` reopened. Handing back to `Architect@Crew1` for Phase 1 finding alignment and Phase 2 (`setup-admin.md`) specification. |
| 2026-12-16 23:48 | Architect@Crew1 | Developer@Crew1 | Completed Phase 1 specification findings (`1128e87`) and Phase 2 Stage 2 specification (`31781c8`): single-part standard Contract format for `profiles/tool-dev/setup-admin.md` and `profiles/generic/setup-admin.md` (header, inline `## Definitions`, `## Handover log`, `## Intent`, 7-Goal `## Goals` as sole verification table, `## Records`), plus User's pre-Setup clean-tree commit decision. Implement condensed Bootstrap Oracles (Round 1 Finding #1 + clean pre-Setup commit), rework both `setup-admin.md` templates to the specified single-part Goal format, and update structural tests without literal prose pinning (Round 1 Finding #3). Route `Developer -> Technical Writer -> Admin -> Tester -> Quality` for final Phase 2 review and User Validation. |
| 2026-12-16 23:58 | Developer@Crew1 | Architect@Crew1 | Implemented both seven-Goal profile Contracts, compact Bootstrap and focused tests at `e316e67`; strict docs and 47 focused tests pass. Verify the consulted specification revisions and update Architecture evidence before routing to Technical Writer, Admin, Tester and Quality. |
| 2026-12-16 23:59 | Architect@Crew1 | Technical Writer@Crew1 | Verified the revised specification and both profile Contracts at `e316e67`; refreshed the Architecture evidence. Align the guides with the pre-Setup commit and Stage 2 Goals and handoff, then route to Admin, Tester and Quality. |
| 2026-12-17 00:02 | Technical Writer@Crew1 | Architect@Crew1 | Aligned guides, profile Cards and documentation links at `ecff135`; Architect and Admin reviewed, 40 focused tests and strict docs pass. Approved Setup Needs still name retired numbered phases and gate tables; align them with the seven Goals, then route to Admin, Tester and Quality. |
| 2026-12-17 00:04 | Architect@Crew1 | Admin@Crew1 | Aligned the remaining Setup Needs with the Stage 2 Goals at `ad83521`. Required evidence and handoff conditions are unchanged. Verify infrastructure and tooling, then route to Tester and Quality. |
| 2026-12-17 00:15 | Admin@Crew1 | Architect@Crew1 | Infrastructure evidence is recorded at `1bcea94`; 40 focused tests pass. The User confirmed the Actor-session boundary below. Align the conflicting specification and directly coupled templates, then route to Tester and Quality. |
| 2026-12-17 00:16 | Architect@Crew1 | Developer@Crew1 | Specified the User-confirmed Actor-session boundary at `a0984aa`; strict docs passed with zero warnings and all seven graph tests passed. Align both Stage 2 templates with the effective Jarvis setting and creation without an initial message or explicit chat opening, then route to Tester and Quality. |
| 2026-12-17 00:17 | Developer@Crew1 | Tester@Crew1 | Aligned both profile templates at `9ef55f3` with the effective Jarvis setting and Stage 2 creation boundary; 40 focused tests pass. Verify the revised Setup, then route to Quality. |
| 2026-12-17 00:25 | Tester@Crew1 | Quality@Crew1 | Renewed integrated acceptance at `701cc0a`: both profiles retain one seven-Goal/Record topology, User plan and Project Manager handoff gates, clean pre-Setup Git boundary and the no-`initialMessage`/effective-session-setting rule. Three isolated mutations are rejected; focused 47/47, strict docs 0 warnings and full 71/71 pass. No live Setup or Actor creation was run. |
| 2026-12-17 00:30 | Quality@Crew1 | Tester@Crew1 | Round 2 Quality review at `12b8fd8`: all three Round 1 findings are resolved; Phase 2 MECE (70/70) and Trace (35/35) are structurally clean; `Architecture & Specification`, `Infrastructure Impact`, `Implementation`, `User Documentation`, and `Example Sync` are `checked @ <sha>`. Recorded one Round 2 Minor finding (`Acceptance Testing` reopened, Coding Guideline #1): restore structural checks for the Setup invariants dropped when `test_setup_wires_optional_migration_and_all_actor_scoped_skills` was deleted (`migration.md` / branch placeholders, `<jarvis-actors-folder>/skills/` vs `.github/skills/`, and `.syspilot/project.toml` `flight_profile` / `baseline_status`). |
| 2026-12-17 00:37 | Tester@Crew1 | Quality@Crew1 | Repaired Round 2 acceptance at `757e189`: restored source-derived branch-substitution checks, Actor-scoped skill placement/non-pollution, and exact baseline identity fields in the Flight Profile domain; four mutations are rejected, focused 48/48, strict docs 0 warnings and full 72/72 pass. The Round 2 finding is ready for Quality disposition. |
| 2026-12-17 00:39 | Quality@Crew1 | User | Round 3 final Quality review complete (`proceed`, `No findings`). Restored `test_flight_profiles.py` structural invariants verified against `757e189` (`48/48` focused, `72/72` full suite, `0` strict docs warnings, 4 negative mutations rejected). `Acceptance Testing` is `checked @ 757e189`; all six Quality-checked Goals are checked. Presenting verified Setup Contract Format deliverables from `Crew1` for direct User Validation. |
| 2026-12-17 00:51 | User | Developer@Crew1 | User authorized an editorial pass on Stage 2 Definitions and affected examples before validation. Implementation reopened; return the committed result and focused evidence directly to `Quality@Crew1` for final review. |
| 2026-12-17 00:52 | Developer@Crew1 | Quality@Crew1 | Removed duplicated source inventory and checker statements from both Stage 2 templates at `d861001`, retaining the Bootstrap reference and handoff refresh boundary. Focused Setup checks pass 41/41; review the editorial pass before User Validation. |
| 2026-12-17 00:53 | Quality@Crew1 | User | Round 4 final Quality review complete (`proceed`, `No findings`). Verified editorial redundancy removal at `d861001` (`41/41` focused Setup/Contract tests, `git diff --check` clean; specs, Goals, and `72/72` full-suite gate at `757e189` intact). `Implementation` is `checked @ d861001`; all six Quality-checked Goals are checked. Presenting verified deliverables from `Crew1` for direct User Validation. |
| 2026-12-17 00:54 | User | Project Manager | User reviewed the final documentation presented from Crew1 at `3b5ea29` and explicitly approved it in chat. Proceed with Integration & Closure. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | release after closure push |
| development | Project Manager | held for integration and push; release after closure push |

## Intent

Rework the Setup Bootstrap and Setup Admin Contracts to conform to the [new Contract format](../Syspilot%20Contracts/contract-documents.md).

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | The Intent, operation mode, and feature branch are recorded; User releases the Contract. | User | checked @ a59bb14 |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs and architecture match the Intent; available strict build and graph checks pass. | Quality | checked @ a0984aa |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure and tooling. | Quality | checked @ 1bcea94 |
| **Implementation** | Developer | The Setup Bootstrap and Setup Admin Contracts realize the specification. | Quality | checked @ d861001 |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ ecff135 |
| **Example Sync** | Technical Writer | Applicable profile artifacts are synchronized within clone-and-own boundaries. | Quality | checked @ ecff135 |
| **Acceptance Testing** | Tester | Verification demonstrates the Intent. | Quality | checked @ 757e189 |
| **User Validation** | Quality | The result is presented from the crew worktree and accepted directly by User against the Intent. | User | checked @ 3b5ea29 |
| **Integration & Closure** | Project Manager | All other active Goals are checked; the feature is squash-integrated and pushed, statistics recorded, and locks released. | — | done @ 31e3de7 |

## Records

### Closure

User acceptance is recorded at `9b504ae`. Squash integration `6ec1691` was
pushed to `origin/development` in the combined tree at `31e3de7`, which
passed 72 tests and the strict documentation build without warnings.
The local statistics record is `.syspilot/stats/setup-contract-format-stat.md`
(start gate `007ad11`). No live Setup or Release was run during integration.

### Stage 2 Definitions editorial pass

- Both profile templates at `d861001` reference the committed Bootstrap
  Decision Records instead of repeating their inventory and rely on the Goals
  table for ownership and checkers. The Handoff definition retains the Project
  Manager context refresh and transfer verification. No additional active
  copy of these Definitions was identified; no specification, Goal or behavior
  changed.
- `.venv\Scripts\python.exe -m unittest tests.test_contracts_and_actors tests.test_flight_profiles`:
  `41/41` passed; `git diff --check`: clean. No prose-wording tests were added
  under Coding Guideline #3. The full-suite gate remains `72/72` at `757e189`;
  it was not rerun for this editorial pass.

### Impact

- **Stage 2 terminology follow-up (`ad83521`):** Bidirectional depth-one
  queries for `SYSP_REQ_SETUP_INSTALLATION`, `SYSP_REQ_SETUP_ONTOLOGY`,
  `SYSP_REQ_SETUP_ADMIN_TRANSFER`, `SYSP_REQ_SETUP_ACTORS`,
  `SYSP_REQ_SETUP_NAMING`, and `SYSP_AC_SETUP_4`. Updated those Needs plus
  `SYSP_VC_SETUP_INSTALLATION_7`, `SYSP_VC_SETUP_CONTINUATION_7`,
  `SYSP_VC_SETUP_ACTORS_12`, and `SYSP_VC_SETUP_NAMING_3` to refer to Goals
  and their evidence instead of retired phases and gates. Other linked Needs
  retain their previous dispositions: the verification outcomes, profile
  boundaries, and delivery contract did not change.

**Authoritative impact query (Phase 1 — Bootstrap):**

```powershell
uv run python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --simple
```

Run across `SYSP_REQ_SETUP`, `SYSP_REQ_SETUP_SOURCE`, `SYSP_REQ_SETUP_JARVIS`, `SYSP_REQ_SETUP_CONTINUATION`, `SYSP_REQ_SETUP_ADMIN_TRANSFER`, `SYSP_REQ_SETUP_ADMIN_DELIVERY`, and `SYSP_REQ_FLIGHT_PROFILE_PACKAGE`.
The Phase 1 follow-up uses the same query for `SYSP_REQ_ADMIN`.

**Reported Need dispositions (Phase 1 — Bootstrap; Stage 2 Needs deferred to Phase 2 in this same Change):**

- **Updated in Phase 1 (`docs/syspilot/requirements/req_setup.rst`):**
  - `SYSP_REQ_SETUP`, `SYSP_VC_SETUP_1` — compact goal-driven format with no separate verifier or Rules section, and Flight Profile selection as sole planned User choice.
  - `SYSP_REQ_SETUP_SOURCE`, `SYSP_VC_SETUP_SOURCE_1`..`4` — updated to include `Git Workspace` (`git` availability, auto `git init` if empty / User confirmation if files exist), `.syspilot/bootstrap.md` clean-tree rule, and start-prompt source repo identity.
  - `SYSP_REQ_SETUP_BOOTSTRAP`, `SYSP_VC_SETUP_BOOTSTRAP_1`..`2` — updated fetch target from `bootstrap/setup.md` to `profiles/bootstrap.md`.
  - `SYSP_REQ_SETUP_JARVIS`, `SYSP_VC_SETUP_JARVIS_1`, `SYSP_VC_SETUP_JARVIS_2`, `SYSP_VC_SETUP_JARVIS_3`, `SYSP_VC_SETUP_JARVIS_5`, `SYSP_VC_SETUP_JARVIS_6` — require Core and Flow availability in the host, callable Core tools, and an actionable Core blocker; retire `SYSP_VC_SETUP_JARVIS_4` because it prescribed test execution rather than a Bootstrap outcome.
  - `SYSP_REQ_SETUP_CONTINUATION`, `SYSP_VC_SETUP_CONTINUATION_1` — updated `:realized_by: profiles/bootstrap.md` and `profile.toml` `entry` handoff.
  - `SYSP_REQ_SETUP_ADMIN_TRANSFER`, `SYSP_VC_SETUP_CONTINUATION_2`, `SYSP_VC_SETUP_CONTINUATION_6`, `SYSP_VC_SETUP_CONTINUATION_7` — updated for `.syspilot/bootstrap.md` single `Initiator -> Admin` Handover log commit before Admin creation/queueing.
  - Retire `SYSP_REQ_SETUP_AUTODELIVERY` and `SYSP_VC_SETUP_CONTINUATION_3`: the settings denylist is not a Bootstrap deliverable.
  - `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_VC_SETUP_CONTINUATION_8`, `SYSP_VC_SETUP_CONTINUATION_9`, `SYSP_VC_SETUP_CONTINUATION_14` — preserve Jarvis creation for a new Admin, with an initial message and an available Terra or Sonnet model. Give the User the continuation prompt for an approved existing Admin.
  - Retire `SYSP_REQ_SETUP_ADMIN_QUEUE` and `SYSP_VC_SETUP_CONTINUATION_10`: the manual continuation uses the same committed facts and removes the dependency on Jarvis's internal inbox format.
  - `SYSP_REQ_SETUP_CONTINUATION_REQUEST`, `SYSP_VC_SETUP_CONTINUATION_4` — updated `:realized_by: profiles/bootstrap.md`, `.syspilot/bootstrap.md`, and `profile.toml` `entry` path.
  - `SYSP_REQ_SETUP_CONTINUATION_LANGUAGE`, `SYSP_VC_SETUP_CONTINUATION_11` — updated `:realized_by: profiles/bootstrap.md`.
  - `SYSP_REQ_SETUP_CONTINUATION_RECEIPT`, `SYSP_VC_SETUP_CONTINUATION_5` — the committed Stage 2 acknowledgement proves receipt; retire `SYSP_VC_SETUP_CONTINUATION_12` because Bootstrap does not inspect message stores.
  - `SYSP_REQ_SETUP_CONTINUATION_FAILURE`, `SYSP_VC_SETUP_CONTINUATION_13` — updated `:realized_by: profiles/bootstrap.md` and `.syspilot/bootstrap.md`.
  - `SYSP_REQ_SETUP_INSTALLATION`, `SYSP_REQ_SETUP_GATES` — path references updated (`profiles/bootstrap.md`, `.syspilot/bootstrap.md`); Stage 2 Contract rework deferred to Phase 2.
  - `SYSP_REQ_ADMIN`, `SYSP_VC_ADMIN_3` (`docs/syspilot/requirements/req_admin.rst`) — verify the committed Bootstrap entry and matching Facts, not an executor header; acknowledge in the Stage 2 record before execution.
  - Phase 1 follow-up leaves `SYSP_REQ_ACTOR_MODEL`, `SYSP_US_ADMIN`, `SYSP_VC_ADMIN_1`, `SYSP_VC_ADMIN_2`, `SYSP_VC_ADMIN_4`, and `SYSP_DOC_CHANGE_CONTRACT` unchanged; their actor model, infrastructure, release, and Change duties do not depend on the Bootstrap evidence. `SYSP_DOC_OPERATIONS` and `SYSP_DOC_PRODUCT_MODEL` are already dispositioned below.
- **Updated in Phase 1 (`docs/syspilot/requirements/req_flight_profiles.rst` and `docs/syspilot/profiles/generic/index.rst`):**
  - `SYSP_VC_FLIGHT_PROFILE_PACKAGE_2` — updated `bootstrap/setup.md` -> `profiles/bootstrap.md`.
  - `SYSP_REQ_ACTOR_SKILLS_PLACEMENT` — updated `:realized_by:` from `bootstrap/setup.md` to `profiles/`.
  - `SYSP_REQ_PROFILE_GENERIC_SETUP` — updated `.syspilot/setup-contract.md` -> `.syspilot/bootstrap.md` reference; Stage 2 rework deferred to Phase 2.
- **Unaffected in Phase 1 (checked, no spec edit required):**
  - `SYSP_US_FLIGHT_PROFILES`, `SYSP_REQ_CONTRACT_DOCUMENTS`, `SYSP_REQ_FLIGHT_PROFILE_PACKAGE`, `SYSP_VC_FLIGHT_PROFILE_PACKAGE_1`, `SYSP_VC_FLIGHT_PROFILE_PACKAGE_3`, `SYSP_REQ_PROFILE_TOOL_DEV`, `SYSP_REQ_PROFILE_GENERIC`.
- **Phase 1 specification alignment after Round 1:** Depth-one, bidirectional
  queries for `SYSP_AC_SETUP_1`, `SYSP_AC_SETUP_2`,
  `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_11`, and
  `SYSP_VC_SETUP_CONTINUATION_14`.
  - `SYSP_AC_SETUP_1` and `SYSP_AC_SETUP_2` now check the committed Admin Setup
    Contract and the actual delivery routes. `SYSP_US_SETUP` remains unchanged:
    the pinned baseline is still the adoption outcome.
  - `SYSP_REQ_SETUP_ACTORS` and `SYSP_VC_SETUP_ACTORS_11` place Admin's memory
    self-check in Stage 2, where the installed role-card path is known.
    `SYSP_VC_SETUP_ACTORS_1`, `SYSP_VC_SETUP_ACTORS_2`, `SYSP_VC_SETUP_ACTORS_3`,
    `SYSP_VC_SETUP_ACTORS_4`, `SYSP_VC_SETUP_ACTORS_5`, `SYSP_VC_SETUP_ACTORS_6`,
    `SYSP_VC_SETUP_ACTORS_7`, `SYSP_VC_SETUP_ACTORS_8`, `SYSP_VC_SETUP_ACTORS_9`,
    `SYSP_VC_SETUP_ACTORS_10`, and `SYSP_VC_SETUP_ACTORS_12` are unchanged:
    the Actor creation and provisioning outcomes are unchanged.
    `SYSP_REQ_SETUP`, `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`,
    and `SYSP_DOC_UPGRADE` need no change for the location of that self-check.
  - `SYSP_REQ_SETUP_ADMIN_DELIVERY` and `SYSP_VC_SETUP_CONTINUATION_14`
    identify the model as a creation input, not a verified inference model.
- **Phase 2 Impact query (`--direction both --depth 1 --simple` across all 13 Stage 2 roots: `SYSP_REQ_SETUP_SCRIPT`, `SYSP_REQ_SETUP_ONTOLOGY`, `SYSP_REQ_SETUP_TOOLS`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_SETUP_INSTALLATION`, `SYSP_REQ_SETUP_GATES`, `SYSP_REQ_SETUP_DOCS`, `SYSP_REQ_SETUP_NAMING`, `SYSP_REQ_SETUP_BRANCHES`, `SYSP_REQ_SETUP_HANDOFF`, `SYSP_REQ_SETUP_UPDATES`, `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE`, `SYSP_REQ_PROFILE_GENERIC_SETUP`):**
  - **Updated in Phase 2 (`31781c8`):**
    - `SYSP_REQ_SETUP`, `SYSP_VC_SETUP_1` — specify single-part standard Contract format for Stage 2 (`**Status:** active | blocked | closed`, inline `## Definitions`, `## Handover log`, `## Intent`, `## Goals` as sole ownership/verification table, `## Records`).
    - `SYSP_REQ_SETUP_SOURCE`, `SYSP_VC_SETUP_SOURCE_2`, `SYSP_VC_SETUP_SOURCE_4` — align with User's pre-Setup clean-tree decision: commit all uncommitted project changes (respecting `.gitignore`) in a separate pre-Setup commit before Setup records so Stage 2 begins on a clean working tree.
    - `SYSP_REQ_SETUP_GATES`, `SYSP_VC_SETUP_GATES_1`..`4` — replace legacy `preparing | blocked | verified | handed off` Contract statuses, separate verification-table rows, and separate `PM handoff` delivery row with the standard Contract `## Goals` table (`Setup Plan` checked by User, `Handoff Readiness` checked by Project Manager, `.syspilot/project.toml` `baseline_status = "preparing" | "verified"`).
    - `SYSP_REQ_SETUP_HANDOFF` — remove legacy `Phase-6` terminology while preserving pre-approved integration and PM handoff content (`SYSP_VC_SETUP_HANDOFF_1`..`3` unchanged).
    - `SYSP_REQ_PROFILE_GENERIC_SETUP`, `SYSP_VC_PROFILE_GENERIC_SETUP_1` — align `profiles/generic/setup-admin.md` with the single-part standard Contract Goal format without a Sphinx-Needs Documentation Oracle (`SYSP_VC_PROFILE_GENERIC_SETUP_2`..`3` unchanged).
  - **Preserved unchanged in Phase 2 (domain obligations retained inside the new Stage 2 Goal Oracles):**
    - `SYSP_REQ_SETUP_SCRIPT` (`SYSP_VC_SETUP_SCRIPT_1`), `SYSP_REQ_SETUP_ONTOLOGY` (`SYSP_VC_SETUP_ONTOLOGY_1`..`2`), `SYSP_REQ_SETUP_TOOLS` (`SYSP_VC_SETUP_TOOLS_1`..`3`), `SYSP_REQ_SETUP_ACTORS` (`SYSP_VC_SETUP_ACTORS_1`..`12`, with `SYSP_VC_SETUP_ACTORS_11` aligned at `1128e87`), `SYSP_REQ_SETUP_INSTALLATION` (`SYSP_VC_SETUP_INSTALLATION_1`..`7`), `SYSP_REQ_SETUP_DOCS` (`SYSP_VC_SETUP_DOCS_1`..`5`), `SYSP_REQ_SETUP_NAMING` (`SYSP_VC_SETUP_NAMING_1`..`7`), `SYSP_REQ_SETUP_BRANCHES` (`SYSP_VC_SETUP_BRANCHES_1`..`2`), `SYSP_REQ_SETUP_UPDATES` (`SYSP_VC_SETUP_UPDATES_1`), `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE` (`SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_1`..`2`).
  - **Affected `SYSP_DOC_*` guides for Technical Writer in Phase 2:**
    - `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_BRANCHING`, `SYSP_DOC_UPGRADE`, `SYSP_DOC_PRODUCT_MODEL`, `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_PROFILE_TOOL_DEV`, `SYSP_DOC_PROFILE_GENERIC` — update pre-Setup clean-tree commit wording (removing the retired dirty-tree caveat) and align Stage 2 Contract descriptions with the single-part Goal-driven format (`## Goals` instead of legacy Phase 1–7 / separate gate-table wording).
  - **Directly identified artifacts outside the script's reach (Phase 2):**
    - `profiles/bootstrap.md` — condense Goals/Oracles to short KISS stated facts (Round 1 Finding #1) and apply pre-Setup clean-tree commit (Developer).
    - `profiles/tool-dev/setup-admin.md`, `profiles/generic/setup-admin.md` — rework from numbered Phase 1–7 runbooks + legacy gate tables into single-part standard Contracts (Developer).
    - `tests/test_contracts_and_actors.py`, `tests/test_flight_profiles.py` — update Stage 2 format assertions and replace literal prose-clause pinning per Coding Guideline #3 (Round 1 Finding #3; Developer / Tester).
- **Actor-session follow-up (`--direction both --depth 1 --simple` on `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_8`, `SYSP_REQ_SETUP_ADMIN_DELIVERY`):**
  - Updated `SYSP_REQ_SETUP_ACTORS` and `SYSP_VC_SETUP_ACTORS_8` at `a0984aa` to distinguish Setup actions from Jarvis host behavior.
  - Unchanged `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_REQ_SETUP_CONTINUATION`, `SYSP_REQ_SETUP`, `SYSP_US_SETUP`, `SYSP_VC_SETUP_CONTINUATION_8`, `SYSP_VC_SETUP_CONTINUATION_9`, and `SYSP_VC_SETUP_CONTINUATION_14`: Bootstrap creation, transfer and receipt evidence are unchanged.
  - Unchanged `SYSP_VC_SETUP_ACTORS_1`, `SYSP_VC_SETUP_ACTORS_2`, `SYSP_VC_SETUP_ACTORS_3`, `SYSP_VC_SETUP_ACTORS_4`, `SYSP_VC_SETUP_ACTORS_5`, `SYSP_VC_SETUP_ACTORS_6`, `SYSP_VC_SETUP_ACTORS_7`, `SYSP_VC_SETUP_ACTORS_9`, `SYSP_VC_SETUP_ACTORS_10`, `SYSP_VC_SETUP_ACTORS_11`, and `SYSP_VC_SETUP_ACTORS_12`: Actor creation, authorized onboarding and verification evidence are unchanged.
  - Unchanged `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`, and `SYSP_DOC_UPGRADE`: the guides do not promise that Jarvis leaves sessions unopened.
  - Directly affected: `profiles/tool-dev/setup-admin.md` and `profiles/generic/setup-admin.md` still prohibit Jarvis' automatic opening; Developer aligns them with the effective setting.
- **Affected `SYSP_DOC_*` guides (Technical Writer in Phase 1):**
  - `SYSP_DOC_README`, `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_BRANCHING`, `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_PRODUCT_MODEL`, `SYSP_DOC_UPGRADE`, `SYSP_DOC_PORTAL` (replace `bootstrap/setup.md` -> `profiles/bootstrap.md` and `.syspilot/setup-contract.md` -> `.syspilot/bootstrap.md`, keep README and Getting Started Setup prompts identical). `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_PROFILE_TOOL_DEV`, `SYSP_DOC_PROFILE_GENERIC` — check for stale path mentions.
  - `SYSP_DOC_GETTING_STARTED` and `SYSP_DOC_OPERATIONS` lose includes links to the retired delivery Needs; Technical Writer aligns the corresponding prose with the lean flow after Bootstrap implementation.

**Directly identified artifacts outside the script's reach (Phase 1):**

- `bootstrap/setup.md` -> retire and replace with `profiles/bootstrap.md` (Developer).
- `tests/test_contracts_and_actors.py` -> update Bootstrap path and contract assertions from `bootstrap/setup.md` to `profiles/bootstrap.md` (Developer).
- `docs/Syspilot Actors/Admin.md` -> align canonical role with the committed Bootstrap entry, matching Facts and Stage 2 acknowledgement (Developer); the profile cards already implement this interface.
- `profiles/tool-dev/setup-admin.md`, `profiles/generic/setup-admin.md` -> update `.syspilot/setup-contract.md` pointer references to `.syspilot/bootstrap.md` for Phase 1 coherence (Technical Writer; full Stage 2 rework follows in Phase 2).
- `README.md`, `docs/getting-started.md`, `docs/operations.md`, `docs/branching.md`, `docs/methodology.md`, `docs/product-model.md`, `docs/upgrade.md`, `docs/index.rst` -> update Bootstrap path and compact-flow references (Technical Writer).
- `scripts/setup_install.py` / packaging / CI workflows -> Admin to confirm no-change or required updates in `### Infrastructure & Tooling`.

### Architecture Decision Records (ADR)

**ADR-1 (Phase 1 — Bootstrap Location, Materialization & Compact Format, settled with User 2026-12-16):**

1. **Two-phase execution within this Change Contract:** Phase 1 specifies, implements, documents, tests, and reviews **Bootstrap** (`profiles/bootstrap.md`) first. **Phase 2** (`setup-tooldev.md` / `setup-generic.md` Stage 2 Admin Setup rework) will be specified by Architect and implemented in the next round of this same Change Contract after Phase 1 passes Quality review. **Routing rule:** After checking Phase 1, `Quality@Crew1` hands back to `Architect@Crew1` for Phase 2 rather than starting `User Validation`.
2. **Source and target paths:** Move Bootstrap from `bootstrap/setup.md` to `profiles/bootstrap.md` (retiring `bootstrap/`, keeping one profile-agnostic entry next to `profiles/<id>/`). Materialize it in the target workspace as `.syspilot/bootstrap.md` (collecting all Setup records under `.syspilot/` alongside future `.syspilot/setup-tooldev.md` / `.syspilot/setup-generic.md`).
3. **Compact non-full-Contract structure:** Because neither Jarvis Actors nor messaging tools exist when Bootstrap starts, `profiles/bootstrap.md` uses a lean Goal-driven format without `Current responsibility`, `Owner`, or `Checked by` columns:
   - `Intent`: one sentence (`Install Syspilot from the start prompt's source repository into this workspace and hand off profile installation to a root Admin Actor.`).
   - `Goals` (`Goal | Oracle | Status`) — 5 ordered Goals:
     1. `Git Workspace` — `git` installed/available; workspace is a Git repo (auto `git init` if empty, User confirmation if unversioned files already exist); no `.syspilot/project.toml` baseline; only `.syspilot/bootstrap.md` uncommitted.
     2. `Setup Branch` — source repo + latest/supplied SemVer tag resolved to one full Core commit SHA; branch `setup/syspilot-<tag>` starts from `HEAD` if it resolves to a commit, otherwise the unborn Setup branch receives the Bootstrap record as its first commit (branch topology `main`/`development` stays in Stage 2).
     3. `Jarvis` — `enthali.jarvis-core >= 0.42.0` is ready in the hosting VS Code profile and the initiating session can call the Actor creation and model listing tools; Flow is available or its failure is reported without blocking.
     4. `Flight Profile` — present `profiles/*/profile.md` Cards from the pinned source (or validate an external profile); User selects one profile (`tool-dev` default) — the only planned User choice on the normal path.
     5. `Admin & Handoff` — commit the record with Handover and Facts on the Setup branch; create root Admin with its initial message or give the User the continuation prompt for an approved existing Admin. Report the outcome and stop at handoff.
   - `Handover log`: single entry (`Initiator -> Admin`) committed before Admin creation; Git history identifies the transfer commit.
   - `Facts For Admin`: compact key-value table (`Source repo`, `Core tag & full SHA`, `Setup branch`, `Flight Profile`, `Profile source`, `Next Contract` from `profile.toml` `entry`, `Existing actors before`). Observed Admin creation evidence belongs in the initiating session, not the pre-creation transfer record.
4. **Oracles only:** Per User review, each Oracle states how to tell that its Goal is met and, when needed, what leaves it blocked. Remove the Rules section rather than moving its positive procedures or negative guardrail lists into the Oracles. Tool picker labels, activation steps and inbox internals are implementation choices, not acceptance criteria.

**ADR-2 (Phase 2 — Single-Part Standard Stage 2 Contracts & Clean Pre-Setup Tree, settled with User 2026-12-16):**

1. **Single-part standard Contract format for Stage 2:** Both `profiles/tool-dev/setup-admin.md` and `profiles/generic/setup-admin.md` adopt the standard Contract structure from `docs/Syspilot Contracts/contract-documents.md` — standard header (`**Status:** active | blocked | closed`, `**Contract owner:** Admin`, `**Current responsibility:** Admin`, `**Current blocker:** none`, `**Flight profile:** tool-dev / generic`), inline `## Definitions`, `## Handover log`, `## Intent`, `## Goals`, and `## Records` — in **one file per profile** so Bootstrap continues to copy the selected entry unchanged to `.syspilot/setup-admin-contract.md`.
2. **`## Goals` is the sole verification table:** Replace numbered Phase 1–7 runbook prose, legacy `preparing | blocked | verified | handed off` Contract statuses, and separate mandatory gate/delivery tables with seven short, positively stated observable Goals (`Goal | Owner | Oracle | Checked by | Status`):
   - `Continuation` (`Admin`, `—`) — Bootstrap handover and Setup Decision Records verified; acknowledgement committed before target writes.
   - `Setup Plan` (`Admin`, `User`) — preflight (`git check-ignore`, branches/remotes, clean tree, profile tools) and `--dry-run` on the execution path, dispositions and authorization scope are recorded in a committed, reviewable plan. The User's `checked @ <plan-sha>` is the single normal-path confirmation of project name, branches, Contracts defaulting to all 5 in `tool-dev` / all 6 in `generic`, coding guidelines, `tool-dev` Python 3.13+/`uv`/Sphinx-Needs 4.1.0+, collisions/integrations, and up-front commit/merge/Crew1/handoff authorization.
   - `Project Installation` (`Admin`, `—`) — declared profile assets, substituted Contracts (`model-considerations.md` static), generated registries, coding guidelines, Actor-scoped skills under `<jarvis-actors-folder>/skills/` (none in `.github/skills/`), instruction, `.syspilot/stats/` + `.gitignore`, `.syspilot/LICENSE`/conditional `NOTICE`, `.syspilot/project.toml` (`flight_profile`), plus ontology & neutral docs scaffold for `tool-dev` only.
   - `Actors, Crew & Resources` (`Admin`, `—`) — 3 root + 6 `Role@Crew1` Actors with exact rendered single-line seeds (`../skills` root, `../../skills` crew), preserved pre-existing memory (pre-existing Admin self-checked; other gaps onboarded only with User consent), `.github/agents/` ignored unless tracked, enclosing worktree ignore state verified, and `Crew1`, `{integration branch}`, `{release branch}`, `release-slot` resources declared.
   - `Verification & Baseline` (`Admin`, `—`) — clean tree admits only Setup records, Bootstrap Jarvis side effects, declared outputs, and approved integrations; `.syspilot/project.toml` (`baseline_status = "verified"`) agrees with this Contract; for `tool-dev` only, fresh-process strict Sphinx-Needs build passes with 0 warnings recorded in `## Records`.
   - `Integration & Crew1 Sync` (`Admin`, `—`) — outputs and both Setup records committed and merged into `{integration branch}` (distinct `{release branch}` untouched), `.syspilot/LICENSE`/conditional `NOTICE` verified in integrated tree, `Crew1` synced to integrated detached commit (and passes strict Sphinx-Needs build with 0 warnings for `tool-dev` only).
   - `Handoff Readiness` (`Admin`, `Project Manager`) — the integrated state, Crew1 synchronization and handoff summary are recorded in a prior evidence commit. Admin marks `done @ <evidence-sha>` and transfers `Current responsibility` to `Project Manager` atomically on `{integration branch}`. Notification follows separately: send `Installation complete, welcome to this project` (with ontology fit-review request for `tool-dev`, none for `generic`; manual route on send failure). Project Manager refreshes, verifies authority and readiness, commits `checked @ <sha>`, and closes the Contract.
3. **Pre-Setup clean-tree commit:** Per User decision, Bootstrap commits all uncommitted project changes (respecting `.gitignore`) in a separate pre-Setup commit before committing Setup records. This resolves the Phase 1/Phase 2 dirty-tree boundary cleanly so Stage 2 always starts on a clean working tree.
4. **Causal gates:** Architect confirmed that the baseline is sealed after
   Continuation, the User-checked Setup Plan, installation, Actors and
   verification evidence; integration follows the verified baseline, and
   handoff follows integration. An integration failure blocks handoff without
   reverting a verified baseline. The User's check is the single normal-path
   confirmation of the already committed, reviewable Setup Plan.
5. **Handoff evidence:** Architect confirmed that the readiness Oracle is
   proved by a pre-transfer commit containing the integrated state, Crew1 sync
   evidence and summary. The transfer cites that commit as `done @ <sha>`;
   notification follows the atomic authority transfer and does not claim
   completion before Project Manager's ACK.

### Design Decision Records (DDR)

- **Bootstrap Oracle condensation (Round 1 Finding #1 + clean-tree decision):**
  Developer condenses `profiles/bootstrap.md` Oracles (`Git Workspace`, `Admin Handoff`) to short, positively stated bullet-like clauses retaining only non-obvious constraints: `Git Workspace` states Git repo initialized on `main` (User confirms before initializing non-empty non-Git workspace or continuing with existing `.syspilot/project.toml`), all uncommitted project changes (respecting `.gitignore`) committed separately before Setup records; `Admin Handoff` states `.syspilot/bootstrap.md` committed on the Setup branch with one `Initiator -> Admin` handover and Setup Decision Records, new root Admin created via Jarvis with a listed Terra/Sonnet model requested and the prompt below as initial message, or User receives the prompt for approved existing Admin reuse.
- **Coding Guideline #3 test cleanup (Round 1 Finding #3):** Developer/Tester replace literal prose-clause pinning in `tests/test_contracts_and_actors.py` with structural/behavioral assertions on the Contract sections, Goal ownership/checker invariants, and profile package consistency.

**Phase 1 Oracle follow-up:** The User found the Bootstrap sentence about
having no separate verifier confusing; remove it and keep positive Goal
completion instructions. The Admin & Handoff Oracle must say a new Admin is
created with a listed Terra or Sonnet model and its initial message, or that
the User is given the continuation prompt for an approved existing Admin.
The current Oracle says the existing Admin receives the prompt and omits the
new Admin's model outcome. State these outcomes once without restoring model
selection procedures. Align the canonical Admin role card's delivery wording
to `initial message or a manual prompt`, as in both profiles.

**Phase 1 follow-up:** An unborn `HEAD` has no parent commit, so select the
Setup branch and make the Bootstrap transfer its first commit without a
synthetic baseline; stage only the Bootstrap record. Preserve branching from
the current commit for repositories with history. Remove the self-SHA field
and creation-result placeholders: Git history proves the transfer and the
initiating session reports the observed Admin path/model after creation.
Developer aligns Bootstrap and the canonical Admin card; Technical Writer
then aligns branch descriptions in the Setup guides before Admin, Tester
and Quality. The Phase 2 specification remains deferred.

**Phase 1 direct User review (2026-12-16):** The User agreed to the six-Goal
draft in [Bootstrap](../../profiles/bootstrap.md) and authorized handoff to
Architect. The draft is not yet a specification update. Resolve these deltas
before downstream verification:

- **Git Workspace and Setup Branch (`SYSP_REQ_SETUP_SOURCE`, `SYSP_REQ_SETUP_BRANCHES`):**
  Git is available or installed, a new repo starts on `main`, staged changes
  are committed, and the User decides whether to continue if
  `.syspilot/project.toml` exists. Tag resolution moves before the Goals; the
  branch Oracle checks only the active `setup/syspilot-<tag>` branch. Clarify
  authorization for existing staged changes, safety when continuing with an
  existing baseline, and the no-commit path from unborn `main` without an
  unrelated initial commit. The approved requirements currently block an
  existing baseline and require Bootstrap to be the only uncommitted path.
- **Jarvis (`SYSP_REQ_SETUP_JARVIS`):** The draft requires both Core and Flow
  in the hosting VS Code profile and verifies Actor creation and model listing
  in-session. This makes Flow mandatory and omits the current Core minimum
  `0.42.0`; resolve both differences explicitly.
- **Profile and Admin Setup Contract (`SYSP_REQ_FLIGHT_PROFILE_PACKAGE`,
  `SYSP_REQ_SETUP_CONTINUATION`, `SYSP_REQ_ADMIN`):** The selection Oracle
  states only that the User selects one profile from the pinned Core source
  or a supplied external source. The draft does not state the current
  `tool-dev` default or profile qualification criteria. Bootstrap now commits
  the selected manifest `entry` as `.syspilot/setup-admin-contract.md` before
  delivery, rather than Admin materializing it. Align the continuation
  boundary and preserve Admin's acknowledgement before Stage 2 execution.
- **Admin Handoff (`SYSP_REQ_SETUP_ADMIN_TRANSFER`,
  `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_REQ_SETUP_CONTINUATION_LANGUAGE`):**
  Rename `Facts For Admin` to `Setup Decision Records` and define the initial
  prompt in Bootstrap. The draft uses the initial message in the new Admin
  chat as delivery evidence and keeps the manual prompt for approved reuse.
  Resolve evidence availability and prompt localization without depending
  on private message-store access or waiting for the Stage 2 acknowledgement.

The depth-one `SYSP_REQ_SETUP_SOURCE` impact query found the parent Setup
requirement, Setup user story, Bootstrap requirement, four verifications,
and six guide inclusions. The existing Impact section lists their roles;
reassess their dispositions against the revised design. Specification,
guides, Admin role cards, and existing tests were left unchanged in this
draft pass.

**Phase 1 reconciliation (2026-12-16):** This decision supersedes the earlier
five-Goal design where they differ. The exact supplied or resolved tag is
pinned before selecting a profile. The User confirmed that a detected
`.syspilot/project.toml` calls for a continue/stop decision and that existing
staged project changes are committed without a separate confirmation; this
preserves the Git index boundary and gives later Setup changes their own
commits. A new repository starts on `main`; with no commit to branch from,
the Setup branch receives the first Setup commit without a synthetic baseline.
Stage 2 preserves its collision checks.

- Core `>= 0.42.0` and Flow availability are the Jarvis outcome. The Oracle
  states readiness; it prescribes no exception-handling procedure.
- The User chooses a qualifying profile from the pinned source or a supplied
  external source. The draft specifies no default. Bootstrap commits the
  selected entry as `.syspilot/setup-admin-contract.md` before handoff; the
  two Setup records may share a commit. Admin verifies the records and
  commits the Stage 2 acknowledgement before execution.
- Setup Decision Records and the committed Handover are the evidence. The
  continuation names the target and handover commit and is supplied as the
  initial message on creation or to the User for an approved existing Admin.
  Bootstrap reports creation and the supplied message without inspecting a
  separate Admin chat log; Stage 2 acknowledgement proves receipt. Preserve
  the User-language convention without duplicating instructions.

The same depth-one Impact query was rerun for the DDR roots plus
`SYSP_REQ_SETUP_JARVIS` and `SYSP_REQ_ADMIN`. The existing Impact dispositions
remain in effect except as clarified here: `SYSP_REQ_SETUP_SOURCE` and its
four VCs reflect the revised Git and baseline behavior; `SYSP_REQ_SETUP` and
`SYSP_VC_SETUP_1` reflect six outcomes and committed Stage 2 input;
`SYSP_REQ_SETUP_JARVIS` and `SYSP_VC_SETUP_JARVIS_6` require Flow readiness,
with VCs 1, 2, 3 and 5 retaining host/Core checks.
`SYSP_REQ_SETUP_CONTINUATION`, `SYSP_REQ_SETUP_ADMIN_TRANSFER`,
`SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_REQ_SETUP_CONTINUATION_REQUEST` and
their VCs use the committed records and supplied continuation.
`SYSP_REQ_ADMIN` and `SYSP_VC_ADMIN_3` align to record verification;
`SYSP_REQ_SETUP_CONTINUATION_LANGUAGE`, `SYSP_REQ_SETUP_CONTINUATION_RECEIPT`,
`SYSP_REQ_SETUP_CONTINUATION_FAILURE` and their VCs preserve language, receipt
and blocker boundaries. `SYSP_REQ_SETUP_BOOTSTRAP` and its VCs retain the
entry and version identity. `SYSP_REQ_SETUP_BRANCHES` and both VCs remain
Stage 2 topology; the Flight Profile package requirement and all three VCs
still define the qualifying interface. Story, actor-model and other Admin
checks remain unchanged. Technical Writer reconciles Setup claims in README,
Getting Started, Operations, Branching, Methodology, Portal and Upgrade and
checks the other previously listed guide inclusions for stale claims.

Developer aligns the Bootstrap draft, canonical Admin role card and focused
test to this decision. Technical Writer aligns the profile Admin cards and
the Stage 2 runbooks' continuation interface, then routes to Admin, Tester
and Quality. The Stage 2 redesign remains deferred.

**Phase 1 handoff evidence clarification:** Architect confirmed that the
transfer commit records the first five Goal outcomes and leaves Admin Handoff
open: creation and message delivery cannot be observed before that commit.
The Initiator reports the observed outcome separately and does not change the
transferred record afterward. `SYSP_REQ_SETUP` was aligned to the existing
delivery requirement on Architect's consultation response.

**Phase 1 Setup Branch decision:** Architect confirmed with the User that
the Oracle checks only the current branch name. `SYSP_REQ_SETUP_SOURCE`
and `SYSP_VC_SETUP_SOURCE_3` now require `setup/syspilot-<tag>` before
Setup-record commits, not a new branch, a particular ancestor, a separate
unborn-branch workflow, or a collision-specific blocker. Inability to select
the required branch prevents continuation. Staged project content is committed
separately before Setup records, including when the Setup branch is already
current. This supersedes earlier ancestry and unborn-branch decisions above.
Technical Writer must remove incompatible guide claims while preserving the
staging and Setup-record boundaries.

### Infrastructure & Tooling

| Surface | Phase 1 assessment | Evidence and limits |
|---|---|---|
| Bootstrap source and profile packages | `profiles/bootstrap.md` is tracked; no live references to retired Bootstrap paths were found outside historical Change/Release records. Both profile manifests resolve their entry, card, and all 5/6 listed Contracts; CI, manifest and ignore rules are unchanged. | Tracked-source sweep and manifest reads at `2fd2a56`; this does not execute Bootstrap or prove a published tag contains the new file. |
| Git workspace and committed Setup records | A temporary Git walkthrough preserved unstaged project content while committing only the staged version, and an unborn `main` selected the Setup branch and committed both records as its first commit. A `.syspilot/` ignore rule, as in this repository, causes ordinary staging of both records to fail. | Architect confirms ignored records are an actionable blocker, not permission to force-add or alter ignore rules. Stage 2's dirty-tree disposition remains an open Phase 2 decision. |
| Jarvis Core and Flow | Installed local 0.42.0 package manifests show Core has no Flow dependency or extension pack; Flow is a separate extension that depends on Core. Core declares Actor creation with `initialMessage` and model-listing tools. Bootstrap requires both extensions available; Core installation alone does not provide Flow. | Core and Flow packages exist locally and `jarvis_listActors` responds in this session; this does not prove the actual host profile has both enabled or that creation/model-listing are callable. Jarvis Admin confirms the tools require the VS Code LM surface and picker availability; model execution can fall back. PM and Architect confirm that the selected/requested model and supplied/queued initial message are the Phase 1 evidence boundary, not proof of inference or receipt; Stage 2's committed acknowledgement proves receipt. Architect will align the stronger `SYSP_VC_SETUP_CONTINUATION_14` title in Phase 2. |
| Setup prerequisites in README and Getting Started | Guides now state that both Core and the separate Flow extension are required in the hosting profile; Kanban remains optional. | PM confirmed both must be available without prescribing who installs Flow or adding a User decision. Architect and Admin reviewed the correction. |
| Pre-Setup Git boundary (Phase 2) | The User's separate pre-Setup commit supersedes the deferred dirty-tree decision above. A temporary Git walkthrough committed staged, unstaged and untracked project changes separately from the Bootstrap record, preserved an ignored file, and then committed both Setup records on the Setup branch. A separate unborn repository accepted both records as its first commit. | Ordinary staging of an ignored Setup record failed in a third temporary repository; ignored required records remain an actionable blocker, not permission to force-add. These probes demonstrate Git mechanisms, not execution of Bootstrap. |
| Stage 2 profile and tooling boundary | Both profile manifests still resolve their entries and declared Contract inventories. Profile structure tests pass; the Release workflow, profile manifests, scripts and profile skills are unchanged by this Change. Contract statistics explicitly cover Change and Release Contracts, not the new Setup record. | Direct manifest and tooling inspection and `40/40` focused tests at `84769a1`; no live installation, publication or CI run was performed. |
| Jarvis Actor session behavior (Phase 2) | Both Stage 2 templates require Actor creation without opening sessions, while `SYSP_REQ_SETUP_ACTORS` also covers Bootstrap, prohibits opening Actor sessions and says not to edit settings. The installed Core 0.42.0 manifest defaults `jarvis.actors.openSessionOnCreate` to true and exposes no per-call suppression. | Jarvis Admin's 0.42.0 source/test consultation confirms the setting is read live and an `initialMessage` can trigger a background session even with automatic opening disabled. Bootstrap intentionally supplies Admin's continuation; routine Stage 2 creation supplies no initial message. Evidence recorded at `1bcea94`. |
| Actor session decision and follow-up | The User confirmed via Architect: honor the effective Jarvis setting; Setup does not explicitly open Actor chats or edit settings, but Jarvis may open a chat as a host side effect. Bootstrap supplies the new Admin's `initialMessage`, whose automatic delivery may start its session; Stage 2 supplies none on creation. | Specification aligned at `a0984aa`; both Stage 2 templates aligned at `9ef55f3`. Tester and Quality verify the boundary. |

### Verification

- **Quality@Crew1 (Round 4 final disposition on `7f077cb`):**
  - Reviewed `d861001` (`profiles/tool-dev/setup-admin.md`,
    `profiles/generic/setup-admin.md`): both templates replace the duplicated
    Bootstrap field inventory in `Source` with a reference to Bootstrap's Setup
    Decision Records and remove repeated `Status` Goal-ownership/checker prose
    while keeping Project Manager's context-refresh and transfer verification
    boundary in `Handoff`. Specifications, Goals, and Setup behavior are
    unchanged (Coding Guideline #3).
  - Verified directly on `7f077cb`: `.venv\Scripts\python.exe -m unittest
    tests.test_contracts_and_actors tests.test_flight_profiles -v` passed
    `41/41` (`3.751 s`) and `git diff --check development...7f077cb` is clean.
    The Round 3 full-suite (`72/72` at `757e189`), strict docs (`0` warnings),
    and MECE/Trace (`70/70`, `35/35`) gates remain intact without a full rerun
    as scoped. Recorded `proceed` with `No findings` and returned
    responsibility to `User` for `User Validation`.

- **Quality@Crew1 (Round 3 final disposition on `f2e32b9`):**
  - Reviewed `test_setup_admin_installation_and_baseline_match_profile_sources`
    in `tests/test_flight_profiles.py` (`757e189`): verifies `<jarvis-actors-folder>/skills/`
    and `.github/skills/` placement boundaries, `.syspilot/project.toml`
    `flight_profile` and `baseline_status` tokens, and `manifest["contracts"]`-derived
    `{integration branch}` / `{release branch}` wiring in `generic/setup-admin.md`
    without literal prose-pinning (Coding Guidelines #1 and #3).
  - Accepted Tester@Crew1's full-suite (`72/72`, `15.908 s` / `16.532 s` wall),
    focused (`48/48`), strict docs (`0` warnings), and four negative mutation
    results on final executable commit `757e189` (`f2e32b9` touched only this
    Contract; `git diff --check development...f2e32b9` clean).
  - **Limits:** live Bootstrap execution, live Jarvis Actor creation/model
    inference, and live Stage 2 installation were not executed in this Change;
    all structural, specification-graph (MECE/Trace), documentation-build, and
    temporary-Git-walkthrough gates pass. Recorded `proceed` with `No findings`
    and transferred responsibility to `User` for `User Validation`.

- **Tester@Crew1 (Round 2 acceptance on `76ca15f`):**
  - Restored structural Setup coverage in `test_flight_profiles.py`: Generic
    branch substitution is derived from manifest-listed Contract sources and
    maps `{integration branch}` to `change.md`, `release.md` and `migration.md`,
    while `{release branch}` maps only to `release.md`; both profiles require
    Actor-scoped profile skills and forbid their installation in
    `.github/skills/`; their Baseline definitions name
    `.syspilot/project.toml`, the exact `flight_profile` value and
    `baseline_status`.
  - Four isolated in-memory mutations were each rejected exactly once:
    `migration.md` was omitted from the Generic integration substitution,
    `.github/skills/` became a positive profile-skill destination, the
    Actor-scoped skill destination changed, and Generic's `flight_profile`
    became `tool-dev`.
  - `uv run python -m unittest tests.test_contracts_and_actors
    tests.test_flight_profiles tests.test_ontology_and_needs_graph -v`:
    `48/48` passed; `uv run python docs/docs-build.py clean`: 0 warnings.
  - `uv run python -m unittest discover -s tests`: `72/72` passed in
    15.908 s (16.532 s process wall); `git diff --check`: clean.
- **Quality@Crew1 (Round 2 review at `12b8fd8`):**
  - **MECE:** ran `.github/skills/syspilot.mece/scripts/analyze_mece.py` in both
    `same-document` and `all-type` scopes across all 35 Phase 2 impacted Need
    IDs (`SYSP_REQ_SETUP`, `SYSP_VC_SETUP_1`, `SYSP_REQ_SETUP_SOURCE`,
    `SYSP_VC_SETUP_SOURCE_2`, `SYSP_VC_SETUP_SOURCE_4`,
    `SYSP_REQ_SETUP_INSTALLATION`, `SYSP_VC_SETUP_INSTALLATION_7`,
    `SYSP_REQ_SETUP_ONTOLOGY`, `SYSP_REQ_SETUP_ADMIN_TRANSFER`,
    `SYSP_VC_SETUP_CONTINUATION_7`, `SYSP_REQ_SETUP_ADMIN_DELIVERY`,
    `SYSP_VC_SETUP_CONTINUATION_14`, `SYSP_REQ_SETUP_ACTORS`,
    `SYSP_VC_SETUP_ACTORS_8`, `SYSP_VC_SETUP_ACTORS_11`,
    `SYSP_VC_SETUP_ACTORS_12`, `SYSP_REQ_SETUP_GATES`,
    `SYSP_VC_SETUP_GATES_1`..`4`, `SYSP_REQ_SETUP_NAMING`,
    `SYSP_VC_SETUP_NAMING_3`, `SYSP_REQ_SETUP_HANDOFF`,
    `SYSP_REQ_PROFILE_GENERIC_SETUP`, `SYSP_VC_PROFILE_GENERIC_SETUP_1`,
    `SYSP_AC_SETUP_1`, `SYSP_AC_SETUP_2`, `SYSP_AC_SETUP_4`,
    `SYSP_DOC_README`, `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`,
    `SYSP_DOC_BRANCHING`, `SYSP_DOC_PROFILE_TOOL_DEV`,
    `SYSP_DOC_PROFILE_GENERIC`; 70 runs total). Zero structural findings and
    zero empty peer sets; semantic review confirmed all three Round 1 findings
    are resolved (`profiles/bootstrap.md` KISS Goals, `us_setup.rst` /
    `req_setup.rst` alignment, and prose-pinning removal in
    `tests/test_contracts_and_actors.py`).
  - **Trace:** ran `.github/skills/syspilot.trace/scripts/analyze_trace.py`
    with `--direction both --depth 2` across all 35 Phase 2 Need IDs (35 runs).
    Zero unresolved targets and zero empty neighborhoods (7..334 edges per ID).
    Semantic review of specification, `profiles/bootstrap.md`,
    `profiles/tool-dev/setup-admin.md`, `profiles/generic/setup-admin.md`,
    guides, and tests identified the Round 2 test-coverage regression recorded
    below.
  - **Test/build basis:** accepted Tester@Crew1's full-suite (`71/71`,
    `14.043 s`), focused (`47/47`), strict docs (`0` warnings), and three
    negative mutation results recorded on `701cc0a` (`12b8fd8` touched only
    this Contract; `git diff --check development...12b8fd8` clean). Live Setup
    and Actor creation remain outside automated coverage as recorded.

- **Tester@Crew1 (Phase 2 acceptance on `082abb7`):**
  - Extended the durable Setup structure control to require one Record heading
    per seven-Goal Stage 2 Contract, the User-checked committed plan,
    pre-transfer evidence and Project Manager ACK state, the `jarvis_createActor`
    no-`initialMessage`/no-explicit-chat boundary, and the unchanged
    `jarvis.actors.openSessionOnCreate` behavior across both profiles.
  - Isolated in-memory mutations were rejected with exactly one failure each:
    Stage 2 creation requested an `initialMessage`, the Generic Contract
    omitted `### Setup Plan`, and Bootstrap allowed project changes to remain
    until Setup records. A temporary Git repository confirmed staged, unstaged,
    untracked and ignored project behavior: the pre-Setup project snapshot was
    committed separately, the ignored file remained, and the later Setup commit
    contained only `.syspilot/bootstrap.md` and
    `.syspilot/setup-admin-contract.md`.
  - Live-source review found no retired numbered-stage, legacy gate/delivery,
    or optional/non-blocking Flow wording in the integrated Setup surfaces.
    The guides retain the separate live-Actor-session evidence limit.
  - `uv run python -m unittest tests.test_contracts_and_actors
    tests.test_flight_profiles tests.test_ontology_and_needs_graph -v`:
    `47/47` passed; `uv run python docs/docs-build.py clean`: 0 warnings.
  - `uv run python -m unittest discover -s tests`: `71/71` passed in
    14.043 s (14.250 s process wall); `git diff --check`: clean.
  - Limits: no live Bootstrap, Jarvis Actor creation/model inference, host
    setting change, Stage 2 installation, CI run or publication was performed.
- **Developer@Crew1 (Actor-session boundary at `9ef55f3`):** Both Stage 2
  templates distinguish explicit chat opening from Jarvis host behavior,
  preserve the effective setting and omit creation-time `initialMessage`.
  `.venv\Scripts\python.exe -m unittest tests.test_contracts_and_actors tests.test_flight_profiles`:
  `40/40` passed; `git diff --check`: clean. No prose-wording tests were added
  under Coding Guideline #3. No live Actor creation was performed.
- **Admin@Crew1 (Phase 2 infrastructure at `84769a1`):**
  - `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`:
    `40/40` passed; `git diff --check`: clean.
  - Isolated Git probes, installed Jarvis manifest inspection and the Jarvis
    Admin source/test consultation are described above. No live Setup or
    Actor creation was performed.
- **Architect@Crew1 (Stage 2 terminology at `ad83521`):** Strict docs build
  passed with zero warnings, Needs graph checks passed 7/7, and retired
  numbered phases and gate names were absent from the amended Needs.

- **Technical Writer@Crew1 (Phase 2 documentation at `ecff135`):**
  - Aligned the pre-Setup project commit, committed User-checked plan,
    seven-Goal baseline, integration and atomic Project Manager handoff in
    the guides. Both Flight Profile Cards now name Core and Flow; their
    documentation Needs and README include the Jarvis requirement.
  - Architect and Admin reviewed the diff; Architect's handoff and
    blocker-wording corrections were applied. Product Model, Upgrade and
    Customization need no further Stage 2 edits.
  - `uv run python docs/docs-build.py clean`: passed with 0 warnings;
    `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`:
    `40/40` passed; `git diff --check`: clean. Rendered Getting Started,
    Operations and Branching contain no Needs markup.
  - **Architecture reopened:** approved `req_setup.rst` Needs and VCs
    still refer to retired numbered phases and gate tables (for example
    lines 409-413 and 784-794), contradicting the seven-Goal Contracts.
    Architect confirmed the mismatch and will reconcile the Needs before
    downstream review; recheck the guides if that reconciliation changes
    their described outcomes.
- **Architect@Crew1 (Phase 2 specification follow-up at `e316e67`):**
  Both profile Contracts match the revised baseline, integration and handoff
  gates. Plan approval checks the committed plan; handoff readiness cites
  prior evidence and the transfer commit establishes authority. Strict docs
  built with zero warnings, 47 focused tests including Needs graph checks
  passed, and `git diff --check 6c6b501..20606cd` passed.

- **Developer@Crew1 (Phase 2 implementation at `e316e67`):**
  - Condensed Bootstrap and made the pre-Setup clean-tree commit explicit;
    replaced both profile runbooks with single-part seven-Goal Contracts and
    inline profile boundaries. Updated structural tests without pinning
    explanatory prose.
  - On Architect consultation, aligned `SYSP_REQ_SETUP_GATES`,
    `SYSP_VC_SETUP_GATES_1`, `SYSP_VC_SETUP_GATES_3`, and the generic profile
    specification with the causal baseline, plan-check and readiness evidence.
    Architecture's existing `done @ 31781c8` predates these revisions and is
    left for its Owner to update after verification.
  - `.venv\Scripts\python.exe docs\docs-build.py clean`: strict build passed.
  - `.venv\Scripts\python.exe -m unittest tests.test_contracts_and_actors tests.test_flight_profiles tests.test_ontology_and_needs_graph`:
    `47/47` passed; `git diff --check`: clean. Pylance's syntax service was
    unavailable; the test runner parsed both modified test modules.
  - No live Bootstrap or Admin Setup was run. Tester and Quality must verify
    the revised executable workflows and acceptance boundaries.
- **Architect@Crew1 (Phase 1 specification alignment & Phase 2 specification at `31781c8`):**
  Strict docs build passed with zero warnings, Needs graph checks passed 7/7,
  and `git diff --check` passed. Phase 1 Round 1 specification findings
  (`1128e87`) and Phase 2 single-part Stage 2 Contract + clean pre-Setup tree
  specification (`31781c8`) are complete and committed.

- **Quality@Crew1 (Phase 1 review at `a890809`):**
  - **MECE:** ran `.github/skills/syspilot.mece/scripts/analyze_mece.py` in both
    `same-document` and `all-type` scopes across all 43 Phase 1 impacted Need
    IDs (`SYSP_REQ_SETUP`, `SYSP_VC_SETUP_1`, `SYSP_REQ_SETUP_SOURCE` + VCs
    1..4, `SYSP_REQ_SETUP_BOOTSTRAP` + VCs 1..2, `SYSP_REQ_SETUP_JARVIS` +
    VCs 1..3/5..6, `SYSP_REQ_SETUP_CONTINUATION`, `SYSP_VC_SETUP_CONTINUATION_1`,
    `SYSP_REQ_SETUP_ADMIN_TRANSFER` + VCs 2/6/7, `SYSP_REQ_SETUP_ADMIN_DELIVERY`
    + VCs 8/9/14, `SYSP_REQ_SETUP_CONTINUATION_REQUEST` + VC 4,
    `SYSP_REQ_SETUP_CONTINUATION_LANGUAGE` + VC 11,
    `SYSP_REQ_SETUP_CONTINUATION_RECEIPT` + VC 5,
    `SYSP_REQ_SETUP_CONTINUATION_FAILURE` + VC 13, `SYSP_REQ_SETUP_INSTALLATION`,
    `SYSP_REQ_SETUP_GATES`, `SYSP_REQ_ADMIN`, `SYSP_VC_ADMIN_3`,
    `SYSP_VC_FLIGHT_PROFILE_PACKAGE_2`, `SYSP_REQ_ACTOR_SKILLS_PLACEMENT`,
    `SYSP_REQ_PROFILE_GENERIC_SETUP`, `SYSP_DOC_GETTING_STARTED`,
    `SYSP_DOC_OPERATIONS`; 86 runs total). Zero structural findings;
    `SYSP_REQ_ADMIN` returned `no-comparable-peers-discovered` under
    `same-document` because it is the sole `req` in `req_admin.rst` (covered
    under `all-type`). Semantic review limits: `SYSP_AC_SETUP_2` and
    `SYSP_AC_SETUP_1` in `us_setup.rst` contradict Phase 1 requirements (Round 1
    Major finding below).
  - **Trace:** ran `.github/skills/syspilot.trace/scripts/analyze_trace.py`
    with `--direction both --depth 2` across all 43 impacted Need IDs (43 runs).
    Zero unresolved targets and zero empty neighborhoods (4..331 edges per ID).
    Semantic review of neighbors identified the `SYSP_AC_SETUP_2` /
    `SYSP_AC_SETUP_1`, `SYSP_VC_SETUP_CONTINUATION_14`, and
    `SYSP_REQ_SETUP_ACTORS` / `SYSP_VC_SETUP_ACTORS_11` mismatches recorded in
    Round 1.
  - **Test/build basis:** accepted Tester@Crew1's full-suite (`72/72`,
    `14.441 s`), focused (`41/41`), graph (`7/7`), strict docs (`0` warnings),
    and `git diff --check` evidence recorded on the final executable commit
    `c8f8c0e` (`a890809` touched only this Contract). Live Bootstrap / Jarvis
    execution remains outside automated coverage as recorded.

- **Tester@Crew1 (Phase 1 acceptance at `4b54f45`):**
  - Added the durable `setup_bootstrap_entry_surfaces_and_profile_handoff_stay_aligned`
    control: README and Getting Started expose the identical prompt; Bootstrap
    requires Core and Flow; both profile `entry` files, committed Setup record
    target, and canonical/profile Admin acknowledgement boundaries agree; no
    live documentation/profile source retains either retired Bootstrap path.
  - A one-line in-memory Getting Started prompt drift was rejected with exactly
    one test failure. Temporary Git walkthroughs confirmed that a staged
    project snapshot is committed separately while an unstaged same-file edit
    remains on disk, and that an existing empty `main` can receive the two
    Setup records as the sole root commit on `setup/syspilot-<tag>`.
  - `uv run python -m unittest tests.test_contracts_and_actors
    tests.test_flight_profiles -v`: `41/41` passed;
    `uv run python -m unittest tests.test_ontology_and_needs_graph -v`: `7/7`
    passed; `uv run python docs/docs-build.py clean`: 0 warnings.
  - `uv run python -m unittest discover -s tests`: `72/72` passed in
    14.441 s (14.666 s process wall); `git diff --check`: clean.
  - Limits: no live Bootstrap, Jarvis Actor creation/model inference, or
    Stage 2 execution was run. The recorded `SYSP_AC_SETUP_2` contradiction,
    `SYSP_VC_SETUP_CONTINUATION_14` title alignment, Phase 2 Admin Setup
    rework, and dirty-tree decision remain deferred as specified.
- **Technical Writer@Crew1 (Phase 1 infrastructure follow-up):**
  - Aligned Core and Flow prerequisites and clarified new Admin creation,
    requested model and supplied-message evidence in the guides. Architect
    and Admin reviewed; Admin requested explicit creation wording, applied.
  - `uv run python docs/docs-build.py clean`: passed with 0 warnings;
    `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`:
    `40/40` passed; `git diff --check`: clean.
  - The `SYSP_AC_SETUP_2` contradiction remains open for Architect; User
    Documentation and Example Sync remain open for Phase 2.
- **Admin@Crew1 (Phase 1 infrastructure at `2fd2a56`):**
  - `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`:
    `40/40` passed; `git diff --check`: clean.
  - Temporary Git walkthrough and local profile/extension-manifest checks are
    described above; no live Bootstrap, Actor creation, or publication was run.
- **Technical Writer@Crew1 (six-Goal Phase 1 reconciliation):**
  - Aligned the guides, profile Admin cards and Stage 2 continuation with
    Setup Decision Records and the already-committed Admin Setup record.
    Removed the former default profile, non-blocking Flow and branch-creation
    claims; README and Getting Started prompts match.
  - Architect reviewed the amended diff without findings.
  - `uv run python docs/docs-build.py clean`: passed with 0 warnings;
    `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`:
    `40/40` passed; `git diff --check`: clean.
  - User Documentation and Example Sync remain open for Phase 2.
- **Developer@Crew1 (Phase 1 branch decision):**
  - Aligned the Setup source requirement and verification, the baseline
    verification, and the Git Workspace staging wording to the confirmed
    name-only branch Oracle; no directly coupled test asserted the superseded
    branch procedure.
  - `.venv\Scripts\python.exe docs\docs-build.py clean`: passed with zero
    schema or Needs warnings.
  - `.venv\Scripts\python.exe -m unittest tests.test_contracts_and_actors tests.test_ontology_and_needs_graph -v`:
    `20/20` passed; `git diff --check`: clean.
- **Developer@Crew1 (Phase 1 six-Goal alignment):**
  - Aligned `profiles/bootstrap.md`, `docs/Syspilot Actors/Admin.md`, the
    focused structure test, and the handoff-evidence sentence in
    `docs/syspilot/requirements/req_setup.rst` after Architect consultation.
  - `.venv\Scripts\python.exe docs\docs-build.py clean`: passed with zero
    schema or Needs warnings.
  - `.venv\Scripts\python.exe -m unittest tests.test_contracts_and_actors tests.test_ontology_and_needs_graph -v`:
    `20/20` passed; `git diff --check`: clean.
  - No live Bootstrap or Jarvis execution was performed; the Phase 2
    implementation remains open.
- **Architect@Crew1 (Phase 1 six-Goal reconciliation):**
  - Strict documentation build, all `7/7` ontology/Needs graph tests, and
    `git diff --check` passed. Template shape and runtime behavior remain
    for downstream verification.
- **Technical Writer@Crew1 (Phase 1 Oracle-only guide follow-up):**
  - Updated README, Getting Started, Operations, and both profile Admin cards
    for new-Admin initial messages and manual continuation for approved
    existing Admins; removed retired inbox and settings procedures. Architect
    reviewed the diff without blocking findings; README and Getting Started
    prompts match.
  - `uv run python docs/docs-build.py clean`: passed with 0 warnings;
    `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`:
    `40/40` passed; `git diff --check`: clean.
  - The documentation and profile Goals remain open for Phase 2.
- **Architect@Crew1 (Phase 1 Oracle simplification):**
  - Strict documentation build passed with zero warnings; ontology/Needs
    graph checks passed `7/7`; `git diff --check` was clean. Template and
    runtime verification remain with Developer and Tester.
- **Architect@Crew1 (Phase 1 specification follow-up):**
  - Strict documentation build passed; ontology/Needs graph checks passed
    `7/7`; `git diff --check` was clean.
  - An isolated Git repository verified the unborn Setup branch, transfer-only
    root commit, commit identification from history, branching from an existing
    `HEAD`, and refusal to overwrite a colliding branch. This verifies the Git
    mechanism, not the Bootstrap walkthrough or Jarvis runtime.
- **Technical Writer@Crew1 (Phase 1 documentation and profile interfaces):**
  - Updated README, Getting Started, Operations, Branching, Methodology,
    Product Model, Upgrade, and portal Bootstrap paths and normal-flow
    descriptions; README and Getting Started prompts match exactly.
  - Updated both profile Admin role cards and Stage 2 runbooks for the committed
    Handover/Facts interface, preserving Stage 2's own record and flow.
    Architect reviewed the amended diff without outstanding findings.
  - `uv run python docs/docs-build.py clean`: passed with 0 warnings.
  - `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`:
    `40/40` passed; `git diff --check`: clean.
  - These Goals remain open for the Phase 2 Admin Setup rework.
- **Technical Writer@Crew1 (Phase 1 branch follow-up):**
  - Updated Getting Started, Operations, and Branching for a committed `HEAD`
    versus an unborn Setup branch and its Bootstrap-only first commit.
    Architect reviewed; the requested `HEAD` wording was applied.
  - `uv run python docs/docs-build.py clean`: passed with 0 warnings;
    `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`:
    `40/40` passed; `git diff --check`: clean.
  - Architect flagged that the Bootstrap oracle covers any unborn `HEAD` but
    its Rules name a newly initialized repository. Admin and Tester should
    examine a pre-existing empty Git repository in the Phase 1 walkthrough.
- **Developer@Crew1 (Phase 1 implementation):**
  - `uv run python -m unittest tests.test_contracts_and_actors -v`: `13/13` passed.
  - `uv run python -m unittest tests.test_ontology_and_needs_graph -v`: `7/7` passed.
  - `git diff --check`: clean.
- **Developer@Crew1 (Phase 1 handoff repair):**
  - `uv run python -m unittest tests.test_contracts_and_actors -v`: `13/13` passed.
  - `uv run python -m unittest tests.test_ontology_and_needs_graph -v`: `7/7` passed.
  - `git diff --check`: clean.
- **Developer@Crew1 (Phase 1 Oracle simplification):**
  - `uv run python -m unittest tests.test_contracts_and_actors -v`: `13/13` passed.
  - `uv run python -m unittest tests.test_ontology_and_needs_graph -v`: `7/7` passed.
  - `git diff --check`: clean.
- **Developer@Crew1 (Phase 1 delivery wording review):**
  - `uv run python -m unittest tests.test_contracts_and_actors -v`: `13/13` passed.
  - `uv run python -m unittest tests.test_ontology_and_needs_graph -v`: `7/7` passed.
  - `git diff --check`: clean.
  - Current responsibility remains `Developer@Crew1` for direct User review of
    `profiles/bootstrap.md`, the canonical Admin card, and focused assertions.
- **Developer@Crew1 (Phase 1 direct User review):**
  - `.venv\Scripts\python.exe -m unittest tests.test_contracts_and_actors -v`:
    `12/13` passed. The Bootstrap shape test stops at the renamed
    `Facts For Admin` heading; its five-Goal assertions also reflect the prior
    format. Reconcile the spec before updating the assertions.
  - `git diff --check`: clean. No live Bootstrap or Jarvis run was performed.
- **Architect@Crew1 (Phase 1 spec @ `49e8d9c`):**
  - `uv run python docs/docs-build.py clean`: passed (`0` schema warnings, `0` sphinx-needs warnings).
  - `uv run python -m unittest discover -s tests -p test_ontology_and_needs_graph.py -v`: `6/7` passed; the sole failure (`test_realized_by_targets_exist_or_are_profile_paths`) reports only the 11 Bootstrap Needs pointing to `profiles/bootstrap.md` before Developer creates that file.
  - `git diff --check`: clean.

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 3 | — | All Quality-checked Goals | — | No findings; proceed (`757e189`, verified at `f2e32b9`). | `757e189` |
| 4 | — | All Quality-checked Goals | — | No findings; proceed (`d861001`, verified at `7f077cb`). | `d861001` |
