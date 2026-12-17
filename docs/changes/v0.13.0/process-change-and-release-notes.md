# Change Contract: process-change-and-release-notes

**Status:** closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-05<br>
- **Operation Mode**: autonomous

- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-05 | 06:34 | Project Manager | Architect | User approved Contract release; handing over for specification and architecture impact analysis. |
| 2026-12-05 | 06:37 | Architect | Developer | Updated specifications for `Process Change` (`us_process_maintenance.rst`, `req_process_maintenance.rst`, `req_examples.rst`) and release-notes scope (`SYSP_REQ_RELEASE_INVENTORY` + `SYSP_VC_RELEASE_INVENTORY_3` in `req_release_contract.rst`); Need IDs kept stable for traceability; strict build passed with 0 warnings. Handing to Developer for canonical Contracts, Admin card, and unit tests. |
| 2026-12-05 | 06:40 | Developer | Technical Writer | Renamed Process Maintenance in the canonical setup.md, Admin card and index, and added the release-notes classification to the canonical release.md; tests updated. Example folder tests fail until the Example sync renames `process-maintenance.md` to `process-change.md` and updates the Example Admin card. |
| 2026-12-05 | 06:45 | Technical Writer | Tester | Updated the guides and examples, including release-notes classification. Architect factual review, the strict build, and 132 focused tests passed. |
| 2026-12-05 | 06:50 | Tester | Quality | Added 15 acceptance tests, 18 mutants killed; strict build and 334-test suite pass; no defects. |
| 2026-12-05 | 06:54 | Quality | User | Proceed. Build, 334 tests, MECE and Trace clean; no live Release run with the new column was observed. |
| 2026-12-05 | 06:55 | User | Project Manager | User accepted the verified outcome for Closure. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User approved adopting the Jarvis upstream proposal (rename `Process Maintenance` to `Process Change` and exclude Process Change and purely internal Changes from user-facing release notes) on 2026-12-05.

### Goal

1. Rename the `Process Maintenance` Contract process (`process-maintenance.md`, instances `process-maintenance-{name}.md`) to `Process Change` (`process-change.md`, instances `process-change-{name}.md`) across Syspilot specifications, Contracts, Examples, documentation, and tests.
2. Update the Release process (`docs/Syspilot Contracts/release.md` and `docs/Example Contracts/release.md`) so Process Change contracts and purely internal Changes (with no user-facing product impact) stay in `Change Inventory` and are archived under `docs/changes/v{version}/`, while being excluded from user-facing release notes (`docs/releasenotes.md`), with Quality checking release-notes coverage only for user-facing entries.

### Value

`Process Change` fits naturally alongside `Change` and `Release` and matches everyday usage. Keeping Process Change contracts and purely internal Changes in the Release `Change Inventory` and archive preserves full traceability, while excluding them from `docs/releasenotes.md` keeps user-facing release notes focused on changes that matter to adopters and prevents unnecessary release-notes churn during Quality review.

### Scope

- Product specifications and verification criteria for the Process Change process, Example Contracts, and Release process (`docs/syspilot/`).
- Canonical Release and Setup Contract processes and Syspilot role cards (`docs/Syspilot Contracts/release.md`, `docs/Syspilot Contracts/setup.md`, `docs/Syspilot Actors/Admin.md`).
- Example Contracts and Example Actors (`docs/Example Contracts/process-maintenance.md` renamed to `docs/Example Contracts/process-change.md`, `docs/Example Contracts/index.md`, `docs/Example Contracts/release.md`, `docs/Example Actors/Admin.md`).
- User-facing documentation (`docs/customization.md`, `docs/methodology.md`, `docs/upgrade.md`, `docs/syspilot/documentation/index.rst`, and any related guide pages identified by impact analysis).
- Automated acceptance and unit tests covering Process Change naming, Example Contracts, Setup contract-list references, and Release process release-notes coverage rules.

### Observable Outcome

