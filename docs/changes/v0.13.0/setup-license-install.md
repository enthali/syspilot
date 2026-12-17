# Change Contract: setup-license-install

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
| 2026-12-08 | 23:30 | Project Manager | Architect | User authorized overnight unattended execution of #18 (`LICENSE`/`NOTICE` installation into `.syspilot/`), including Contract release (`USER REVIEW REQUIRED`); handing over for specification and architecture impact analysis. |
| 2026-12-08 | 23:32 | Architect | Admin | Updated `SYSP_REQ_SETUP_INSTALLATION` and added `SYSP_VC_SETUP_INSTALLATION_7` in `req_setup.rst` for `.syspilot/LICENSE` and conditional `.syspilot/NOTICE` (`release-owned`, target root untouched); dispositioned all 12 impact candidates; strict build 0 warnings. Handing to Admin for Infrastructure Impact assessment. |
| 2026-12-08 | 23:33 | Admin | Architect | Assessed archives and workflow; Architect confirmed ignored license and notice destinations require pre-write checking and committed-tree verification. Infrastructure assessment remains pending that clarification. |
| 2026-12-08 | 23:34 | Architect | Admin | Clarified `SYSP_REQ_SETUP_INSTALLATION` and `SYSP_VC_SETUP_INSTALLATION_7`: pre-write `git check-ignore` covers `.syspilot/LICENSE` and conditional `.syspilot/NOTICE` (blocking without silently overriding `.gitignore` or force-adding), and Phase 6 integration verifies committed persistence in the integrated commit tree on `{integration branch}`; strict build 0 warnings. Returning for Infrastructure row closure. |
| 2026-12-08 | 23:35 | Admin | Developer | Completed the infrastructure assessment; the specification now addresses ignored destinations and committed-tree verification. Hosted archives and live target installation remain unverified. |
| 2026-12-08 | 23:37 | Developer | Technical Writer | Implemented the license and notice rows, ignore check and committed-tree check in setup-admin.md with tests; suite and strict build pass. Documentation open. |
| 2026-12-08 | 23:40 | Technical Writer | Tester | Documented license and notice installation and verification. Architect factual review, strict build, and eight focused tests passed. |
| 2026-12-08 | 23:47 | Tester | Quality | Added 26 acceptance tests (20 mutants killed); suite 483 and strict build pass. No findings. Live Setup untested. |
| 2026-12-08 | 23:51 | Quality | User | Verdict proceed; strict build, 483 tests, MECE and Trace re-run clean. Live Setup and hosted archives unverified. |
| 2026-12-10 | 06:17 | User | Project Manager | User approved and accepted the verified outcome (including unattended Contract release) for Closure. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User decided on 2026-12-08 that Setup must copy Syspilot's MIT `LICENSE` into `.syspilot/LICENSE` (and `NOTICE` into `.syspilot/NOTICE` when present in the pinned Syspilot release commit) without touching target root files, and authorized unattended overnight execution on 2026-12-08 (`USER REVIEW REQUIRED` on Contract wording at User validation).

### Goal

Ensure Pristine Syspilot Setup (`docs/Syspilot Contracts/setup-admin.md`) installs Syspilot's MIT `LICENSE` to `.syspilot/LICENSE` as a `release-owned` file (and copies root `NOTICE` to `.syspilot/NOTICE` as `release-owned` when the pinned Syspilot release commit contains a root `NOTICE`), without ever creating, modifying, or overwriting a target project's own root `LICENSE` or `NOTICE`.

### Value

Syspilot's MIT `LICENSE` requires including the copyright and permission notice in copies or substantial portions of the Software. Setup copies Syspilot release skills, instructions, and example Contracts into adopting projects; placing Syspilot's `LICENSE` (and `NOTICE` when present) inside `.syspilot/` satisfies that condition cleanly without colliding with the adopting project's own root license or notice files.

### Scope

- Product specification and verification criteria for Setup installation inventory (`docs/syspilot/requirements/req_setup.rst` and any related verification criteria).
- Canonical Admin Setup Contract (`docs/Syspilot Contracts/setup-admin.md`) installation inventory and verification rules for `.syspilot/LICENSE` (required, copied from pinned commit root `LICENSE`) and `.syspilot/NOTICE` (copied from pinned commit root `NOTICE` only when present in that commit; omitted cleanly when absent).
- Infrastructure impact confirmation (Admin) for release packaging / archive verification.
- User-facing documentation (`docs/getting-started.md`, `docs/operations.md`, `docs/upgrade.md`, or other guides identified by impact analysis) where installed `.syspilot/` contents are described.
- Automated unit and acceptance tests verifying `.syspilot/LICENSE` inventory rules, conditional `.syspilot/NOTICE` handling, and preservation of target project root `LICENSE`/`NOTICE`.

