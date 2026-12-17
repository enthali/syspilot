# Change Contract: contract-statistics-crew-filter

**Status:** closed<br>
**Process:** docs/Syspilot Contracts/change.md. Read it first; its rules apply to this Contract.<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-12<br>
**Assigned crew:** Crew1<br>
- **Operation Mode**: autonomous

- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.

## Handover log

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-12 | 06:24 | Project Manager | Architect@Crew1 | User approved Contract release; handing over on `Crew1` for specification and architecture impact analysis. |
| 2026-12-12 | 06:34 | Architect@Crew1 | Developer@Crew1 | Specified crew-scoped session filtering, CLI/header precedence, `Quality@<crew>` phase-marker handling, and header/Limits scope reporting in `req_contract_statistics.rst` (`SYSP_REQ_CONTRACT_STATISTICS_SKILL`, `SYSP_VC_CONTRACT_STATISTICS_SKILL_5`, `SYSP_REQ_CONTRACT_STATISTICS_RECORD`, `SYSP_VC_CONTRACT_STATISTICS_RECORD_1`); dispositioned all 12 impact IDs individually; strict build 0 warnings. |
| 2026-12-12 | 06:41 | Developer@Crew1 | Technical Writer@Crew1 | Implemented and unit-verified crew precedence, automatic Contract-header detection, scoped worktree selection, record scope reporting, and `Quality@<crew>` phase handling; implementation section records the commands and results. |
| 2026-12-12 | 06:47 | Technical Writer@Crew1 | Tester@Crew1 | Updated `docs/contract-statistics.md` (`SYSP_DOC_CONTRACT_STATISTICS`) for crew filtering, confirmed `docs/upgrade.md` (`SYSP_DOC_UPGRADE`) needs no change, recorded `Architect@Crew1` factual review, and verified `SpecificationAndGuideTests` (4 OK) and strict build (0 warnings). |
| 2026-12-12 | 06:59 | Tester@Crew1 | Quality@Crew1 | Added ten passing black-box crew-scope scenarios; acceptance is ready for Quality review. |
| 2026-12-12 | 07:01 | Quality@Crew1 | Developer@Crew1 | Blocked: two reproduced automatic crew-selection errors can misattribute usage. |
| 2026-12-12 | 07:03 | Developer@Crew1 | Quality@Crew1 | Fixed deletion-history fallback and header-only `Assigned crew` parsing; both CLI regressions and the no-readable-version failure test pass. |
| 2026-12-12 | 07:08 | Quality@Crew1 | Developer@Crew1 | Confirmed both CLI regressions; the history fix still treats non-deletion read failures like deletions. |
| 2026-12-12 | 07:09 | Developer@Crew1 | Quality@Crew1 | Distinguished absent commit-tree paths from failed reads of existing blobs; the newest-read failure stops without using an older assignment. |
| 2026-12-12 | 07:14 | Quality@Crew1 | User | Quality judgment is `proceed`; no issues remain. User validation is pending. |
| 2026-12-12 | 10:58 | User | Project Manager | User approved and accepted the verified outcome for Closure, squash integration, and push to origin/development. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | released |
| development | Project Manager | released |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User directed starting Backlog #23 (`contract-statistics-crew-filter`) on `Crew1` on 2026-12-12.

### Goal

Add crew-aware session filtering to `syspilot.contract-statistics` (`contract_stats.py`) so that when parallel Contracts run in separate worktree crews (`Crew1`, `Crew2`, etc.) within overlapping time windows, the usage record can attribute only the sessions belonging to the Contract's assigned crew (plus root Actors such as `Project Manager` and root `Admin`, while excluding other crews' worktree sessions):
- Support an explicit `--crew <name>` CLI option (e.g. `--crew Crew1`) and automatic detection of `**Assigned crew:** <name>` from the located Contract file when `--crew` is omitted (with an explicit override such as `--all-crews` or clean fallback to all repository worktrees when no `Assigned crew` header is present, preserving backwards compatibility with older Contracts).
- Record the applied crew filter (or unfiltered scope) in the generated statistics header and `Limits` section.

### Value

With Syspilot running parallel worktree crews (`Crew1` and `Crew2`), overlapping Contract windows currently lump both crews' usage into each Contract's statistics record. Crew-scoped filtering makes per-Contract AIU, call, and token figures accurate for parallel multi-crew work while staying backwards-compatible with single-crew and historical Contracts.