- The process is consistently named `Process Change` (`process-change.md`, instances `process-change-{name}.md`) in active specifications, Contracts, Examples, user-facing documentation, and tests (historical archived Change Contracts under `docs/changes/v*/` remain unchanged historical records).
- `docs/Syspilot Contracts/release.md` and `docs/Example Contracts/release.md` explicitly distinguish user-facing Changes from Process Change / purely internal Changes: all included Changes remain in `Change Inventory` and are archived under `docs/changes/v{version}/`, only user-facing Changes belong in `docs/releasenotes.md`, and Quality checks release-notes coverage only for user-facing entries.
- Strict documentation build (`python docs/docs-build.py clean`) passes with 0 warnings and the full test suite passes.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User approved Contract release on 2026-12-05 | approved |
| Version control | yes | Project Manager | Branch `feature/process-change-and-release-notes` created from `development` at `b804cd3`; squash-integrated into `development` at `5574bb1` | merged |
| Infrastructure impact | not applicable: this Change renames a Contract process, updates release-notes rules, and aligns specifications, documentation, examples, and tests; no workflow, CI, or packaging artifact is affected | Admin | — | not applicable |
| Product specification and architecture decisions | yes | Architect | Updated `us_process_maintenance.rst`, `req_process_maintenance.rst`, `req_examples.rst`, and `req_release_contract.rst` (`SYSP_VC_RELEASE_INVENTORY_3`); dispositioned all impact candidates; strict build 0 warnings | approved |
| User-facing documentation | yes | Technical Writer | Guides and documentation map use Process Change and distinguish the full archive from user-facing release notes; Architect review and strict build passed | complete |
| Example sync | yes | Technical Writer | Process Change, Example Release, and Example Admin are aligned; no role-card deviation or ontology change needed; 132 focused tests passed | complete |
| Implementation and unit verification | yes | Developer | Changed artifacts and durable technical decisions are linked; the Developer wrote and ran the unit tests, and their commands and results are recorded | complete |
| Acceptance test design and results | yes | Tester | Requirement tests written and run by the Tester, with their commands and results, and the means for User validation trace to the intended outcome | complete |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; current verification judgment is `proceed` and no open quality issue remains | complete |
| User validation and approval | yes | User | User approved and accepted the verified outcome on 2026-12-05 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, checkout statistics run, and squash integration at `5574bb1` recorded | complete |

## Architecture And Specification

**Status:** approved

### Affected Artifacts

Built with the project's impact skill after a clean build.

Impact queries:
- `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_PROCESS_MAINTENANCE --direction both --depth 1 --flat --no-build`
- `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_RELEASE_INVENTORY --direction both --depth 1 --flat --no-build`
- `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_EXAMPLES --direction both --depth 1 --flat --no-build`

