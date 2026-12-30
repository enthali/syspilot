# Change Contract: contract-owner-and-intent-release

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** —<br>
**Current blocker:** none<br>
**Created:** 2026-12-27<br>
**Assigned crew:** Crew1<br>
**Branch:** feature/contract-owner-and-intent-release<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-27 10:41 | Project Manager | User | Drafted on `feature/contract-owner-and-intent-release` from `development` (`024b52b`). Ready for `Intent & Release`. |
| 2026-12-27 10:49 | Project Manager | Architect@Crew1 | User released the Contract (`checked @ d1ba6e6`, `autonomous`). Proceed with `Architecture & Specification`. |
| 2026-12-27 10:53 | Architect@Crew1 | Developer@Crew1 | Core/TD/GEN specs, Impact (64 unique Need IDs), ADR/DDR, and verification evidence committed at `61bf996`. Proceed with `Design Review` (use one `"none"` row if none proposed), then return to `Architect@Crew1` before `Implementation`. |
| 2026-12-27 10:54 | Developer@Crew1 | Architect@Crew1 | Recorded 1 `Design Review` suggestion at `ab1ea32` (single glob loop in `ContractStructureTests` for `**Contract owner:**` absence instead of duplicated per-template assertions across two test modules). Ready for Architect accept/reject decision. |
| 2026-12-27 10:55 | Architect@Crew1 | Admin@Crew1 | Accepted the `Design Review` suggestion and updated `### Impact` and DDR at `cf94476`. Confirm `Infrastructure Impact` before `Implementation`. |
| 2026-12-27 10:55 | Admin@Crew1 | Quality@Crew1 | Review `Infrastructure Impact` (`done @ 55ebd71`) alongside `Architecture & Specification` (`done @ 61bf996`). All 21 templates, 4 test assertions, and 3 byte-identical `contract-documents.md` copies confirmed; 0 Python parser/script/workflow hits. |
| 2026-12-27 10:57 | Quality@Crew1 | Developer@Crew1 | Checked `Architecture & Specification` (`checked @ 61bf996`) and `Infrastructure Impact` (`checked @ 55ebd71`), reviewed at `f7fbd41`. Proceed with `Implementation`. |
| 2026-12-27 10:58 | Developer@Crew1 | Quality@Crew1 | Review `Implementation` at `043c939`: removed `**Contract owner:**` across all 21 templates (including `contract-documents.md`), updated `change.md` `**Intent & Release**` Oracles in all 3 copies, replaced the 4 `assertIn("**Contract owner:** ...")` checks with one glob loop in `ContractStructureTests`, and added the `change.md` `**Intent & Release**` Oracle assertion. 49/49 targeted tests pass and `git diff --check` is clean. |
| 2026-12-27 11:00 | Quality@Crew1 | Technical Writer@Crew1 | Checked `Implementation` (`checked @ 043c939`, reviewed at `5f14b80`). Proceed with `User Documentation` and `Example Sync`. |
| 2026-12-27 11:00 | Technical Writer@Crew1 | Quality@Crew1 | Review `User Documentation` and `Example Sync` (`done @ 043c939`; guides coherent unchanged, 21 templates and 3 `contract-documents.md` copies synced). |
| 2026-12-27 11:02 | Quality@Crew1 | Tester@Crew1 | Checked `User Documentation` and `Example Sync` (`checked @ 043c939`, reviewed at `49c9f25`). Proceed with `Acceptance Testing`. |
| 2026-12-27 11:03 | Tester@Crew1 | Quality@Crew1 | Review `Acceptance Testing` at `b2134d5`; strict build (121 sources, 0 warnings), `test_docs_build.py` (4/4), full suite (95/95, 0 skips), `contract-documents.md` byte-identity, and template/spec grep checks pass. |
| 2026-12-27 11:05 | Quality@Crew1 | Project Manager@ | Checked `Acceptance Testing` (`checked @ b2134d5`) and User accepted `User Validation` (`checked @ c96036c`). Handing off for `Integration & Closure`. |
| 2026-12-27 11:14 | Project Manager | — | Squash-integrated `feature/contract-owner-and-intent-release` (`0764df2`) into `development` as `66c51b3` (exact tree verified). Recorded statistics (`.syspilot/stats/contract-owner-and-intent-release-stat.md`: 127 calls, 1030.4 AIU, 20m 13s wall clock, 35% before / 65% from first handover to Quality). User authorized push to `origin/development`; released `Crew1` and `development` locks. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | released |
| development | Project Manager | released |

