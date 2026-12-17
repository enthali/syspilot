# Change Contract: push-integration-branch-at-closure

**Status:** closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-08<br>
- **Operation Mode**: unattended

- **unattended** - the user is not reachable. When unsure, the actor flags `USER REVIEW REQUIRED` in this document, takes the simplest KISS path that is cheapest to reverse or amend, and keeps the change moving. The PM reviews flagged points once reachable again; decision ownership remains with the actor that made the decision.

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-08 | 23:51 | Project Manager | Architect | User authorized overnight unattended execution of #17 (push integration branch at Change Closure) on top of `feature/setup-license-install` (`896b830`); `USER REVIEW REQUIRED` flagged on Contract release and base branch. Handing over for specification and architecture impact analysis. |
| 2026-12-08 | 23:54 | Architect | Developer | Updated `SYSP_REQ_CHANGE_VERSION_CONTROL` (`_VC_1`) and `SYSP_REQ_CHANGE_CLOSURE` (added `SYSP_VC_CHANGE_INTEGRATION_2`) in `req_change_contract.rst` to require pushing `development` (`{integration branch}` in the example) to its configured remote after squash-integration and committing the closure record (allowing local-only repos without a remote; failed push blocks closure; feature branches stay local); strict build 0 warnings. Handing to Developer for canonical `change.md` and unit tests. |
| 2026-12-09 | 00:01 | Developer | Technical Writer | Added the closure push item and Version control row text to canonical change.md with tests; suite and strict build pass. Example sync and guides open; Example Contract not yet changed. |
| 2026-12-09 | 00:04 | Technical Writer | Tester | Updated the guides, documentation links, and Example Change Contract. Architect confirmed alignment with the requirements; strict build and 35 focused tests passed. |
| 2026-12-09 | 00:10 | Tester | Quality | Wrote 17 acceptance tests and killed 22 mutants; suite 504 OK, strict build 0 warnings. Low observation: no not-applicable escape on the push item. |
| 2026-12-10 | 06:18 | User | Project Manager | User approved and accepted the verified outcome (including unattended Contract release and integration after setup-license-install) for Closure. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User proposed pushing the integration branch (`development`) at Change Closure on 2026-12-08 (after PR #66 branched off a stale `origin/development`) and authorized unattended overnight execution of #17 on 2026-12-08 (`USER REVIEW REQUIRED` on Contract wording at User validation).

### Goal

Extend the Change Closure checklist and rules so that after squash-integrating a Change into the integration branch (`development` / `{integration branch}`) and committing the closure record, the Project Manager pushes the integration branch to its configured remote when a remote is configured (and handles local-only repositories without a remote cleanly by recording that no remote is configured).

### Value

When closed Changes remain unpushed on local `development`, external contributors (pull requests) and secondary developer machines branch off stale remote history, causing unnecessary merge conflicts and duplicated reconciliation work. Pushing the integration branch as part of Change Closure keeps `origin/development` current immediately after User acceptance and integration.

### Scope

- Product specification and verification criteria for Change Closure and version control (`docs/syspilot/requirements/req_change_contract.rst` and related verification criteria).
- Canonical Change Contract process and template (`docs/Syspilot Contracts/change.md`) and Example Change Contract (`docs/Example Contracts/change.md`, using `{integration branch}`).
- User-facing documentation (`docs/branching.md`, `docs/change-contract.md`, `docs/operations.md`, or other guides identified by impact analysis).
- Automated unit and acceptance tests verifying the Change Closure push requirement in both the Syspilot and Example Change Contracts and the local-only (no remote) case.

### Observable Outcome

- `docs/syspilot/requirements/req_change_contract.rst`, `docs/Syspilot Contracts/change.md`, and `docs/Example Contracts/change.md` require pushing the integration branch (`development` / `{integration branch}`) to its configured remote at Change Closure after squash integration and the closure commit, while cleanly allowing local-only repositories without a configured remote.
- User-facing documentation accurately reflects the updated Change Closure behavior.
- Strict documentation build (`python docs/docs-build.py clean`) passes with 0 warnings and the full test suite passes.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User authorized overnight unattended start on 2026-12-08 (`USER REVIEW REQUIRED` on Contract wording at User validation; accepted on 2026-12-10) | approved (unattended; USER REVIEW REQUIRED) |
| Version control | yes | Project Manager | Branch `feature/push-integration-branch-at-closure` created from `feature/setup-license-install` at `896b830`; squash-integrated into `development` at `a2ba59d` after `setup-license-install` (`6f85a05`) | merged |
| Infrastructure impact | not applicable: this Change updates only Change Contract closure wording, Example sync, specifications, guides, and tests; no workflow, CI, or packaging artifact is affected | Admin | — | not applicable |
| Product specification and architecture decisions | yes | Architect | Updated `SYSP_REQ_CHANGE_VERSION_CONTROL` (`_VC_1`) and `SYSP_REQ_CHANGE_CLOSURE` (new `SYSP_VC_CHANGE_INTEGRATION_2`) in `docs/syspilot/requirements/req_change_contract.rst`; dispositioned all impact candidates; strict build 0 warnings | approved |
| User-facing documentation | yes | Technical Writer | Updated Branching and Change Contract guides and the Branching `includes` link; Architect confirmed factual alignment; strict build passed | complete |
| Example sync | yes | Technical Writer | Mirrored the canonical push clauses in `docs/Example Contracts/change.md` using `{integration branch}`; exact clause comparison and strict build passed | complete |
| Implementation and unit verification | yes | Developer | Changed artifacts and durable technical decisions are linked; the Developer wrote and ran the unit tests, and their commands and results are recorded | complete |
| Acceptance test design and results | yes | Tester | Requirement tests written and run by the Tester, with their commands and results, and the means for User validation trace to the intended outcome | complete |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; current verification judgment is `proceed` and no open quality issue remains | complete |
| User validation and approval | yes | User | User approved and accepted the verified outcome on 2026-12-10 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, checkout statistics run, and squash integration at `a2ba59d` recorded | complete |

## Architecture And Specification

**Status:** approved

### Affected Artifacts

Built with the project's impact skill after a clean build.

Impact queries:
- `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_CHANGE_VERSION_CONTROL --direction both --depth 1 --flat --no-build`
- `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_CHANGE_CLOSURE --direction both --depth 1 --flat --no-build`

| Artifact | Change | Rationale |
|---|---|---|
| `SYSP_REQ_CHANGE_VERSION_CONTROL`, `SYSP_VC_CHANGE_VERSION_CONTROL_1` (`docs/syspilot/requirements/req_change_contract.rst`) | Updated | Extends Project Manager's Change Version Control authority to cover pushing `development` (`{integration branch}` in the example) to its configured remote at Change Closure, while still leaving promotion to `main` to Release |
| `SYSP_REQ_CHANGE_CLOSURE`, `SYSP_VC_CHANGE_INTEGRATION_2` (`docs/syspilot/requirements/req_change_contract.rst`) | Updated / Added | Requires the Closure checklist in both canonical and Example Change templates to push `development` / `{integration branch}` to its configured remote after squash-integration and committing the closure record, cleanly handling local-only repositories without a remote (recording no remote configured) and blocking closure on push failure; feature branches remain local |
| `SYSP_REQ_CHANGE_CONTRACT`, `SYSP_US_CHANGE_CONTRACT`, `SYSP_VC_CHANGE_CLOSURE_1`, `SYSP_VC_CHANGE_CLOSURE_2`, `SYSP_VC_CHANGE_INTEGRATION_1` | Unchanged | Core Change initialization, direct validation provenance, terminal-evidence closure, and squash-integration criteria remain valid |
| `SYSP_DOC_BRANCHING`, `SYSP_DOC_CHANGE_CONTRACT`, `SYSP_DOC_EXAMPLE_CONTRACTS`, `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_UPGRADE` (`docs/syspilot/documentation/index.rst` and linked guides) | Technical Writer to assess/update | Update `docs/branching.md` and `docs/change-contract.md` (and verify `docs/operations.md`, `docs/methodology.md`, `docs/upgrade.md`) to describe pushing the integration branch at Change Closure and local-only handling; `:includes:` links already reference `SYSP_REQ_CHANGE_VERSION_CONTROL` and `SYSP_REQ_CHANGE_CLOSURE` |
| `docs/Syspilot Contracts/change.md` | Developer to update (not in query) | Add the Closure checklist item and version-control push rule for `development` after squash-integration and committing the closure record, with local-only no-remote handling and failure blocking |
| `docs/Example Contracts/change.md` | Technical Writer (`Example sync`, not in query) | Mirror the Closure checklist item and version-control push rule using `{integration branch}` |
| `tests/` (unit and acceptance tests for Change Contract closure) | Developer / Tester (not in query) | Add unit and acceptance tests verifying `SYSP_VC_CHANGE_VERSION_CONTROL_1` and `SYSP_VC_CHANGE_INTEGRATION_2` across both `docs/Syspilot Contracts/change.md` and `docs/Example Contracts/change.md` |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Push occurs after squash-integration and committing the closure record, and covers only the integration branch (`development` / `{integration branch}`) | Ensures the remote receives both the integrated Change and the closed Contract record in one push, keeps feature branches local (avoiding remote branch clutter), and preserves Release's exclusive authority over `main` (`SYSP_REQ_CHANGE_VERSION_CONTROL`, `SYSP_REQ_CHANGE_CLOSURE`, `SYSP_VC_CHANGE_INTEGRATION_2`) |
| Explicit handling of local-only repositories vs failed pushes | Local-only repositories with no configured remote satisfy the checklist item by recording that no remote is configured; when a remote is configured and `git push` fails, the item remains unchecked and blocks closure rather than silently succeeding (`SYSP_REQ_CHANGE_CLOSURE`, `SYSP_VC_CHANGE_INTEGRATION_2`) |
| Strict documentation build after specification edits | `python docs/docs-build.py clean`: `Schema validation completed with 0 warning(s)`, `build succeeded.` |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| Branching and Change Contract guide | `SYSP_DOC_BRANCHING`, `SYSP_DOC_CHANGE_CONTRACT` | Both link Change version control; added the Change Closure link to Branching, which now explains the push and its failure rule | Updated |
| Operations, Methodology, Upgrade | Existing `doc` Needs unchanged | No competing instruction for publishing the integration branch at Change closure; release publication and migration guidance remain distinct | No change |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| Branching, Change Contract guide, and Example Change | Architect | Do the guides and example match the push order, local-only exception, and failed-push blocker while keeping feature branches local? | Reviewed `01b6e38` against `SYSP_VC_CHANGE_VERSION_CONTROL_1` and `SYSP_VC_CHANGE_INTEGRATION_2`; no findings |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| Branching and Change Contract guide | Explained who pushes which branch and when, what to record without a remote, and what happens if the push fails | Compared against the amended version-control and closure requirements; strict documentation build passed with zero warnings |

## Example Sync

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| Example Change Contract | Mirrored the Version control row and Closure checklist with `{integration branch}` instead of `development`; no role-card or ontology changes | Both clauses matched exactly after branch substitution; 35 focused Change closure and Setup branch tests passed |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

Record implementation decisions that remain relevant to understanding or maintaining the outcome. The evidence explains why the chosen approach fits better than the relevant alternatives.

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Closure item placement | New checklist item directly after the squash-integration item; Version control row text also names the push | Fold the push into the integration item | A separate item lets a local-only repository or failed push be recorded and block closure independently (`SYSP_VC_CHANGE_INTEGRATION_2`). |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Syspilot Contracts/change.md` | Version control row and Closure checklist require pushing `development` after the closure commit, with local-only and failed-push handling | Covered by `tests/test_change_closure_push.py` |
| `tests/test_change_closure_push.py` | New, 4 tests | `python -m unittest discover -s tests`: 487 tests, OK; `python docs/docs-build.py clean`: 0 warnings. `docs/Example Contracts/change.md` is left to Example sync, so the tests cover the canonical template only. |

## Acceptance Testing

**Status:** complete

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Push item appears exactly once in both Contracts, between the integration item and `Current blocker is none` | `SYSP_VC_CHANGE_INTEGRATION_2` | pass | `ContractMirrorTests` |
| Example Closure checklist and Version control row equal the canonical ones with `{integration branch}` substituted | `SYSP_REQ_CHANGE_CLOSURE` | pass | `ContractMirrorTests` |
| Item states the configured remote, the local-only record and that a failed push leaves it open; never names `main` or the feature branch | `SYSP_REQ_CHANGE_CLOSURE`, `SYSP_REQ_CHANGE_VERSION_CONTROL` | pass | `ContractMirrorTests`, `SpecificationTests` |
| Specification: criterion approved and verifying the closure requirement; authority covers the push but not promotion to `main` | `SYSP_VC_CHANGE_INTEGRATION_2`, `SYSP_VC_CHANGE_VERSION_CONTROL_1` | pass | `SpecificationTests` |
| Guides agree with the Contract (who pushes, local-only, failure blocks, feature branches stay local); Branching Need includes the closure requirement | `SYSP_DOC_BRANCHING` | pass | `GuideTests` |

Commands: `python -m unittest tests.test_acceptance_push_integration_branch` (17 tests, OK); `python -m unittest discover -s tests` (504 tests, OK); `python docs/docs-build.py clean` (0 warnings). 22 mutants across both change.md files, the specification, both guides and the doc includes: all killed.

**Observation (low, for Architect/Project Manager):** the push item has no escape for a Change whose `Version control` is not applicable, unlike the integration item; the item is then unconditional. Unattended: flagged `USER REVIEW REQUIRED`, not a blocker.

**Untested limit:** no live Project Manager closure run and no real `git push`; the tests check the text of the Contracts, specification and guides.

## Quality Review

**Status:** complete

**Current judgment:** proceed

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Specification, process and test review; strict build; full suite; MECE and Trace | Diff of req_change_contract.rst, canonical and Example change.md, guides, tests; SYSP_REQ_CHANGE_VERSION_CONTROL and SYSP_REQ_CHANGE_CLOSURE | Strict build 0 warnings; 504 tests OK; MECE and Trace on both requirements `findings: []`; stamps not later than commits | None | No live Closure with a real push; Tester's low observation (no not-applicable escape on the push item) is a design limit the Architect may decide; Markdown process text reviewed by reading only |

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

**Decision and evidence:** Accepted by the User on 2026-12-10 (`Approved`), including the `USER REVIEW REQUIRED` unattended Contract release and integration after `setup-license-install`, with the recorded limits (no live Closure push observed; Tester's low observation noted).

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

**Final outcome:** Accepted by the User on 2026-12-10 and squash-integrated into `development` at `a2ba59d` (`feat: push-integration-branch-at-closure`). Canonical and Example Change Contracts now require pushing the integration branch to its configured remote after the closure commit (with local-only handling when no remote is configured). Checkout statistics record generated in `.syspilot/stats/push-integration-branch-at-closure-stat.md`.