### Observable Outcome

- `docs/Syspilot Contracts/setup-admin.md` and `docs/syspilot/requirements/req_setup.rst` specify that Setup copies pinned-commit `LICENSE` to `.syspilot/LICENSE` (`release-owned`) and copies pinned-commit `NOTICE` to `.syspilot/NOTICE` (`release-owned`) when present, while leaving any target project root `LICENSE` or `NOTICE` untouched.
- User-facing documentation describing `.syspilot/` contents aligns with the specification.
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
| Version control | yes | Project Manager | Branch `feature/setup-license-install` created from `development` at `f612bcb`; squash-integrated into `development` at `6f85a05` | merged |
| Infrastructure impact | yes | Admin | Local source archives, workflow and target ignore behavior assessed; no workflow change identified. Hosted archive and live installation remain unverified | complete |
| Product specification and architecture decisions | yes | Architect | Updated `SYSP_REQ_SETUP_INSTALLATION` and added `SYSP_VC_SETUP_INSTALLATION_7` in `docs/syspilot/requirements/req_setup.rst`; dispositioned all 12 impact candidates plus downstream artifacts; strict build 0 warnings | approved |
| User-facing documentation | yes | Technical Writer | Getting Started and Operations document license and notice installation; Architect review and strict build passed; existing Need links remain current | complete |
| Example sync | not applicable: this Change updates only Syspilot's Admin Setup inventory and documentation for `.syspilot/LICENSE` and conditional `.syspilot/NOTICE`; no role card or generic Example Contract changes | Technical Writer | — | not applicable |
| Implementation and unit verification | yes | Developer | Changed artifacts and durable technical decisions are linked; the Developer wrote and ran the unit tests, and their commands and results are recorded | complete |
| Acceptance test design and results | yes | Tester | Requirement tests written and run by the Tester, with their commands and results, and the means for User validation trace to the intended outcome | complete |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; current verification judgment is `proceed` and no open quality issue remains | complete |
| User validation and approval | yes | User | User approved and accepted the verified outcome on 2026-12-10 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, checkout statistics run, and squash integration at `6f85a05` recorded | complete |

## Architecture And Specification

**Status:** approved

### Affected Artifacts

Built with the project's impact skill after a clean build.

Impact query: `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_SETUP_INSTALLATION --direction both --depth 1 --flat --no-build`

