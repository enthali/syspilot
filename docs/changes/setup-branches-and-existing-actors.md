# Change Contract: setup-branches-and-existing-actors

**Status:** closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-05<br>
- **Operation Mode**: unattended

- **unattended** - the user is not reachable. When unsure, the actor flags `USER REVIEW REQUIRED` in this document, takes the simplest KISS path that is cheapest to reverse or amend, and keeps the change moving. The PM reviews flagged points once reachable again; decision ownership remains with the actor that made the decision.

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-05 | 06:56 | Project Manager | Architect | User authorized unattended start for #63 + #64 on top of `feature/modular-setup` (`0145b51`); `USER REVIEW REQUIRED` flagged on Contract release and base branch. Handing over for specification and architecture impact analysis. |
| 2026-12-05 | 07:00 | Architect | Admin | Added `SYSP_REQ_SETUP_BRANCHES` (`SYSP_VC_SETUP_BRANCHES_1..2`) and updated `SYSP_REQ_SETUP_INSTALLATION`, `_CONTINUATION_REQUEST`, `_ACTORS` (`_VC_5`, new `_VC_11`), `_NAMING` (`_VC_4`), and `_HANDOFF` (`_VC_1`, `_VC_3`) for #63 and #64; strict build passed with 0 warnings. Handing to Admin for Infrastructure Impact assessment. |
| 2026-12-05 | 07:02 | Admin | Architect | Assessed release workflow, Git topology and Jarvis messaging; Architect confirmed clarification is needed for Admin path timing, remote-only branches and onboarding evidence. Infrastructure assessment remains pending that clarification. |
| 2026-12-05 | 07:03 | Architect | Admin | Clarified all three items in `req_setup.rst`: deferred pre-existing Admin path comparison until `<Project name>` and `Admin.md` are resolved (`SYSP_REQ_SETUP_CONTINUATION_REQUEST`, `_ACTORS`, `_VC_11`), three-state `{integration branch}` handling preserving remote-only history (`SYSP_REQ_SETUP_BRANCHES`, `_VC_1`), and onboarding send evidence bounded to queued/sent without claiming self-update (`SYSP_REQ_SETUP_ACTORS`, `_VC_11`); strict build 0 warnings. Returning for Infrastructure row closure. |
| 2026-12-05 | 07:03 | Admin | Developer | Completed infrastructure assessment; the specification addresses the timing, remote branch and queue evidence findings. Live target Git and Jarvis behavior remain unverified. |
| 2026-12-05 | 07:09 | Developer | Technical Writer | Implemented #63 and #64 in both Setup Contracts with tests; full suite and strict build pass. Documentation and Example sync open; no Example file is required by this change beyond your judgment. |
| 2026-12-05 | 07:12 | Technical Writer | Tester | Documented branch topology and pre-existing Actor onboarding. Architect confirmed the guides and no-change example assessment; strict build and 145 focused tests passed. No live Setup was run. |
| 2026-12-05 | 07:17 | Tester | Quality | Wrote 31 acceptance tests, 48 mutants killed, 421 tests and strict build pass. Live Git and Jarvis untested. |
| 2026-12-05 | 07:20 | Quality | Tester | Revise: Tester row time 07:20 is later than commit ce12b37 (07:17:30). Build and 421 tests pass; rest of review pending the corrected revision. |
| 2026-12-05 | 07:20 | Tester | Quality | Corrected my 07:17 row time to the clock at ce12b37; no other change. |
| 2026-12-05 | 07:21 | Quality | User | Proceed. Build, 421 tests, MECE and Trace clean; live Git and Jarvis behaviour not observed. |
| 2026-12-05 | 11:33 | User | Project Manager | User approved and accepted the verified outcome (including unattended Contract release and integration after modular-setup) for Closure. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User agreed on the combined scope for #63 and #64 on 2026-11-27, authorized `unattended` start on 2026-12-04, and confirmed starting immediately after `process-change-and-release-notes` on top of `feature/modular-setup` on 2026-12-05 (`USER REVIEW REQUIRED` on final Contract wording at User validation).

### Goal

Close two Setup usability gaps reported in GitHub #63 and #64 on top of the modular two-Contract Setup (`setup.md` Bootstrap + `setup-admin.md` Admin Setup):