## Intent

**Intent:** A Contract asks its Actors only for what they need: the constant `Contract owner` leaves the per-instance part, and `Intent & Release` asks for what a Contract actually records, so no Actor writes a scope corridor again.<br>
**Oracle:** A Contract created from any shipped or local template carries no `Contract owner` line in Part 2 and asks at `Intent & Release` for Intent, Oracle, mode and branch only; a test fails when either returns.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, Oracle, mode and feature branch are recorded; User releases the Contract. | User | checked @ d1ba6e6 |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; available strict build and graph checks pass. | Quality | checked @ 61bf996 |
| **Design Review** | Developer | One round before `Implementation` (independent of `Infrastructure Impact`, sequential under single-writer `Current responsibility`): `### Design Review` records up to 3 simpler alternatives (or one row reading `"none"` when none are proposed) with what each drops, and Architect records accept/reject decisions with reasons. `n/a (reason)` is reserved for skipping the Goal itself. Exception: checked by Architect rather than Quality. | Architect | checked @ cf94476 |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure and tooling. | Quality | checked @ 55ebd71 |
| **Implementation** | Developer | Code/templates realize the specification. | Quality | checked @ 043c939 |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ 043c939 |
| **Example Sync** | Technical Writer | Applicable `profiles/tool-dev/` and `profiles/generic/` artifacts are synchronized within clone-and-own boundaries. | Quality | checked @ 043c939 |
| **Acceptance Testing** | Tester | Domain checks, adversarial Markdown walkthroughs, and one full-suite gate prove the outcome. | Quality | checked @ b2134d5 |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ c96036c |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | done @ 66c51b3 |

## Records

### Impact