### Scope

- Product specification and verification criteria for `syspilot.contract-statistics` (`docs/syspilot/requirements/req_contract_statistics.rst`).
- Implementation in `.github/skills/syspilot.contract-statistics/scripts/contract_stats.py` and skill guidance in `.github/skills/syspilot.contract-statistics/SKILL.md`.
- User-facing documentation in `docs/contract-statistics.md`.
- Automated unit and acceptance tests covering automatic `Assigned crew` detection, explicit `--crew` override, exclusion of concurrent other-crew sessions, inclusion of root Actors (`Project Manager`, root `Admin`), and backwards-compatible unfiltered behavior for Contracts without `Assigned crew`.

### Observable Outcome

- Running `contract_stats.py` on a Contract with `**Assigned crew:** Crew1` (or with `--crew Crew1`) counts `Crew1` worktree sessions and root-checkout sessions while excluding concurrent `Crew2` sessions, and states the crew filter in the generated `.syspilot/stats/<contract>-stat.md` header and limits.
- Running `contract_stats.py` on a historical Contract without `Assigned crew` (or with `--all-crews`) preserves existing whole-repository + all-worktrees behavior.
- Strict documentation build (`uv run python docs/docs-build.py clean`) passes with 0 warnings, MECE/Trace checks pass, and the full test suite passes.

## Artifacts, Ownership And Process Gates

**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User approved Contract release on 2026-12-12 | approved |
| Version control | yes | Project Manager | Branch `feature/contract-statistics-crew-filter` created from `development` at `8988baf` in `Crew1`; squash-integrated into `development` at `c28a2d6` and `development` pushed to `origin` after the closure commit | merged |
| Infrastructure impact | not applicable: this Change modifies only the `syspilot.contract-statistics` skill script, its specification, user-facing guide, and tests; no workflow, CI, or packaging artifact is affected | Admin | — | not applicable |
| Product specification and architecture decisions | yes | Architect | Updated `SYSP_REQ_CONTRACT_STATISTICS_SKILL` (added `SYSP_VC_CONTRACT_STATISTICS_SKILL_5`) and `SYSP_REQ_CONTRACT_STATISTICS_RECORD` (updated `SYSP_VC_CONTRACT_STATISTICS_RECORD_1`) in `docs/syspilot/requirements/req_contract_statistics.rst`; dispositioned all 12 impact IDs individually plus downstream artifacts; strict build 0 warnings | complete |
| User-facing documentation | yes | Technical Writer | Updated `docs/contract-statistics.md` (`SYSP_DOC_CONTRACT_STATISTICS`) and confirmed `docs/upgrade.md` (`SYSP_DOC_UPGRADE`) needs no change; `Architect@Crew1` factual review recorded; `SpecificationAndGuideTests` (4 OK) and strict build (0 warnings) pass | complete |
| Example sync | not applicable: this Change touches no role card, Contract process, or requirement describing one | Technical Writer | — | not applicable |
| Implementation and unit verification | yes | Developer | `contract_stats.py` skips only absent commit-tree paths, fails explicitly when an existing blob cannot be read, and parses `Assigned crew` only in the header; 60 targeted tests and the full suite pass | complete |
| Acceptance test design and results | yes | Tester | Ten black-box scenarios in `tests/test_acceptance_contract_statistics_worktrees.py`; 56 targeted tests and 588 full-suite tests pass, with strict docs, MECE/Trace, and mutation evidence recorded below | complete |
| Quality review | yes | Quality | `proceed`: automation covers crew scope and output; the deletion, body-only field, and newest-version read failure findings are resolved | complete |
| User validation and approval | yes | User | User approved and accepted the verified outcome on 2026-12-12 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, live crew-filtered checkout statistics run, and squash integration at `c28a2d6` recorded; pushing `development` to `origin` and detaching/releasing `Crew1` follow this closure commit | complete |

## Architecture And Specification

**Status:** complete

### Affected Artifacts

Impact queries:
- `uv run python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_US_CONTRACT_STATISTICS --direction in --depth 1 --flat`
- `uv run python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_CONTRACT_STATISTICS_SKILL --direction both --depth 1 --flat`
- `uv run python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSP_REQ_CONTRACT_STATISTICS_RECORD --direction both --depth 1 --flat`

