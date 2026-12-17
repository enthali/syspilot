# Change Contract: modular-setup

**Status:** closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-11-29<br>
- **Operation Mode**: autonomous

- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-11-29 | 05:14 | Project Manager | Architect | The User released the autonomous Change. The approved intent defines the two Setup Contracts and the queued Admin continuation. |
| 2026-11-29 | 05:23 | Architect | Admin | Specified the two-Contract split (`setup.md` Bootstrap + `setup-admin.md` Admin Setup), optional Jarvis Flow, User-controlled autodelivery, Admin tool provisioning (`SYSP_REQ_SETUP_TOOLS`), and all impact dispositions; strict build passed with 0 warnings. Handing to Admin for formal Infrastructure Impact assessment. |
| 2026-11-29 | 05:24 | Admin | Architect | Assessed the infrastructure and recorded evidence limits. Queue diagnostic wording needs correction before the assessment closes. |
| 2026-11-29 | 05:25 | Architect | Admin | Corrected queue-diagnostic boundaries in `SYSP_REQ_SETUP_CONTINUATION_RECEIPT` and `SYSP_VC_SETUP_CONTINUATION_12` (`present/notified` = announced to host, not yet consumed/deleted; `absent` = consumed/deleted/overwritten in a valid queue; `unreadable/invalid` reported as such, never as absence); strict build 0 warnings. Returning for Infrastructure row closure. |
| 2026-11-29 | 05:26 | Admin | Developer | Infrastructure assessment is complete with live continuation and provisioning limits recorded. The two Setup Contracts and focused checks remain open. |
| 2026-11-29 | 05:41 | Developer | Technical Writer | Split Setup into the Bootstrap Contract and the Admin Setup Contract and re-pointed the regression tests; no live Setup was run. The README, Getting Started and Operations prompts still fetch `setup.md`. Admin Setup now writes the Model Considerations record; the guide's Admin model row (Gemini 4 Carbon) differs from the Admin line Setup writes (Claude Sonnet 5.5). |
| 2026-11-29 | 05:46 | Technical Writer | Developer | Aligned the user guides with the specification; strict build and 57 focused tests passed. Three source discrepancies remain; they are listed in the documentation evidence. |
| 2026-11-29 | 05:51 | Developer | Technical Writer | Resolved the three source discrepancies: Bootstrap queue diagnostics, the Technical Writer model fallback in Admin Setup, and both Admin role cards (Syspilot and Example, identical). Example sync can close. |
| 2026-11-29 | 05:53 | Technical Writer | Tester | Closed documentation and example sync after factual review and verification of the corrected Admin cards. The strict build and 57 focused tests passed again; live modular Setup remains unverified. |
| 2026-11-29 | 05:59 | Tester | Quality | 66 acceptance tests pass, 43 mutants all killed, strict build and full suite (373) OK; no defects. Text-level only: no live Setup or continuation was run. |
| 2026-11-29 | 06:03 | Quality | User | Proceed. Build, 373 tests, MECE and Trace clean. No live Setup, continuation or provisioning was run; the User's validation is where they are shown. |
| 2026-11-29 | 19:37 | Project Manager | Architect | The User requested a bootstrap model for a new Admin before its first session: newest available Terra, with Haiku 5.5 as fallback. Reassess the completed specification and evidence against the amended intent. |
| 2026-11-29 | 19:40 | Architect | Admin | Reassessed and updated the specification (`SYSP_AC_SETUP_2`, `SYSP_REQ_SETUP`, `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_VC_SETUP_CONTINUATION_14`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_9`) for the Bootstrap Admin model (newest available Terra or Haiku 5.5 fallback, blocking if unavailable, independent of Model Considerations; Admin Setup now sets only Technical Writer on adoption and preserves Admin's Bootstrap model); strict build 0 warnings. Handing to Admin to reassess Infrastructure Impact for host model discovery and front-matter format. |
| 2026-11-29 | 19:42 | Admin | Architect | Assessed Core model discovery and auto-open limitations; no target-host or first-session model was verified. Architect confirmed specification clarifications are needed; Infrastructure Impact remains pending their assessment. |
| 2026-11-29 | 19:43 | Architect | Admin | Clarified `SYSP_REQ_SETUP_ADMIN_DELIVERY` and `SYSP_VC_SETUP_CONTINUATION_14`: numeric-version Terra ordering (block on tie/ambiguity), User confirmation of front-matter `model:` when only raw catalog IDs are exposed, pre-creation `.github/agents/` collision/differing-`model:` stop before `jarvis_createActor`/auto-open, direct pre-write/readback without relying on Core 0.36.0's `model` argument, and explicit boundary that disk readback alone does not prove live first-session selection; strict build 0 warnings. Returning for Infrastructure row closure. |
| 2026-11-29 | 19:44 | Admin | Developer | Completed the infrastructure reassessment against the revised specification. Host-specific model mapping, agent discovery and first-session behavior remain unverified live. |
| 2026-11-29 | 19:49 | Developer | Technical Writer | Implemented the Bootstrap Admin model in `setup.md` Phase 2 step 5 (new row `Admin bootstrap model`) and removed the Admin `model:` write from Admin Setup. Documentation that names the Admin model line (Model Considerations, Getting Started, Operations) needs review; the Tester's Bootstrap evidence and Quality's judgment predate this change. |
| 2026-11-29 | 19:52 | Technical Writer | Tester | Closed the amended documentation and confirmed example sync still holds. Architect factual review passed; prior acceptance and Quality evidence predate the Admin bootstrap model change. |
| 2026-11-29 | 19:57 | Tester | Quality | Re-ran acceptance after the Admin bootstrap model change and added 11 tests for it; 77 tests, strict build and full suite (385) OK, 27 further mutants killed, no defects. Text-level only: no host model list, agent-file write or first session was observed. |
| 2026-11-29 | 20:00 | Quality | User | Proceed on the amended revision. Build, 385 tests, MECE and Trace clean. The Admin first-session model and live Setup are not observed; renewed validation must demonstrate them. |
| 2026-12-05 | 11:11 | User | Project Manager | User approved and accepted the verified outcome for Closure. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** On 2026-11-29 the User agreed to the two-Contract boundary, a queued continuation for Admin with User-controlled tool access and no wait for acknowledgement, and retaining `setup.md` as the entry point. The User requested this Change Contract and selected autonomous mode. During validation the User requested that a new Admin start on the newest available Terra and named Haiku 5.5 as the fallback; relying on the Haiku 4.5 host default would not meet the intended outcome.

### Goal

Split Pristine Syspilot Setup into two Contracts. Keep `setup.md` as the entry point: the initiating session establishes Jarvis and Admin, queues a request naming the Admin Setup Contract, and ends without waiting for Admin. Admin then sets up the tools, project, and current single crew and hands the installed project to the Project Manager.

### Value

Existing Users start Setup the same way. The initiating session only prepares what Admin needs to take over, because Admin can carry the rest once the User grants the required tools. The Admin Setup Contract is the continuation that Admin follows to complete the installation and handoff to the Project Manager.

### Scope

- `docs/Syspilot Contracts/setup.md` remains the Bootstrap entry point. It establishes or reuses Jarvis Core in the target host, handles optional Jarvis Flow with User consent, establishes Admin, and records the target, pinned Syspilot source revision, and concrete next Contract.
- Bootstrap queues Admin's next step and tells the User to switch to Admin and enable the required tools. Bootstrap reports the queued request and does not wait for acknowledgement from Admin. If queueing cannot be established, Bootstrap reports a blocker rather than claiming delivery.
- Bootstrap selects the newest Terra model available in the target Copilot host for a newly created Admin, or Haiku 5.5 if Terra is unavailable and that fallback is offered. It configures the selected model before the Admin's first session, independently of any later Model Considerations decision. If neither model is available, Bootstrap reports a blocker instead of starting Admin on the host default. An existing Admin's model stays unchanged.
- The downstream Admin Setup Contract covers checking and, when needed and authorized, installing Python, `uv`, and Sphinx-Needs; setting up the project and the current single crew from the pinned revision; verifying the installation; and handing it to the Project Manager. It reuses suitable existing tools and preserves project and Actor state under the applicable Setup rules. Advantage here, Admin knows the setup from the first tool provisioning and can continue seamlessly.
- Align the Setup requirements, verification criteria, user-facing entry and continuation guidance, and directly affected examples and tests with the two Contracts. The named continuation is the boundary a future crew mode can use to select a different downstream Contract.

### Observable Outcome

- In a fresh target project the existing entry point reaches a recorded Bootstrap state with Admin, a pinned source revision, and a queued request naming the Admin Setup Contract. The initiating session has not provisioned the project or the rest of the crew and does not wait for a reply.
- A new Admin's first session uses the selected Terra or Haiku 5.5 fallback without relying on adoption of the Model Considerations guide. The unavailable-model case reports a blocker, and Setup preserves an existing Admin's model.
- A User who switches to Admin and enables the needed tools can continue from the queued request without recreating the prompt. A missing tool is visible as a concrete blocker in the Admin session. The acceptance evidence distinguishes a queued request from actual continuation.
- Admin uses the same pinned revision, verifies or provisions the tools, installs and verifies the project and single crew, and hands the verified installation to the Project Manager. Existing applicable preservation and Setup checks still pass.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | The User wrote "contract approved" in chat on 2026-11-29 at 05:14 after reviewing the Contract; recorded by the Project Manager | approved |
| Version control | yes | Project Manager | `feature/modular-setup` squash-integrated into `development` at `5576750` (including the 2-line `Process Change` carry-forward in `setup-admin.md` and `test_acceptance_process_change_release_notes.py`) | merged |
| Infrastructure impact | yes | Admin | Reassessed model discovery, collision and auto-open limitations; revised specification includes pre-creation stops and an evidence boundary. Target-host and first-session behavior remain unverified | complete |
| Product specification and architecture decisions | yes | Architect | Specified two-Contract Setup and Bootstrap Admin model (`us_setup.rst`, `req_setup.rst`, `req_contract_statistics.rst`, `req_examples.rst`, incl. `SYSP_VC_SETUP_CONTINUATION_14`), dispositioned all impact candidates; strict build 0 warnings | approved |
| User-facing documentation | yes | Technical Writer | Guides and ownership map updated for the amended Admin bootstrap model; Architect confirmed factual accuracy | complete |
| Example sync | yes | Technical Writer | The amended model selection belongs to Bootstrap, which is not an installed example; the Admin cards, generic Contract examples, and starter seeds do not specify a model or its timing | complete |
| Implementation and unit verification | yes | Developer | The two Setup Contracts and focused regression checks agree with the specification | complete |
| Acceptance test design and results | yes | Tester | Evidence covers Bootstrap, the queued Admin continuation with a User tool grant, and verified single-crew installation | complete |
| Quality review | yes | Quality | Record the review judgment and evidence limits | complete |
| User validation and approval | yes | User | User approved and accepted the verified outcome on 2026-12-05 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, checkout statistics run, and squash integration at `5576750` recorded | complete |

## Architecture And Specification

**Status:** approved

### Affected Artifacts

Repeated `get_need_links.py` (`--direction both --depth 1 --flat --no-build` after a clean build) for `SYSP_REQ_SETUP` (24 items) and `SYSP_REQ_SETUP_CONTINUATION` (13 items). Disposition of every candidate and directly affected artifact:

| Candidate / Artifact | Owner | Disposition | Reason |
|---|---|---|---|
| `SYSP_US_SETUP` (`SYSP_AC_SETUP_1`, `_2`) in `docs/syspilot/userstories/us_setup.rst` | Architect | Updated | Reflects two-Contract Bootstrap -> Admin Setup split, optional Jarvis Flow, User-controlled tool access, no wait for reply, and queued vs actual continuation |
| `SYSP_REQ_SETUP`, `_SOURCE`, `_JARVIS`, `_CONTINUATION`, `_ADMIN_TRANSFER`, `_AUTODELIVERY`, `_ADMIN_DELIVERY`, `_ADMIN_QUEUE`, `_CONTINUATION_REQUEST`, `_CONTINUATION_LANGUAGE`, `_CONTINUATION_RECEIPT`, `_CONTINUATION_FAILURE` in `docs/syspilot/requirements/req_setup.rst` | Architect | Updated | Defines Bootstrap (`setup.md` -> `.syspilot/setup-contract.md`), optional `enthali.jarvis-flow`, no `autodelivery.json` edit, queued continuation naming `setup-admin.md`, no wait for Admin, and Admin's committed continuation receipt in `.syspilot/setup-admin-contract.md` |
| `SYSP_REQ_SETUP_TOOLS` (`SYSP_VC_SETUP_TOOLS_1..3`) in `docs/syspilot/requirements/req_setup.rst` | Architect | Added | Specifies Admin-session tool blockers and execution-host reuse/authorized provisioning/fresh-process verification for Python 3.13+, `uv`, and Sphinx-Needs |
| `SYSP_REQ_SETUP_INSTALLATION`, `_SCRIPT`, `_ONTOLOGY`, `_ACTORS`, `_GATES`, `_DOCS`, `_NAMING`, `_HANDOFF`, `_UPDATES` in `docs/syspilot/requirements/req_setup.rst`; `SYSP_REQ_SETUP_STATISTICS` in `req_contract_statistics.rst` | Architect | Updated | Reassigned `realized_by` to `docs/Syspilot Contracts/setup-admin.md`; updated two-stage Actor creation (Bootstrap Admin + 8 crew Actors), Admin self-update of `context.md`, Model Considerations timing, dual Setup records preservation, and exclusion of both `setup.md` and `setup-admin.md` from installed Contracts |
| `SYSP_REQ_SETUP_BOOTSTRAP` | Architect | Unchanged | README and Getting Started prompts keep fetching `docs/Syspilot Contracts/setup.md` from the User-selected exact tag |
| `SYSP_REQ_CONTRACT_DOCUMENTS` | Architect | Unchanged | Shared Contract rules continue to apply unchanged to both Setup Contracts |
| `SYSP_REQ_EXAMPLES` in `docs/syspilot/requirements/req_examples.rst` | Architect | Updated | Excludes both `setup.md` and `setup-admin.md` from installed project Contracts |
| `docs/Syspilot Contracts/setup.md`, `docs/Syspilot Contracts/setup-admin.md`, `docs/Syspilot Contracts/index.md` | Developer | To implement | Split `setup.md` into Bootstrap and create `setup-admin.md` as the downstream single-crew Admin Setup Contract; register `setup-admin` in `docs/Syspilot Contracts/index.md` |
| `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_UPGRADE`, `SYSP_DOC_PRODUCT_MODEL`, `SYSP_DOC_BRANCHING`, `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_README`, `SYSP_DOC_PORTAL` (`docs/syspilot/documentation/index.rst` and linked guides) | Technical Writer | Assess & update | Document the two-Contract entry/continuation, optional Jarvis Flow, User tool-enablement step, and Admin tool provisioning; add `SYSP_REQ_SETUP_TOOLS` to `SYSP_DOC_GETTING_STARTED` and `SYSP_DOC_OPERATIONS` |
| `SYSP_DOC_CUSTOMIZATION` | Technical Writer | Unchanged / verify | Customization guidance is unaffected unless it references single-Contract Setup phases |
| `docs/Example Actors/`, `docs/Example Contracts/`, `docs/Example Actor Memory Seeds/` | Technical Writer | Assess (`Example sync`) | Verify example surfaces stay consistent with two-Contract Setup; no seed change required |
| `tests/test_setup_contract_feedback.py`, `tests/test_acceptance_setup_feedback_2.py`, `tests/test_acceptance_coding_guidelines_seeds.py`, `tests/test_setup_gate_fixtures.py` | Developer / Tester | Update & add | Align existing Setup contract/acceptance assertions with `setup.md` + `setup-admin.md` and add acceptance evidence for Bootstrap queueing, User tool grant / missing-tool blocker, and Admin single-crew completion |

### Decisions And Evidence

| Decision | Reason | Evidence / Reference |
|---|---|---|
| Two Contracts and two materialized records: `docs/Syspilot Contracts/setup.md` (`.syspilot/setup-contract.md`) for Bootstrap and `docs/Syspilot Contracts/setup-admin.md` (`.syspilot/setup-admin-contract.md`) for single-crew Admin Setup | Preserves `setup.md` as the familiar entry point, keeps Bootstrap evidence separate from Admin execution, and makes the concrete next Contract path the modular boundary for future crew modes without altering Bootstrap's template | `SYSP_REQ_SETUP`, `SYSP_REQ_SETUP_ADMIN_TRANSFER`, `SYSP_REQ_SETUP_CONTINUATION_REQUEST` |
| Bootstrap never edits `.jarvis/messages/autodelivery.json` and does not wait for Admin | Leaves automatic delivery under User control so the User can switch to Admin and enable required tools; Jarvis Core 0.32.0–0.36.0 separates the inbox (`queue.json`) from `autodelivery.json` so `jarvis_receiveMessage` and the MESSAGES play action work without auto-delivery. Bootstrap still discloses `jarvis.actors.openSessionOnCreate` and does not claim omission disables pre-existing entries | Admin CONSULT (2026-11-29); `SYSP_REQ_SETUP_AUTODELIVERY`, `SYSP_REQ_SETUP_CONTINUATION_RECEIPT`, `SYSP_REQ_SETUP_CONTINUATION_FAILURE` |
| Queued request vs actual continuation are separate evidence | Bootstrap claims only queueing (or records a queueing blocker without claiming delivery); only Admin's committed acknowledgement in `.syspilot/setup-admin-contract.md` proves actual continuation | `SYSP_REQ_SETUP_CONTINUATION_RECEIPT`, `SYSP_VC_SETUP_CONTINUATION_5`, `_12` |
| Admin's Bootstrap summary carries no unresolved project path; Admin updates its own `context.md` after installing role cards | `<Project name>` and role cards are not established during Bootstrap. Creating a new Admin with a single-line Bootstrap summary avoids dangling paths, and Admin owns its own `context.md` under the Actor Kernel so it can write its rendered Admin seed once `docs/<Project name> Actors/Admin.md` is installed (pre-existing Admin stays untouched) | `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_10` |
| Optional Jarvis Flow (`enthali.jarvis-flow`) handled in Bootstrap with consent, non-blocking | Uses the same identified host instance/profile as Jarvis Core without editing settings; declining or install failure is recorded without blocking Bootstrap | Installed `enthali.jarvis-flow-0.36.0/package.json`; `SYSP_REQ_SETUP_JARVIS`, `SYSP_VC_SETUP_JARVIS_6` |
| Target tool provisioning specified in `SYSP_REQ_SETUP_TOOLS` | Separates host-specific Python 3.13+, `uv`, and Sphinx-Needs checks/provisioning into Admin Setup: reuse suitable tools first, require explicit User authorization before install/download (without assuming elevation), verify in a fresh process or via verified absolute executable (Windows PATH propagation), and surface missing Admin session tools as concrete blockers | Admin CONSULT (2026-11-29); `SYSP_REQ_SETUP_TOOLS`, `SYSP_VC_SETUP_TOOLS_1..3` |
| Model Considerations `model:` lines align cleanly with two stages | On adoption in Admin Setup, Admin writes `.github/agents/Technical Writer.agent.md` immediately before creating Technical Writer, and adds a missing `model:` line to a Bootstrap-created Admin's agent file before messaging Technical Writer (recording next-session-start effect); pre-existing Actors and existing `model:` lines stay untouched | `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_9` |
| Verification of specification build | Clean strict Sphinx-Needs build succeeded with 0 warnings after all specification edits | `python docs/docs-build.py clean`: `Schema validation completed with 0 warning(s)`, `build succeeded.` |
| Queue diagnostic wording bounded to observable facts | `notified` only records Agent Host announcement (not whether the Actor began acting), unlocked writes can overwrite entries, and Jarvis treats unreadable/invalid queue files as empty; wording now distinguishes valid-queue absence from unreadable/invalid observations | Admin CONSULT (2026-11-29); `SYSP_REQ_SETUP_CONTINUATION_RECEIPT`, `SYSP_VC_SETUP_CONTINUATION_12` |
| Bootstrap Admin model independent of Model Considerations | Per User validation request (2026-11-29), Bootstrap inspects target Copilot host models and configures `.github/agents/Admin.agent.md` before a new Admin's first session with the newest available Terra model or Haiku 5.5 fallback, blocking if neither is available (or availability cannot be determined) instead of starting on the host default, and leaving an existing Admin's agent file and model unchanged. Admin Setup no longer writes `Claude Sonnet 5.5` onto Admin on Model Considerations adoption; it configures only Technical Writer on adoption and preserves Admin's Bootstrap model. Reassessment of host model discovery (`jarvis_core_listModels` or equivalent) and VS Code `model:` front-matter format is handed to Admin | `SYSP_AC_SETUP_2`, `SYSP_REQ_SETUP`, `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_VC_SETUP_CONTINUATION_14`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_9`; `python docs/docs-build.py clean`: 0 warnings, `build succeeded.` |
| Bootstrap Admin model discovery, pre-creation stop, and evidence boundary | Addressed Admin's infrastructure findings: compare Copilot Terra candidates by parsed numeric version (not lexical order, block on tie/ambiguity); confirm exact front-matter `model:` with the User when only raw catalog IDs are exposed (block if unresolved); inspect `.github/agents/` before `jarvis_createActor` (before any `openSessionOnCreate` auto-open) for duplicate/conflicting/unreadable Admin agent files or a differing existing `model:` line and stop with a blocker without modifying it; write and read back `.github/agents/Admin.agent.md` directly rather than relying on Core 0.36.0's raw-ID `model` parameter; and do not claim that disk readback alone proves `ensureActorAgent` succeeded or live first-session model selection | Admin CONSULT & Infrastructure Impact (2026-11-29); `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_VC_SETUP_CONTINUATION_14`; `python docs/docs-build.py clean`: 0 warnings, `build succeeded.` |

## Infrastructure Impact

**Status:** complete

| Check | Evidence and limit |
|---|---|
| Jarvis queue and delivery | Tagged Core 0.32.0 source and installed 0.36.0 code separate queue consumption from automatic announcements: `jarvis_receiveMessage` pops the calling Actor's inbox without an auto-delivery membership check; the MESSAGES play action can request an announcement. An existing auto-delivery entry or session auto-open can nevertheless start work without Bootstrap adding an entry. Both inspected versions return `created: false` before appending `initialMessage` for an existing Actor. Direct queue writes are unlocked and can lose concurrent updates. No live continuation or active-host version was verified. |
| Queue diagnostics | In both inspected versions `notified` records handover of an announcement to the Agent Host, not whether the Actor has begun processing. An absent entry may also have been lost to a concurrent write; a missing or unparseable queue is treated as empty by Jarvis. The Architect corrected both diagnostic boundaries in `SYSP_REQ_SETUP_CONTINUATION_RECEIPT` and `SYSP_VC_SETUP_CONTINUATION_12`. |
| Admin session and tools | Core's message handlers require the calling chat to resolve as the Actor, and the Agent Host connection and tool publication can fail. The User's tool grant and actual continuation were not tested. Admin must identify and verify the execution host, interpreter and target environment; a fresh process or verified executable avoids assuming Windows PATH propagation. Local `uv venv --help` exposes explicit Python selection and download controls; no tool installation was performed. |
| Optional Flow and source packaging | Installed `enthali.jarvis-flow-0.36.0/package.json` identifies the optional message-traffic visualization and its Core dependency; it does not prove availability or activation in the target host. The Developer has implemented `setup-admin.md`; both Contracts must be included in the eventual pinned source, which was not checked here. No workflow change is indicated by the specified split. |
| Bootstrap model discovery | Core 0.32.0 and 0.36.0 `jarvis_listModels` expose `{vendor, model: id}` from `vscode.lm.selectChatModels()`, sorted lexically, without display name, version or agent suitability. Core 0.32.0 has no creation `model` argument; 0.36.0 validates a supplied catalog ID and writes it into a new agent file. The local VS Code source snapshot `e9b7ce2` resolves agent model preferences by qualified display name, or Copilot display name, not generally raw IDs; the snapshot is not identified as the target host. No live target model catalog or first-session selection was verified. |
| Existing agent and first session | Core 0.32.0 and 0.36.0 preserve existing agent front matter, including a different `model:`. Their agent setup can skip on duplicate, mismatched or excluded agents or file failure, and creation does not check the result before auto-open. Installed Core 0.36.0 discovers agent files in every workspace folder, so a target-folder-only check cannot establish uniqueness in a multi-root host. The revised specification requires a pre-creation collision stop and readback; neither file readback nor User-confirmed mapping alone proves the host discovered that agent or selected its model. Live selection was not verified. |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Surface | Disposition |
|---|---|
| `README.md`, `docs/index.rst`, `docs/getting-started.md`, `docs/operations.md` | Keep the tag-based entry prompt; explain Bootstrap, optional Jarvis Flow, the User's switch and tool grant, Admin's provisioning, and the two records. Add `SYSP_REQ_SETUP_TOOLS` to the Getting Started and Operations documentation Needs. |
| `docs/model-considerations.md`, `docs/getting-started.md`, `docs/operations.md` | Distinguish the amended Admin bootstrap model from the Technical Writer's adoption-only model and later role recommendations; Operations explains how to interpret the Bootstrap evidence. Link `SYSP_REQ_SETUP_ADMIN_DELIVERY` from the Model Considerations documentation Need. |
| `docs/product-model.md`, `docs/methodology.md`, `docs/upgrade.md` | Update the description of the entry point and the two-Contract boundary. Branching and Customization do not prescribe the old continuation sequence. |

### Consultations And Factual Reviews

The Architect fact-checked `bfbd3cd` against the initial two-Contract scope and
confirmed the guides, documentation Need links, and the three source
discrepancies below. The Architect fact-checked the amended model guidance and
ownership map in `7e1a819` against the approved Setup requirements and reported
no findings.

### Changed Documentation And Verification

Updated the surfaces in the plan against the released Scope and Setup
requirements. `python -m unittest tests.test_setup_bootstrap_prompt tests.test_acceptance_setup_examples tests.test_acceptance_setup_feedback_2`
passed all 57 tests; `python docs/docs-build.py clean` built with no warnings.
These checks do not establish a live modular Setup.

Rechecked all three source corrections in `4014958`: the Admin role card
now describes the Bootstrap handoff and separate Admin Setup record;
Bootstrap Phase 2 step 8 limits `present/notified` to queue evidence, not
proof that Admin acted; Admin Setup now includes the post-creation model
fallback for a new Technical Writer, including manual creation.

For the amended scope, updated Getting Started, Operations, Model
Considerations, and the documentation ownership map. The strict documentation
build and 132 focused Setup tests passed. These checks cover instructions
and documentation, not the host's live choice for Admin's first session.
The Developer resolved the contradiction between the Bootstrap handoff step
and model evidence recording in `c711d33`: the record may capture model
evidence and blockers after the pre-request commit. The same 132 focused
tests passed after that correction.

## Example Sync

**Status:** complete

The generic Contract examples and starter seeds do not assume the former
continuation sequence and need no change. Verified that the Admin example
and canonical cards have identical committed content in `4014958`: both
name the queued or manual Bootstrap handoff and the separate Admin Setup
record. No example deviation is needed.
The amended model selection changes neither card nor the starter seeds and
generic Contracts: none supplies an initial model, and the Bootstrap Contract
is not copied as an example.

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

- `setup.md` is the Bootstrap Contract: Phase 1 prepares the project and tools, Phase 2 hands off to the Admin. Neither record is installed as a Contract, and both stay in `.syspilot/`.
- `setup-admin.md` is the Admin Setup Contract: it continues from the Bootstrap record, records its continuation acknowledgement first, then inventories, installs, verifies and hands off to the Project Manager. Admin is the sole owner of the Phase 5 gates.
- Jarvis Core, Jarvis Flow, the before scan, the tool check and Admin creation, delivery and recovery live in Bootstrap. Python, `uv`, Sphinx-Needs, project name, guidelines path and the eight crew Actors live in Admin Setup.
- A new Admin gets a one-line summary without a project path and the request as `initialMessage`; an existing Admin is queued only with User consent. Bootstrap never waits and never edits `autodelivery.json`.
- Rework after documentation review: Bootstrap Phase 2 step 8 now states the queue diagnostics as in `SYSP_REQ_SETUP_CONTINUATION_RECEIPT`; Admin Setup Actor setup adds the Technical Writer's post-creation `model:` fallback; `docs/Syspilot Actors/Admin.md` and `docs/Example Actors/Admin.md` describe the Bootstrap handoff and the separate Admin Setup record. Full suite 307 tests OK, strict docs build clean.
- Bootstrap Admin model (amended intent): `setup.md` Phase 2 step 5 selects the newest Terra model by numeric version or Haiku 5.5, confirms the front-matter value with the User when needed, checks `.github/agents/` for collisions, writes and reads back `Admin.agent.md` before `jarvis_createActor`, and records it in the new row `Admin bootstrap model`. `setup-admin.md` leaves the Admin agent file unchanged and writes only the Technical Writer line. A new test covers the Bootstrap step; 374 tests OK, strict docs build clean.
- Limit: no live Setup, continuation or provisioning was run; host model mapping and first-session selection are unverified.

### Changed Artifacts And Verification

- Changed: `docs/Syspilot Contracts/setup.md`, `setup-admin.md` (new), `index.md` (toctree).
- Tests re-pointed to the owning Contract: `test_setup_contract_feedback`, `test_acceptance_setup_feedback_2`, `test_setup_gate_fixtures`, `test_acceptance_adoption_feedback`, `test_acceptance_coding_guidelines_seeds`, `test_acceptance_setup_examples`, `test_acceptance_ontology_example`, `test_acceptance_contract_statistics`, `test_contract_statistics`. Tests that checked a 120-second wait now follow the specification, which has none.
- Evidence: `python -m unittest discover -s tests` ran 307 tests, all OK; `python docs/docs-build.py clean` built with no warnings.

## Acceptance Testing

**Status:** complete

**Command:** `python -m unittest tests.test_acceptance_modular_setup` (77 tests, OK). Full suite `python -m unittest discover -s tests`: 385 tests OK. `python docs/docs-build.py clean`: strict build OK. Re-run at ee727bb after the Admin bootstrap model change.

| Requirement / Verification Criteria | Test class |
|---|---|
| `SYSP_REQ_SETUP_JARVIS` (VC 1-6, Flow in VC 6), Bootstrap scope | `BootstrapScopeTests`, `JarvisFlowTests` |
| `_CONTINUATION`, `_ADMIN_TRANSFER` (VC 1, 2, 6, 7) | `AdminTransferTests` |
| `_AUTODELIVERY` (VC 3) | `AutodeliveryTests` |
| `_ADMIN_DELIVERY`, `_ADMIN_QUEUE` (VC 8-10) | `AdminDeliveryTests` |
| `_CONTINUATION_REQUEST`, `_CONTINUATION_LANGUAGE` (VC 4, 11) | `ContinuationRequestTests` |
| `_CONTINUATION_RECEIPT` (VC 5, 12) | `ReceiptTests` |
| `_CONTINUATION_FAILURE` (VC 13) | `ContinuationFailureTests` |
| `SYSP_REQ_SETUP_TOOLS` (VC 1-3) | `AdminToolTests` |
| Installation boundary, `realized_by` and registry trace | `InstallationBoundaryTests`, `RequirementTraceTests` |
| Guides, README, Admin cards | `UserFacingTests`, `AdminRoleCardTests` |
| `SYSP_REQ_SETUP_ADMIN_DELIVERY` Admin bootstrap model (VC `_CONTINUATION_14`), preserved by Admin Setup (`SYSP_REQ_SETUP_TOOLS`, `SYSP_VC_SETUP_ACTORS`), guides | `AdminBootstrapModelTests` |

**Mutation check:** 43 mutants of the shipped Contracts, guides, requirements and Admin cards were killed for the first 66 tests. For the 11 new tests 27 further mutants (Bootstrap step 5 rules, Admin Setup preservation, VC 14 target and wording, requirement text, three guides) were applied; 25 were killed at once. Two survived because the assertions were too loose (a requirement phrase that also occurs in a sibling sentence, and a guide sentence without its closing clause); both assertions were tightened and the mutants are now killed. One earlier test-side defect (a forbidden `project.toml` term that Bootstrap legitimately mentions) was corrected in the test, and the one existing assertion on Phase 2 step 4 was updated by the Developer to the amended wording.

**Defects:** none found.

**Untested:** No live Setup, Jarvis continuation or tool provisioning was run; checks are text-level on the shipped Contracts, requirements, guides and cards. The distinction between a queued request and an actual continuation is verified only in the Contract text. The Admin bootstrap model is verified as specified text only: no host model list, `jarvis_listModels` call, agent-file write, readback or first-session model was observed, and the Contract's own limit (disk readback does not prove first-session selection) stands. Infrastructure limits remain as recorded by the Admin (0.32.0 and 0.36.0 probes, queue race).

## Quality Review

**Status:** complete

**Current judgment:** proceed

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Strict build and full test suite | Whole repository at `771931d` | `python docs/docs-build.py clean`: 0 warnings; `python -m unittest discover -s tests`: 385 tests OK. Re-run after the Admin bootstrap model change, because the earlier counts (307, 373) predate it | None | Browser rendering not exercised |
| MECE and Trace | `SYSP_REQ_SETUP`, `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_SETUP_CONTINUATION`, `SYSP_REQ_SETUP_TOOLS`, same-document peers, both directions, depth 2 | `analyze_mece.py` and `analyze_trace.py`: no findings, no unresolved targets | None | Semantic content review only by reading |
| Stale wait wording | `setup.md`, `setup-admin.md`, README, Getting Started, Operations | No 120-second wait remains; the only bounds are the 60-second Jarvis rescan in Admin Setup. Admin Setup records the continuation acknowledgement first | None | Text search, not a run |
| Admin bootstrap model consistency | `setup.md` step 5, `setup-admin.md`, `model-considerations.md`, Getting Started, Operations against the User's request | All name the newest Terra with Haiku 5.5 fallback and a blocker if neither is offered; Admin Setup leaves the Admin model unchanged and writes only the Technical Writer line. The Sonnet 5.5 mention in Operations is a record of the earlier live run | None | Text search and reading, not a run |
| Handover stamps | Log rows against commits `development..HEAD` | All rows, including the eight added by the amendment, are at or before their commits | None | None |
| Live Setup, continuation, tool provisioning and Admin first-session model | Observable Outcome bullets 1 to 3 and the amended Admin model | Not run: no Jarvis creation, host model list or first session is available to Quality; the Tester evidence is text-level, as are the Admin's 0.32.0 and 0.36.0 source probes. Disk readback does not prove the host's selection, as the Contract itself states | Limit recorded, not accepted as evidence | The queued request versus actual continuation, the User's tool grant and provisioning are shown only by a live run; the User's validation is where they are demonstrated |
Verification is fully automated. Quality reviews the commands and results that the Developer and the Tester recorded, and executes a check itself only when a recorded result cannot support its judgment, recording the reason in the table above. A Markdown process artifact whose content has no automated check is verified by Quality's review, and the table above records that review and its limits.

Quality communicates its `proceed` judgment and supporting evidence directly to the Project Manager before the Project Manager presents the verified outcome for validation. Another actor's forwarded claim does not establish Quality's decision.

### Open Quality Issues

Keep this table synchronized with currently open issues. A missing automation is an open issue whose row names the task that closes it, the owner of that task, and the completion evidence. For each issue, Quality transfers current responsibility to the owner of the affected artifact. When Quality confirms the required outcome, update the affected artifact or evidence and remove the resolved row. At closure this table contains `None`.

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | None | None |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

Quality's `proceed` judgment verifies that the change is ready for validation; it does not validate user value. For an included validation, the Project Manager presents the observable outcome after receiving Quality's direct judgment and evidence. The User communicates the validation decision directly to the Project Manager, who records the decision and evidence. Another actor's forwarded claim does not establish the User's decision. If the user requests changes, the Project Manager transfers responsibility to an included artifact owner that can produce the required outcome.

Current responsibility remains with the User from Quality's handoff until the validation decision is recorded. The Project Manager's presentation and recording duties support that User-owned artifact; they do not make the Project Manager the validation owner or an intermediate responsibility relay.

Set this artifact to `not applicable` only when the User explicitly delegates validation of the finished outcome and that delegation is recorded in its artifact row. Operation mode does not delegate validation. In unattended mode, keep it `pending` until the User returns.

**Decision and evidence:** On 2026-11-29 the User requested that Bootstrap select the newest available Terra for a new Admin before its first session, rather than relying on the default Haiku 4.5, and named Haiku 5.5 as the fallback. The Project Manager recorded the decision and returned the Change to the Architect. Quality then recorded `proceed` for the amended revision at `0d61d0a`. Accepted by the User on 2026-12-05 (`change approved`) with the recorded limits (no live Setup or first-session Admin model run observed during automated checks).

## Closure

**Status:** closed

- [x] Every included artifact or gate has terminal status and completion evidence.
- [x] Intent and outcome are `approved`.
- [x] Quality has recorded a `proceed` judgment.
- [x] Open Quality Issues contains `None`.
- [x] User validation is `accepted`, or its `not applicable` status and explicit User delegation are recorded in the artifact row.
- [x] The feature branch is squash-integrated into `development`, or the `Version control` row is `not applicable` with its recorded reason.
- [x] Current blocker is `none`.
- [x] The observable outcome is demonstrated.
- [x] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.

**Final outcome:** Accepted by the User on 2026-12-05 and squash-integrated into `development` at `5576750` (`feat: modular-setup`, carrying forward the `Process Change` rename into `setup-admin.md` and `tests/test_acceptance_process_change_release_notes.py`). Pristine Setup is split into `setup.md` (Bootstrap with Admin Terra/Haiku 5.5 bootstrap model and queued continuation) and `setup-admin.md` (Admin Setup). Checkout statistics record generated in `.syspilot/stats/modular-setup-stat.md`.