| Artifact | Change | Rationale |
|---|---|---|
| `SYSP_REQ_SETUP_INSTALLATION` (`docs/syspilot/requirements/req_setup.rst`) | Updated | Specifies copying pinned-commit root `LICENSE` to `.syspilot/LICENSE` (`release-owned`) and root `NOTICE` to `.syspilot/NOTICE` (`release-owned`) when present (omitted cleanly when absent), applying the release-owned collision rule, and leaving target project root `LICENSE`/`NOTICE` untouched |
| `SYSP_VC_SETUP_INSTALLATION_7` (`docs/syspilot/requirements/req_setup.rst`) | Added (not in pre-edit query) | Verification criterion covering `.syspilot/LICENSE`, conditional `.syspilot/NOTICE`, release-owned collision handling, and target root preservation |
| `SYSP_REQ_SETUP`, `SYSP_US_SETUP`, `SYSP_VC_SETUP_INSTALLATION_1..6` | Unchanged | Top-level Setup Contract, inventory ownership classes, additive installation, ignored-output blocking, baseline identity, and coding-guidelines criteria remain valid |
| `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_UPGRADE`, `SYSP_DOC_PRODUCT_MODEL` (`docs/syspilot/documentation/index.rst` and linked guides) | Technical Writer to assess/update | Document `.syspilot/LICENSE` and conditional `.syspilot/NOTICE` where `.syspilot/` contents or installation outputs are described; `:includes:` links already reference `SYSP_REQ_SETUP_INSTALLATION` |
| `docs/Syspilot Contracts/setup-admin.md` | Developer to update (not in query) | Add `Syspilot license` (`.syspilot/LICENSE`, required `release-owned`) and `Syspilot notice` (`.syspilot/NOTICE`, conditional `release-owned` when pinned commit has root `NOTICE`) rows to `Installation Jobs` and ensure target root `LICENSE`/`NOTICE` preservation and Integrity verification cover them |
| Release packaging / archive (`LICENSE`, `NOTICE`, `.github/workflows/release.yml`) | Admin (`Infrastructure impact`, not in query) | Confirm pinned-commit availability of `LICENSE` and conditional `NOTICE` in release archives and any workflow/packaging impact |
| `tests/test_setup_contract_feedback.py`, `tests/test_acceptance_setup_feedback_2.py` (or dedicated acceptance test module) | Developer / Tester (not in query) | Add unit and acceptance tests verifying `.syspilot/LICENSE`, conditional `.syspilot/NOTICE` (present and absent cases), collision handling, and untouched target root `LICENSE`/`NOTICE` |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Install `LICENSE` and conditional `NOTICE` under `.syspilot/` as `release-owned` rather than at target project root | Satisfies MIT `LICENSE` redistribution terms for copied Syspilot skills, instructions, and example Contracts without colliding with an adopting project's own root `LICENSE` or `NOTICE`; `release-owned` keeps them immutable with retain-identical / block-on-differing collision handling (`SYSP_REQ_SETUP_INSTALLATION`, `SYSP_VC_SETUP_INSTALLATION_7`) |
| Conditional `.syspilot/NOTICE` tied to presence of root `NOTICE` in the pinned Syspilot release commit | Older or minimal releases without a root `NOTICE` (including current `development` before PR #66 merges) remain valid Setup sources without error, while releases containing root `NOTICE` copy it to `.syspilot/NOTICE` (`SYSP_REQ_SETUP_INSTALLATION`, `SYSP_VC_SETUP_INSTALLATION_7`) |
| Strict documentation build after specification edits | `python docs/docs-build.py clean`: `Schema validation completed with 0 warning(s)`, `build succeeded.` |
| Pre-write ignore check and committed-tree verification (Admin CONSULT, 2026-12-08) | Extended `SYSP_REQ_SETUP_INSTALLATION` and `SYSP_VC_SETUP_INSTALLATION_7`: Phase 1 `git check-ignore` inspects `.syspilot/LICENSE` and (when present in pinned commit) `.syspilot/NOTICE`, blocking on any excluding ignore rule and requiring explicit User approval for an additive ignore-policy adjustment without silently overriding `.gitignore` or force-adding; Phase 6 verifies committed persistence in the integrated commit tree on `{integration branch}` rather than relying on disk readback alone (`python docs/docs-build.py clean`: 0 warnings) |

## Infrastructure Impact

**Status:** complete

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| Source packaging | No workflow change identified | Baseline `f612bcb` contains root `LICENSE` and no root `NOTICE`; PR #66 commit `e2cd21f` contains both. Local `git archive` lists the available files in each case and `.gitattributes` has no export exclusions. No hosted archive or future release tag was checked. |
| Release workflow | No workflow change identified | `.github/workflows/release.yml` checks out the selected revision, builds documentation and runs the full test suite; it creates no separate source package with an explicit license file list. Hosted execution remains unverified. |
| Target Git ignore | Specification clarified; implementation pending | This repository's `.gitignore` ignores `.syspilot/`: `git check-ignore` reports both `.syspilot/LICENSE` and `.syspilot/NOTICE` ignored. Disk readback alone cannot show committed persistence. The revised specification requires a pre-write check, User-approved ignore-policy adjustment when needed, and verification in the integrated commit tree; Developer must implement it. |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| Getting Started and Operations | `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS` | Existing `SYSP_REQ_SETUP_INSTALLATION` links remain current | Updated |
| Upgrade and Product Model | Existing `doc` Needs unchanged | Neither guide lists these pristine Setup outputs; Upgrade does not run Setup | No change |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| Getting Started and Operations | Architect | Do the guides match the installed destinations, conditional notice, collision and ignore handling, and committed-tree verification? | `CONSULTRESPOND` for `af108f6`: confirmed against `SYSP_REQ_SETUP_INSTALLATION` and `SYSP_VC_SETUP_INSTALLATION_7`; clarified that the collision rule applies to both destinations when selected by the inventory. |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| Getting Started and Operations | Documented license and notice placement, root-file preservation, ignore and collision handling, and verification after merge | Strict documentation build and eight focused Setup tests passed |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

Record implementation decisions that remain relevant to understanding or maintaining the outcome. The evidence explains why the chosen approach fits better than the relevant alternatives.

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Two inventory rows | `Syspilot license` (required) and `Syspilot notice` (only with a root `NOTICE` in the verified commit), both release-owned | One combined row; seeded copy | Release-owned gives retain-identical/block-on-differing and a different collision rule for NOTICE would not fit one row. |
| Ignore check | Phase 1 step 8 extends `git check-ignore` to both destinations and stops until the User approves an additive ignore adjustment | Force-add; silent `.gitignore` edit | Spec forbids both; this repository ignores `.syspilot/`. |
| Persistence proof | New Phase 6 step 5 checks `git ls-tree` and blob equality on `{integration branch}` | Disk readback | Disk readback cannot show committed persistence. |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Syspilot Contracts/setup-admin.md` | Two inventory rows, Phase 1 step 8 ignore check, Phase 6 step 5 | `tests/test_setup_license_install.py` (5 tests) |
| `tests/test_setup_license_install.py` | New | `python -m unittest discover -s tests`: 457 tests, OK; `python docs/docs-build.py clean`: 0 warnings. Live installation and hosted archives untested. |

## Acceptance Testing

**Status:** complete

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Inventory: two new rows with the header's cell count, placed after the statistics folder, unique destinations, exactly `.syspilot/LICENSE` and `.syspilot/NOTICE`, sourced from the verified commit's root files, retain-identical/block-on-differing on both, only the notice conditional, no root `LICENSE`/`NOTICE` destination | `SYSP_REQ_SETUP_INSTALLATION`, `SYSP_VC_SETUP_INSTALLATION_7` | pass | `InventoryAcceptanceTests` in `tests/test_acceptance_setup_license_install.py` |
| Contract steps agree with the specification: Phase 1 ignore check before any write and keeps the `.syspilot/stats/` exception; Phase 6 step 5 follows the merge, compares each blob with the source blob and blocks on a missing or differing entry; the notice is conditional in every place it is named; the verification criterion verifies the requirement | same | pass | `ContractAgreementTests` |
| User guides match the Contract on destinations, untouched root files, conditional notice, collision, ignore approval, no force-add and the committed-tree check; the cross-link resolves; the `doc` Needs still include the requirement | `SYSP_REQ_SETUP_INSTALLATION` | pass | `GuideAgreementTests` |
| The prescribed Git commands behave as the Contract assumes, in a scratch repository: `git check-ignore` flags both destinations under `.syspilot/` and not under `.syspilot/stats/`; disk readback passes while the committed tree lacks an ignored license; the committed blob equals the source blob; the target root `LICENSE` is untouched and no notice appears without a source | same | pass | `PrescribedGitCommandTests` |

Commands: `python -m unittest tests.test_acceptance_setup_license_install` (26 tests, OK); `python -m unittest discover -s tests` (483 tests, OK, at `f129243`); `python docs/docs-build.py clean` (0 warnings).

Mutation check: 20 mutants over the Admin Contract, the specification, both guides and the Getting Started link; all killed. One survivor (notice destination changed to the statistics folder) led to the destination-equality test; it is now killed.

Findings: none. The Developer's test file `tests/test_setup_license_install.py` was not repeated; the Contract's step 5 requires blob equality while `SYSP_VC_SETUP_INSTALLATION_7` says only that the files exist in the integrated commit, which is weaker but consistent.

Untested: no live Setup run against a target project, so the generated script's actual copy, retain and block behaviour is not exercised; no hosted archive; the scratch-repository tests use `LICENSE` of this repository's `HEAD` as the verified-commit source and never a real release with a root `NOTICE`.

User validation: run Setup against a scratch project whose `.gitignore` contains `.syspilot/`, check that Setup stops before writing, approve an additive ignore adjustment, and confirm `.syspilot/LICENSE` is in the integration branch tree and the project's own root `LICENSE` is unchanged.

## Quality Review

**Status:** complete

**Current judgment:** proceed

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Specification, process and test review; strict build; full suite; MECE and Trace | Diff development...2a8f3b9 (setup-admin.md, req_setup.rst, guides, 2 test files); SYSP_REQ_SETUP_INSTALLATION | Strict build 0 warnings; 483 tests OK; MECE and Trace on SYSP_REQ_SETUP_INSTALLATION indings: []; handover stamps not later than commits | None | No live Setup run; hosted archives and target installation unverified (Admin and Tester stated); Markdown process text reviewed by reading only |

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

**Decision and evidence:** Accepted by the User on 2026-12-10 (`Approved`), including the `USER REVIEW REQUIRED` unattended Contract release, with the recorded limits (no live Setup run or hosted archive check observed).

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

**Final outcome:** Accepted by the User on 2026-12-10 and squash-integrated into `development` at `6f85a05` (`feat: setup-license-install`). Admin Setup now installs `.syspilot/LICENSE` and conditional `.syspilot/NOTICE` as `release-owned` files without touching target project root files, with pre-write ignore checks and committed-tree verification. Checkout statistics record generated in `.syspilot/stats/setup-license-install-stat.md`.