| Artifact | Change | Rationale |
|---|---|---|
| `SYSP_US_CONTRACT_STATISTICS` (`docs/syspilot/userstories/us_contract_statistics.rst`) | no change | Story already states recording participating actors' credit use and runtime per finished Contract |
| `SYSP_AC_CONTRACT_STATISTICS_1` (`docs/syspilot/userstories/us_contract_statistics.rst`) | no change | Acceptance criterion already scopes the usage record to each participating actor in the Contract's window |
| `SYSP_REQ_CONTRACT_STATISTICS_SKILL` (`docs/syspilot/requirements/req_contract_statistics.rst`) | modified | Specifies `--crew <name>`, `--all-crews`, automatic `**Assigned crew:** <name>` detection from the newest committed Contract file across branches, crew-scoped `cwd` matching (main checkout + matching active Git worktree + `<repo>.worktrees/<name>` path-segment boundary), and explicit failure on conflicting or non-plain crew arguments |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_1` (`docs/syspilot/requirements/req_contract_statistics.rst`) | no change | Start-gate detection in Git history across renames is unaffected |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_2` (`docs/syspilot/requirements/req_contract_statistics.rst`) | no change | Validated `ontology-example`-era explicit-window figures (no `Assigned crew`) remain unchanged |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_3` (`docs/syspilot/requirements/req_contract_statistics.rst`) | no change | Existing missing-store, missing-gate, empty-window, and plain-contract-name failure checks remain unchanged |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_4` (`docs/syspilot/requirements/req_contract_statistics.rst`) | no change | Unfiltered three-part repository/worktree matching and sibling-prefix exclusion remain unchanged |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_5` (`docs/syspilot/requirements/req_contract_statistics.rst`) | added (not in pre-edit query) | Verifies automatic `Assigned crew` detection, explicit `--crew`, `--all-crews` / missing-header unfiltered fallback, main-checkout root Actor retention, exclusion of `Crew2` and prefix-sharing `Crew10`, and failure on conflicting or non-plain crew arguments |
| `SYSP_REQ_CONTRACT_STATISTICS_RECORD` (`docs/syspilot/requirements/req_contract_statistics.rst`) | modified | Requires recording the crew filter and its source (or `none` when unfiltered, noting main-checkout inclusion) in the header, recognizing `Quality@<crew>` for the phase split, and stating the filtered or unfiltered worktree scope in `Limits` |
| `SYSP_VC_CONTRACT_STATISTICS_RECORD_1` (`docs/syspilot/requirements/req_contract_statistics.rst`) | modified | Extends record verification to cover the crew-filter header field, `Quality@<crew>` phase split, and filtered/unfiltered `Limits` statement |
| `SYSP_REQ_CONTRACT_STATISTICS_CLOSURE` (`docs/syspilot/requirements/req_contract_statistics.rst`) | no change | Closure checklist step in Change and Release Contracts is unchanged because `Assigned crew` is detected automatically at checkout |
| `SYSP_REQ_SETUP_STATISTICS` (`docs/syspilot/requirements/req_contract_statistics.rst`) | no change | Setup installation of the skill and `.syspilot/stats/` ignore handling are unchanged |
| `SYSP_DOC_CONTRACT_STATISTICS` (`docs/syspilot/documentation/index.rst`, `docs/contract-statistics.md`) | `doc` Need unchanged; guide modified (Technical Writer) | `:includes:` already links `SYSP_REQ_CONTRACT_STATISTICS_SKILL` and `SYSP_REQ_CONTRACT_STATISTICS_RECORD`; `docs/contract-statistics.md` must document `Assigned crew` auto-detection, `--crew`, `--all-crews`, root Actor inclusion, other-crew exclusion, and the crew-filter header/Limits |
| `SYSP_DOC_UPGRADE` (`docs/syspilot/documentation/index.rst`, `docs/upgrade.md`) | no change (Technical Writer to confirm) | Mentions copying the statistics skill and `.syspilot/stats/` preparation during upgrade, not session-filter CLI flags |
| `.github/skills/syspilot.contract-statistics/scripts/contract_stats.py` | modified (Developer, added by hand) | Realizes `SYSP_REQ_CONTRACT_STATISTICS_SKILL`: implement `--crew`, `--all-crews`, `**Assigned crew:**` parsing, crew-filtered `cwd` matching, and header/`Limits` rendering |
| `.github/skills/syspilot.contract-statistics/SKILL.md` | modified (Developer, added by hand) | Realizes `SYSP_REQ_CONTRACT_STATISTICS_RECORD`: document `--crew`, `--all-crews`, automatic `Assigned crew` detection, and crew-filter header/`Limits` while preserving existing worktree/sibling guidance |
| `tests/test_contract_statistics.py` | modified (Developer, added by hand) | Unit tests for crew-filter precedence, `Assigned crew` extraction, crew-scoped session matching, invalid/conflicting flags, `Quality@<crew>` phase split, and header/`Limits` output |
| `tests/test_acceptance_contract_statistics_worktrees.py` / `tests/test_acceptance_contract_statistics.py` | modified (Tester, added by hand) | Black-box CLI acceptance tests verifying `SYSP_VC_CONTRACT_STATISTICS_SKILL_5` and `SYSP_VC_CONTRACT_STATISTICS_RECORD_1` |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Crew-filter precedence: `--crew <name>` and `--all-crews` are mutually exclusive overrides; when neither is given, inspect the newest committed version of the located Contract file across all branches for `**Assigned crew:** <name>` (ignoring `{...}` placeholders and `none`), falling back cleanly to all repository worktrees when absent or when `--start` has no located Contract file; reject non-plain crew names (`..`, path separators, `@`, whitespace) | Makes default `contract_stats.py <contract>` crew-accurate out of the box on multi-crew Contracts without changing closure checklists, preserves backwards compatibility with pre-crew Contracts and Contract-less `--start` runs, and fails safely on conflicting or path-traversing inputs (`SYSP_REQ_CONTRACT_STATISTICS_SKILL`, `SYSP_VC_CONTRACT_STATISTICS_SKILL_5`) |
| Three-part crew-filtered `cwd` match: (1) main repository checkout (first worktree from `git worktree list --porcelain`, fallback `--repo`), (2) active linked Git worktree whose directory name matches `<name>` case-insensitively, (3) `<repo>.worktrees/<name>` by path-segment boundary | Retains root Actors (`Project Manager`, `Research`, root `Admin`) in the main checkout and active/decommissioned `<name>` crew sessions (including subdirectories) while excluding concurrent crews (`Crew2`, `Lab`) and prefix-sharing worktree names (`Crew10`) (`SYSP_REQ_CONTRACT_STATISTICS_SKILL`, `SYSP_VC_CONTRACT_STATISTICS_SKILL_5`) |
| Record header and `Limits` state the active crew filter and its source (or `none` when unfiltered) and recognize `Quality@<crew>` for phase splitting | Makes crew scoping and remaining attribution limits (shared root-checkout activity or unrelated work inside the included crew during the window) explicit in `.syspilot/stats/<contract>-stat.md`, and aligns phase splitting with crew-qualified `Current responsibility: Quality@<crew>` (`SYSP_REQ_CONTRACT_STATISTICS_RECORD`, `SYSP_VC_CONTRACT_STATISTICS_RECORD_1`) |
| Strict documentation build, MECE/Trace checks, and baseline test suite | `uv run python docs/docs-build.py clean`: 0 warnings, `build succeeded.`; `analyze_mece.py` (`same-document`) and `analyze_trace.py` (`both`, depth 2) on `SYSP_REQ_CONTRACT_STATISTICS_SKILL`, `SYSP_REQ_CONTRACT_STATISTICS_RECORD`, and `SYSP_VC_CONTRACT_STATISTICS_SKILL_5`: 0 findings; `uv run python -m unittest tests.test_contract_statistics tests.test_acceptance_contract_statistics tests.test_acceptance_contract_statistics_worktrees`: 41 tests OK |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| `docs/contract-statistics.md` | `SYSP_DOC_CONTRACT_STATISTICS` (`docs/syspilot/documentation/index.rst`) | `SYSP_REQ_CONTRACT_STATISTICS_SKILL`, `SYSP_REQ_CONTRACT_STATISTICS_RECORD`, `SYSP_REQ_CONTRACT_STATISTICS_CLOSURE`, `SYSP_REQ_SETUP_STATISTICS` | complete |
| `docs/upgrade.md` | `SYSP_DOC_UPGRADE` (`docs/syspilot/documentation/index.rst`) | `SYSP_REQ_CONTRACT_STATISTICS_SKILL`, `SYSP_REQ_SETUP_STATISTICS` | complete (no change needed) |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| `docs/contract-statistics.md`, `docs/upgrade.md` | `Architect@Crew1` | Is this accurate and understandable for the intended user? | Factual review clear after restoring three phrases pinned by `SpecificationAndGuideTests` and adding primary-worktree resolution detail; confirmed `docs/upgrade.md` needs no change |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/contract-statistics.md` | Documented `--crew`, `--all-crews`, automatic `**Assigned crew:** <name>` detection, 3-part crew-scoped `cwd` matching (main checkout + matching active/removed crew worktree), `Quality@<crew>` phase split, header/`Limits` reporting, and crew failure diagnostics | `uv run python -m unittest tests.test_acceptance_contract_statistics_worktrees.SpecificationAndGuideTests -v`: 4 tests OK; `uv run python docs/docs-build.py clean`: 0 warnings, `build succeeded.` |
| `docs/syspilot/documentation/index.rst` | No change (`SYSP_DOC_CONTRACT_STATISTICS` already `:includes:` all four requirements) | Verified in `docs/syspilot/documentation/index.rst` and strict docs build |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Crew-option precedence and validation | Mutually exclusive `--crew` / `--all-crews`; otherwise read `Assigned crew` from the newest committed Contract version; reject non-plain names | Derive scope only from the Actor name, or inspect the checked-out Contract file | CLI intent wins explicitly, the committed Contract is branch-independent, Actor-name parsing is not path authority, and placeholders/`none` retain historical unfiltered behavior (`SYSP_VC_CONTRACT_STATISTICS_SKILL_5`) |
| Automatic history lookup | Confirm whether each historical path exists with `git ls-tree`; skip absent deletion entries, but fail immediately when an existing blob cannot be read | Treat every failed `git show` as a deletion | A commit-tree lookup distinguishes an expected deletion from a repository read failure. The CLI retains Crew1 across an archive/delete branch, but never silently substitutes an older assignment for a failed newest read |
| Header assignment boundary | Parse `Assigned crew` only before the first `## ` body section | Match the field anywhere in the Markdown document | Contract-body notes must not alter session selection; the body-only regression preserves unfiltered historical behavior |
| Session scope | Preserve the primary checkout plus only the matching active worktree basename or exact `<repo>.worktrees/<crew>` path-segment subtree | Filter only by Actor suffix or prefix-match all worktrees | Path selection retains root Actors and removed crew worktrees while excluding other crews and prefix-sharing names such as `Crew10`; six unit scenarios exercise the boundary |
| Record attribution scope | Render crew/source in the header, filtered/unfiltered `Limits`, and a `Quality` / `Quality@<crew>` phase marker | Keep filtering implicit in counts | The record remains auditable without reading implementation state, and the observed output is pinned by the unit tests (`SYSP_VC_CONTRACT_STATISTICS_RECORD_1`) |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `.github/skills/syspilot.contract-statistics/scripts/contract_stats.py` | Added CLI/header crew resolution, safe crew validation, crew-scoped active/historical path matching, header scope, `Quality@<crew>` recognition, deletion fallback, explicit existing-blob read errors, and header-only assignment parsing | `uv run python -m unittest tests.test_contract_statistics tests.test_acceptance_contract_statistics tests.test_acceptance_contract_statistics_worktrees -v`: 60 tests OK |
| `.github/skills/syspilot.contract-statistics/SKILL.md` | Documented `--crew`, `--all-crews`, automatic `Assigned crew`, crew-filter header/Limits, and crew-qualified Quality phase behavior | `uv run python docs/docs-build.py clean`: 0 warnings, `build succeeded.` |
| `tests/test_contract_statistics.py`, `tests/test_acceptance_contract_statistics_worktrees.py` | Added unit and CLI coverage for automatic and explicit precedence, root Actor retention, active/historical boundaries, deletion fallback, existing-newest read failure, body-only fields, invalid inputs, `Quality@Crew1`, and header/Limits output | Same 60-test targeted command; the deletion CLI regression and the no-fallback-to-older read-failure regression pass |

