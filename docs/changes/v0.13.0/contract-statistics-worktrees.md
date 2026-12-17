# Change Contract: contract-statistics-worktrees

**Status:** closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-04<br>
- **Operation Mode**: autonomous

- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-04 | 18:42 | Project Manager | Architect | User approved Contract release; handing over for specification and architecture impact analysis. |
| 2026-12-04 | 18:44 | Architect | Developer | Specified worktree session matching and `<Role>@<worktree>` attribution in `SYSP_REQ_CONTRACT_STATISTICS_SKILL` and added `SYSP_VC_CONTRACT_STATISTICS_SKILL_4`; dispositioned all impact candidates; strict build passed with 0 warnings. Handing to Developer for skill and unit-test implementation. |
| 2026-12-04 | 18:48 | Developer | Technical Writer | Implemented the three-part session match in `contract_stats.py` and updated `SKILL.md` and the record Limits line; unit test added. `docs/contract-statistics.md` still describes session selection by repository only. |
| 2026-12-04 | 18:51 | Technical Writer | Tester | Documented worktree coverage and Actor attribution. The strict documentation build passed and the Architect confirmed the guide matches the specification. |
| 2026-12-04 | 18:58 | Tester | Quality | 14 acceptance tests with real Git worktrees pass; strict build and full suite (318) OK; 19 of 20 mutants killed, the survivor is equivalent; no defects. Observation for the Architect: a subfolder cwd of the main checkout or an active worktree is not matched. Fixture store only. |
| 2026-12-04 | 19:02 | Quality | User | Proceed. Build, 318 tests, MECE and Trace clean. Real Jarvis worktree sessions not observed; subfolder cwd stays unmatched. |
| 2026-12-04 | 23:26 | User | Project Manager | User accepted the verified outcome for Closure. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User directed implementing the Research-reported worktree statistics fix as a Change Contract in autonomous mode on 2026-12-04.

### Goal

Include Copilot sessions executed in Git worktrees of the target repository when `syspilot.contract-statistics` collects usage for a Contract, while continuing to count main-checkout sessions and excluding unrelated sibling repositories.

### Value

Jarvis 0.37+ supports worktree-based Actors whose Copilot sessions record `cwd` as the worktree directory (for example `c:\workspace\<repo>.worktrees\<worktree>`) rather than the main repository root. Today `contract_stats.py` matches only `norm_path(row["cwd"]) == repo_key`, dropping every worktree Actor session and either under-reporting usage or failing with `The window holds no usage events`. Counting both active and historical worktrees makes Contract statistics accurate for worktree-based crews and formations.

### Scope

- Specification and verification criteria for `syspilot.contract-statistics` session matching (`SYSP_REQ_CONTRACT_STATISTICS_SKILL` and related VCs).
- Implementation in `.github/skills/syspilot.contract-statistics/scripts/contract_stats.py` and skill guidance in `.github/skills/syspilot.contract-statistics/SKILL.md` so sessions are matched when their `cwd` belongs to:
  1. the main repository checkout (`repo_key`),
  2. any active Git worktree reported for the repository by `git worktree list --porcelain`, or
  3. the repository's Jarvis worktree namespace (`<repo>.worktrees/<worktree>`) so already-decommissioned worktrees still match historical runs, without matching unrelated sibling repositories whose names merely share a prefix.
- User-facing documentation in `docs/contract-statistics.md` where session selection is described.
- Unit and acceptance tests covering main-checkout sessions, active Git worktrees, removed Jarvis worktrees, and exclusion of unrelated sibling repositories.

### Observable Outcome