Impact query: `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat` for 12 seeds (`SYSP_REQ{,_TD,_GEN}_{CHANGE_CONTRACT,CONTRACT_TWO_PART,CONTRACT_GOALS,MODEL_CONSIDERATIONS}`), unioned with the seeds (64 unique Need IDs).

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `SYSP_REQ_CHANGE_CONTRACT` | Changed | Removes `Contract owner` from Part 2 header list; clarifies `Intent & Release` asks for `Intent` and `Oracle`, mode, and feature branch. | — |
| `SYSP_VC_CHANGE_CONTRACT_1` | Changed | Checks Part 2 omits `**Contract owner:**` and `Intent & Release` asks for `Intent`, `Oracle`, mode, and feature branch only. | — |
| `SYSP_VC_CHANGE_CONTRACT_2` | Unchanged | Start authorization and unattended ownership remain unchanged. | — |
| `SYSP_REQ_TD_CHANGE_CONTRACT` | Changed | Mirrors Core change in Tool Development `change_contract.rst`. | — |
| `SYSP_VC_TD_CHANGE_CONTRACT_1` | Changed | Mirrors Core VC update in Tool Development `change_contract.rst`. | — |
| `SYSP_VC_TD_CHANGE_CONTRACT_2` | Unchanged | Start authorization and unattended ownership remain unchanged. | — |
| `SYSP_REQ_GEN_CHANGE_CONTRACT` | Changed | Mirrors Core change in Generic `change_contract.rst`. | — |
| `SYSP_VC_GEN_CHANGE_CONTRACT_1` | Changed | Mirrors Core VC update in Generic `change_contract.rst`. | — |
| `SYSP_VC_GEN_CHANGE_CONTRACT_2` | Unchanged | Start authorization and unattended ownership remain unchanged. | — |
| `SYSP_REQ_CONTRACT_GOALS` | Changed | Replaces ``Contract owner`` with `its ``Owner``` in the terminal administrative closure sentence. | — |
| `SYSP_VC_CONTRACT_GOALS_1` | Unchanged | Single `## Goals` ownership and five-state authority remain unchanged. | — |
| `SYSP_VC_CONTRACT_GOALS_2` | Unchanged | Closure and User-gate presentation remain unchanged. | — |
| `SYSP_REQ_TD_CONTRACT_GOALS` | Changed | Mirrors Core change in Tool Development `contract_documents.rst`. | — |
| `SYSP_VC_TD_CONTRACT_GOALS_1` | Unchanged | Single `## Goals` ownership and five-state authority remain unchanged. | — |
| `SYSP_VC_TD_CONTRACT_GOALS_2` | Unchanged | Closure and User-gate presentation remain unchanged. | — |
| `SYSP_REQ_GEN_CONTRACT_GOALS` | Changed | Mirrors Core change in Generic `contract_documents.rst`. | — |
| `SYSP_VC_GEN_CONTRACT_GOALS_1` | Unchanged | Single `## Goals` ownership and five-state authority remain unchanged. | — |
| `SYSP_VC_GEN_CONTRACT_GOALS_2` | Unchanged | Closure and User-gate presentation remain unchanged. | — |
| `SYSP_REQ_CONTRACT_TWO_PART` | Changed | Removes `Contract owner` from Part 2 header list. | — |
| `SYSP_VC_CONTRACT_TWO_PART_1` | Changed | Removes `**Contract owner:**` from expected Part 2 fields and explicitly states Part 2 omits it. | — |
| `SYSP_VC_CONTRACT_TWO_PART_2` | Unchanged | Compact instruction invariants and Jarvis files remain unchanged. | — |
| `SYSP_REQ_TD_CONTRACT_TWO_PART` | Changed | Mirrors Core change in Tool Development `contract_documents.rst`. | — |
| `SYSP_VC_TD_CONTRACT_TWO_PART_1` | Changed | Mirrors Core VC update in Tool Development `contract_documents.rst`. | — |
| `SYSP_VC_TD_CONTRACT_TWO_PART_2` | Unchanged | Compact instruction invariants and Jarvis files remain unchanged. | — |
| `SYSP_REQ_GEN_CONTRACT_TWO_PART` | Changed | Mirrors Core change in Generic `contract_documents.rst`. | — |
| `SYSP_VC_GEN_CONTRACT_TWO_PART_1` | Changed | Mirrors Core VC update in Generic `contract_documents.rst`. | — |
| `SYSP_VC_GEN_CONTRACT_TWO_PART_2` | Unchanged | Compact instruction invariants and Jarvis files remain unchanged. | — |
| `SYSP_REQ_MODEL_CONSIDERATIONS` | Changed | Removes `Contract owner: Project Manager` from Part 2 slim header list. | — |
| `SYSP_VC_MODEL_CONSIDERATIONS_1` | Unchanged | Does not require `Contract owner`. | — |
| `SYSP_REQ_TD_MODEL_CONSIDERATIONS` | Changed | Mirrors Core change in Tool Development `contract_documents.rst`. | — |
| `SYSP_VC_TD_MODEL_CONSIDERATIONS_1` | Unchanged | Does not require `Contract owner`. | — |
| `SYSP_REQ_GEN_MODEL_CONSIDERATIONS` | Changed | Mirrors Core change in Generic `contract_documents.rst`. | — |
| `SYSP_VC_GEN_MODEL_CONSIDERATIONS_1` | Unchanged | Does not require `Contract owner`. | — |
| `SYSP_REQ_CHANGE_CLOSURE` | Unchanged | User Validation and closure requirements remain unchanged. | — |
| `SYSP_REQ_TD_CHANGE_CLOSURE` | Unchanged | User Validation and closure requirements remain unchanged. | — |
| `SYSP_REQ_GEN_CHANGE_CLOSURE` | Unchanged | User Validation and closure requirements remain unchanged. | — |
| `SYSP_REQ_CHANGE_VERIFICATION` | Unchanged | Record tables and verification tiering remain unchanged. | — |
| `SYSP_REQ_TD_CHANGE_VERIFICATION` | Unchanged | Record tables and verification tiering remain unchanged. | — |
| `SYSP_REQ_GEN_CHANGE_VERIFICATION` | Unchanged | Record tables and verification tiering remain unchanged. | — |
| `SYSP_REQ_CONTRACT_DOCUMENTS` | Unchanged | Already defines `## Intent` as only `**Intent:**` and `**Oracle:**`. | — |
| `SYSP_REQ_TD_CONTRACT_DOCUMENTS` | Unchanged | Already defines `## Intent` as only `**Intent:**` and `**Oracle:**`. | — |
| `SYSP_REQ_GEN_CONTRACT_DOCUMENTS` | Unchanged | Already defines `## Intent` as only `**Intent:**` and `**Oracle:**`. | — |
| `SYSP_REQ_CONTRACT_HANDLING` | Unchanged | Handoff, ACK, consultation, and single-writer rules remain unchanged. | — |
| `SYSP_REQ_TD_CONTRACT_HANDLING` | Unchanged | Handoff, ACK, consultation, and single-writer rules remain unchanged. | — |
| `SYSP_REQ_GEN_CONTRACT_HANDLING` | Unchanged | Handoff, ACK, consultation, and single-writer rules remain unchanged. | — |
| `SYSP_REQ_UPDATE_CONTRACT` | Unchanged | Does not mention `Contract owner` or `Goal, Value, Scope`. | — |
| `SYSP_US_CHANGE_CONTRACT` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_TD_CHANGE_CONTRACT` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_GEN_CHANGE_CONTRACT` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_CONTRACT_DOCUMENTS` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_TD_CONTRACT_DOCUMENTS` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_GEN_CONTRACT_DOCUMENTS` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_FLIGHT_PROFILES` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_DOC_BRANCHING` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_CHANGE_CONTRACT` | Guide review; Need unchanged | Technical Writer checks `docs/change-contract.md` (no `Contract owner` / `Goal, Value, Scope` hits found by grep); `includes` unchanged. | — |
| `SYSP_DOC_CUSTOMIZATION` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_GETTING_STARTED` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_METHODOLOGY` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_OPERATIONS` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_PORTAL` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_PRODUCT_MODEL` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_PROFILE_GENERIC` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_PROFILE_TOOL_DEV` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_UPGRADE` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |

Directly identified artifacts outside the graph:

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `docs/Syspilot Contracts/change.md`, `profiles/tool-dev/contracts/change.md`, `profiles/generic/contracts/change.md` | Changed (Implementation / Example Sync) | Remove `**Contract owner:** Project Manager<br>` from Part 2; change `**Intent & Release**` Oracle from `Goal, Value, Scope, Observable Outcome, mode, and feature branch are recorded; User releases the Contract.` to `Intent, Oracle, mode, and feature branch are recorded; User releases the Contract.`. | `043c939` |
| `docs/Syspilot Contracts/contract-documents.md`, `profiles/tool-dev/contracts/contract-documents.md`, `profiles/generic/contracts/contract-documents.md` | Changed (Implementation / Example Sync) | Remove `` `**Contract owner:**`, `` from line 29 (`Two-part Contract` definition); keep all three copies byte-identical. | `043c939` |
| `docs/Syspilot Contracts/{update,release,process-change,model-considerations}.md`, `profiles/tool-dev/contracts/{update,release,process-change,model-considerations}.md`, `profiles/generic/contracts/{update,release,process-change,model-considerations,migration}.md` | Changed (Implementation / Example Sync) | Remove `**Contract owner:** ...<br>` from Part 2 header. Leave their contract-specific `Intent & Release` Oracles unchanged. | `043c939` |
| `profiles/tool-dev/setup-admin.md`, `profiles/generic/setup-admin.md` | Changed (Implementation / Example Sync) | Remove `**Contract owner:** Admin<br>` from line 5 so no shipped template retains the constant header. | `043c939` |
| `tests/test_contracts_and_actors.py` | Changed (Implementation / Acceptance Testing) | Replace `assertIn("**Contract owner:** ...")` (lines 94, 193, 259) with one glob loop in `ContractStructureTests` asserting `**Contract owner:**` is absent across `docs/Syspilot Contracts/*.md`, `profiles/*/contracts/*.md`, `profiles/*/setup-admin.md`, and `profiles/bootstrap.md`; assert `change.md` `**Intent & Release**` Oracle asks for `Intent`, `Oracle`, mode, and feature branch and rejects `Goal, Value, Scope` / `Observable Outcome`. | `043c939` |
| `tests/test_flight_profiles.py` | Changed (Implementation / Acceptance Testing) | Remove `assertIn("**Contract owner:** Project Manager", value)` (line 1243); absence is enforced by the single glob loop in `ContractStructureTests` per accepted `Design Review`. | `043c939` |
| `docs/changes/*`, `docs/releases/*` | Unchanged | Historical records remain immutable. | — |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Drop `Contract owner` entirely from Part 2 headers, `contract-documents.md`, and all contract specs (replacing its sole reference in `contract_documents.rst` with `its Owner`). | `Contract owner` carries no semantics beyond individual Goal `Owner` rows in `## Goals` (and even contradicted `Intent & Release` / `User Validation` / `Integration & Closure` ownership in `process-change.md`, where it read `Admin` while PM owned those Goals). | — |
| Narrow the `Intent & Release` Oracle rewrite strictly to the three `change.md` templates. | Only `change.md` still asks for `Goal, Value, Scope, Observable Outcome`; `update.md`, `process-change.md`, and `migration.md` carry contract-specific release Oracles (`Profile, target, branch`, `integration target / affected paths`, `Baseline, target, interface, drops, parity`). | — |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| Input (User): `Contract owner` leaves Part 2. Input (PM): keep one sentence in Part 1 only if the term has an effect beyond Goal owners; otherwise drop it. | Settled in ADR above: drop completely (no Part 1 sentence needed). | — |
| Use one glob loop in `ContractStructureTests` (`tests/test_contracts_and_actors.py`) covering `docs/Syspilot Contracts/*.md`, `profiles/*/contracts/*.md`, `profiles/*/setup-admin.md`, and `profiles/bootstrap.md` for `**Contract owner:**` absence (removing `test_flight_profiles.py:1243`), plus the `change.md` `**Intent & Release**` Oracle assertion. | Updated per accepted `Design Review` suggestion: directly satisfies this Contract's Oracle without duplicating checks across two test modules and catches future templates automatically. | — |