| Artifact | Change | Rationale |
|---|---|---|
| `SYSP_US_PROCESS_MAINTENANCE`, `SYSP_AC_PROCESS_MAINTENANCE_1` (`docs/syspilot/userstories/us_process_maintenance.rst`) | Updated | Renamed story, prose, and AC wording from `Process Maintenance` to `Process Change`; Need IDs kept stable |
| `SYSP_REQ_PROCESS_MAINTENANCE`, `SYSP_VC_PROCESS_MAINTENANCE_1..5` (`docs/syspilot/requirements/req_process_maintenance.rst`) | Updated | Renamed title, prose, and VCs to `Process Change`; updated `:realized_by:` to `docs/Example Contracts/process-change.md` and instance pattern to `docs/changes/process-change-{name}.md`; Need IDs kept stable |
| `SYSP_REQ_EXAMPLES` (`docs/syspilot/requirements/req_examples.rst`) | Updated | Replaced `process-maintenance.md` with `process-change.md` in the Example Contracts inventory |
| `SYSP_REQ_RELEASE_INVENTORY`, `SYSP_VC_RELEASE_INVENTORY_3` (`docs/syspilot/requirements/req_release_contract.rst`) | Updated / Added | Distinguished user-facing Changes from Process Change and purely internal Changes in `Change Inventory`: all stay in inventory and archive under `docs/changes/v{version}/`, only user-facing Changes belong in release notes, and Quality checks release-notes coverage only for user-facing entries; added `SYSP_VC_RELEASE_INVENTORY_3` |
| `SYSP_REQ_CONTRACT_DOCUMENTS`, `SYSP_REQ_RELEASE_CONTRACT`, `SYSP_US_RELEASE_CONTRACT`, `SYSP_US_EXAMPLES`, `SYSP_VC_RELEASE_INVENTORY_1..2`, `SYSP_VC_EXAMPLES_1..6` | Unchanged | Shared Contract method, Release start/archive rules, and general example rules remain valid without wording changes |
| `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_UPGRADE`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_BRANCHING`, `SYSP_DOC_EXAMPLE_CONTRACTS`, `SYSP_DOC_EXAMPLE_ACTORS` (`docs/syspilot/documentation/index.rst` and linked guides) | Technical Writer to assess/update | Update `Process Maintenance` -> `Process Change` and document the user-facing release-notes scope rule where guides describe it; `doc` Need `:includes:` stay valid because Need IDs remain stable |
| `docs/Syspilot Contracts/release.md`, `docs/Syspilot Contracts/setup.md`, `docs/Syspilot Actors/Admin.md`, `docs/Syspilot Actors/index.md` | Developer to update (not in query) | Update `release.md` (`Change Inventory`, `Release notes` artifact row, `Release Notes`, `Release Verification`) for user-facing vs Process Change/internal exclusion; update `setup.md` selection table and Admin card/index (`Process Change` / `process-change.md`) |
| `docs/Example Contracts/process-maintenance.md` -> `docs/Example Contracts/process-change.md`, `docs/Example Contracts/index.md`, `docs/Example Contracts/release.md`, `docs/Example Actors/Admin.md`, `docs/Example Actors/index.md` | Technical Writer (`Example sync`, not in query) | Rename `process-maintenance.md` to `process-change.md` (title, template, instance pattern `docs/changes/process-change-{name}.md`), update `index.md`, mirror release-notes scope rule in Example `release.md`, and sync Example Admin card/index |
| `tests/test_acceptance_adoption_feedback.py`, `tests/test_acceptance_setup_examples.py`, `tests/test_acceptance_setup_feedback_2.py`, `tests/test_release_record.py`, `tests/test_acceptance_release_record.py` | Developer / Tester (not in query) | Update Process Change path/name assertions and add verification of the user-facing vs Process Change/internal release-notes rule |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Keep Need IDs (`SYSP_US_PROCESS_MAINTENANCE`, `SYSP_AC_PROCESS_MAINTENANCE_1`, `SYSP_REQ_PROCESS_MAINTENANCE`, `SYSP_VC_PROCESS_MAINTENANCE_1..5`) and `.rst` file names stable while renaming the process to `Process Change` | Need IDs are permanent traceability identifiers referenced by historical archived Changes and Technical Writer's `doc` Needs in `docs/syspilot/documentation/index.rst`; keeping IDs stable preserves cross-version traceability while updating titles, prose, `:realized_by: docs/Example Contracts/process-change.md`, and instance pattern `docs/changes/process-change-{name}.md` |
| Place release-notes scope rule in `SYSP_REQ_RELEASE_INVENTORY` and `SYSP_VC_RELEASE_INVENTORY_3` | Keeps `Change Inventory`, archiving, and release-notes inclusion in one requirement; `scripts/check_release_record.py` protects the whole `Change Inventory` section text rather than hardcoding column count, so adding a `Release notes` classification column (`yes / no (process change \| internal)`) in `release.md` is compatible with existing record checking |
| Strict documentation build after specification edits | `python docs/docs-build.py clean`: `Schema validation completed with 0 warning(s)`, `build succeeded.` |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| Customization, Methodology, Upgrade | `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_UPGRADE` | Process Change and Example Contract guidance | Updated name and links |
| Operations and Branching | `SYSP_DOC_OPERATIONS`, `SYSP_DOC_BRANCHING` | `SYSP_REQ_RELEASE_INVENTORY` | Explained inventory and archive coverage versus release notes |
| Example registries and documentation ownership map | `SYSP_DOC_EXAMPLE_CONTRACTS`, `SYSP_DOC_EXAMPLE_ACTORS` | Existing requirement IDs and ownership links remain valid | Updated terminology |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| Current guides and synced examples | Architect | Do the Process Change naming and release-notes scope match the approved requirements, including the unchanged archive boundary? | `CONSULTRESPOND` for `cfd2ee3`: confirmed naming, archive coverage, release-notes scope, and Quality's check against the approved requirements; no findings |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| Current guides and documentation ownership map | Renamed the process references and distinguished user-facing release notes from the full archive | `python docs/docs-build.py clean` passed with zero warnings |

## Example Sync

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| Example Process Change and Contract registry | Renamed the example file, template, instance pattern, and registry entry | Strict build and focused example checks passed |
| Example Release Contract | Matched the canonical release-notes classification, archive boundary, and Quality coverage; retained project placeholders | Focused Setup, example, and release-record suites passed: 132 tests |
| Example Admin card and registry | Matched the canonical Process Change wording; no role-card deviation or ontology change needed | Focused example and card-parity checks passed |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

Record implementation decisions that remain relevant to understanding or maintaining the outcome. The evidence explains why the chosen approach fits better than the relevant alternatives.

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Release-notes classification | New `Release notes` column in the `Change Inventory` table: `user-facing` or `internal: {reason}`, with a definition above the table | Separate list or section for internal Changes | One table keeps every Change in the inventory and archive as specified; `check_release_record.py` protects the whole section text, so the extra column needs no script change |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Syspilot Contracts/release.md` | Inventory column and definition; Change inventory and Release notes rows; Release Notes and Quality rule limited to user-facing Changes | `test_release_notes_cover_only_user_facing_changes_while_the_inventory_archives_all` and the updated inventory-header assertion in `tests/test_acceptance_setup_examples.py` pass; `tests.test_release_record` and `tests.test_acceptance_release_record` pass |
| `docs/Syspilot Contracts/setup.md`, `docs/Syspilot Actors/Admin.md`, `docs/Syspilot Actors/index.md` | `Process Maintenance` / `process maintenance` renamed to `Process Change` / `process change`, selection row `process-change.md` | `python docs/docs-build.py clean`: 0 warnings, build succeeded |
| `tests/test_acceptance_adoption_feedback.py`, `tests/test_acceptance_setup_examples.py`, `tests/test_acceptance_setup_feedback_2.py` | Process Change names and path `process-change.md` | Open: 16 tests in these modules (Example folder content, registry, links, card identity, scaffold build) fail only because `docs/Example Contracts/process-change.md` and the matching Example Admin card do not exist yet; they pass once the Technical Writer completes the Example sync. Full suite not yet run |