## Acceptance Testing

**Status:** passed

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Automatic `Assigned crew: Crew1` scope retains root Actors plus active and removed `Crew1` worktrees and excludes `Crew2` and `Crew10`, including removed-path prefix boundaries | `SYSP_VC_CONTRACT_STATISTICS_SKILL_5` | pass | `CrewFilteringTests.test_assigned_crew_keeps_root_active_and_removed_matching_worktrees_only`; 11 included calls and separate usage/activity rows are observed through the CLI |
| `--crew Crew1` overrides the Contract crew and matches active worktree paths case-insensitively; `--all-crews` restores unfiltered selection and reports its source | `SYSP_VC_CONTRACT_STATISTICS_SKILL_5` | pass | `CrewFilteringTests.test_explicit_crew_overrides_assignment_and_matches_active_path_case_insensitively` and `test_all_crews_overrides_assignment_and_records_unfiltered_scope` |
| Automatic resolution reads the newest committed Contract version across branches, and `--contract-file` supplies a non-locatable Contract's crew | `SYSP_VC_CONTRACT_STATISTICS_SKILL_5` | pass | `CrewFilteringTests.test_newest_committed_assignment_is_read_across_branches` and `test_contract_file_argument_supplies_the_assignment` |
| Missing, placeholder, `none`, or absent Contract assignments preserve unfiltered backwards-compatible selection | `SYSP_VC_CONTRACT_STATISTICS_SKILL_5` | pass | `CrewFilteringTests.test_missing_placeholder_and_none_assignments_are_unfiltered` and `test_explicit_start_without_a_contract_file_is_unfiltered` |
| Conflicting or unsafe explicit/header crew values exit non-zero and write no record | `SYSP_VC_CONTRACT_STATISTICS_SKILL_5` | pass | `CrewFilteringTests.test_conflicting_and_unsafe_explicit_crews_fail_without_record` and `test_unsafe_assigned_crew_fails_without_record` |
| The record states crew/source and active Limits, and `Current responsibility: Quality@Crew1` creates the two required phases | `SYSP_VC_CONTRACT_STATISTICS_RECORD_1` | pass | Header/Limits assertions in the automatic and override scenarios plus `CrewRecordTests.test_quality_at_crew_phase_marker_splits_the_window` |
| All changed behavior discriminates from defective alternatives | `SYSP_VC_CONTRACT_STATISTICS_SKILL_5`, `SYSP_VC_CONTRACT_STATISTICS_RECORD_1` | pass | 13 focused mutants on isolated temporary script copies were killed across precedence, newest-branch lookup, `--contract-file`, validation, scope boundaries, phase detection, header, and Limits |
| Verification chain is clean | Observable Outcome | pass | `uv run python -m unittest tests.test_contract_statistics tests.test_acceptance_contract_statistics tests.test_acceptance_contract_statistics_worktrees -v`: 56 OK; `uv run python -m unittest discover -s tests -v`: 588 OK, 1 skipped (`base commit not in history`); `uv run python docs/docs-build.py clean`: 0 warnings; MECE same-document and Trace both/depth 2 on `SYSP_REQ_CONTRACT_STATISTICS_SKILL`, `SYSP_REQ_CONTRACT_STATISTICS_RECORD`, and `SYSP_VC_CONTRACT_STATISTICS_SKILL_5`: no findings |

