# Change Contract: Promote Design Review, Round-3 Look-back, and Retained Findings

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager@<br>
**Current blocker:** none<br>
**Created:** 2026-12-23<br>
**Assigned crew:** Crew1<br>
**Branch:** `feature/promote-change-review-rules`<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-23 15:54 | Project Manager | User | Drafted K52 Change Contract on `feature/promote-change-review-rules` (`d2ded33`) to promote the K48 prototype rules and the 3 wording clarifications validated in Jarvis (`5cbe01ad`) into the product specification, `contract-documents.md`, both shipped profiles, and `docs/change-contract.md`. Ready for `Intent & Release` check. |
| 2026-12-23 15:58 | Project Manager | Architect@Crew1 | User checked `Intent & Release` (`checked @ da5bdd7`) and released K52 in `autonomous` mode. Proceed with `Architecture & Specification`; `Design Review` runs before `Implementation`. |
| 2026-12-23 16:08 | Architect@Crew1 | Developer@Crew1 | Specification, Impact (28 unique Need IDs), ADR/DDR, and verification evidence committed at `15ea960`. Proceed with `Design Review` in `### Design Review` (use one `"none"` row if none proposed), then return to `Architect@Crew1` before `Implementation`. |
| 2026-12-23 16:09 | Developer@Crew1 | Architect@Crew1 | Recorded 2 `Design Review` suggestions at `b9ec8ab` (structural-only test assertions in `test_contracts_and_actors.py` per Guideline #3; drop temporary `"Prototype deviation:"` wording in `Design Review` Oracle). Ready for Architect accept/reject decisions. |
| 2026-12-23 16:10 | Architect@Crew1 | Admin@Crew1 | Accepted both `Design Review` suggestions and updated `### Impact` and DDR at `91bf673`. Confirm `Infrastructure Impact` before `Implementation`. |
| 2026-12-23 16:10 | Admin@Crew1 | Quality@Crew1 | Review `Infrastructure Impact` (`done @ a0a1750`) alongside `Architecture & Specification` (`done @ 15ea960`). All 3 `contract-documents.md` copies are byte-identical; `test_contracts_and_actors.py:131-133` pins `(10, 8, 8)` Goal counts; no parser, Setup, manifest, or workflow impact. |
| 2026-12-23 16:13 | Quality@Crew1 | Developer@Crew1 | Checked `Architecture & Specification` (`checked @ 15ea960`) and `Infrastructure Impact` (`checked @ a0a1750`), reviewed at `c8a773d`. Proceed with `Implementation`. |
| 2026-12-23 16:15 | Developer@Crew1 | Quality@Crew1 | Review `Implementation` at `a556b08`: promoted `Retained findings` across all three byte-identical `contract-documents.md` copies, promoted `Design Review` (with `"none"` vs `n/a`, ordering independence, and neutral `"Exception:"` wording) and Round-3 `Look-back` across all three `change.md` templates, removed the duplicate `Retained findings` bullet from local `change.md`, and updated `tests/test_contracts_and_actors.py` to `(10, 9, 9)` plus structural `Design Review` assertions. 47/47 targeted tests pass and `git diff --check` is clean. |
| 2026-12-23 16:16 | Quality@Crew1 | Technical Writer@Crew1 | Checked `Implementation` (`checked @ a556b08`, reviewed at `83da0d7`). Proceed with `User Documentation` and `Example Sync`. |
| 2026-12-23 16:16 | Technical Writer@Crew1 | Quality@Crew1 | Review `User Documentation` (`done @ 79bcc3b`) and `Example Sync` (`done @ a556b08`). |
| 2026-12-23 16:18 | Quality@Crew1 | Tester@Crew1 | Checked `User Documentation` (`checked @ 79bcc3b`) and `Example Sync` (`checked @ a556b08`), reviewed at `fa698a5`. Proceed with `Acceptance Testing`. |
| 2026-12-23 16:20 | Tester@Crew1 | Quality@Crew1 | Review `Acceptance Testing` at `cf1b1cb`; strict build (0 warnings), `test_docs_build.py` (4/4), full suite (93/93, 0 skips), byte-identity, and template/grep checks pass. |
| 2026-12-23 16:23 | Quality@Crew1 | Project Manager@ | Checked `Acceptance Testing` (`checked @ cf1b1cb`) and User accepted `User Validation` (`checked @ f1dc2ec`). Handing off for `Integration & Closure`. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | release after closure push |
| development | Project Manager | held for integration and push; release after closure push |

## Intent

**User story:** As a Syspilot adopter using either shipped Flight Profile, I want the validated K48 Change review rules — the one-round `Design Review` Goal before `Implementation`, the Round-3 `Look-back` when findings remain open, and retained `resolved @ <sha>` findings — to be part of the official Change Contract specification, shared Contract Documents method, and both profiles, so that every project benefits from simpler designs, bounded review spirals, and durable finding history across squash integrations.<br>
**Scope:** Promote the three K48 prototype rules (already prototyped locally in `docs/Syspilot Contracts/change.md` and validated across 6 live Jarvis Changes on 2026-12-23) plus the 3 wording clarifications from Jarvis `5cbe01ad`:
1. **`Design Review` Goal:** Add the one-round `Design Review` Goal (`Owner: Developer`, `Checked by: Architect`, noting the explicit exception to Quality checking technical Goals) and `### Design Review` table (`Suggestion | Drops | Architect decision | Reason | Commit`) to both shipped `profiles/{tool-dev,generic}/contracts/change.md` templates and align local `docs/Syspilot Contracts/change.md`. Clarify:
   - An empty `### Design Review` uses one row reading `"none"`; `n/a (reason)` is reserved for skipping the Goal itself.
   - `Design Review` runs before `Implementation`, independent of `Infrastructure Impact`: either may run first, sequentially under single-writer `Current responsibility`.
2. **Round-3 `Look-back`:** Add the Round-3 `Look-back` definition (triggered only when findings remain open in review round 3; Intent stays fixed unless changed by User; max-5 rounds limit unchanged) to both shipped `profiles/{tool-dev,generic}/contracts/change.md` templates and align local `docs/Syspilot Contracts/change.md`.
3. **Retained findings (`resolved @ <sha>`):** Update `docs/Syspilot Contracts/contract-documents.md` and both byte-identical `profiles/{tool-dev,generic}/contracts/contract-documents.md` copies so resolved findings remain in `### Findings & Final Approval` marked `resolved @ <sha>` (reconciling the prior replace-in-place Records wording for Findings). Clarify that `<sha>` is the **commit on the working branch that resolves the finding** (not the re-check commit). Remove the temporary prototype-only caveat from local `docs/Syspilot Contracts/change.md`.
4. **Specification, documentation, and tests:** Update the affected requirements/VCs (including `SYSP_REQ_CHANGE_CONTRACT`, `SYSP_REQ_CONTRACT_STATE`, and related VCs), `docs/change-contract.md` (and any other affected guides), and existing domain tests in `tests/test_contracts_and_actors.py` so canonical and profile Goal counts, `contract-documents.md` byte-equality, and wording stay consistent.<br>
**Observable outcome:** `docs/Syspilot Contracts/{change,contract-documents}.md`, both `profiles/{tool-dev,generic}/contracts/{change,contract-documents}.md`, the product specification, `docs/change-contract.md`, and `tests/test_contracts_and_actors.py` consistently encode all three rules and the three wording clarifications; `contract-documents.md` stays byte-identical across all three locations; strict docs build and full test suite pass.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Goal, Value, Scope, Observable Outcome, mode, and feature branch are recorded; User releases the Contract. | User | checked @ da5bdd7 |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; available strict build and graph checks pass. | Quality | checked @ 15ea960 |
| **Design Review** | Developer | One round before `Implementation`: `### Design Review` records up to 3 simpler alternatives (or `none`) with what each drops, and Architect records accept/reject decisions with reasons. Prototype deviation: checked by Architect rather than Quality. | Architect | checked @ 91bf673 |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure, templates, and tests. | Quality | checked @ a0a1750 |
| **Implementation** | Developer | Code/templates realize the specification. | Quality | checked @ a556b08 |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ 79bcc3b |
| **Example Sync** | Technical Writer | Applicable `profiles/tool-dev/` and `profiles/generic/` artifacts are synchronized within clone-and-own boundaries. | Quality | checked @ a556b08 |
| **Acceptance Testing** | Tester | Domain checks, adversarial Markdown walkthroughs, and one full-suite gate prove the outcome. | Quality | checked @ cf1b1cb |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ f1dc2ec |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | done @ 4d6d050 |

## Records

### Closure

User acceptance is recorded at `f1dc2ec` and handed off at `6ec87a4`.
Squash integration `4d6d050` has the same diff as `d2ded33..6ec87a4`
and was pushed to `origin/development` with User approval. Acceptance
evidence covers the strict documentation build (91 sources, 0 warnings,
`doc_lacks_includes: passed`), `test_docs_build.py` (4/4), the full test
suite (93/93, 0 skips), byte-identical `contract-documents.md` across
all three locations, and `(10, 9, 9)` Goal counts across canonical and
profile `change.md` templates. Usage statistics were recorded locally in
`.syspilot/stats/promote-change-review-rules-stat.md` (start gate
`f3a6402`; 738.2 AIU, 100 calls, 26m 02s active time, 28m 47s wall
clock).

### Impact

Impact query: `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat` for seeds `SYSP_REQ_CHANGE_CONTRACT`, `SYSP_REQ_CHANGE_VERIFICATION`, `SYSP_REQ_CONTRACT_STATE`, and `SYSP_REQ_CONTRACT_DOCUMENTS`, unioned with the seeds (28 unique Need IDs).

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `SYSP_REQ_CHANGE_CONTRACT` | Changed | Adds `Look-back` to `## Definitions` and promotes `Design Review` (`Developer` / `Architect` exception, before `Implementation`, independent of `Infrastructure Impact`, `"none"` row vs `n/a (reason)`) as Goal #3 (9 Goals in shipped profiles). | — |
| `SYSP_VC_CHANGE_CONTRACT_1` | Changed | Updates oracle from eight to nine Goals, adds `Look-back`, and checks `Design Review` authority, ordering independence, and `"none"` vs `n/a (reason)`. | — |
| `SYSP_VC_CHANGE_CONTRACT_2` | Unchanged | Start authorization and unattended ownership remain unchanged. | — |
| `SYSP_REQ_CHANGE_VERIFICATION` | Changed | Adds `### Design Review`, orders `### Infrastructure & Tooling` after `Design Review`, notes `Architect` checking `Design Review`, and aligns `### Findings & Final Approval` with `resolved @ <sha>` and Round-3 `Look-back:`. | — |
| `SYSP_VC_CHANGE_VERIFICATION_1` | Changed | Checks `### Design Review` (with `"none"` row when empty), retained `resolved @ <sha>` findings (resolving working-branch commit), and `Look-back:` row when triggered. | — |
| `SYSP_VC_CHANGE_VERIFICATION_2` | Changed | Notes `Architect` checking `Design Review` while `Quality` checks the remaining technical Goals. | — |
| `SYSP_REQ_CONTRACT_STATE` | Changed | Reconciles replace-in-place wording: stale facts and resolved blockers are replaced in place, while resolved findings stay in `### Findings & Final Approval` marked `resolved @ <sha>` (resolving working-branch commit, no new column). | — |
| `SYSP_VC_CONTRACT_STATE_1` | Changed | Aligns oracle with retained `resolved @ <sha>` findings (resolving working-branch commit, no new column) and stale-field/blocker replacement. | — |
| `SYSP_REQ_CONTRACT_DOCUMENTS` | Unchanged | Shared Contract method structure and Intent/Goals separation remain unchanged. | — |
| `SYSP_VC_CONTRACT_DOCUMENTS_1` | Unchanged | Method-structure oracle remains unchanged. | — |
| `SYSP_REQ_CONTRACT_GOALS` | Unchanged | Five Goal states and asymmetric write authority remain unchanged. | — |
| `SYSP_REQ_CONTRACT_HANDLING` | Unchanged | Handoff, ACK, consultation, and single-writer rules remain unchanged. | — |
| `SYSP_REQ_CONTRACT_TWO_PART` | Unchanged | Two-part multi-instance Contract layout remains unchanged. | — |
| `SYSP_REQ_CHANGE_CLOSURE` | Unchanged | User Validation and closure requirements remain unchanged. | — |
| `SYSP_REQ_MODEL_CONSIDERATIONS` | Unchanged | Compactness reference Contract remains unchanged. | — |
| `SYSP_REQ_PROCESS_MAINTENANCE` | Unchanged | Process-change maintenance rules remain unchanged. | — |
| `SYSP_REQ_SETUP` | Unchanged | Setup boundary remains unchanged. | — |
| `SYSP_US_CHANGE_CONTRACT` | Unchanged | Parent Change Contract User Story remains unchanged. | — |
| `SYSP_US_CONTRACT_DOCUMENTS` | Unchanged | Parent Contract Documents User Story remains unchanged. | — |
| `SYSP_DOC_CHANGE_CONTRACT` | Guide update; Need unchanged | Technical Writer updates `docs/change-contract.md` (Goal count 8 → 9 for profiles, `Design Review` exception, `Look-back`, retained `resolved @ <sha>` findings); `includes` unchanged. | — |
| `SYSP_DOC_METHODOLOGY` | Guide review; Need unchanged | Technical Writer checks coherence with promoted review rules; `includes` unchanged. | — |
| `SYSP_DOC_BRANCHING` | Guide review; Need unchanged | Technical Writer verifies no conflicting wording; `includes` unchanged. | — |
| `SYSP_DOC_CUSTOMIZATION` | Guide review; Need unchanged | Technical Writer verifies no conflicting wording; `includes` unchanged. | — |
| `SYSP_DOC_GETTING_STARTED` | Guide review; Need unchanged | Technical Writer verifies no conflicting wording; `includes` unchanged. | — |
| `SYSP_DOC_OPERATIONS` | Guide review; Need unchanged | Technical Writer verifies no conflicting wording; `includes` unchanged. | — |
| `SYSP_DOC_PORTAL` | Guide review; Need unchanged | Technical Writer verifies no conflicting wording; `includes` unchanged. | — |
| `SYSP_DOC_PRODUCT_MODEL` | Guide review; Need unchanged | Technical Writer verifies no conflicting wording; `includes` unchanged. | — |
| `SYSP_DOC_UPGRADE` | Guide review; Need unchanged | Technical Writer verifies no conflicting wording; `includes` unchanged. | — |

Directly identified artifacts outside the graph:

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `docs/Syspilot Contracts/change.md` | Changed (Implementation) | Remove temporary prototype-only caveats, apply the 3 Jarvis `5cbe01ad` wording clarifications (`"none"` row vs `n/a (reason)`, `Design Review` independent of `Infrastructure Impact`, `<sha>` = resolving working-branch commit), and remove the duplicated `Retained findings` bullet once promoted to `contract-documents.md`. | `a556b08` |
| `docs/Syspilot Contracts/contract-documents.md` | Changed (Implementation) | Promote `Retained findings` (`resolved @ <sha>`, no new column, resolving working-branch commit) and reconcile `replace-in-place` Records wording for Findings. | `a556b08` |
| `profiles/tool-dev/contracts/change.md` | Changed (Implementation / Example Sync) | Add `Look-back`, `Design Review` Goal (8 → 9 Goals), `### Design Review` table, and the 3 wording clarifications while keeping `### Impact`. | `a556b08` |
| `profiles/generic/contracts/change.md` | Changed (Implementation / Example Sync) | Add `Look-back`, `Design Review` Goal (8 → 9 Goals), `### Design Review` table, and the 3 wording clarifications while staying ontology-free (no `### Impact`). | `a556b08` |
| `profiles/tool-dev/contracts/contract-documents.md`, `profiles/generic/contracts/contract-documents.md` | Changed (Implementation / Example Sync) | Sync byte-identically with `docs/Syspilot Contracts/contract-documents.md` (enforced by `ContractStructureTests.test_shared_contract_method_and_handling_preserve_goal_invariants`). | `a556b08` |
| `docs/change-contract.md` | Changed (User Documentation) | Update Goal counts (9/8 → 10/9), `Design Review` exception and `"none"` vs `n/a` wording, Round-3 `Look-back`, and retained `resolved @ <sha>` findings. | `79bcc3b` |
| `tests/test_contracts_and_actors.py` | Changed (Implementation / Acceptance Testing) | Update canonical/profile Goal counts in `test_canonical_and_profile_change_templates_keep_goals_and_records_shape` (`10 / 9 / 9`, lines 131–133) and assert structural invariants only (`**Design Review**` Owner/Checked by and `### Design Review` table header) per accepted `Design Review` decision and Coding Guideline #3. | `a556b08` |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Promote `Retained findings` (`resolved @ <sha>`) into `SYSP_REQ_CONTRACT_STATE` and `contract-documents.md`, while keeping `Design Review` and Round-3 `Look-back` in `SYSP_REQ_CHANGE_CONTRACT` and `change.md`. | `Retained findings` applies to every Quality-checked Contract using `### Findings & Final Approval` (and preserves byte-equality across all three `contract-documents.md` copies), whereas `Design Review` (pre-`Implementation`) and Change review `Look-back` are specific to Change Contracts. | — |
| Keep `Design Review` checked by `Architect` as a narrow, explicit exception to `Quality` checking technical Goals. | Validated across 6 live Jarvis Changes: `Architect` owns design/simplicity trade-offs against the specification, while `Quality` remains independent checker on all other technical Goals. | — |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| Incorporate the 3 wording clarifications from Jarvis `5cbe01ad` across spec and templates: (a) empty `### Design Review` uses one `"none"` row and `n/a (reason)` is reserved for skipping the Goal; (b) `Design Review` runs before `Implementation` independently of `Infrastructure Impact` (sequential under single-writer `Current responsibility`); (c) `resolved @ <sha>` cites the working-branch commit that resolves the finding (not the re-check commit). | Eliminates all three ambiguities surfaced during live trial before promoting into `v0.14.0`. | — |
| Remove the temporary `Retained findings` prototype bullet from `docs/Syspilot Contracts/change.md` once promoted to `contract-documents.md`. | Keeps one authoritative source (Coding Guideline #3) instead of restating the rule in both `contract-documents.md` and `change.md`. | — |
| Update `tests/test_contracts_and_actors.py` in place (`10 / 9 / 9` Goal counts plus structural `**Design Review**` Owner/Checked by and `### Design Review` table-header assertions) with no standalone `tests/test_*.py` file. | Updated per accepted `Design Review` suggestion: avoids parallel-crew collisions and brittle prose-wording assertions (Coding Guideline #3). | — |
| Replace temporary `"Prototype deviation:"` wording in the `Design Review` Goal Oracle across all three `change.md` templates with `"Exception: checked by Architect rather than Quality."`. | Updated per accepted `Design Review` suggestion: removes stale prototype-phase language in the promoted rule. | — |

### Design Review

| Suggestion | Drops | Architect decision | Reason | Commit |
|---|---|---|---|---|
| In `tests/test_contracts_and_actors.py` (`assert_change_template_shape`), update Goal counts to `10 / 9 / 9` and assert only structural invariants (`**Design Review**` Owner/Checked by and `### Design Review` table header), not exact `Look-back` / retained-findings prose wording. | Drops brittle prose-wording assertions per Coding Guideline #3. | accept | Directly follows Coding Guidelines Rule 3 (automated tests verify executable behavior and structural invariants, not prose wording); `### Impact` and DDR updated above. | b9ec8ab |
| Drop the temporary `"Prototype deviation:"` wording from the `Design Review` Goal Oracle across all three `change.md` templates once promoted (e.g., `"Exception: checked by Architect rather than Quality."`). | Drops stale prototype-phase wording in the promoted rule. | accept | Keeps promoted templates free of prototype-phase terminology and consistent with `SYSP_REQ_CHANGE_CONTRACT`; DDR updated above. | b9ec8ab |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| Shared `contract-documents.md` copies (`docs/Syspilot Contracts/`, `profiles/tool-dev/contracts/`, `profiles/generic/contracts/`) | Currently byte-identical (`git diff --no-index` empty). Implementation and Example Sync must update all three copies together. | Two existing tests enforce byte equality across the three paths: `test_shared_contract_method_and_handling_preserve_goal_invariants` (`test_contracts_and_actors.py:449-453`) and `test_declared_shared_core_files_are_byte_identical` (`test_flight_profiles.py:45,144`). | `0a3ccad` |
| `change.md` templates (`docs/Syspilot Contracts/`, `profiles/tool-dev/contracts/`, `profiles/generic/contracts/`) | Canonical template currently has 10 Goals (with prototype `Design Review`, `Look-back`, and duplicate `Retained findings` bullet); both profile templates currently have 8 Goals. | Implementation updates both profile templates to 9 Goals (adding `Design Review` + `### Design Review` + `Look-back`), removes the temporary `Retained findings` bullet from canonical `change.md`, and replaces `"Prototype deviation:"` wording across all three. | `0a3ccad` |
| `tests/test_contracts_and_actors.py` | Lines 131–133 currently assert Goal counts `(10, 8, 8)` in `test_canonical_and_profile_change_templates_keep_goals_and_records_shape`. | Implementation must update counts to `(10, 9, 9)` and add structural-only `Design Review` assertions per the accepted DDR and Coding Guideline #3. `test_flight_profiles.py` needs no change (manifests and package inventories are unchanged). | `0a3ccad` |
| Contract parsers, workflows, and Setup | No change required. `contract_stats.py` reads `Intent & Release` / `Release start` start gates and `Current responsibility`; `check_contract_needs.py` reads `## Goals` (`User Validation`), `### Impact`, and `### Verification`. Setup, `profile.toml`, and `.github/workflows/` are unaffected. | Adding `Design Review`, `### Design Review`, `Look-back`, and `resolved @ <sha>` does not alter any section, column, or status parsed by tooling, CI, or Setup. | `0a3ccad` |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat` across 4 seeds | 28 unique Need IDs returned and individually dispositioned. | — |
| Architect | `python docs/docs-build.py clean`; `python -m unittest tests.test_ontology_and_needs_graph tests.test_contracts_and_actors -v`; `git --no-pager diff --check` | Strict docs build and schema validation passed with 0 warnings (`doc_lacks_includes: passed`); 25 tests passed in 24.693 s; no whitespace errors. | — |
| Admin | `git diff --no-index --stat` across all three `contract-documents.md` copies; grep `tests/` for `contract-documents` and `change.md` assertions; inspect `tests/test_contracts_and_actors.py:120-152,449-485`; grep `contract_stats.py` and `check_contract_needs.py` for Contract section/status selectors; `git diff --name-status da5bdd7..HEAD`. | All three `contract-documents.md` copies are byte-identical; located `(10, 8, 8)` Goal counts at `test_contracts_and_actors.py:131-133` and both byte-equality tests; confirmed no parser, Setup, manifest, or workflow impact. Only the Contract and two `.rst` spec files have changed since `da5bdd7`. | `0a3ccad` |
| Quality | Reproduced 4-seed Impact union vs `### Impact` (28/28); MECE (`same-document`) and Trace (`both`, depth 1) on `SYSP_REQ_CHANGE_CONTRACT` and `SYSP_REQ_CONTRACT_STATE`; `python -m unittest tests.test_ontology_and_needs_graph tests.test_contracts_and_actors tests.test_flight_profiles -v`; `git diff --check` at `c8a773d`. | 28/28 Impact candidates match (0 missing, 0 extra); 0 MECE/Trace structural findings; 57/57 tests pass; `git diff --check` clean; `Design Review` (`checked @ 91bf673`) and `### Infrastructure & Tooling` confirmed. | `c8a773d` |
| Developer | `python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; `git diff --check`. | 47/47 targeted tests passed in 11.623 s; `git diff --check` clean. All three `contract-documents.md` copies are byte-identical with promoted `Retained findings` (`resolved @ <sha>` = resolving working-branch commit, no new column) and reconciled `replace-in-place` Records wording. All three `change.md` templates carry `Look-back`, `Design Review` (`Developer` / `Architect` exception, `"none"` row vs `n/a (reason)`, independent of `Infrastructure Impact`), and `### Design Review` (local `change.md` drops the temporary `Retained findings` duplicate; `profiles/tool-dev/` keeps `### Impact`; `profiles/generic/` stays ontology-free). `tests/test_contracts_and_actors.py` updated to `(10, 9, 9)` plus structural-only `Design Review` assertions. Full-suite acceptance remains with Tester. | `a556b08` |
| Quality | Inspect `git show a556b08`; `git diff --no-index` across all 3 `contract-documents.md` copies; `python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; `git diff --check` at `83da0d7`. | All 3 `contract-documents.md` copies are byte-identical; all 3 `change.md` templates and `tests/test_contracts_and_actors.py` satisfy the DDR and accepted Design Review; 47/47 tests pass; `git diff --check` clean; coding guidelines 1–3 satisfied. | `83da0d7` |
| Technical Writer | `uv run python docs/docs-build.py clean`; `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; `git diff --no-index` across all 3 `contract-documents.md` copies; inspect 9 `doc` Needs and rendered `change-contract.html`/`methodology.html` articles; `git diff --check`. | Strict build passed (91 sources, 0 warnings, 0 schema warnings, `doc_lacks_includes: passed`); 47/47 domain tests passed; all 3 `contract-documents.md` copies are byte-identical; all 9 `doc` Needs resolve `realized_by` and `includes`; rendered articles contain no Needs markup; `diff --check` clean. Both profile templates (`change.md`, `contract-documents.md`) are already synced in `a556b08`. | `79bcc3b` |
| Quality | `git show 79bcc3b -- docs/change-contract.md docs/methodology.md`; `python docs/docs-build.py clean`; `git diff --check`; check `change-contract.html` and `methodology.html` for Needs markup at `fa698a5`. | `docs/change-contract.md` and `docs/methodology.md` accurately document the 10/9 Goal counts, `Design Review` exception, `"none"` vs `n/a (<reason>)`, ordering independence, Round-3 `Look-back`, and retained `resolved @ <sha>` findings; strict build (91 sources, 0 warnings, `doc_lacks_includes: passed`) and `git diff --check` clean; 0 Needs markup hits in rendered HTML; `Example Sync` (`a556b08`) confirmed. | `fa698a5` |
| Tester | At `c1ade4d`, `git diff --stat` and `--check da5bdd7..HEAD`; inspect `docs/Syspilot Contracts/`, `profiles/`, and `tests/` diffs; `git diff --no-index` across all three `contract-documents.md` copies; grep for stale `Prototype deviation` / `Retained findings` wording; `python docs/docs-build.py clean`; `python docs/test_docs_build.py -v`; one `python -m unittest discover -s tests -v`. | All three `contract-documents.md` copies are byte-identical (`exit_codes=0,0`) with promoted `resolved @ <sha>` retained findings (resolving working-branch commit, no new column) and reconciled `replace-in-place` Records wording. All three `change.md` templates carry Round-3 `Look-back`, `Design Review` (`Developer`/`Architect` exception, `"none"` row vs `n/a (reason)`, independent of `Infrastructure Impact`), and `### Design Review`; local `change.md` drops the duplicate prototype bullet, `profiles/tool-dev/` keeps `### Impact`, `profiles/generic/` stays ontology-free, and no stale `Prototype deviation` wording remains. Strict build passed (91 sources, 0 warnings, 0 schema warnings, `doc_lacks_includes: passed`); `test_docs_build.py` passed 4/4 in 0.016s; full suite passed 93/93 in 76.336s (0 skips, 0 failures); `diff --check` clean. Walkthrough is static/template-based, not a new live Change run. | `c1ade4d` |
| Quality | Review Tester's full-suite (`93/93` pass, 0 skips), `test_docs_build.py` (`4/4`), strict build (91 sources, 0 schema warnings, `doc_lacks_includes: passed`), byte-identity, template/grep checks, and `git diff --check da5bdd7..HEAD` at `202ef03`. | Recorded evidence is complete, consistent with Quality's prior checks, and explicitly bounds static/template walkthrough limits; `Acceptance Testing` approved. | `202ef03` |
| User | User Validation of promoted `Design Review`, Round-3 `Look-back`, and retained `resolved @ <sha>` findings rules from Crew1 worktree (`docs/_build/html/`). | Accepted (`checked @ f1dc2ec`). | `f1dc2ec` |

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | Approval | Architecture & Specification | Quality | Approved (`checked @ 15ea960`). 28/28 Impact candidates and directly identified surfaces dispositioned; ADR/DDR promote `Retained findings` into `SYSP_REQ_CONTRACT_STATE` / `contract-documents.md`, `Design Review` and Round-3 `Look-back` into `SYSP_REQ_CHANGE_CONTRACT` / `change.md`, and the 3 Jarvis `5cbe01ad` wording clarifications; `Design Review` (`checked @ 91bf673`) accepted; MECE (`SYSP_REQ_CHANGE_CONTRACT` = 2 peers, `SYSP_REQ_CONTRACT_STATE` = 3 peers) and Trace (`SYSP_REQ_CHANGE_CONTRACT` = 11 edges, `SYSP_REQ_CONTRACT_STATE` = 10 edges) show 0 structural findings; 57/57 tests pass. Limits: `semantic-content-review-required` resolved for architecture; `structured-coverage-data-unavailable` remains until implementation and acceptance. | `c8a773d` |
| 1 | Approval | Infrastructure Impact | Quality | Approved (`checked @ a0a1750`). `### Infrastructure & Tooling` confirms the 3 byte-identical `contract-documents.md` copies, `change.md` template Goal counts (`10, 8, 8` → `10, 9, 9`), `tests/test_contracts_and_actors.py:131-133`, and no parser/Setup/manifest/workflow impact. | `c8a773d` |
| 2 | Approval | Implementation | Quality | Approved (`checked @ a556b08`). All 3 `contract-documents.md` copies are byte-identical with promoted `Retained findings`; all 3 `change.md` templates carry `Look-back`, `Design Review`, and `### Design Review` with the 3 wording clarifications and neutral `"Exception:"` wording; `tests/test_contracts_and_actors.py` updated to `(10, 9, 9)` plus structural assertions; 47/47 tests pass; coding guidelines 1–3 satisfied. | `83da0d7` |
| 3 | Approval | User Documentation | Quality | Approved (`checked @ 79bcc3b`). `docs/change-contract.md` and `docs/methodology.md` align with the promoted rules and 3 clarifications; strict build passes (91 sources, 0 warnings, 0 schema warnings, `doc_lacks_includes: passed`) with 0 Needs markup in rendered HTML. | `fa698a5` |
| 3 | Approval | Example Sync | Quality | Approved (`checked @ a556b08`). Both `profiles/{tool-dev,generic}/contracts/{change,contract-documents}.md` templates are synchronized within clone-and-own boundaries (`contract-documents.md` byte-identical across all 3 copies). | `fa698a5` |
| 4 | Approval | Acceptance Testing | Quality | Approved (`checked @ cf1b1cb`). Full suite (`93/93` in 76.336s, 0 skips), `test_docs_build.py` (`4/4`), strict build (`0` schema warnings, `doc_lacks_includes: passed`), byte-identity, template/grep checks, and `git diff --check` pass. | `202ef03` |