## Acceptance Testing

**Status:** complete

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Example, registry, specification, Setup table and both Admin cards name Process Change and its instance pattern; no active document keeps the old name | `SYSP_VC_PROCESS_MAINTENANCE_1`, Goal 1 | pass | `ProcessChangeNamingTests`, 8 tests |
| Both Release templates carry the `Release notes` column and gate wording; specification and guides say the archive keeps every Change while the notes do not | `SYSP_VC_RELEASE_INVENTORY_3`, Goal 2 | pass | `ReleaseNotesClassificationTests`, 4 tests |
| A filled classification passes the release record check; reclassifying or dropping a Change after P is rejected | `SYSP_VC_RELEASE_INVENTORY_3`, Goal 2 | pass | `ClassificationIsProtectedAfterPreflightTests`, 3 tests |

Commands: `python -m unittest tests.test_acceptance_process_change_release_notes` (15 tests OK), `python docs/docs-build.py clean` (0 warnings), `python -m unittest discover -s tests` (334 tests OK), all at the commit that carries this section. The test file is `tests/test_acceptance_process_change_release_notes.py`.

Mutation check: 18 mutants (old names, wrong paths, removed column, gate wording, specification and guide sentences), all killed.

Untested: Quality's coverage check of a real release's notes against the classification is a Markdown review, not an automated check. The wording in `docs/product-model.md` and `docs/model-considerations.md` keeps the generic phrase "process maintenance" for the Admin domain; the Architect's scope does not name them, so I assert nothing there.

