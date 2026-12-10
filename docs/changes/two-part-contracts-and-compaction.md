# Change Contract: two-part-contracts-and-compaction

**Status:** closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-09<br>
- **Operation Mode**: unattended

- **unattended** - the user is not reachable. When unsure, the actor flags `USER REVIEW REQUIRED` in this document, takes the simplest KISS path that is cheapest to reverse or amend, and keeps the change moving. The PM reviews flagged points once reachable again; decision ownership remains with the actor that made the decision.

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-09 | 00:14 | Project Manager | Architect | User authorized overnight unattended execution of #19 + #20 (two-part Contract architecture + K90-style compaction of Syspilot instructions and Contracts) on top of `feature/push-integration-branch-at-closure` (`ca824f2`); `USER REVIEW REQUIRED` flagged on Contract release and base branch. Handing over for specification and architecture impact analysis. |
| 2026-12-09 | 00:17 | Architect | Developer | Added `SYSP_REQ_CONTRACT_TWO_PART` (`SYSP_VC_CONTRACT_TWO_PART_1..2`) and updated `SYSP_REQ_CONTRACT_INHERITANCE`, `SYSP_REQ_CONTRACT_REFRESH`, and `SYSP_REQ_CONTRACT_HANDLING` in `req_contract_documents.rst` and `req_contract_handling.rst` (two-part multi-instance Contracts with `**Process:**` header pointer + read-first instruction, Part 1 single-source rules, K90 compaction, `check_release_record.py` structure preservation, and Jarvis instructions untouched); strict build 0 warnings. Handing to Developer for instruction + canonical Contracts + unit tests. |
| 2026-12-09 | 00:28 | Developer | Technical Writer | Two-part change.md and release.md, slim Part 2 with Process pointer, compact handling instruction with Part 1 refresh, tests; 511 tests and strict build pass. Example Contracts still old structure; Example sync is yours. |
| 2026-12-09 | 23:37 | Technical Writer | Architect | Updated guides and the four scoped Example Contracts; factual review passed. Project Manager confirmed Migration closed without integration, so the specification must stop naming it as a current kind. |
| 2026-12-09 | 23:38 | Architect | Tester | Removed `migration.md` from `SYSP_REQ_CONTRACT_TWO_PART` and `SYSP_VC_CONTRACT_TWO_PART_1` (now scoped to `change.md`, `release.md`, `process-change.md`, and any future multi-instance kind); strict build 0 warnings. Handing to Tester for acceptance testing. |
| 2026-12-09 | 23:44 | Tester | Quality | 29 acceptance tests, 52 mutants killed; full suite and strict build pass; two low observations recorded. Handing to Quality for review. |
| 2026-12-10 | 06:19 | User | Project Manager | User reviewed `docs/Syspilot Contracts/change.md` and approved the verified outcome (including unattended Contract release and integration after #18 and #17) for Closure. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User proposed K90-style Markdown/instruction compaction (#19) and two-part Contract standardization (#20) on 2026-12-08, directed working #19 and #20 together, and authorized overnight unattended execution on 2026-12-08 (`USER REVIEW REQUIRED` on Contract wording at User validation).

### Goal

1. **Standardize all multi-instance Contract kinds on a two-part structure (#20):**
   - **Part 1 (Process definition):** defines durable process rules, goals, ownership, gates, scope-change rules, handover-log rules, quality/validation rules, and closure rules once in the process document.
   - **Part 2 (Slim runtime tracking template):** copied when initializing a Contract instance; carries a `**Process:**` header field pointing to its governing Part 1 process document (with a clear read-first instruction for receiving Actors) and holds only runtime tracking state (header, handover log, intent & outcome, artifacts/gates table, owner evidence sections, closure checklist) without duplicating Part 1 prose into every instance.
2. **Apply K90-style compaction and deduplication to Syspilot's own instructions and Contracts (#19):**
   - Tighten `.github/instructions/syspilot.contract-handling.instructions.md` and Syspilot's Contract documents (`contract-documents.md`, `change.md`, `release.md`, and Example counterparts including `process-change.md`) to remove redundant prose and cross-file duplication while preserving every binding invariant, gate, ownership rule, and filename. Leave Jarvis-managed `.github/instructions/jarvis-*.instructions.md` untouched.

### Value

Today every initialized Change or Release Contract copies multi-paragraph process explanations (handover-log rules, quality-review rules, user-validation rules, scope-change rules, open-issues rules) into every instance, creating token overhead on every actor turn and maintenance drift whenever process rules change. Separating Part 1 (durable process) from Part 2 (slim runtime instance with a `Process` link back to Part 1) and compacting Syspilot's always-on instruction and Contract prose cuts per-turn token cost and establishes a single authoritative source per rule.

### Scope

- Product specifications and verification criteria for Contract Documents, Change, Release, Process Change, and Contract Handling (`docs/syspilot/requirements/`).
- Syspilot's own always-on instruction `.github/instructions/syspilot.contract-handling.instructions.md` (preserve `applyTo: "**"`, keep all binding handoff/ACK/CONSULT/blocker invariants, leave Jarvis-owned `jarvis-*.instructions.md` unchanged).
- Canonical Syspilot Contracts (`docs/Syspilot Contracts/contract-documents.md`, `change.md`, `release.md`) and Example Contracts (`docs/Example Contracts/contract-documents.md`, `change.md`, `release.md`, `process-change.md`), keeping all filenames stable.
- User-facing documentation describing Contract structure and authoring (`docs/methodology.md`, `docs/change-contract.md`, `docs/customization.md`, or other guides identified by impact analysis).
- Automated unit and acceptance tests updated where literal wording or template-boilerplate assertions change, plus new tests verifying the two-part `Process` header pointer + read-first instruction and absence of duplicated process prose in Part 2 templates.

### Observable Outcome

- `contract-documents.md` (Syspilot and Example) defines the two-part Contract rule (Part 1 = durable process definition; Part 2 = slim runtime tracking template with `**Process:**` pointer and read-first instruction back to Part 1).
- `change.md`, `release.md` (Syspilot and Example), and `process-change.md` (Example) each follow the two-part structure: Part 1 holds all durable process rules once, and Part 2 carries the `**Process:**` header pointer + read-first instruction with duplicated multi-paragraph process prose removed from the copied template.
- `.github/instructions/syspilot.contract-handling.instructions.md` and the touched Contract documents are measurably more compact with zero loss of binding invariants and zero edits to Jarvis-managed `jarvis-*.instructions.md`.
- Strict documentation build (`python docs/docs-build.py clean`) passes with 0 warnings, MECE/Trace checks pass, and the full test suite passes.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User authorized overnight unattended start on 2026-12-08 (`USER REVIEW REQUIRED` on Contract wording at User validation; accepted on 2026-12-10) | approved (unattended; USER REVIEW REQUIRED) |
| Version control | yes | Project Manager | Branch `feature/two-part-contracts-and-compaction` created from `feature/push-integration-branch-at-closure` at `ca824f2`; squash-integrated into `development` at `916a9f1` after #18 (`6f85a05`) and #17 (`a2ba59d`) | merged |
| Infrastructure impact | not applicable: this Change modifies only Syspilot's own instruction file (keeping its filename and `applyTo`), Contract documents, specifications, guides, and tests; no workflow, CI, or packaging artifact changes | Admin | — | not applicable |
| Product specification and architecture decisions | yes | Architect | Added `SYSP_REQ_CONTRACT_TWO_PART` (`SYSP_VC_CONTRACT_TWO_PART_1..2`) and updated `SYSP_REQ_CONTRACT_INHERITANCE`, `SYSP_REQ_CONTRACT_REFRESH`, and `SYSP_REQ_CONTRACT_HANDLING`; dispositioned all impact candidates; strict build 0 warnings | approved |
| User-facing documentation | yes | Technical Writer | Updated guides and four `doc` Need links; Architect found no factual issues at `ea004b9`; strict build passed without warnings | complete |
| Example sync | yes | Technical Writer | Four scoped Example Contracts aligned at `ea004b9`; Architect confirmed the Part 2 pointers and preserved runtime structure | complete |
| Implementation and unit verification | yes | Developer | Changed artifacts and durable technical decisions are linked; the Developer wrote and ran the unit tests, and their commands and results are recorded | complete |
| Acceptance test design and results | yes | Tester | Requirement tests written and run by the Tester, with their commands and results, and the means for User validation trace to the intended outcome | complete |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; current verification judgment is `proceed` and no open quality issue remains | complete |
| User validation and approval | yes | User | User reviewed `docs/Syspilot Contracts/change.md` and approved the verified outcome on 2026-12-10 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, checkout statistics run, and squash integration at `916a9f1` recorded | complete |

## Architecture And Specification

**Status:** approved

### Affected Artifacts

Built with the project's impact skill after a clean build.

Impact queries:
- `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_CONTRACT_DOCUMENTS --direction both --depth 1 --flat --no-build`
- `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_CONTRACT_INHERITANCE --direction both --depth 1 --flat --no-build`
- `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_CONTRACT_HANDLING --direction both --depth 1 --flat --no-build`

| Artifact | Change | Rationale |
|---|---|---|
| `SYSP_REQ_CONTRACT_TWO_PART`, `SYSP_VC_CONTRACT_TWO_PART_1..2` (`docs/syspilot/requirements/req_contract_documents.rst`) | Added (not in pre-edit query) | Defines the two-part multi-instance Contract standard (Part 1 = durable process rules once; Part 2 = slim runtime template with `**Process:**` header pointer + read-first instruction and no duplicated multi-paragraph prose), K90-style compaction, `check_release_record.py` structure preservation, and Jarvis instruction exclusion |
| `SYSP_REQ_CONTRACT_INHERITANCE`, `SYSP_VC_CONTRACT_DOCUMENTS_6` (`docs/syspilot/requirements/req_contract_documents.rst`) | Updated | Places the five shared rules in each Contract kind's process definition (Part 1 for multi-instance kinds, materialized runbook for single-run kinds) rather than duplicating their prose into every Part 2 instance |
| `SYSP_REQ_CONTRACT_REFRESH` (`docs/syspilot/requirements/req_contract_documents.rst`) | Updated | Extends receiver refresh to include reading the governing Part 1 process document named by the instance's `Process` header field when present |
| `SYSP_REQ_CONTRACT_HANDLING` (`docs/syspilot/requirements/req_contract_handling.rst`) | Updated | Aligns the workspace-shared instruction's ACK refresh bullet with reading the Contract's `Process` Part 1 document when present |
| `SYSP_REQ_CONTRACT_DOCUMENTS`, `_STATE`, `_LOG`, `_RESPONSIBILITY`, `_OWNERSHIP`, `_GATES`, `_SCOPE`, `_TAILORING`, `_COMPOSITION`, `_MODES`, `_PRESENTATION`, `SYSP_REQ_CHANGE_CONTRACT`, `SYSP_REQ_RELEASE_CONTRACT`, `SYSP_REQ_PROCESS_MAINTENANCE`, `SYSP_REQ_SETUP`, `SYSP_US_CONTRACT_DOCUMENTS`, `SYSP_VC_CONTRACT_DOCUMENTS_1..5`, `_7..15`, `SYSP_VC_CONTRACT_HANDLING_1..6` | Unchanged | Existing core method, gate, state, and single-run Setup rules remain valid and are preserved through compaction |
| `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_CHANGE_CONTRACT`, `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_EXAMPLE_CONTRACTS`, `SYSP_DOC_PRODUCT_MODEL`, `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_PORTAL`, `SYSP_DOC_UPGRADE` (`docs/syspilot/documentation/index.rst` and linked guides) | Technical Writer to assess/update | Document the two-part Contract structure (`Part 1` process + `Part 2` slim runtime template with `Process` header pointer) in `docs/methodology.md`, `docs/change-contract.md`, and `docs/customization.md`; add `SYSP_REQ_CONTRACT_TWO_PART` to the relevant `doc` Needs' `:includes:` |
| `.github/instructions/syspilot.contract-handling.instructions.md`, `docs/Syspilot Contracts/{contract-documents,change,release}.md` | Developer to update (not in query) | Apply K90 compaction to the instruction (preserving `applyTo: "**"` and all invariants, leaving `jarvis-*.instructions.md` untouched) and refactor canonical `contract-documents.md`, `change.md`, and `release.md` into Part 1 + slim Part 2 with `**Process:**` header pointer and `check_release_record.py` compatibility |
| `docs/Example Contracts/{contract-documents,change,release,process-change}.md` | Technical Writer (`Example sync`, not in query) | Mirror the two-part structure and compaction in Example Contracts using fill-in `**Process:**` path placeholders (preserving `SYSP_REQ_EXAMPLES` and `{integration branch}`/`{release branch}`) |
| `tests/` (existing Contract/adoption/release-record tests + new two-part/compaction tests) | Developer / Tester (not in query) | Update literal-boilerplate assertions where Part 2 prose moved to Part 1 and add unit + acceptance tests verifying `SYSP_VC_CONTRACT_TWO_PART_1..2` |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Two-part standard applies to multi-instance Contract kinds only; single-run Setup Contracts remain whole materialized runbooks | `setup.md` and `setup-admin.md` are executed once per project as materialized runbooks and do not spawn recurring instances; multi-instance kinds (`change.md`, `release.md`, `process-change.md`, and any future multi-instance kind) benefit directly from keeping Part 1 rules in one file and slimming Part 2 (`SYSP_REQ_CONTRACT_TWO_PART`) |
| Preserve `scripts/check_release_record.py` structural invariants in Part 2 of `release.md` | Inspected `scripts/check_release_record.py`: requires `- **Operation Mode` line, all template `##` headings, `Artifacts, Ownership And Process Gates` table, `Objective And Scope` / `Version` / `Change Inventory` sections, `Preflight` numbered command list, and `Release Verification` version/tag line. Moving only explanatory multi-paragraph prose to Part 1 keeps the checker 100% compatible (`SYSP_REQ_CONTRACT_TWO_PART`, `SYSP_VC_CONTRACT_TWO_PART_1`) |
| Concrete Part 1 paths in Syspilot templates, fill-in path placeholders in Example templates | Preserves `SYSP_REQ_EXAMPLES` (no hardcoded Syspilot folder names or broken relative links in Example Contracts) while giving Syspilot's own instances exact paths (`docs/Syspilot Contracts/change.md`, `docs/Syspilot Contracts/release.md`) (`SYSP_REQ_CONTRACT_TWO_PART`) |
| Strict documentation build after specification edits | `python docs/docs-build.py clean`: `Schema validation completed with 0 warning(s)`, `build succeeded.` |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| Methodology, Change Contract guide, Customization, Example Contracts | `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_CHANGE_CONTRACT`, `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_EXAMPLE_CONTRACTS` | Added `SYSP_REQ_CONTRACT_TWO_PART` to each surface that now explains or realizes the new structure | Updated |
| Product model, Getting Started, portal, Upgrade | Existing `doc` Needs unchanged | These surfaces introduce the model, installation, or upgrade without prescribing the body of a recurring Contract instance | No change |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| Guides and Example Contracts | Architect | Do the examples retain their gates and project-tailored settings while the copied Part 2 records only runtime state? | Reviewed `ea004b9` against `SYSP_REQ_CONTRACT_TWO_PART`, `SYSP_REQ_CONTRACT_INHERITANCE`, and `SYSP_REQ_CONTRACT_REFRESH`; no findings |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `methodology.md`, `change-contract.md`, `customization.md` and documentation ownership map | Explained when to copy Part 2, where the rules live, how adopters fill `Process`, and why single-run Setup stays whole | Strict documentation build passed with zero warnings |

## Example Sync

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| Example `contract-documents.md`, `change.md`, `release.md`, `process-change.md` | Put durable rules in Part 1 and added project-root-relative `Process` placeholders and read-first instructions to Part 2 | Copied text shrank from 2,142 to 1,565 words (Change), 3,111 to 1,347 (Release), and 915 to 709 (Process Change). All runtime headings, closure checklist items, and integration/release branch placeholder counts were preserved; Release preflight commands remained unchanged. |
| Documentation coverage test | The documented Example Contracts requirement set now includes `SYSP_REQ_CONTRACT_TWO_PART` | 142 of 143 focused tests passed; `test_acceptance_setup_examples.DocNeedTests` still expects the old exact set. Tester confirmed it will update the expectation during acceptance. |
| Migration applicability | Project Manager confirmed the separate Migration Change closed without integration, so no Migration example is in scope. | Architect owns the pending correction to `SYSP_REQ_CONTRACT_TWO_PART` and `SYSP_VC_CONTRACT_TWO_PART_1`: name only current kinds explicitly and keep the rule for future multi-instance kinds. |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

Record implementation decisions that remain relevant to understanding or maintaining the outcome. The evidence explains why the chosen approach fits better than the relevant alternatives.

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Part 1 carries multi-instance rules once | `change.md` and `release.md` gain a `## Contract Rules` section; Part 2 templates gain a `**Process:**` header line with read-first instruction and lose duplicated process prose | Keep rules in every template; separate process files | Instances stop repeating process text on every read; `release.md` keeps every heading, protected row and command list that `check_release_record.py` reads. |
| Part 1 refresh on acknowledgement | ACK bullet and shared rule 5 add reading the Part 1 document named by the `Process` field | Rely on the template pointer alone | The pointer is only effective if the receiver reads it at the moment it takes over. |
| Compaction scope | Only `syspilot.contract-handling.instructions.md` compacted; every invariant and `applyTo: "**"` kept; `jarvis-*` untouched | Compact all instructions | Spec limits compaction to the Contract-handling instruction; Jarvis files are not Syspilot-owned. |
| Existing tests follow the rules into Part 1 | Prose asserts now read the Part 1 bullets (`log_rule`, trigger bullet, inventory wording) | Duplicate prose in templates | Behaviour asserted is unchanged; only its location moved. |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Syspilot Contracts/{change,release,contract-documents}.md`, `.github/instructions/syspilot.contract-handling.instructions.md` | Two-part structure, Part 1 refresh, compaction | `python -m unittest discover -s tests`: 511 tests OK; `python docs/docs-build.py clean`: 0 warnings, build succeeded |
| `tests/test_two_part_contracts.py` (new), `tests/test_acceptance_adoption_feedback.py`, `tests/test_acceptance_setup_examples.py` | Cover the structure and instruction invariants; follow moved prose | Included in the 511-test run |
| `docs/Example Contracts/*`, `migration.md` | Not changed: Example sync is the Technical Writer's; `migration.md` stays unsplit | n/a |

## Acceptance Testing

**Status:** complete

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Part 1 and Part 2 split at the canonical heading; Part 2 carries a `Process` pointer to the kind's Part 1 and says read first (change, release; Example change, release, process-change) | `SYSP_VC_CONTRACT_TWO_PART_1` | pass | `ProcessPointerTests` |
| Moved process prose appears once in Part 1 and not in Part 2; canonical and Example Part 1 keep every rule | `SYSP_VC_CONTRACT_TWO_PART_1` | pass | `SingleSourceTests` |
| Part 2 keeps its headings, closure checklist, Operation Mode line and a size ceiling | `SYSP_VC_CONTRACT_TWO_PART_1` | pass | `RuntimeStructureTests` |
| Specification names the kinds, excludes single-run `setup.md`/`setup-admin.md`, protects `check_release_record.py` and Jarvis files; doc Needs include the requirement | `SYSP_VC_CONTRACT_TWO_PART_1..2` | pass | `SpecificationTests`, `DocumentationTests`, `test_acceptance_setup_examples.DocNeedTests` |
| Handling instruction reads Part 1 before verifying responsibility, keeps every handoff rule, applies to `**` | `SYSP_VC_CONTRACT_TWO_PART_2` | pass | `HandlingInstructionTests` |

Commands: `python -m unittest tests.test_acceptance_two_part_contracts tests.test_acceptance_setup_examples` (29 + 30 OK); `python docs/docs-build.py clean` (0 warnings); `python -m unittest discover -s tests` (OK). Mutation check: 52 mutants over the templates, specification, doc Needs, guides and instruction; the one survivor of the first round (the instruction's `applyTo`) was killed by a new test, and the Part 1 growth mutant is intentionally not asserted. `test_acceptance_setup_examples` now expects `SYSP_REQ_CONTRACT_TWO_PART` in the Example Contracts set.

Observations (low, for Architect and Project Manager):
- The handling instruction shrank from 294 to 289 words (about 2%). The Observable Outcome says "measurably more compact" but the specification has no threshold; the change is mostly rephrasing.
- The Example `change.md` no longer carries the base sentence that responsibility returns to the Project Manager only for Closure; the canonical change.md never had it.

Untested: no live actor run on the two-part templates; `check_release_record.py` is covered only by the Developer's unit tests.

For User validation: open the canonical and Example `change.md`, confirm Part 2 shows the `Process` pointer and Part 1 holds the rules.

## Quality Review

**Status:** complete

**Current judgment:** proceed

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Specification, process and test review; strict build; full suite; MECE and Trace | Diff of req_contract_documents.rst and req_contract_handling.rst; SYSP_REQ_CONTRACT_TWO_PART, _INHERITANCE, _REFRESH, _HANDLING | Strict build 0 warnings; 540 tests OK; MECE and Trace on all four requirements `findings: []`; stamps not later than commits | None | No live actor run on two-part templates; the handling instruction shrank only about 2% (294 to 289 words) so measurably more compact has no threshold and is for User validation to judge; Example change.md lacks the Closure-responsibility sentence the canonical never had; Markdown text reviewed by reading only |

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

**Decision and evidence:** Accepted by the User on 2026-12-10 (`Approved`) after reviewing `docs/Syspilot Contracts/change.md` (human-readable, not terse shorthand, captures required behavior), including the `USER REVIEW REQUIRED` unattended Contract release and integration after `#18` and `#17`, with the recorded limits (no live actor run on the two-part templates; handling instruction ~2% shorter).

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

**Final outcome:** Accepted by the User on 2026-12-10 and squash-integrated into `development` at `916a9f1` (`feat: two-part-contracts-and-compaction`). All multi-instance Contract kinds (`change.md`, `release.md`, `process-change.md`) and `contract-documents.md` (Syspilot and Example) now follow the two-part structure (Part 1 durable process + slim Part 2 runtime template with `**Process:**` pointer and read-first instruction), and `.github/instructions/syspilot.contract-handling.instructions.md` is updated for Part 1 refresh. Checkout statistics record generated in `.syspilot/stats/two-part-contracts-and-compaction-stat.md`.
