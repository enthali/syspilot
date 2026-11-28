# Change Contract: release-closure-steps

**Status:** closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-11-22<br>
- **Operation Mode**: autonomous, agreed with the User on 2026-11-22.

- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-11-22 | 15:10 | Project Manager | Architect | Contract released by the User in autonomous mode. Open for you: the Affected Artifacts query for the Release Process and template, and the decision whether the closure steps need a requirement or only the process text. Release owns `release.md` and follows. |
| 2026-11-22 | 15:12 | Architect | Release | Steps specified in `SYSP_REQ_RELEASE_CLOSURE` and its verification criterion; strict build passes. Release writes them into the `release.md` process and the template `Closure`. |
| 2026-11-22 | 15:12 | Release | Developer | Canonical process and template now carry the three ordered closure steps and one checklist item each; strict clean build passes with 0 schema warnings. Your checks and checker work remain open. |
| 2026-11-22 | 15:16 | Developer | Technical Writer | Checker needs no change; one test added for the template's three Closure items; full suite and strict build pass. Example sync is yours. |
| 2026-11-22 | 15:21 | Technical Writer | Admin | Updated `docs/Example Contracts/release.md`, `docs/branching.md`, `docs/operations.md`, and `SYSP_DOC_*` `includes` links at `837c82b` (confirmed by Architect and Release; synced Release's section status to `complete` on Release's confirmation). `Infrastructure impact` is the remaining open artifact row before Quality review. |
| 2026-11-22 | 15:23 | Admin | Quality | Workflow, checker and environment configuration assessed; focused checker tests pass. Closure execution remains a Release responsibility, not automated by the checker or workflow. |
| 2026-11-22 | 15:26 | Quality | Developer | Build, 269 tests, MECE and Trace clean. One open issue: your 15:17 row is later than its commit `c12e308` (15:16). |
| 2026-11-22 | 15:26 | Developer | Quality | Earlier handover stamp corrected to the commit time 15:16. |
| 2026-11-22 | 15:27 | Quality | User | Build, 269 tests, MECE and Trace clean; the stamp issue is resolved and no open issue remains. Judgment `proceed`. |
| 2026-11-22 | 15:57 | User | Project Manager | The User accepted the outcome ("ja nimm sie auf"); `development` merged into the branch, build and 272 tests pass; closure follows. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** Origin: Release's change request of 2026-11-22, forwarded as "from User/Release", after the Release v0.11.0 closure. On 2026-11-22 the User agreed the Operation Mode (autonomous) in chat and, after reading the Contract, wrote "contract approved" at 15:09.

### Goal

The canonical Release Process and its Release Contract template require three closure steps that the v0.11.0 Release performed and recorded at commit `843fed7`: the release state on `main` is merged back into `development`; `main` and `development` are both pushed, so that both remote branches contain the post-release evidence and closure record; and Release sends a closure outcome to the Project Manager.

### Value

Today a release that omits these steps is still valid by the process, so the next release inherits them only if the Release actor remembers them. `development` then misses the evidence commits made on `main`, the remote branches diverge, and the Project Manager learns that the release is closed only by asking. A step that every release performs belongs in the template that every release copies.

### Scope

- `docs/Syspilot Contracts/release.md`: the Release Process and the Release Contract template, whose `Closure` section lists the three steps with the evidence each leaves in the Contract.
- Closure verification, tests, and the release-record checker where they read the template's Closure checklist.
- User-facing documentation and example surfaces that describe the release closure, where they exist.

### Observable Outcome

- The Release Process names the three closure steps in order and states that the Release Contract's `Closure` is complete only after all three.
- The Release Contract template's `Closure` checklist carries one item for each step.
- A Release Contract created from the template shows the steps without a further instruction from the Project Manager.
- The record check and the test suite pass, and the strict documentation build passes.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** pending