User validation: the User reads `docs/Example Contracts/process-change.md` and the `Change Inventory` in `docs/Syspilot Contracts/release.md`.

## Quality Review

**Status:** complete

**Current judgment:** proceed

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Strict build and full test suite | Whole repository at `1ac16b1` | `python docs/docs-build.py clean`: 0 warnings; `python -m unittest discover -s tests`: 334 tests OK. Re-run because recorded counts come from earlier revisions | None | None |
| MECE and Trace | `SYSP_REQ_PROCESS_MAINTENANCE`, `SYSP_REQ_RELEASE_INVENTORY` | Same-document MECE and Trace depth 2: no findings | None | Tools do not review meaning |
| Stale-name search and release diff read | `git grep` for Process Maintenance outside archives; `release.md` and `req_release_contract.rst` diff | Only generic prose uses (model-considerations, product-model) and the negative assertions in the acceptance test remain; the classification column, notes rule, requirement, VC 3 and Quality check agree | None | Need IDs keep the old name by decision; archived Contracts unchanged |
| Handover stamps | Five log rows against commits | All at or before their commits | None | None |

Verification is fully automated. Quality reviews the commands and results that the Developer and the Tester recorded, and executes a check itself only when a recorded result cannot support its judgment, recording the reason in the table above. A Markdown process artifact whose content has no automated check is verified by Quality's review, and the table above records that review and its limits.

Quality communicates its `proceed` judgment and supporting evidence directly to the Project Manager before the Project Manager presents the verified outcome for validation. Another actor's forwarded claim does not establish Quality's decision.

### Open Quality Issues

Keep this table synchronized with currently open issues. A missing automation is an open issue whose row names the task that closes it, the owner of that task, and the completion evidence. For each issue, Quality transfers current responsibility to the owner of the affected artifact. When Quality confirms the required outcome, update the affected artifact or evidence and remove the resolved row. At closure this table contains `None`.

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | — | — |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

Quality's `proceed` judgment verifies that the change is ready for validation; it does not validate user value. For an included validation, the Project Manager presents the observable outcome after receiving Quality's direct judgment and evidence. The User communicates the validation decision directly to the Project Manager, who records the decision and evidence. Another actor's forwarded claim does not establish the User's decision. If the user requests changes, the Project Manager transfers responsibility to an included artifact owner that can produce the required outcome.

Current responsibility remains with the User from Quality's handoff until the validation decision is recorded. The Project Manager's presentation and recording duties support that User-owned artifact; they do not make the Project Manager the validation owner or an intermediate responsibility relay.

Set this artifact to `not applicable` only when the User explicitly delegates validation of the finished outcome and that delegation is recorded in its artifact row. Operation mode does not delegate validation. In unattended mode, keep it `pending` until the User returns.

**Decision and evidence:** Accepted by the User on 2026-12-05 (`approved`) after reviewing Quality's `proceed` judgment at `bd1dbc2` and the documented limit (no live Release run with the new column observed).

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

**Final outcome:** Accepted by the User on 2026-12-05 and squash-integrated into `development` at `5574bb1` (`feat: process-change-and-release-notes`). `Process Maintenance` is renamed to `Process Change` across active specifications, Contracts, Examples, guides, and tests, and `release.md` (Syspilot and Example) scopes user-facing release notes and Quality's release-notes coverage check to user-facing Changes while keeping all Changes in `Change Inventory` and archived under `docs/changes/v{version}/`. Checkout statistics record generated in `.syspilot/stats/process-change-and-release-notes-stat.md`.