## Quality Review

**Status:** proceed

**Current judgment:** Ready for User validation. The CLI regressions verify deletion fallback and header-only parsing. A failed read of the newest existing Contract version now stops with a diagnostic before any record is written, rather than substituting an older assignment.

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| MECE | All 14 Needs in Affected Artifacts, `same-document` | `analyze_mece.py <id> --scope same-document` on the built Needs. Compared the four statistics requirements; the eight statistics VCs (including closure and setup); and the 19 `doc` Needs in the documentation index. The story and AC have no same-document same-type peers. | Session selection, record content, closure, and setup specify distinct obligations. The use cases for unfiltered selection and crew-specific selection in Skill VC 4 and VC 5 complement each other. The statistics guide owns usage instructions; the upgrade guide owns migration. No semantic overlap or contradiction found in those peer sets. | No structured coverage data; no horizontal peer comparison for the story or AC within the selected scope. |
| Trace | All 14 Needs in Affected Artifacts, both directions, depth 1 for semantic review | `analyze_trace.py <id> --direction both --depth 1`; 36 distinct nodes including seeds, no unresolved edges. Reviewed direct neighbors for `validates`, `implements`, `verifies`, `includes`, and standard links. A supplemental depth-2 structural check reached 184 distinct nodes. | The AC validates the story; the selection, record, Setup, and Closure requirements implement it; VCs verify their owning requirements; the guide includes all four. Worktree requirements support root-checkout inclusion; migration references do not introduce a second crew rule. | Semantic review is bounded to direct neighbors. Depth 2 is structural evidence only; a resolved edge is not proof of its semantic correctness. |
| Artifact and verification review | Specification, implementation, skill guidance, user guide, tests, and recorded verification at `05c2213` | Reviewed Developer and Tester commands and results (56 targeted, 588 in the full run with 1 skipped, strict docs 0 warnings, and 13 killed mutants). Ran two additional CLI checks with the acceptance fixture because the recorded tests do not distinguish absent headers from failed blob reads or body-only fields. | Both additional checks reproduced scope errors; see open issues. The documented command and ordinary CLI scenarios otherwise trace to Skill VC 5 and Record VC 1. | Checks used temporary Git repositories and session-store fixtures, not customer session data. |
| Focused re-review | History and header repairs at `a2f4b63` | Reviewed the recorded 59-test targeted run and strict build, including both CLI regressions and the no-readable-version unit test. The unit test covers only a history with no readable entry, so Quality injected a Git blob-read error for the newest entry with a readable older Crew1 entry. | The header-only issue is closed. The archive/deletion regression is covered, but the injected non-deletion failure returned `('Crew1', 'Assigned crew')` rather than an error. | The check simulated Git's failed blob read; it did not corrupt any Git objects. No Needs or relationship changes invalidate the prior MECE/Trace evidence. |
| Final re-review | Latest history repair at `ebc6592` and retained CLI regressions | Reviewed the recorded 60-test targeted run, Developer's reported full run (592 tests, 2 skipped), and strict docs build (0 warnings). The regression checks the diagnostic and verifies that the older readable version is not consulted. | Confirmed that `git ls-tree` distinguishes absence from an inspection failure; only absence permits fallback. A failed read raises before record generation. The archive/deletion and body-only CLI tests remain covered. | The Git read failure is simulated. No specification or relationship changes invalidate the prior MECE/Trace evidence. Shared root-checkout usage can still include unrelated work. |

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | — | — |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