1. **Branch topology discovery, creation, and placeholder binding (#63, Variant A):** Setup detects existing local/remote trunk branches (`main`, `master`, `development`, `develop`, etc.), confirms `{release branch}` and `{integration branch}` with the User, defaults `{integration branch}` to `development` (creating it from `{release branch}` if absent, while allowing explicit single-branch mode), merges the Setup branch into `{integration branch}` so `{release branch}` stays clean for releases, records both branch names in `.syspilot/project.toml`, the Setup record, and the PM handoff, and substitutes `{integration branch}` and `{release branch}` when seeding `change.md` (and `release.md` when selected).
2. **Kernel-compliant onboarding of pre-existing Jarvis Actors (#64):** When a target Actor already existed before Setup (`created: false`), Setup inspects its `context.md` read-only against that role's expected starter references from `docs/Example Actor Memory Seeds/` (role-specific since v0.12.0 — only `Project Manager` requires the Contract-registry pointer; other roles carry their role card and coding-guidelines pointers where applicable), surfaces any missing references to the User without overwriting another Actor's memory directly, includes missing Admin starter paths in the Bootstrap continuation request when `Admin` pre-existed so `Admin` self-updates its own `context.md`, and sends a consented onboarding message naming the missing starter paths to other pre-existing target Actors so each owning Actor can self-update.

### Value

- Adopters installing Syspilot into a single-trunk repository (`main` or `master` only) get a clean `development` integration branch (or an explicit single-branch choice) and ready-to-use seeded Contracts with concrete branch names instead of literal `{integration branch}` / `{release branch}` placeholders.
- Adopters who already created an `Admin` or other Jarvis Actors before running Setup are no longer left with silently unconfigured Actors missing their role-card or Contract-registry pointers, while strictly respecting the Jarvis Actor Kernel's single-owner memory rule.

### Scope

- Product specifications and verification criteria for Setup branch topology, Contract placeholder substitution, and pre-existing Actor onboarding (`docs/syspilot/requirements/` and related user stories).
- Canonical Setup Contracts (`docs/Syspilot Contracts/setup.md` and `docs/Syspilot Contracts/setup-admin.md`) and `.syspilot/project.toml` schema/documentation where confirmed branch names are recorded.
- Seeded Contract handling (`docs/Example Contracts/change.md` and `docs/Example Contracts/release.md` placeholder verification/binding rules in Setup, plus any Example Sync alignment).
- User-facing documentation (`docs/getting-started.md`, `docs/operations.md`, `docs/branching.md`, or other guides identified by impact analysis).
- Unit and acceptance tests verifying branch discovery/confirmation/creation, single-branch mode, placeholder substitution, read-only inspection of pre-existing Actors against role-specific starter seeds, and Kernel-compliant self-update requests.

### Observable Outcome

- `setup.md` and `setup-admin.md` specify and verify:
  - trunk branch discovery, explicit User confirmation of `{release branch}` and `{integration branch}` (default `development`, created from `{release branch}` if absent; single-branch mode on explicit User choice), Setup merge into `{integration branch}`, persistence of both branch names in `.syspilot/project.toml`, the Setup record, and the PM handoff, and concrete substitution of `{integration branch}` and `{release branch}` in seeded `change.md` and `release.md`;
  - read-only inspection of every pre-existing (`created: false`) target Actor's `context.md` against its role-specific starter references, explicit surfacing of gaps to the User, inclusion of missing Admin starter paths in the Bootstrap continuation request for a pre-existing `Admin`, and consented onboarding messages for other pre-existing target Actors with missing references, with no direct overwrite of another Actor's `context.md`.
- Strict documentation build (`python docs/docs-build.py clean`) passes with 0 warnings and the full test suite passes.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User authorized unattended start on 2026-12-04 and confirmed on 2026-12-05 (`USER REVIEW REQUIRED` on Contract wording at User validation; accepted on 2026-12-05) | approved (unattended; USER REVIEW REQUIRED) |
| Version control | yes | Project Manager | Branch `feature/setup-branches-and-existing-actors` created from `feature/modular-setup` at `0145b51`; squash-integrated into `development` at `9f7eccb` after `modular-setup` (`5576750`) | merged |
| Infrastructure impact | yes | Admin | Release workflow and source packaging assessed; no changes identified. Git topology and Jarvis evidence limits are recorded | complete |
| Product specification and architecture decisions | yes | Architect | Added `SYSP_REQ_SETUP_BRANCHES` (`SYSP_VC_SETUP_BRANCHES_1..2`), added `SYSP_VC_SETUP_ACTORS_11`, and updated `SYSP_REQ_SETUP_INSTALLATION`, `_CONTINUATION_REQUEST`, `_ACTORS`, `_NAMING`, and `_HANDOFF` in `req_setup.rst`; dispositioned all impact candidates; strict build 0 warnings | approved |
| User-facing documentation | yes | Technical Writer | Getting Started, Operations, Branching, and their Need links are updated; Architect factual review and strict build passed | complete |
| Example sync | yes | Technical Writer | Existing placeholders and role-specific seeds match Setup; no example edits or role-card deviations needed | complete |
| Implementation and unit verification | yes | Developer | Changed artifacts and durable technical decisions are linked; the Developer wrote and ran the unit tests, and their commands and results are recorded | complete |
| Acceptance test design and results | yes | Tester | Requirement tests written and run by the Tester, with their commands and results, and the means for User validation trace to the intended outcome | complete |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; current verification judgment is `proceed` and no open quality issue remains | complete |
| User validation and approval | yes | User | User approved and accepted the verified outcome on 2026-12-05 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, checkout statistics run, and squash integration at `9f7eccb` recorded | complete |

## Architecture And Specification

**Status:** approved

### Affected Artifacts

Built with the project's impact skill after a clean build.

Impact queries:
- `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_SETUP_INSTALLATION --direction both --depth 1 --flat --no-build`
- `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_SETUP_ACTORS --direction both --depth 1 --flat --no-build`
- `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_SETUP_HANDOFF --direction both --depth 1 --flat --no-build`
- `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_SETUP_NAMING --direction both --depth 1 --flat --no-build`

| Artifact | Change | Rationale |
|---|---|---|
| `SYSP_REQ_SETUP_BRANCHES`, `SYSP_VC_SETUP_BRANCHES_1..2` (`docs/syspilot/requirements/req_setup.rst`) | Added (not in pre-edit query) | Specifies local/remote trunk discovery, User confirmation of `{release branch}` and `{integration branch}` (default `development`, created from `{release branch}` if absent; explicit single-branch mode), Setup merge into `{integration branch}`, persistence in `.syspilot/project.toml`, `.syspilot/setup-admin-contract.md`, and PM handoff, and `{integration branch}` / `{release branch}` substitution in seeded `change.md` and `release.md` |
| `SYSP_REQ_SETUP_INSTALLATION` (`docs/syspilot/requirements/req_setup.rst`) | Updated | Reconciles seeded-copy identity rule with the declared `{integration branch}` / `{release branch}` substitution in `change.md` and `release.md`, and adds `release_branch` / `integration_branch` to `.syspilot/project.toml` |
| `SYSP_REQ_SETUP_NAMING`, `SYSP_VC_SETUP_NAMING_4` (`docs/syspilot/requirements/req_setup.rst`) | Updated | Clarifies that no project-name substitution occurs and all seeded files remain byte-identical except the confirmed branch-placeholder bindings in `change.md` and `release.md` |
| `SYSP_REQ_SETUP_HANDOFF`, `SYSP_VC_SETUP_HANDOFF_1`, `_3` (`docs/syspilot/requirements/req_setup.rst`) | Updated | Merges Setup branch into confirmed `{integration branch}` (keeping `{release branch}` untouched when distinct) and includes both confirmed branch names in the PM handoff message |
| `SYSP_REQ_SETUP_CONTINUATION_REQUEST`, `SYSP_VC_SETUP_CONTINUATION_4` (`docs/syspilot/requirements/req_setup.rst`) | Updated | Includes missing Admin starter-path context and self-update instruction in the Bootstrap continuation request when `Admin` already existed before Bootstrap |
| `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_5`, `SYSP_VC_SETUP_ACTORS_11` (`docs/syspilot/requirements/req_setup.rst`) | Updated / Added | Specifies read-only inspection of every pre-existing (`created: false`) target Actor's `context.md` against role-specific starter seeds, surfacing gaps without direct overwrite, Admin self-update for pre-existing Admin, and User-consented onboarding messages (or manual paths without consent) for other pre-existing target Actors with missing references |
| `SYSP_REQ_SETUP`, `SYSP_US_SETUP`, `SYSP_VC_SETUP_INSTALLATION_1..6`, `SYSP_VC_SETUP_ACTORS_1..4`, `_6..10`, `SYSP_VC_SETUP_NAMING_1..3`, `_5..7`, `SYSP_VC_SETUP_HANDOFF_2` | Unchanged | Existing top-level Setup contract, naming validation, Actor creation, and ontology feedback criteria remain valid |
| `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_BRANCHING`, `SYSP_DOC_PRODUCT_MODEL`, `SYSP_DOC_UPGRADE`, `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_MODEL_RECOMMENDATION` (`docs/syspilot/documentation/index.rst` and linked guides) | Technical Writer to assess/update | Document branch topology discovery/creation/binding and pre-existing Actor onboarding in `getting-started.md`, `operations.md`, and `branching.md`; add `SYSP_REQ_SETUP_BRANCHES` to the relevant `doc` Needs' `:includes:` |
| `docs/Syspilot Contracts/setup.md`, `docs/Syspilot Contracts/setup-admin.md` | Developer to update (not in query) | Implement #63 branch discovery/confirmation/creation, `.syspilot/project.toml` branch fields, `change.md`/`release.md` placeholder substitution, Phase 6 merge to `{integration branch}`, Phase 7 PM handoff branch names, and #64 read-only pre-existing Actor inspection, pre-existing Admin continuation self-update, and consented onboarding messages |
| `docs/Example Contracts/change.md`, `docs/Example Contracts/release.md`, `docs/Example Actors/` | Technical Writer (`Example sync`, not in query) | Verify `{integration branch}` and `{release branch}` placeholders in Example `change.md` (3 occurrences) and `release.md` (16 occurrences) stay clean and consistent with Setup substitution |
| `tests/test_setup_contract_feedback.py`, `tests/test_acceptance_setup_feedback_2.py`, `tests/test_acceptance_coding_guidelines_seeds.py`, `tests/test_acceptance_setup_examples.py` | Developer / Tester (not in query) | Update seeded-copy assertions for `change.md`/`release.md` branch substitution and add unit + acceptance tests covering #63 and #64 |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Branch discovery, confirmation, creation, and placeholder substitution live in Admin Setup (`setup-admin.md`), keeping Bootstrap (`setup.md`) minimal | Bootstrap only needs the Setup branch to commit `.syspilot/setup-contract.md` and hand off to Admin; Admin Setup owns `.syspilot/project.toml`, Contract seeding (`change.md`, `release.md`), Phase 6 merge, and Phase 7 PM handoff (`SYSP_REQ_SETUP_BRANCHES`) |
| Reconciled seeded-copy byte-identity with #63 branch substitution (`SYSP_REQ_SETUP_INSTALLATION`, `SYSP_REQ_SETUP_NAMING`, `SYSP_VC_SETUP_NAMING_4`) | Explicitly permits only `{integration branch}` and `{release branch}` substitution in seeded `change.md` and `release.md` (no project-name or other substitution); all other seeded files remain byte-identical to their example sources, avoiding contradiction between `SYSP_VC_SETUP_NAMING_4` and `SYSP_VC_SETUP_BRANCHES_2` |
| Kernel-compliant pre-existing Actor onboarding preserves single-owner memory (`SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_11`, `SYSP_REQ_SETUP_CONTINUATION_REQUEST`) | Setup inspects pre-existing target Actors' `context.md` read-only against role-specific seeds (only PM requires Contract registry; Developer/Tester/Quality require coding guidelines; all nine require role card) and never writes another Actor's `context.md`; pre-existing Admin self-updates via the Bootstrap continuation request once role cards are installed, and other pre-existing target Actors with missing references receive a User-consented onboarding message (or manual paths without consent) |
| Strict documentation build after specification edits | `python docs/docs-build.py clean`: `Schema validation completed with 0 warning(s)`, `build succeeded.` |
| Infrastructure-driven clarifications (Admin CONSULT, 2026-12-05) | (1) Deferred pre-existing Admin role-card path comparison until Admin Setup confirms `<Project name>` and installs `docs/<Project name> Actors/Admin.md`, with Bootstrap's continuation request carrying the deferred self-check instruction; (2) distinguished local, remote-only (track from remote ref, blocking if remotes disagree), and genuinely absent `{integration branch}` so remote history is preserved; (3) bounded consented onboarding send evidence to queued/sent without claiming completed self-update (`SYSP_REQ_SETUP_CONTINUATION_REQUEST`, `SYSP_REQ_SETUP_BRANCHES`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_BRANCHES_1`, `SYSP_VC_SETUP_ACTORS_11`; strict build 0 warnings) |

## Infrastructure Impact

**Status:** complete

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| Release workflow and packaging | No workflow or packaging change identified | `.github/workflows/release.yml` validates a checkout, runs the strict documentation build and full test suite, and publishes only on version-tag pushes; it has no fixed integration branch. `setup.md`, `setup-admin.md` and the example Contracts are tracked source files. No target-hosted release or source archive was tested. |
| Pre-existing Admin reference | Clarified in specification | The Admin role-card path depends on a project name confirmed only after Bootstrap. The revised `SYSP_REQ_SETUP_CONTINUATION_REQUEST` defers comparison and self-update until Admin Setup resolves and installs that path. |
| Remote branch discovery | Clarified in specification | The revised `SYSP_REQ_SETUP_BRANCHES` distinguishes existing local, remote-only and genuinely absent integration branches, preserving remote history and blocking when remotes disagree. Live target Git topology and merge behavior were not tested. |
| Onboarding messages | No Jarvis change identified; delivery is not completion | Installed Core 0.38.0 `actorMessageTools.js` resolves the calling Actor and destination, then appends to the queue and reports `Message queued`; this is not evidence that the recipient updated its memory. No live onboarding or target-host version was tested. |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| Getting Started, Operations, Branching | `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_BRANCHING` | Added `SYSP_REQ_SETUP_BRANCHES`; Getting Started and Operations already link `SYSP_REQ_SETUP_ACTORS` | Updated |
| Product Model, Upgrade, Customization, Model Considerations | Existing `doc` Needs unchanged | No claim about branch binding on pristine Setup or existing Actor onboarding that needs correction | No change |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| Getting Started, Operations, Branching | Architect | Do the guides distinguish topology and branch binding from the Git integration step, and consented message send from completed memory update? | `CONSULTRESPOND` for `0d28d22`: confirmed the guides, Need links, and no-change example assessment against the approved requirements; clarified one pronoun in Getting Started as suggested |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| Getting Started, Operations, Branching, and documentation ownership map | Documented branch confirmation, default and explicit single-branch choice, remote history, binding and records, and role-specific onboarding without direct edits to another Actor's memory | `python docs/docs-build.py clean` and 145 targeted Setup and example tests passed; no live Git or Jarvis run |

## Example Sync

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| Example Change and Release Contracts | Verified all 3 Change and 16 Release branch placeholders use the exact names Setup substitutes. Keep examples generic; binding is a Setup copy rule. | Focused Setup and example checks passed |
| Example Actors, memory seeds, ontology | No change: existing role-specific seeds supply the references; onboarding and Git topology stay in Setup. No new role-card deviation. | Compared against Setup branching and Actor setup requirements |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

Record implementation decisions that remain relevant to understanding or maintaining the outcome. The evidence explains why the chosen approach fits better than the relevant alternatives.

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Pre-existing Actor onboarding | Admin Setup reads each pre-existing Actor's `context.md` only, and sends one onboarding message only with User consent; the pre-existing Admin self-checks through Bootstrap's continuation request. | Setup writing the memory itself; Bootstrap comparing the Admin path | `context.md` belongs to its Actor, and the Admin path is unresolved before the project name is confirmed. |
| Branch binding | Only the two branch placeholders are substituted when seeded `change.md` and `release.md` are copied; the Integrity gate allows exactly that. | Substituting in every seeded file; a new template engine | Keeps all other bytes identical and the verification rule checkable. |
| Remote-only integration branch | Create a local tracking branch from the remote reference; block when remotes disagree. | Create from `{release branch}` | Preserves existing history. |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Syspilot Contracts/setup-admin.md` | Branch Topology section and Phase 1 step 9, branch names in project.toml and the handoff, seeded-copy exception, Phase 6 merge into `{integration branch}`, pre-existing Actor step 7, reconciled message wording, new Evidence rows | Full suite and strict docs build, see below |
| `docs/Syspilot Contracts/setup.md` | Continuation request instruction for a pre-existing Admin | Same |
| `tests/test_acceptance_modular_setup.py`, `tests/test_setup_contract_feedback.py` | Three assertions updated to the new wording; `BranchTopologyAndExistingActorTests` added | `python -m unittest discover -s tests`: 390 tests, OK; `python docs/docs-build.py clean`: 0 warnings. Live Git and Jarvis behaviour untested. |

## Acceptance Testing

**Status:** complete

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Spec Needs carry the branch topology and onboarding wording and stay consistent with the Setup Contracts | `SYSP_REQ_SETUP_BRANCHES`, `SYSP_VC_SETUP_BRANCHES_1`/`_2`, `SYSP_VC_SETUP_ACTORS_11`, `_INSTALLATION`, `_NAMING`, `_HANDOFF`, `_CONTINUATION_REQUEST` | pass | `SpecificationTraceTests` in `tests/test_acceptance_setup_branches_actors.py` |
| Placeholders `{integration branch}` / `{release branch}` exist only in the real `change.md` and `release.md`; binding replaces them and nothing else | `SYSP_VC_SETUP_BRANCHES_2` | pass | `PlaceholderBindingTests` on the real example sources |
| Branch topology: local, remote-only, absent; blockers for diverging remotes and missing release branch; names checked; toml fields; merge target; handoff and Evidence rows | `SYSP_VC_SETUP_BRANCHES_1`, `_HANDOFF` | pass | `BranchTopologyTests` |
| Pre-existing Actors: read-only inspection, consent before messaging, queued/sent only, Admin self-update left to Bootstrap, role-to-reference mapping matches the real seeds | `SYSP_VC_SETUP_ACTORS_5`, `_11`, `_CONTINUATION_REQUEST` | pass | `PreExistingActorTests` |
| Guides state the same topology and onboarding rules | `SYSP_REQ_SETUP_BRANCHES` | pass | `GuideTests` |

Commands: `python -m unittest tests.test_acceptance_setup_branches_actors` (31 tests, OK); `python -m unittest discover -s tests` (421 tests, OK); `python docs/docs-build.py clean` (0 warnings).

Mutation check: 48 mutants over the Setup Contracts, requirement text, guides, doc includes, example Contracts and seeds; all killed after tightening two assertions (default `development` branch, exact binding sentence). Two mutants were no-ops or touched an unasserted link and are not counted.

Untested: Setup Contracts are Markdown executed by an Admin, so no program runs them. No live Git topology, remote-only branch, `git ls-remote`, merge, Jarvis message delivery or Admin self-update was run. The Developer's wording tests in `tests/test_acceptance_modular_setup.py` are not repeated.

User validation: run Setup against a repository with a remote-only integration branch and one pre-existing Actor, and check the Evidence Summary rows `Branch topology` and `Pre-existing Actors`.

**Status:** pending

**Current judgment:** pending

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Strict build and full test suite | Whole repository at `ce12b37` (content unchanged since; `5d81af1` edits only the log) | `python docs/docs-build.py clean`: 0 warnings; `python -m unittest discover -s tests`: 421 tests OK | None | None |
| MECE and Trace | `SYSP_REQ_SETUP_BRANCHES`, `_ACTORS`, `_INSTALLATION`, `_HANDOFF`, `_NAMING`, `_CONTINUATION_REQUEST` | Same-document MECE and Trace depth 2: no findings; `setup-admin.md` carries the branch placeholders, three integration-branch states and handoff wording the requirement names | None | Tools do not review meaning; spec text not read line by line |
| Handover stamps | Log rows against their commits | The earlier Tester stamp defect is fixed at `5d81af1`; all rows are at or before their commits | None | None |
| Live Git and Jarvis behaviour | Observable Outcome | Not run: Tester and Admin record no live branch topology or onboarding run | None | Stated limit, not evidence of User acceptance |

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

**Decision and evidence:** Accepted by the User on 2026-12-05 (`approved`), including the `USER REVIEW REQUIRED` unattended Contract release and integration onto `development` after `modular-setup`, with the documented limit (no live Git topology or Jarvis onboarding run observed).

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

**Final outcome:** Accepted by the User on 2026-12-05 and squash-integrated into `development` at `9f7eccb` (`feat: setup-branches-and-existing-actors`). Setup now discovers and confirms `{release branch}` and `{integration branch}` (with three-state integration branch handling, `.syspilot/project.toml` + handoff persistence, and seeded Contract placeholder substitution) and performs Kernel-compliant read-only inspection and self-update/consented onboarding for pre-existing Jarvis Actors. Checkout statistics record generated in `.syspilot/stats/setup-branches-and-existing-actors-stat.md`.
