# Change Contract: setup-actor-models

**Status:** closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-11-23<br>
- **Operation Mode**: user-guided for the Architect, autonomous for every other actor, agreed with the User on 2026-11-23.

- **user-guided** - every actor involves the user in its decision-making before proceeding.
- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-11-24 | 01:16 | Project Manager | Architect | Contract released by the User, user-guided for you, autonomous for everyone else. Open for you with the User: confirm that "line 69" means the clause "Setup changes no `model:` line" and not the whole adoption paragraph; decide the order for the Admin, which Jarvis starts with `initialMessage` before a line set afterwards can apply; then the Affected Artifacts query. |
| 2026-11-24 | 01:31 | Architect | Developer | Specified in `SYSP_REQ_SETUP_ACTORS` and `SYSP_VC_SETUP_ACTORS_9` with the User: lines set before creating the two Actors, only when the guide is adopted. Wording for `setup.md` is in my Decisions table; the Goal text still says unconditional, which the Project Manager reconciles. |
| 2026-11-24 | 01:39 | Developer | Technical Writer | Edited setup.md and added a test; build and suite pass. Guide (docs/model-considerations.md, getting-started) must match; the model: survival after creation is not yet run-verified. |
| 2026-11-27 | 17:42 | Technical Writer | Admin | Updated `docs/model-considerations.md`, `docs/getting-started.md`, `docs/operations.md` and `SYSP_DOC_MODEL_RECOMMENDATION` (`SYSP_REQ_SETUP_ACTORS`), verified `Example sync` needs no edit, and got `CONSULTRESPOND` from Architect and Developer; `Infrastructure impact` is open for you. |
| 2026-11-27 | 17:48 | Admin | Architect | Infrastructure assessed; the post-creation fallback conflicts with decline and pre-existing-file preservation, and first-session model selection remains unverified. |
| 2026-11-27 | 17:51 | Architect | Developer | Fallback settled with the User in `SYSP_REQ_SETUP_ACTORS` and `SYSP_VC_SETUP_ACTORS_9` (2e1e95e), wording in my Fallback row: setup.md step 2 read-back and its test need the adoption, created-in-this-Setup and no-line conditions; the guide and docs text for the fallback then needs a re-sync. |
| 2026-11-27 | 17:53 | Developer | Technical Writer | Re-synced setup.md step 2 and its test to the settled fallback; guide, getting-started and operations text on the fallback needs the re-sync (created in this Setup, file without Actor completed, no replace, decline writes nothing). |
| 2026-11-27 | 18:27 | Technical Writer | Admin | Re-synced fallback wording across `docs/model-considerations.md`, `docs/getting-started.md`, and `docs/operations.md` (`91b4212`) and got `CONSULTRESPOND` from Architect (`2e1e95e`) and Developer (`48b41d4`); returning to you so `Infrastructure impact` can reflect the resolved fallback before Quality. |
| 2026-11-27 | 18:30 | Admin | Quality | Infrastructure evidence reflects the settled fallback; the focused wording test passes, but first-session model selection and actual Setup remain unverified. |
| 2026-11-27 | 18:34 | Quality | Developer | Build, 273 tests, MECE and Trace clean. One open issue: a wrong commit reference in your Implementation row. |
| 2026-11-27 | 18:33 | Developer | Quality | Corrected the Implementation row citation to 48b41d4. |
| 2026-11-27 | 18:34 | Quality | User | Checks clean, stamp and reference issue resolved, no open issue. Judgment `proceed`; the live adopting Setup and first-session model remain unrun and belong to validation. |
| 2026-11-27 | 20:50 | User | Project Manager | The Project Manager recorded the User's acceptance in chat. Live Setup evidence is still outstanding for closure. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** Origin: the User's observation of 2026-11-23 from Setup runs in empty projects, and the User's decision the same day to create this Change, to set the `model:` lines in the agent files of the Actors, and to state what Setup sets explicitly in the Contract. On 2026-11-24 the User wrote "contract approved" at 01:16, in answer to the Project Manager's request to read the Contract and release it. Later on 2026-11-24 the User decided with the Architect that Setup sets the lines only when the User adopts the Model Considerations guide; the Goal, Value, Scope and Observable Outcome were aligned to that decision by the Project Manager on 2026-11-24 and the User was told.

### Goal