### Design Review

| Suggestion | Drops | Architect decision | Reason | Commit |
|---|---|---|---|---|
| Replace the 4 `assertIn("**Contract owner:** ...")` lines (`test_contracts_and_actors.py:94,193,259` and `test_flight_profiles.py:1243`) with one single loop in `ContractStructureTests` (`test_contracts_and_actors.py`) that checks all `docs/Syspilot Contracts/*.md`, `profiles/*/contracts/*.md`, `profiles/*/setup-admin.md`, and `profiles/bootstrap.md` omit `**Contract owner:**`. | Drops duplicated per-template `assertNotIn` checks across two test modules and catches future templates automatically. | accept | Cleaner, single source of truth (Coding Guidelines Rule 3), and automatically guards future templates as well as `contract-documents.md`. `### Impact` and DDR updated above. | ab1ea32 |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| 21 Contract & Setup templates (`docs/Syspilot Contracts/`, `profiles/tool-dev/`, `profiles/generic/`) | Confirmed all 24 template hits match `### Impact`: 3 `contract-documents.md` (line 29, currently byte-identical), 3 `change.md` (`**Contract owner:**` + `Goal, Value, Scope, Observable Outcome`), 15 other templates (`update`, `release`, `process-change`, `model-considerations` × 3, `generic/migration`, `setup-admin` × 2). `profiles/generic/actors/index.md:5` mentions `"Contract ownership"` generically (not the header field). | Implementation and Example Sync must remove `**Contract owner:**` across all 21 templates and update the 3 `change.md` `**Intent & Release**` Oracles together, keeping all 3 `contract-documents.md` copies byte-identical. | `98c69b8` |
| Structural tests (`tests/test_contracts_and_actors.py`, `tests/test_flight_profiles.py`) | Confirmed the exact 4 `assertIn("**Contract owner:** ...")` lines: `test_contracts_and_actors.py:94,193,259` and `test_flight_profiles.py:1243`. | Per accepted `Design Review` DDR, Implementation replaces all 4 with one glob loop in `ContractStructureTests` checking absence across `docs/Syspilot Contracts/*.md`, `profiles/*/contracts/*.md`, `profiles/*/setup-admin.md`, and `profiles/bootstrap.md`, plus the `change.md` `**Intent & Release**` Oracle check. No new standalone test file needed. | `98c69b8` |
| Parsers, scripts, workflows & Setup | No change required. Case-insensitive grep across `scripts/`, `contract_stats.py` (`.github/skills/` and `profiles/tool-dev/skills/`), `check_contract_needs.py`, and `check_migration_contract.py` found 0 references to `contract owner`, `user story`, `observable outcome`, or `goal, value, scope`. | Removing the constant header and tightening the `change.md` Oracle affects no runtime parser, CI workflow, manifest, or Setup copy target. | `98c69b8` |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat` across 12 Core/TD/GEN seeds | 64 unique Need IDs returned and individually dispositioned. | — |
| Architect | `python docs/docs-build.py clean`; `python -m unittest tests.test_ontology_and_needs_graph -v`; `git --no-pager diff --check` | Strict docs build and schema validation passed with 0 warnings (`doc_lacks_includes: passed`); 10/10 graph tests passed in 17.775 s; no whitespace errors. | — |
| Admin | Grep `docs/Syspilot Contracts/`, `profiles/`, `tests/`, `scripts/`, `.github/` for `Contract owner|Goal, Value, Scope|Observable Outcome`; case-insensitive grep across Python scripts (`scripts/`, `contract_stats.py`, `check_contract_needs.py`, `check_migration_contract.py`); `git diff --no-index --stat` across all 3 `contract-documents.md` copies; `git diff --name-status d1ba6e6..HEAD`. | Confirmed 29 matches across 24 files matching `### Impact` (21 templates + 2 test files + `generic/actors/index.md` generic phrase); 0 matches in Python parsers/scripts; all 3 `contract-documents.md` copies are currently byte-identical; only the Contract and 6 `.rst` spec files changed since `d1ba6e6`. | `98c69b8` |
| Quality | Reproduced 12-seed Impact union vs `### Impact` (64/64); MECE (`same-document`) and Trace (`both`, depth 1) on `SYSP_REQ_CHANGE_CONTRACT` and `SYSP_REQ_CONTRACT_TWO_PART`; inspected Core spec diff in `61bf996`; `git diff --check` at `f7fbd41`. | 64/64 Impact candidates match (0 missing, 0 extra); 0 MECE/Trace structural findings; `git diff --check` clean; `Design Review` (`checked @ cf94476`) and `### Infrastructure & Tooling` confirmed. | `f7fbd41` |
| Developer | `python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; `git diff --check`. | 49/49 targeted tests passed in 7.306 s; `git diff --check` clean. Removed `**Contract owner:**` across all 21 templates (3 byte-identical `contract-documents.md`, 3 `change.md`, 15 other Contract/Setup templates), rewrote the 3 `change.md` `**Intent & Release**` Oracles to `Intent, Oracle, mode, and feature branch are recorded; User releases the Contract.`, replaced the 4 `assertIn("**Contract owner:** ...")` checks with one glob loop (`test_no_contract_template_contains_contract_owner_header`) in `ContractStructureTests`, and asserted the `change.md` `**Intent & Release**` Oracle. Full-suite acceptance remains with Tester. | `043c939` |
| Quality | Inspect `git show 043c939 -- tests/test_contracts_and_actors.py tests/test_flight_profiles.py "docs/Syspilot Contracts/change.md" "docs/Syspilot Contracts/contract-documents.md"`; `git diff --no-index` across all 3 `contract-documents.md` copies; `python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; `git diff --check` at `5f14b80`. | All 21 templates and both test modules realize the DDR and accepted Design Review; all 3 `contract-documents.md` copies are byte-identical; 49/49 targeted tests pass (7.142 s); `git diff --check` clean; Coding Guidelines 1–3 satisfied. | `5f14b80` |
| Technical Writer | Grep all 11 impacted guides and both profile cards for `Contract owner`, `Goal, Value, Scope`, `Observable Outcome`, `User story`, and `Scope:`; inspect `docs/change-contract.md` (`## Intent`); `git diff --no-index` across all 3 `contract-documents.md` copies; `uv run python docs/docs-build.py clean`; `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; verify 11 `doc` Needs and 9 rendered HTML articles; `git diff --check`. | Zero `Contract owner` or `Goal, Value, Scope` hits in user guides (`docs/change-contract.md` already defines `## Intent` as `**Intent:**` and `**Oracle:**`); all 3 `contract-documents.md` copies are byte-identical and all 21 templates are synced in `043c939`. Strict build passed (0 warnings, 0 schema warnings, `doc_lacks_includes: passed`); 49/49 targeted tests passed (8.057 s); all 11 `doc` Needs resolve `realized_by` and `includes`; 9 rendered HTML guide articles contain no Needs markup; `diff --check` clean. | `043c939` |
| Quality | `python docs/docs-build.py clean`; `git diff --check`; review Technical Writer's guide/profile-card evidence at `49c9f25`. | Strict build passed (121 sources, 0 warnings, 0 schema warnings, `doc_lacks_includes: passed`); `git diff --check` clean; 11 impacted guides remain coherent unchanged; all 21 templates and 3 `contract-documents.md` copies synced in `043c939`. | `49c9f25` |
| Tester | At `470dee9`, `git diff --stat` and `--check d1ba6e6..HEAD`; `git diff --no-index` across all 3 `contract-documents.md` copies; grep `docs/Syspilot Contracts/`, `profiles/`, and `docs/syspilot/` for `Contract owner`, `Goal, Value, Scope`, and `Observable Outcome`; `python docs/docs-build.py clean`; `python docs/test_docs_build.py -v`; one `python -m unittest discover -s tests -v`. | All 3 `contract-documents.md` copies are byte-identical (`exit_codes=0,0`); zero `**Contract owner:**` headers remain in any template and zero `Goal, Value, Scope` / `Observable Outcome` hits remain (only the explicit prohibition lines in the 6 `.rst` specs and generic `"Contract ownership"` phrasing in `generic/profile.rst` and `generic/actors/index.md` match). Strict build passed (121 sources, 0 warnings, 0 schema warnings, `doc_lacks_includes: passed`); `test_docs_build.py` passed 4/4 in 0.012s; full suite passed 95/95 in 46.429s (0 skips, 0 failures); `diff --check` clean. Walkthrough is static/template-based, not a new live Change run. | `470dee9` |
| Quality | Review Tester's full-suite (`95/95` pass, 0 skips), `test_docs_build.py` (`4/4`), strict build (121 sources, 0 schema warnings, `doc_lacks_includes: passed`), byte-identity, template/spec grep checks, and `git diff --check d1ba6e6..HEAD` at `690f7c8`. | Recorded evidence is complete, consistent with Quality's prior checks, and explicitly bounds static/template walkthrough limits; `Acceptance Testing` approved. | `690f7c8` |
| User | User Validation of removed `**Contract owner:**` header across all 21 templates and tightened `change.md` `**Intent & Release**` Oracle from Crew1 worktree. | Accepted (`checked @ c96036c`). | `c96036c` |
| Project Manager | `git merge-tree --write-tree development 0764df2`; `contract_stats.py contract-owner-and-intent-release`; push to `origin/development` (User-authorized) | Clean squash (`66c51b3`, byte-identical tree to `0764df2`). Statistics saved locally to `.syspilot/stats/contract-owner-and-intent-release-stat.md` (127 calls, 1030.4 AIU, 20m 13s wall clock). | `66c51b3` |

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | Approval | Architecture & Specification | Quality | Approved (`checked @ 61bf996`). 64/64 Impact candidates and directly identified surfaces dispositioned; ADR/DDR drop `Contract owner` from Part 2 / `contract-documents.md` / Core, TD, and GEN specs and narrow the `Intent & Release` Oracle rewrite to the 3 `change.md` templates; `Design Review` (`checked @ cf94476`) accepted the single glob-loop test check (Guideline #3); MECE (`SYSP_REQ_CHANGE_CONTRACT` = 2 peers, `SYSP_REQ_CONTRACT_TWO_PART` = 5 peers) and Trace (`SYSP_REQ_CHANGE_CONTRACT` = 11 edges, `SYSP_REQ_CONTRACT_TWO_PART` = 10 edges) show 0 structural findings. Limits: `semantic-content-review-required` resolved for architecture; `structured-coverage-data-unavailable` remains until implementation and acceptance. | `f7fbd41` |
| 1 | Approval | Infrastructure Impact | Quality | Approved (`checked @ 55ebd71`). `### Infrastructure & Tooling` confirms all 21 templates, 4 test assertions (`test_contracts_and_actors.py:94,193,259`, `test_flight_profiles.py:1243`), 3 byte-identical `contract-documents.md` copies, and 0 Python parser/script/workflow hits. | `f7fbd41` |
| 2 | Approval | Implementation | Quality | Approved (`checked @ 043c939`). All 21 templates drop `**Contract owner:**`, all 3 `change.md` `**Intent & Release**` Oracles ask for Intent, Oracle, mode, and feature branch only, all 3 `contract-documents.md` copies remain byte-identical, and `ContractStructureTests` enforces both invariants with one glob loop (`49/49` tests pass); Coding Guidelines 1–3 satisfied. | `5f14b80` |
| 3 | Approval | User Documentation | Quality | Approved (`checked @ 043c939`). All 11 impacted guides remain coherent unchanged; strict build passes (121 sources, 0 warnings, 0 schema warnings, `doc_lacks_includes: passed`) with 0 Needs markup in rendered HTML. | `49c9f25` |
| 3 | Approval | Example Sync | Quality | Approved (`checked @ 043c939`). Both `profiles/tool-dev/` and `profiles/generic/` Contract/Setup templates are synchronized with local copies (`contract-documents.md` byte-identical across all 3 copies). | `49c9f25` |
| 4 | Approval | Acceptance Testing | Quality | Approved (`checked @ b2134d5`). Full suite (`95/95` in 46.429s, 0 skips), `test_docs_build.py` (`4/4`), strict build (`0` schema warnings, `doc_lacks_includes: passed`), byte-identity, template/spec grep checks, and `git diff --check` pass. | `690f7c8` |