**Decision and evidence:** Accepted by the User on 2026-12-12 (`ok beide approved`) after reviewing Quality@Crew1's `proceed` judgment at `a9084a0` (592 tests OK, 2 skipped, strict docs build 0 warnings). Live crew-filtered statistics run exercised immediately at checkout.

## Closure

**Status:** closed

- [x] Every included artifact or gate has terminal status and completion evidence.
- [x] Intent and outcome are `approved`.
- [x] Quality has recorded a `proceed` judgment.
- [x] Open Quality Issues contains `None`.
- [x] User validation is `accepted`, or its `not applicable` status and explicit User delegation are recorded in the artifact row.
- [x] The feature branch is squash-integrated into `development`, or the `Version control` row is `not applicable` with its recorded reason.
- [x] After the closure commit, `development` is pushed to its configured remote; a local-only repository records that no remote is configured, and a failed push leaves this item open.
- [x] Current blocker is `none`.
- [x] The observable outcome is demonstrated.
- [x] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.

**Final outcome:** Accepted by the User on 2026-12-12 and squash-integrated into `development` at `c28a2d6` (`feat: contract-statistics-crew-filter`). `syspilot.contract-statistics` now supports automatic `**Assigned crew:**` filtering, `--crew <name>`, and `--all-crews`, excluding concurrent other-crew sessions while retaining root-checkout sessions and reporting scope in header/Limits. Live crew-filtered checkout statistics generated in `.syspilot/stats/contract-statistics-crew-filter-stat.md`; `development` pushed to `origin` and `Crew1` detached/released immediately after this closure commit.