When the User adopts the Model Considerations guide, Setup sets the `model:` line in the agent file (`.github/agents/<Actor>.agent.md`) of the Admin and of the Technical Writer to `Claude Sonnet 5.5`, so that both start on a model that completes the work of the guide. Setup states in `docs/Syspilot Contracts/setup.md` which lines it sets, to which value, at which point of the Actor creation, and how it records them; every other `model:` line is set only by the Admin after the User agreed a change, as `docs/model-considerations.md` describes.

### Value

In an empty project Jarvis creates the Actors without a `model:` line, and the User observed on 2026-11-23 that they then run on `Claude Haiku 4.5`, which does not carry the Model Considerations through cleanly. When the User adopts the guide, the Technical Writer runs steps 1 to 3 and the Admin changes the lines, so a late correction by the Admin comes after the work that needed the better model. Both Actors run seldom, so the higher rate per token has little weight on the project's cost. The User decided that the lines are set only on adoption, because the two Actors then work by the Considerations; with a decline Setup sets no line and the Actors run on the environment default. What Setup does is written down, because what the Contract does not state is not done.

### Scope

- `docs/Syspilot Contracts/setup.md`: on adoption, the `model:` lines of the Admin and the Technical Writer, set by Setup in the agent files before Jarvis creates the Actors; the value; the point in the Actor creation order; the Evidence Summary row that records them. The clause of the Model Considerations Adoption paragraph that says Setup changes no `model:` line is replaced by this statement; the rest of the paragraph stays (confirmed by the Architect with the User on 2026-11-24).
- The order for the Admin: the lines are written before the creation, because `jarvis_createActor` has no model parameter and a line written afterwards applies at the next session start of the Admin (decided by the Architect with the User, see Architecture And Specification).
- `docs/model-considerations.md` (`Adoption During Setup`) and the requirements that repeat the statement about Setup and `model:` lines, aligned with the Setup Contract.
- User-facing documentation and example surfaces that describe the Actors' models at Setup, where they exist.
- Tests that read these Setup statements.

### Observable Outcome

- The Setup Contract names the Admin and the Technical Writer, the value `Claude Sonnet 5.5`, the condition that the User adopted the guide, the point at which Setup sets the lines, and the record of the result in the Evidence Summary.
- In a freshly installed project where the User adopted the guide, the agent files of the Admin and the Technical Writer carry the `model:` line, and the Admin's first session starts on that model; where the User declined, Setup set no `model:` line.
- The guide, the requirements and the Setup Contract say the same about which `model:` lines Setup sets and which the Admin changes after the User's agreement.
- The strict documentation build and the test suite pass.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** pending