Running `contract_stats.py` against a session store containing main-checkout sessions, active Git worktree sessions, historical `<repo>.worktrees/<worktree>` sessions, and unrelated sibling-repository sessions attributes all repository and worktree Actor sessions (including `<Role>@<worktree>` names) to the Contract usage record, excludes unrelated sibling repositories, and passes all unit, acceptance, and strict documentation checks.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User approved Contract release on 2026-12-04 | approved |
| Version control | yes | Project Manager | Branch `feature/contract-statistics-worktrees` created from `development` at `543a889`; squash-integrated into `development` at `dee4aef` | merged |
| Infrastructure impact | not applicable: this Change modifies only the contract-statistics skill, its specification, user-facing documentation, and tests; no workflow, CI, or packaging artifact is affected | Admin | — | not applicable |
| Product specification and architecture decisions | yes | Architect | Updated `SYSP_REQ_CONTRACT_STATISTICS_SKILL` and added `SYSP_VC_CONTRACT_STATISTICS_SKILL_4` in `docs/syspilot/requirements/req_contract_statistics.rst`; dispositioned all 6 impact candidates plus downstream artifacts; strict build 0 warnings | approved |
| User-facing documentation | yes | Technical Writer | Guide explains worktree inclusion, sibling exclusion, and Actor attribution; Architect review and strict build passed; existing `doc` Need links remain current | complete |
| Example sync | not applicable: this Change touches no role card, Contract process, or requirement describing one | Technical Writer | — | not applicable |
| Implementation and unit verification | yes | Developer | Changed artifacts and durable technical decisions are linked; the Developer wrote and ran the unit tests, and their commands and results are recorded | complete |
| Acceptance test design and results | yes | Tester | Requirement tests written and run by the Tester, with their commands and results, and the means for User validation trace to the intended outcome | complete |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; current verification judgment is `proceed` and no open quality issue remains | complete |
| User validation and approval | yes | User | User approved and accepted the verified outcome on 2026-12-04 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, checkout statistics run, and squash integration at `dee4aef` recorded | complete |

## Architecture And Specification

**Status:** approved

### Affected Artifacts

Built with the project's impact skill after a clean build.

Impact query: `python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_CONTRACT_STATISTICS_SKILL --direction both --depth 1 --flat --no-build`