Order of work: Architect (specification impact), Release (Release Process and template), Developer (tests and checker), Technical Writer (documentation and examples where they apply), Quality.

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | The User released the Contract in chat on 2026-11-22 at 15:09 ("contract approved", in answer to the Project Manager's request to read the Contract and release it); the Project Manager set the gate on that statement | approved |
| Version control | yes | Project Manager | Feature branch `feature/release-closure-steps`; squash-integrated into `development` at closure | complete: squash commit 7c3b068 `feat: release-closure-steps` |
| Infrastructure impact | yes | Admin | Workflow, checker and configured environment assessed; no changes needed for the post-publication manual steps. Focused checker tests pass; actual future closure execution is not proven | complete |
| Product specification and architecture decisions | yes | Architect | Changed specification and architecture artifacts are linked and checked; Affected Artifacts built from the impact query, every reported ID dispositioned | approved |
| Release Process and Release Contract template | yes | Release | `docs/Syspilot Contracts/release.md` states the three closure steps in order and the template's `Closure` checklist carries one item for each; strict documentation build passes | complete |
| User-facing documentation | yes | Technical Writer | `docs/branching.md`, `docs/operations.md`, and `docs/syspilot/documentation/index.rst` (`SYSP_DOC_BRANCHING`, `SYSP_DOC_OPERATIONS`) carry the three ordered release-closure steps (`837c82b`), confirmed by Architect and Release; strict clean build and 106 targeted tests pass | complete |
| Example sync | yes | Technical Writer | `docs/Example Contracts/release.md` mirrors the three ordered closure steps with `{release branch}` and `{integration branch}` placeholders (`837c82b`), confirmed by Architect and Release; strict clean build and 106 targeted tests pass | complete |
| Implementation and unit verification | yes | Developer | Tests and the record checker that read the template's `Closure` checklist are current; commands and results recorded | complete |
| Acceptance test design and results | not applicable: Quality reviews the Markdown process artifacts and the automated checks directly | Tester | Requirement tests written and run by the Tester, with their commands and results, and the means for User validation trace to the intended outcome | not applicable |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; current verification judgment is `proceed` and no open quality issue remains | complete |
| User validation and approval | yes | User | The User accepted the outcome in chat on 2026-11-22 at 15:53 ("ja nimm sie auf", in answer to the Project Manager's question whether to record the validation as passed); the Project Manager recorded it | accepted |
| Closure decision | yes | Project Manager | Final outcome, validation disposition, and integration state are recorded | complete |

## Architecture And Specification

**Status:** approved

### Affected Artifacts

Impact query: `get_need_links.py SYSP_REQ_RELEASE_CLOSURE --direction both --depth 1 --flat --no-build`, reporting `SYSP_DOC_EXAMPLE_CONTRACTS`, `SYSP_REQ_RELEASE_CONTRACT`, `SYSP_US_RELEASE_CONTRACT` and `SYSP_VC_RELEASE_CLOSURE_1`.

| Artifact | Change | Rationale |
|---|---|---|
| `SYSP_REQ_RELEASE_CLOSURE` | changed | Closes only after the merge-back into `development`, the push of both branches and the closure outcome to the Project Manager, in this order |
| `SYSP_VC_RELEASE_CLOSURE_1` | changed | The closure checklist carries one item for each of the three steps |
| `SYSP_REQ_RELEASE_CONTRACT`, `SYSP_US_RELEASE_CONTRACT` | unchanged | Parent and story already cover Release closure; the steps refine the closure requirement only |
| `SYSP_DOC_EXAMPLE_CONTRACTS` | unchanged by me | The Technical Writer decides in the Example sync row whether the example release process needs the steps |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Requirement or process text only | The steps are conditions for a valid closure, and today a release that omits them is still valid, so they belong in `SYSP_REQ_RELEASE_CLOSURE`, which `release.md` realizes |
| Wording level | The requirement states what and in which order; the exact checklist wording stays with Release in `release.md` |
| Strict build | `python docs/docs-build.py clean`: build succeeded, 0 warnings |

## Infrastructure Impact

**Status:** complete

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| `.github/workflows/release.yml` | No workflow change: the three closure steps follow publication and are performed by Release, not the tag-triggered workflow | Workflow inspection shows validation, documentation and GitHub Release jobs; `git diff --name-status development...HEAD -- .github/workflows` reports no change. No hosted run or actual closure was performed for this Change |
| `scripts/check_release_record.py` | No checker change: it compares P and R before publication and checks template heading presence, not the post-publication Closure checklist or its completion | Source inspection and `git diff --name-status development...HEAD -- scripts/check_release_record.py`; `uv run python -m unittest tests.test_release_record tests.test_acceptance_release_record` passes 34 tests, including the new ordered-template test. Checklist content and future completion are not enforced by the P-to-R checker |
| Build and runner environment | No configured environment or dependency change required by the process text or test | The workflow and `docs/requirements.txt`, `pyproject.toml`, and `uv.lock` have no changes against `development`. The workflow uses `ubuntu-latest` and resolves unpinned dependencies; actual future hosted image and package versions were not checked |

## Release Process And Release Contract Template

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Syspilot Contracts/release.md` | Added the three ordered closure conditions to the Process Definition and Publication procedure, and one checklist item per condition to the canonical Release Contract template | `uv run python docs/docs-build.py clean` passed with 0 schema warnings and a strict build |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| `docs/branching.md` | `SYSP_DOC_BRANCHING` (`realized_by: docs/branching.md`) | Existing links plus `SYSP_REQ_RELEASE_CLOSURE` | complete |
| `docs/operations.md` | `SYSP_DOC_OPERATIONS` (`realized_by: docs/operations.md`) | Existing links plus `SYSP_REQ_RELEASE_CLOSURE` | complete |
| `docs/Example Contracts/` | `SYSP_DOC_EXAMPLE_CONTRACTS` (`realized_by: docs/Example Contracts/index.md`) | Existing links (already includes `SYSP_REQ_RELEASE_CLOSURE`) | complete |
| Other user guides and portal (`README.md`, `docs/index.rst`, `docs/getting-started.md`, `docs/product-model.md`, `docs/change-contract.md`, `docs/contract-statistics.md`, `docs/model-considerations.md`, `docs/customization.md`, `docs/upgrade.md`, `docs/methodology.md`) | Respective `SYSP_DOC_*` Needs | Unchanged | no change: none describes the post-tag release closure sequence |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| `docs/branching.md`, `docs/operations.md`, `docs/Example Contracts/release.md`, `docs/syspilot/documentation/index.rst` | Architect (`SYSP_REQ_RELEASE_CLOSURE`) and Release (`docs/Syspilot Contracts/release.md`) | Do the updated closure paragraphs in `branching.md` and `operations.md`, the `{release branch}` / `{integration branch}` parameterization in `Example Contracts/release.md`, and the added `SYSP_REQ_RELEASE_CLOSURE` `includes` links accurately reflect the requirement and canonical process? | Both directly confirmed `837c82b` via `CONSULTRESPOND` on 2026-11-22 with no changes requested; Release also confirmed setting the `Release Process And Release Contract Template` section header status to `complete` to match its completed artifact row |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/branching.md`, `docs/operations.md` | Added the three ordered release-closure steps after post-tag evidence recording (merge `main` back into `development`, push `main` and `development` so both remotes hold the post-release evidence and closure record, send closure outcome to Project Manager) | `uv run python docs/docs-build.py clean` passed strictly with 0 warnings; `uv run python -m unittest tests.test_acceptance_setup_examples tests.test_release_record tests.test_acceptance_release_record tests.test_acceptance_adoption_feedback -v`: 106 tests OK |
| `docs/syspilot/documentation/index.rst` | Added `SYSP_REQ_RELEASE_CLOSURE` to `:includes:` of `SYSP_DOC_OPERATIONS` and `SYSP_DOC_BRANCHING` | Strict clean build passed with 0 schema/link warnings; `get_need_links.py SYSP_REQ_RELEASE_CLOSURE --direction both --depth 1 --flat --no-build` resolves `SYSP_DOC_BRANCHING`, `SYSP_DOC_EXAMPLE_CONTRACTS`, and `SYSP_DOC_OPERATIONS` |

## Example Sync

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Example Contracts/release.md` | Mirrored the three ordered closure steps in `Process Definition` (`Closure conditions`), `Publication` step 7, and the `Closure` checklist using `{release branch}` and `{integration branch}` placeholders | Strict clean build passed with 0 warnings; `tests.test_acceptance_setup_examples` and `tests.test_acceptance_adoption_feedback` passed within the 106-test run; Architect and Release confirmed fidelity |
| `docs/Example Actors/`, `docs/Example Ontology/` | No change: no role card (including `Release.md`, which remains identical between canonical and example) or ontology surface states release-closure checklist steps | Reviewed `docs/Syspilot Actors/Release.md` and `docs/Example Actors/Release.md`; deviation tests pass |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Record checker | No change | Check the three Closure items | `scripts/check_release_record.py` reads no Closure item: it compares the record at R with P and ignores Closure checkboxes, so there is no reader to update. |
| Test | One unit test reads the canonical template's Closure section and asserts the three items exist in the stated order | Assert text of the process step 7 | The template is what every release copies; the checklist is the observable outcome. |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `tests/test_release_record.py` | Added `test_the_canonical_closure_checklist_carries_the_three_ordered_steps` | `python -m unittest discover -s tests`: 269 tests OK; `python docs/docs-build.py clean` OK |

## Quality Review

**Status:** complete

**Current judgment:** proceed

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Strict build and full test suite | Whole repository at `a7f5677` | `python docs/docs-build.py clean` OK; `python -m unittest discover -s tests`: 269 tests OK. Re-run because the Developer's 106-test run predates the later documentation commits | None | Browser rendering not exercised |
| MECE and Trace | `SYSP_REQ_RELEASE_CLOSURE`, same-document peers, both directions, depth 2 | `analyze_mece.py` and `analyze_trace.py`: no findings, no unresolved targets | None | Semantic content review only by reading; structured coverage data unavailable |
| Handover-log stamps against commit times | Six handover rows and their commits | `c12e308` committed 15:16:27 carries the Developer row stamped 15:17 | Developer row was later than its commit; corrected to 15:16 at `40b6c29`, which changes only the log | Other rows are at or before their commits |
| Reading of process, template, guides and test | `release.md`, `Example Contracts/release.md`, `branching.md`, `operations.md`, requirement, new test | Three ordered closure steps agree across the files and the requirement | None | Live release closure not exercised |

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

**Decision and evidence:** The User accepted the outcome in chat on 2026-11-22 at 15:53 ("ja nimm sie auf"), after Quality's `proceed` at `24e3788` and after the Project Manager had read the full diff. Before the squash merge `development` was merged into the feature branch, because the User had changed `development` in parallel (`aef34b0`, `78962da`); the merge had no conflict, and on the merged state the strict documentation build passed and 272 tests passed. The Project Manager noted that the checklist item "both remote branches contain the closure record" can be ticked only after the push, which v0.11.0 handled with a record-only commit after the push (`843fed7`); the process text does not name that commit.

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

**Final outcome:** The User accepted the outcome on 2026-11-22. The Release Process and the canonical Release Contract template require that Release closes in order: merge the release state on `main` back into `development`, push `main` and `development`, and send the closure outcome to the Project Manager; the Example Contract, `branching.md`, `operations.md` and `SYSP_REQ_RELEASE_CLOSURE` carry the same steps, and one test checks the template. Squash commit `7c3b068` on `development`. Checkout statistics: 422.8 AIU, 7 actors, 58% before the first handover to Quality.