Order of work: Architect (specification impact and the Admin order, with the User), Developer (`setup.md` and tests), Technical Writer (guide and documentation), Admin (infrastructure impact), Quality.

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | The User released the Contract in chat on 2026-11-24 at 01:16 ("contract approved", in answer to the Project Manager's request to read the Contract and release it); the Project Manager set the gate on that statement | approved |
| Version control | yes | Project Manager | Merged into the seed branch at `01105da` and squash-integrated with it into `development` at `1482046` | merged |
| Infrastructure impact | yes | Admin | Agent creation, generated Setup script and model identifier assessed; settled fallback and unverified first-session behavior recorded below | complete |
| Product specification and architecture decisions | yes | Architect | Changed specification and architecture artifacts are linked and checked; Affected Artifacts built from the impact query, every reported ID dispositioned; the order for the Admin decided with the User | approved |
| User-facing documentation | yes | Technical Writer | `docs/model-considerations.md`, `docs/getting-started.md`, and `docs/operations.md` updated and re-synced (`91b4212`) to match `SYSP_REQ_SETUP_ACTORS` (`2e1e95e`) and `docs/Syspilot Contracts/setup.md` (`48b41d4`); `SYSP_DOC_MODEL_RECOMMENDATION` includes `SYSP_REQ_SETUP_ACTORS`; confirmed by Architect and Developer (`CONSULTRESPOND` on `91b4212`); strict clean Sphinx build, target seeded-copy `-W` build, and 273 tests pass | complete |
| Example sync | yes | Technical Writer | Audited `docs/Example Actors/`, `docs/Example Contracts/`, and `docs/Example Ontology/`: no example surface changes because Setup stays in `docs/Syspilot Contracts/setup.md` and `SYSP_REQ_ADMIN` / `SYSP_REQ_TECHNICAL_WRITER` govern only post-Setup `model:` changes after User agreement (confirmed by Architect); strict clean Sphinx build passes | complete |
| Implementation and unit verification | yes | Developer | `docs/Syspilot Contracts/setup.md` and the tests that read it are current; commands and results recorded | complete |
| Acceptance test design and results | not applicable: Quality reviews the Markdown process artifacts and the automated checks directly | Tester | Requirement tests written and run by the Tester, with their commands and results, and the means for User validation trace to the intended outcome | not applicable |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; current verification judgment is `proceed` and no open quality issue remains | complete |
| User validation and approval | yes | User | User accepted in chat on 2026-11-27 at 20:50 and reported a successful Setup in a new project that day; see User Validation And Approval for evidence limits | accepted |
| Closure decision | yes | Project Manager | Live adoption evidence and remaining verification limit recorded; combined integration checked | complete |

## Architecture And Specification

**Status:** approved

### Affected Artifacts

Impact query: `get_need_links.py SYSP_REQ_SETUP_ACTORS --direction both --depth 1 --flat --no-build`, reporting `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`, `SYSP_REQ_SETUP`, `SYSP_US_SETUP` and `SYSP_VC_SETUP_ACTORS_1` to `_8`.

| Artifact | Change | Rationale |
|---|---|---|
| `SYSP_REQ_SETUP_ACTORS` | changed | Setup writes `model: Claude Sonnet 5.5` into the agent files of the Technical Writer and the Admin before creating them, only on adoption; no other line; pre-existing Actor unchanged; fallback after creation; evidence per line |
| `SYSP_VC_SETUP_ACTORS_9` | new | Verifies the two lines on adoption, none on a decline, no other line, a pre-existing agent file unchanged |
| `SYSP_VC_SETUP_ACTORS_1` to `_8` | unchanged | Creation, paths, scan, discovery and session settings are not touched; the Actor creation call, `summary` and `initialMessage` rules stay |
| `SYSP_REQ_SETUP`, `SYSP_US_SETUP` | unchanged | The parent and story cover Actor creation; the model lines refine the Actor requirement only |
| `SYSP_REQ_ADMIN`, `SYSP_REQ_TECHNICAL_WRITER` | unchanged | They govern later changes to `model:` lines after the User agreed a changed recommendation; Setup's initial lines are not such a change |
| `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS` | unchanged by me | The Technical Writer decides in its rows whether `docs/getting-started.md` (line 143: "Setup changes no agent file's `model:` line") and `docs/operations.md` need the change |
| `docs/Syspilot Contracts/setup.md` | for the Developer | Wording below; the clause at line 69, the inventory row of the guide (line 81, "no agent file changed"), Actor setup step 2, Transfer step 4 and the Evidence Summary row `Model Considerations` |
| `docs/model-considerations.md` (`Adoption During Setup`) | for the Technical Writer | Says that Setup sets the two lines and no other |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Line 69 clause | Confirmed with the User on 2026-11-24: only the clause "Setup changes no `model:` line of any agent file" is replaced; the rest of the adoption paragraph stays |
| Condition: only on adoption | Decided by the User on 2026-11-24 (in chat): Setup sets the lines only when the User adopts the guide, because the two Actors then work by the Considerations. **Tension for the Project Manager:** the approved Goal and Value say Setup sets the lines without condition, and the observed Haiku 4.5 problem arises without adoption too; I raised this and the User kept adoption as the condition. With a decline the Admin runs on the environment default |
| Order for the Admin: before creation | `jarvis_createActor` has parameters `name`, `summary` and `initialMessage` only, and no model parameter (Jarvis Core 0.34.0 `package.json`). Reason it works: Jarvis creates `.github/agents/<Name>.agent.md` through `ensureActorAgent`, and for an existing agent file of the same name it changes only an empty `description` and the two instruction lines and keeps the other front matter, so a `model:` line written before the creation is kept and the first session, which `initialMessage` or auto-open starts, already runs on it (`actorAgent.ts`, `_ensureActorAgent`, read in source and not run). Writing after creation would reach the Admin only at its next session start. Setup writes the file with `name: "<Actor name>"` and `model: Claude Sonnet 5.5`; Jarvis adds the description and the two lines |
| Fallback | Settled with the User on 2026-11-27 after the Admin and the Developer found the earlier wording contradictory (`SYSP_REQ_SETUP_ACTORS`, commit 2e1e95e). Read-back and add only when the guide is adopted, the Actor is created in this Setup (by Jarvis or manually; the before scan named no such Actor) and its agent file lacks a `model:` line afterwards, including a file that existed without its Actor; the line is added before the Technical Writer receives its task and the record states that it applies from the next session start. An existing `model:` line is never replaced, an Actor that existed before Setup keeps its agent file, and a decline writes nothing; each result is recorded. This differs from the Developer's proposal (the file also absent in the before scan): the User chose to complete a file that exists without its Actor |
| Verification limit | The source reading is not a run; the Tester or Quality shows in a real adopting Setup that the line survives creation and the first Admin session uses it. If it does not, the fallback applies and the specification stays valid |
| Wording for the Developer in `setup.md` | Line 69: replace "that Setup changes no `model:` line of any agent file and pre-approves no later model switch" with a statement that, so that the Technical Writer and the Admin can carry out the guide, Setup sets the `model:` line of exactly their agent files to `Claude Sonnet 5.5` before creating them, sets no other `model:` line, and pre-approves no later model switch. Line 81: replace "no agent file changed" with "only the `model:` lines of the Technical Writer and the Admin agent files changed". Evidence row `Model Considerations` records each line, its file and result |
| Strict build | `python docs/docs-build.py clean`: build succeeded, 0 warnings |

## Infrastructure Impact

**Status:** complete

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| Agent files and Jarvis | Adoption introduces a model field for Actors created during Setup; existing Actor files and existing model lines are protected | In the locally installed Jarvis Core 0.35.1, `out/engine/actors/actorAgent.js` discovers existing agent files by name and retains other front matter while adding a description and restoring Jarvis body lines. This source inspection does not establish which extension version hosts a future Setup, that a file is discovered in every environment, or that its first session uses the selected model |
| Setup procedure and generated script | The executor must apply the adoption and preservation decisions when generating and running Setup | `docs/Syspilot Contracts/setup.md` is an instruction to generate a release-specific script, not a shipped implementation. Architect settled the conflicting fallback with the User in `2e1e95e`; Developer aligned Actor setup step 2 in `48b41d4`: only on adoption, for an Actor created in this Setup, add a missing line and never replace an existing one; an existing Actor is untouched. `uv run python -m unittest tests.test_setup_contract_feedback.ActorCreationTests.test_model_lines_are_set_only_on_adoption_for_the_two_actors` passes; this checks wording, not execution |
| Model identifier and live behavior | The literal `Claude Sonnet 5.5` and first-session selection depend on the target host's model inventory and harness | VS Code's [custom agent reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference#_model-preferences) directs use of identifiers from completions for the intended harness and notes model preferences can be overridden. No adopting Setup or first-session model-selection run was performed here; the recorded text tests do not demonstrate either. Quality must assess the resulting evidence against the observable outcome |
| Workflow and environment configuration | No workflow or dependency file changed in this Change | `git diff --name-status development...HEAD -- .github/workflows docs/requirements.txt` reports no changes; that does not establish the target host's model availability or configuration |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| `docs/model-considerations.md` | `SYSP_DOC_MODEL_RECOMMENDATION` | `SYSP_REQ_TECHNICAL_WRITER`, `SYSP_REQ_ADMIN`, `SYSP_REQ_SETUP_ACTORS` | complete |
| `docs/getting-started.md` | `SYSP_DOC_GETTING_STARTED` | `SYSP_REQ_SETUP_ACTORS` (already included alongside existing Setup requirements) | complete |
| `docs/operations.md` | `SYSP_DOC_OPERATIONS` | `SYSP_REQ_SETUP_ACTORS` (already included alongside existing Setup/Release requirements) | complete |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| `docs/model-considerations.md`, `docs/getting-started.md`, `docs/operations.md`, `docs/syspilot/documentation/index.rst`, and `Example sync` disposition | Architect | Do the updated user guides, `SYSP_DOC_MODEL_RECOMMENDATION` `:includes: SYSP_REQ_SETUP_ACTORS`, and the `Example sync` no-change disposition match `SYSP_REQ_SETUP_ACTORS` and `SYSP_VC_SETUP_ACTORS_9` (including the settled fallback at `2e1e95e`)? | `CONSULTRESPOND` on 2026-11-24 (`4bd4fbb`/`eab328e`) and 2026-11-27 (`91b4212`): confirmed factual accuracy across all three guides, the `SYSP_REQ_SETUP_ACTORS` include on `SYSP_DOC_MODEL_RECOMMENDATION`, the `Example sync` disposition, and the re-synced fallback conditions |
| `docs/model-considerations.md`, `docs/getting-started.md`, `docs/operations.md` | Developer | Do the three guides match `docs/Syspilot Contracts/setup.md` (`8683abb` and fallback re-sync `48b41d4`)? | `CONSULTRESPOND` on 2026-11-27 (`4bd4fbb` and `91b4212`): confirmed factual consistency with `setup.md` including step 2's settled fallback; `docs/model-considerations.md` states `Claude Sonnet 5.5` as the bootstrap model written before role-table recommendations are agreed and names the `Model Considerations` Evidence Summary row of `.syspilot/setup-contract.md` |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/model-considerations.md` | Updated `## Adoption During Setup` (`4bd4fbb`, `db21d27`, `91b4212`) to state the adoption-only bootstrap `model: Claude Sonnet 5.5` written into `.github/agents/Technical Writer.agent.md` and `.github/agents/Admin.agent.md` before Actor creation when no such Actor existed before Setup, completing an agent file without its Actor only when `model:` is missing, never replacing an existing `model:` line, leaving pre-existing Actor files untouched, post-creation next-session fallback only on adoption for Actors created in this Setup, no write on decline, no pre-approval of later switches, and recording in the `Model Considerations` Evidence Summary row of `.syspilot/setup-contract.md` (with zero Syspilot-only relative links) | `uv run python docs/docs-build.py clean` (0 warnings); standalone target seeded-copy `sphinx -b html -W` check passed |
| `docs/getting-started.md` | Replaced `"Setup changes no agent file's model: line"` (`4bd4fbb`, `91b4212`) with the adoption-only `model: Claude Sonnet 5.5` rule, pre-creation ordering, agent-file-without-Actor and no-replace rules, pre-existing Actor preservation, adoption-only post-creation fallback, and decline behavior | `uv run python docs/docs-build.py clean` (0 warnings); `tests.test_setup_bootstrap_prompt` and `tests.test_acceptance_setup_feedback_2` passed |
| `docs/operations.md` | Added and re-synced (`4bd4fbb`, `91b4212`) the `Model Considerations` adoption/decline `model:` and fallback behavior under `Pristine Installation` | `uv run python docs/docs-build.py clean` (0 warnings); `tests.test_acceptance_setup_feedback_2` passed |
| `docs/syspilot/documentation/index.rst` | Added `SYSP_REQ_SETUP_ACTORS` to `:includes:` of `SYSP_DOC_MODEL_RECOMMENDATION` | `uv run python docs/docs-build.py clean` (0 warnings); `get_need_links.py SYSP_DOC_MODEL_RECOMMENDATION --direction both --depth 1 --simple --no-build` verified outgoing link |

## Example Sync

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Example Actors/`, `docs/Example Contracts/`, `docs/Example Ontology/` | None required: Setup lives in `docs/Syspilot Contracts/setup.md` (not in `docs/Example Contracts/`), and `docs/Example Actors/Admin.md` plus `docs/Example Actors/Technical Writer.md` describe only post-Setup `model:` changes after User agreement under `SYSP_REQ_ADMIN` and `SYSP_REQ_TECHNICAL_WRITER` | `uv run python docs/docs-build.py clean` (0 warnings); full suite `uv run python -m unittest discover -s tests -v` (273 tests OK, including `tests.test_acceptance_setup_examples`) |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Wording | Followed the Architect's Decisions table: lines 69 and 81 reworded, Actor setup step 2 writes the two agent files (`name`, `model: Claude Sonnet 5.5`) before creation only on adoption, with a post-creation read-back and fallback; Transfer step 4 states the Admin file is written first | none | Spec in `SYSP_REQ_SETUP_ACTORS`. Source reading, not a run: that Jarvis keeps the line is for the Tester or Quality to show in an adopting Setup |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Syspilot Contracts/setup.md` | clause, inventory row, Actor setup step 2, Transfer step 4 | strict docs build passed |
| `tests/test_setup_contract_feedback.py` | new test for the two-Actor, adoption-only `model:` lines | full suite 273 tests passed |
| `docs/Syspilot Contracts/setup.md` step 2 (fallback re-sync, 48b41d4) | pre-write only when the before scan names no Actor, never replaces a `model:` line; read-back only on adoption for Actors created in this Setup, never for pre-existing Actors or on decline | `test_setup_contract_feedback` extended; strict build and full suite passed |

## Quality Review

**Status:** complete

**Current judgment:** proceed

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Strict build and full test suite | Whole repository at `bd3d590` | `python docs/docs-build.py clean` OK; `python -m unittest discover -s tests`: 273 tests OK. Re-run because the recorded counts come from earlier commits than the final fallback re-sync | None | Browser rendering not exercised |
| MECE and Trace | `SYSP_REQ_SETUP_ACTORS`, same-document peers, both directions, depth 2 | `analyze_mece.py` and `analyze_trace.py`: no findings, no unresolved targets | None | Semantic content review only by reading; structured coverage data unavailable |
| Reading of `setup.md`, requirement, `SYSP_VC_SETUP_ACTORS_9`, guides and new test | `git diff development...HEAD` | Step 2, Transfer step 4, the inventory row, the requirement and the verification criterion state the same adoption-only, before-creation rule with the settled fallback | None blocking. The read-back in step 2 is placed before the Technical Writer's task, while the Admin is created later in Transfer; where the Admin's read-back happens is not stated | Wording is checked by text tests, not executed |
| Jarvis source for the pre-written file | `enthali.jarvis-core-0.35.1` `out/engine/actors/actorAgent.js` | An existing agent file keeps its front matter; only an empty `description` and the two Jarvis lines are added | None | Source reading, not a run; the extension version hosting a future Setup is not established |
| Evidence references and handover stamps | Contract rows against `development..HEAD` | Developer row of Implementation cites `d2cefd7` for the `setup.md` fallback re-sync, which is the Architect's Contract commit; the Developer's change is `48b41d4`. Log stamps of the Architect, Developer, Technical Writer and Admin rows are at or before their commits; the Project Manager's 01:17 row is later than its commit `92428a9` (01:16:56) | Wrong commit reference in a Developer row; corrected to `48b41d4` at `8c6eb3c`, which changes only that cell and the log. Log stamps of the Architect, Developer, Technical Writer and Admin rows are at or before their commits; the Project Manager's 01:17 row is later than its commit `92428a9` (01:16:56), passed on to the closure | None |
| Live adopting or declining Setup, first Admin session model | Observable Outcome bullet 2 | Not run: no Setup run and no Jarvis creation tool are available to Quality; the Tester gate is `not applicable` | Limit recorded, not accepted by Quality as evidence | The outcome "the Admin's first session starts on that model" is shown only by a live adopting Setup in a fresh project. The Contract's Closure item "The observable outcome is demonstrated" and the User's validation are where it is shown; a result that differs applies the fallback, and the specification stays valid |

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

**Decision and evidence:** The User wrote "accepted" in chat on 2026-11-27 at 20:50 after the Project Manager presented Quality's `proceed` judgment and its evidence limits. When asked for live evidence, the User reported that Setup worked in a new project that day and referred to GitHub issues #63 and #64 for the two reported Setup findings. The report does not name the Setup revision or separately confirm the two agent-file values, the first Admin session's model, or a run that declined the guide.

On 2026-11-28 the User ran Setup in `sypTest` with `v0.12.0-rc.1` (`782ac57`, the combined model and seed revision) and adopted the guide. The Project Manager read `model: Claude Sonnet 5.5` in both agent files after Setup. The User directly confirmed that the first Admin session started with Claude Sonnet 5.5. The decline path was not exercised.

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

**Final outcome:** Integrated with `coding-guidelines-and-actor-seeds` at `1482046`. The live adopting run confirmed both bootstrap model lines and the actual first Admin session model. The decline path is covered at the Setup-instruction level, not by a live run; on 2026-11-28 the User said no second installation was needed, and Quality's consultation on the combined revision supported closure (strict build with zero warnings and 303 tests passed). The original PM handoff time was corrected to the minute of commit `92428a9`. Statistics: `.syspilot/stats/setup-actor-models-stat.md`.