| Artifact | Change | Rationale |
|---|---|---|
| `SYSP_REQ_CONTRACT_STATISTICS_SKILL` (`docs/syspilot/requirements/req_contract_statistics.rst`) | Updated | Specifies session `cwd` matching across main checkout, active Git worktrees (`git worktree list --porcelain`), and historical `<repo>.worktrees/<worktree>` namespace by path-segment boundary, plus preserving worktree-qualified Actor names (`<Role>@<worktree>`) |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_4` (`docs/syspilot/requirements/req_contract_statistics.rst`) | Added (not in pre-edit query) | Verification criterion covering main-checkout, active Git worktree, and removed Jarvis worktree inclusion, `<Role>@<worktree>` attribution, and exclusion of prefix-sharing sibling repositories |
| `SYSP_US_CONTRACT_STATISTICS` (`docs/syspilot/userstories/us_contract_statistics.rst`) | Unchanged | `SYSP_AC_CONTRACT_STATISTICS_1` already covers every participating actor in the Contract window without restricting to the main checkout |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_1` | Unchanged | Start-gate detection in git history is unaffected by session `cwd` matching |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_2` | Unchanged | Validated `ontology-example`-era figures remain unchanged |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_3` | Unchanged | Missing-input failure modes and plain-name validation remain unchanged |
| `SYSP_DOC_CONTRACT_STATISTICS` (`docs/contract-statistics.md`) | Technical Writer to update | Describes session selection by repository and time; must be updated to cover repository worktrees and sibling exclusion |
| `SYSP_DOC_UPGRADE` (`docs/upgrade.md`) | Unchanged (Technical Writer to confirm) | Mentions installing/running the skill during upgrade, not session `cwd` matching |
| `.github/skills/syspilot.contract-statistics/scripts/contract_stats.py` | Developer to update (not in query) | Realizes `SYSP_REQ_CONTRACT_STATISTICS_SKILL`: extend session `cwd` matching and update the Limits note to mention worktrees |
| `.github/skills/syspilot.contract-statistics/SKILL.md` | Developer to update (not in query) | Update session-selection guidance to state main checkout and repository worktrees |
| `tests/test_contract_statistics.py` | Developer to update (not in query) | Add unit tests for active Git worktrees, historical `<repo>.worktrees/<worktree>` paths, `<Role>@<worktree>` attribution, and prefix-sharing sibling exclusion |
| `tests/test_acceptance_contract_statistics.py` | Tester to update (not in query) | Add CLI acceptance tests verifying `SYSP_VC_CONTRACT_STATISTICS_SKILL_4` |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Three-part `cwd` match rule: (1) main repository checkout, (2) active Git worktrees from `git worktree list --porcelain`, (3) `<repo>.worktrees/<worktree>` path-segment prefix | Active worktrees can live outside `<repo>.worktrees/`, so `git worktree list --porcelain` captures all live worktrees; historical decommissioned Jarvis worktrees no longer appear in `git worktree list`, so matching `<repo>.worktrees/` with a trailing path separator captures them while preventing false positives on prefix-sharing sibling repos like `<repo>-other` or `<repo>.worktrees-other` (`SYSP_REQ_CONTRACT_STATISTICS_SKILL`, `SYSP_VC_CONTRACT_STATISTICS_SKILL_4`) |
| Preserve `<Role>@<worktree>` Actor names verbatim from session summaries | `contract_stats.py` extracts `Actor "([^"]+)"` from `sessions.summary`, which already retains worktree-qualified names; keeping them distinct in usage and activity tables avoids conflating worktree Actors with main-checkout Actors (`SYSP_REQ_CONTRACT_STATISTICS_SKILL`) |
| Strict documentation build after specification edits | `python docs/docs-build.py clean`: `Schema validation completed with 0 warning(s)`, `build succeeded.` |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| `docs/contract-statistics.md` | `SYSP_DOC_CONTRACT_STATISTICS` | Existing `SYSP_REQ_CONTRACT_STATISTICS_SKILL` link covers the amended session selection and attribution | Updated |
| `docs/upgrade.md` | `SYSP_DOC_UPGRADE` | Existing skill link covers installation and use during upgrade, not session selection | No change |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| `docs/contract-statistics.md` | Architect | Does the guide describe all three session match paths, sibling exclusion, and worktree Actor attribution without implying selection by Contract content? | `CONSULTRESPOND` for `686e9aa`: confirmed against `SYSP_REQ_CONTRACT_STATISTICS_SKILL` and `SYSP_VC_CONTRACT_STATISTICS_SKILL_4`, with no findings |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/contract-statistics.md` | Documented active and removed worktree coverage and distinct Actor rows; clarified that unrelated work in included worktrees still counts | Matched against `SYSP_REQ_CONTRACT_STATISTICS_SKILL` and the skill guidance; `python docs/docs-build.py clean` passed |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

Record implementation decisions that remain relevant to understanding or maintaining the outcome. The evidence explains why the chosen approach fits better than the relevant alternatives.

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Session match | `in_repository` accepts a `cwd` equal to the checkout or an active worktree from `git worktree list --porcelain`, or below `<repo>.worktrees\` | Match only `<repo>.worktrees\*` by prefix; match only the active worktrees | Active worktrees may live anywhere, removed Jarvis worktrees are no longer listed; the trailing separator and a non-empty remainder exclude `<repo>-other`, `<repo>.worktrees-other` and `<repo>.worktrees` itself. Path matching stays case-insensitive and separator-normalised as before |
| Actor names | Unchanged: `Actor "<name>"` from the summary | Strip the `@<worktree>` suffix | The summary already carries `<Role>@<worktree>`; keeping it gives each worktree Actor its own row, as the specification states |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `.github/skills/syspilot.contract-statistics/scripts/contract_stats.py` | Added `worktree_roots` and `in_repository`; `collect` uses them; Limits line names worktrees | `python -m unittest tests.test_contract_statistics tests.test_acceptance_contract_statistics`: 27 tests OK |
| `.github/skills/syspilot.contract-statistics/SKILL.md` | Session-selection bullet covers checkout, active worktrees, `<repo>.worktrees/` and `<Role>@<worktree>` rows | Read against the specification |
| `tests/test_contract_statistics.py` | `WorktreeSessionTests`: active worktree, removed worktree, nested path, four sibling cases excluded | Same run; full suite `python -m unittest discover -s tests`: 304 tests OK; `python docs/docs-build.py clean`: 0 warnings, build succeeded |

## Acceptance Testing

**Status:** complete

**Command:** `python -m unittest tests.test_acceptance_contract_statistics_worktrees` (14 tests, OK). Full suite `python -m unittest discover -s tests`: 318 tests OK. `python docs/docs-build.py clean`: strict build OK. The tests are in a new file beside `tests/test_acceptance_contract_statistics.py` and reuse its CLI helpers; the Affected Artifacts row that names the older file is satisfied by this sibling.

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Active Git worktree outside the Jarvis folder counts and has its own `<Role>@<worktree>` row; main-checkout role stays a separate row; forward-slash and upper-case `cwd` match | `SYSP_REQ_CONTRACT_STATISTICS_SKILL`, `_SKILL_4` | pass | `ActiveWorktreeTests` (real `git worktree add`, CLI run) |
| Removed Jarvis worktree under `<repo>.worktrees/` still counts after `git worktree remove`; path below it counts; trailing-separator main checkout counts | `_SKILL_4` | pass | `JarvisNamespaceTests` |
| Prefix-sharing siblings (`<repo>-other`, `<repo>.worktrees-other/…`, `<repo>2`, `<repo>.worktreesx/…`), the bare namespace and another repository's namespace are excluded | `_SKILL_4` | pass | `JarvisNamespaceTests`, `WindowAndTotalsTests` |
| Window bounds apply to worktree sessions; total is the sum of main, active and removed sessions without siblings; the record names worktrees in its Limits | `_SKILL_1`, `_SKILL_4` | pass | `WindowAndTotalsTests` |
| Requirement, VC 4, guide and skill guidance state the three match paths, sibling exclusion and attribution | `_SKILL_4`, `SYSP_DOC_CONTRACT_STATISTICS` | pass | `SpecificationAndGuideTests` |

**Mutation check:** 20 mutants of `contract_stats.py` (match rule, path normalisation, worktree list, filter, window), of the requirement and VC 4, the guide and `SKILL.md`; 19 were killed. The survivor (`startswith(namespace)` without the non-empty-remainder check) is equivalent: path normalisation strips the trailing separator, so the bare namespace can never start with the namespace.

**Defects:** none. **Observation, not a defect:** a session whose `cwd` is a subfolder of the main checkout or of an active worktree is not matched, because only equality is checked for those roots (subfolders are matched only under `<repo>.worktrees/`). The specification does not require subfolder matching and I did not assert it; the Architect may decide whether it should.

**Untested:** the fixture store is hand-made and the Jarvis layout is imitated with temporary directories; no real Copilot session store or Jarvis worktree was read. Matching is case-insensitive and separator-normalised as on Windows; behaviour on a case-sensitive file system is not checked.

## Quality Review

**Status:** complete

**Current judgment:** proceed

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Strict build and full test suite | Whole repository at `3d85284` | `python docs/docs-build.py clean`: 0 warnings; `python -m unittest discover -s tests`: 318 tests OK (1 skipped). Re-run because the recorded counts (304, 318) come from different revisions | None | None |
| MECE and Trace | `SYSP_REQ_CONTRACT_STATISTICS_SKILL` | Same-document MECE and Trace depth 2 report no findings; semantic review done by reading the requirement, VC 4, code, skill text and guide against each other | None | Tools do not review meaning |
| Code and text read | Diff `development..HEAD` | Three-part match, path-segment boundary and non-empty remainder agree with requirement, VC 4, guide and Limits line. The Tester's subfolder observation is not a defect: equality-only matching for checkout and worktrees predates this Change and the specification does not require subfolders | None | Subfolder `cwd` stays unmatched; Architect may decide |
| Handover stamps | Five log rows against their commits | All at or before their commits | None | None |
| Real session store and case-sensitive file systems | Observable Outcome | Not run: Tester used a hand-made fixture store and real `git worktree` runs; no real Jarvis worktree session was read | None | Stated limit, not evidence of User acceptance |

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

**Decision and evidence:** Accepted by the User on 2026-12-04 (`approved`) after reviewing Quality's `proceed` judgment at `779bf3c` and the documented limits (fixture store plus real Git worktrees; subfolder `cwd` remains unmatched).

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

**Final outcome:** Accepted by the User on 2026-12-04 and squash-integrated into `development` at `dee4aef` (`feat: contract-statistics-worktrees`). `syspilot.contract-statistics` now matches sessions in the main checkout, active Git worktrees, and removed `<repo>.worktrees/` directories while excluding unrelated sibling repositories and preserving `<Role>@<worktree>` attribution. Checkout statistics record generated in `.syspilot/stats/contract-statistics-worktrees-stat.md`.
