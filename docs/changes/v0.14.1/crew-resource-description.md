# Change Contract: crew-resource-description

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Current responsibility:** —<br>
**Current blocker:** none<br>
**Created:** 2026-12-30<br>
**Assigned crew:** Crew1<br>
**Branch:** feature/crew-resource-description<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-30 02:32 | Project Manager | User | Drafted on `feature/crew-resource-description` from `development` (`5d3df01`). Ready for `Intent & Release`. |
| 2026-12-30 02:33 | Project Manager | Architect@Crew1 | User released the Contract (`checked @ 2dfd78c`, `autonomous`). Proceed with `Architecture & Specification`. |
| 2026-12-30 02:35 | Architect@Crew1 | Quality@Crew1 | Core/TD/GEN specs, Impact (37 unique Need IDs), ADR/DDR, and verification evidence committed at `6ad60af`. Check `Architecture & Specification` directly per the checker-handoff rule (`Design Review` by `Developer@Crew1` follows). |
| 2026-12-30 02:36 | Quality@Crew1 | Architect@Crew1 | Reopened `Architecture & Specification`; make the crew-description requirement an explicit Setup compatibility check for existing resources before `Design Review`. |
| 2026-12-30 02:39 | Architect@Crew1 | Quality@Crew1 | Added explicit three-element reuse compatibility check and blocker rules (without editing/recreating held resources) to both Setup specs and VCs at `6a04e20`; Round 1 finding marked `resolved @ 6a04e20`. Ready for re-check. |
| 2026-12-30 02:39 | Quality@Crew1 | Developer@Crew1 | Checked `Architecture & Specification` at `6a04e20` after confirming the reuse blocker in both Setup specs. Proceed with `Design Review`. |
| 2026-12-30 02:41 | Developer@Crew1 | Architect@Crew1 | Recorded `"none"` in `### Design Review` at `96a0252` (design is already minimal: single concise clause on the existing resource-declaration sentence in both Setup templates, semantic element check, no rigid literal string or brittle prose tests). Ready for Architect check. |
| 2026-12-30 02:42 | Architect@Crew1 | Admin@Crew1 | Accepted `"none"` in `### Design Review` (`checked @ 441a04f`). Confirm `Infrastructure Impact` before `Implementation`. |
| 2026-12-30 02:42 | Admin@Crew1 | Quality@Crew1 | Review `Infrastructure Impact` (`done @ 8a6add2`). Confirmed exact `setup-admin.md` lines, verbatim Jarvis catalog propagation of legacy `Crew1`/`Crew2` descriptions (no live resource modified), and 0 test/script/workflow hits. |
| 2026-12-30 02:42 | Quality@Crew1 | Developer@Crew1 | Checked `Infrastructure Impact` at `8a6add2`. Proceed with `Implementation` in both Setup templates; leave live resources unchanged. |
| 2026-12-30 02:44 | Developer@Crew1 | Quality@Crew1 | Review `Implementation` at `7cae36d`: updated the `Declare compatible Crew1, ...` sentence in both `profiles/tool-dev/setup-admin.md` and `profiles/generic/setup-admin.md` with all three required description elements, example pattern, and reuse compatibility blocker. No live resources modified; 49/49 targeted tests pass and `git diff --check` is clean. |
| 2026-12-30 02:44 | Quality@Crew1 | Technical Writer@Crew1 | Checked `Implementation` at `7cae36d`. Proceed with `User Documentation` and `Example Sync`. |
| 2026-12-30 02:45 | Technical Writer@Crew1 | Quality@Crew1 | Review `User Documentation` (`done @ 7f633ea`) and `Example Sync` (`done @ 7cae36d`). |
| 2026-12-30 02:46 | Quality@Crew1 | Tester@Crew1 | Checked `User Documentation` at `7f633ea` and `Example Sync` at `7cae36d`. Proceed with `Acceptance Testing`. |
| 2026-12-30 02:48 | Tester@Crew1 | Quality@Crew1 | Review `Acceptance Testing` at `aaa4d9a`; strict build (121 sources, 0 warnings), `test_docs_build.py` (4/4), full suite (95/95, 0 skips), and adversarial Setup walkthrough pass. |
| 2026-12-30 02:49 | Quality@Crew1 | User | Checked `Acceptance Testing` at `aaa4d9a`. Present the verified crew worktree outcome at `037f472` for direct `User Validation` in chat. |
| 2026-12-30 02:49 | Quality@Crew1 | Project Manager | User accepted `User Validation` directly in chat at `b57b967`. Proceed with `Integration & Closure`. |
| 2026-12-30 03:06 | Project Manager | — | Squash-integrated `feature/crew-resource-description` (`785a371`) into `development` as `d58d1bb` (exact tree verified). Recorded statistics (`.syspilot/stats/crew-resource-description-stat.md`: 144 calls, 1081.0 AIU, 17m 20s wall clock, 22% before / 78% from first handover to Quality). User authorized push to `origin/development`; released `Crew1` and `development` locks. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | released |
| development | Project Manager | released |

## Intent

**Intent:** Prevent crew Actors from attempting to acquire their own crew lock during a Contract handoff. Today Setup does not prescribe what a crew resource description should say, and Jarvis propagates that description into every worktree's auto-generated resource catalog instruction; a vague description caused a crew member to queue behind the Project Manager's full-Contract hold and stall the handoff.<br>
**Oracle:** Both shipped Setup templates (`profiles/tool-dev/setup-admin.md`, `profiles/generic/setup-admin.md`) and matching specifications require the declared crew resource description to state that the Project Manager holds the lock for the full Contract and that crew members never acquire their own crew lock; relevant checks and strict documentation build pass.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, Oracle, mode, and feature branch are recorded; User releases the Contract. | User | checked @ 2dfd78c |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; available strict build and graph checks pass. | Quality | checked @ 6a04e20 |
| **Design Review** | Developer | One round before `Implementation` (independent of `Infrastructure Impact`, sequential under single-writer `Current responsibility`): `### Design Review` records up to 3 simpler alternatives (or one row reading `"none"` when none are proposed) with what each drops, and Architect records accept/reject decisions with reasons. `n/a (reason)` is reserved for skipping the Goal itself. Exception: checked by Architect rather than Quality. | Architect | checked @ 441a04f |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure and tooling. | Quality | checked @ 8a6add2 |
| **Implementation** | Developer | Code/templates realize the specification. | Quality | checked @ 7cae36d |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ 7f633ea |
| **Example Sync** | Technical Writer | Applicable `profiles/tool-dev/` and `profiles/generic/` artifacts are synchronized within clone-and-own boundaries. | Quality | checked @ 7cae36d |
| **Acceptance Testing** | Tester | Domain checks, adversarial Markdown walkthroughs, and one full-suite gate prove the outcome. | Quality | checked @ aaa4d9a |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ b57b967 |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | done @ d58d1bb |

## Records

### Impact

Impact query: `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat` for 3 seeds (`SYSP_REQ_ACTOR_WORKTREES`, `SYSP_REQ_TD_SETUP_ACTORS`, `SYSP_REQ_GEN_PROFILE_GENERIC_SETUP`), unioned with the seeds (37 unique Need IDs).

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `SYSP_REQ_ACTOR_WORKTREES` | Changed | Requires each declared crew resource description to state the worktree path, that Project Manager holds the lock for the full Contract, and that `<crew>` members never acquire their own crew lock (because Jarvis propagates the description into every worktree's generated resource catalog instruction). | — |
| `SYSP_VC_ACTOR_WORKTREES_1` | Changed | Verifies the declared crew resource description states the worktree path, Project Manager's full-Contract hold, and that crew members never acquire their own crew lock. | — |
| `SYSP_VC_ACTOR_WORKTREES_2` | Unchanged | Single-main-window rule and stale-buffer caution remain unchanged. | — |
| `SYSP_REQ_TD_SETUP_ACTORS` | Changed | Adds the required crew resource description content (with example pattern) and explicit reuse compatibility check (all three elements required; block naming missing elements without editing or recreating a held resource or completing Setup with a nonconforming description). | — |
| `SYSP_VC_TD_SETUP_ACTORS_1` | Unchanged | Preservation of existing Actors remains valid. | — |
| `SYSP_VC_TD_SETUP_ACTORS_2` | Unchanged | Seed resolution rules remain valid. | — |
| `SYSP_VC_TD_SETUP_ACTORS_3` | Unchanged | Before-scan vs discovery distinction remains valid. | — |
| `SYSP_VC_TD_SETUP_ACTORS_4` | Unchanged | Manual Actor creation scope remains valid. | — |
| `SYSP_VC_TD_SETUP_ACTORS_5` | Unchanged | Creation-stage messaging restrictions remain valid. | — |
| `SYSP_VC_TD_SETUP_ACTORS_6` | Unchanged | Enclosing Git worktree `git check-ignore` probing remains valid. | — |
| `SYSP_VC_TD_SETUP_ACTORS_7` | Unchanged | Expected Actor discovery list remains valid. | — |
| `SYSP_VC_TD_SETUP_ACTORS_8` | Unchanged | Auto-open session setting control remains valid. | — |
| `SYSP_VC_TD_SETUP_ACTORS_9` | Unchanged | No `model:` writes during Setup remains valid. | — |
| `SYSP_VC_TD_SETUP_ACTORS_10` | Unchanged | Rendered single-line seed contract remains valid. | — |
| `SYSP_VC_TD_SETUP_ACTORS_11` | Unchanged | Read-only pre-existing Actor inspection remains valid. | — |
| `SYSP_VC_TD_SETUP_ACTORS_12` | Changed | Verifies declared and reused `Crew1` resource descriptions state all three elements and block on collisions or missing elements rather than editing/recreating a held resource or completing Setup with a nonconforming description. | — |
| `SYSP_REQ_GEN_PROFILE_GENERIC_SETUP` | Changed | Adds the required `Crew1` resource description content and explicit reuse compatibility check (all three elements required; block naming missing elements without editing or recreating a held resource). | — |
| `SYSP_VC_GEN_PROFILE_GENERIC_SETUP_1` | Unchanged | Ontology-free Setup structure remains valid. | — |
| `SYSP_VC_GEN_PROFILE_GENERIC_SETUP_2` | Changed | Verifies Generic Setup declares and reuses `Crew1` only when all three description elements are present, blocking with missing elements rather than editing or recreating a held resource. | — |
| `SYSP_VC_GEN_PROFILE_GENERIC_SETUP_3` | Unchanged | Generic Setup completion handoff remains valid. | — |
| `SYSP_REQ_ACTOR_MODEL` | Unchanged | Parent eight-role Actor model remains valid. | — |
| `SYSP_REQ_SETUP` | Unchanged | High-level Setup boundary delegates Resource Mutex details to specialized Needs. | — |
| `SYSP_US_ACTOR_MODEL` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_TD_PROFILE_TOOL_DEV` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_GEN_PROFILE_GENERIC` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_DOC_BRANCHING` | Guide review; Need unchanged | Technical Writer verifies coherence; `includes` unchanged. | — |
| `SYSP_DOC_CHANGE_CONTRACT` | Guide review; Need unchanged | Technical Writer verifies coherence; `includes` unchanged. | — |
| `SYSP_DOC_CUSTOMIZATION` | Guide review; Need unchanged | Technical Writer verifies coherence; `includes` unchanged. | — |
| `SYSP_DOC_GETTING_STARTED` | Guide review; Need unchanged | Technical Writer verifies coherence; `includes` unchanged. | — |
| `SYSP_DOC_METHODOLOGY` | Guide review; Need unchanged | Technical Writer verifies coherence; `includes` unchanged. | — |
| `SYSP_DOC_OPERATIONS` | Guide update; Need unchanged | Technical Writer may add one concise note beside the Setup resource declaration (lines 237–240) aligning with the required crew description; `includes` unchanged. | — |
| `SYSP_DOC_PORTAL` | Guide review; Need unchanged | Technical Writer verifies coherence; `includes` unchanged. | — |
| `SYSP_DOC_PRODUCT_MODEL` | Guide review; Need unchanged | Technical Writer verifies coherence; `includes` unchanged. | — |
| `SYSP_DOC_PROFILE_GENERIC` | Guide review; Need unchanged | Technical Writer confirms Generic profile description stays accurate; `includes` unchanged. | — |
| `SYSP_DOC_PROFILE_TOOL_DEV` | Guide review; Need unchanged | Technical Writer confirms Tool Development profile description stays accurate; `includes` unchanged. | — |
| `SYSP_DOC_README` | Guide review; Need unchanged | Technical Writer verifies coherence; `includes` unchanged. | — |
| `SYSP_DOC_UPGRADE` | Guide review; Need unchanged | Technical Writer verifies coherence; `includes` unchanged. | — |

Directly identified artifacts outside the graph:

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `profiles/tool-dev/setup-admin.md` | Changed (Implementation / Example Sync) | Specify the required `Crew1` resource description (worktree path, Project Manager full-Contract hold, `Crew1` members never acquire `Crew1`) and reuse compatibility check (all three elements required; block naming missing elements without editing or recreating a held resource) in `Actors and resources`. | `7cae36d` |
| `profiles/generic/setup-admin.md` | Changed (Implementation / Example Sync) | Mirror the same required `Crew1` resource description and reuse compatibility check in the ontology-free Generic Setup template. | `7cae36d` |
| `docs/operations.md` | Changed (User Documentation) | Updated Setup resource declaration note with the three required `Crew1` description elements and reuse compatibility blocker (no edit/recreate of a held resource). | `7f633ea` |
| `tests/test_contracts_and_actors.py` | Review (Implementation / Acceptance Testing) | Existing Setup tests check structural markers only; per Coding Guideline #3, automated tests avoid brittle prose-wording assertions (adversarial Markdown walkthrough in `Acceptance Testing` covers prose completeness). | — |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Record the crew resource description requirement in Core `SYSP_REQ_ACTOR_WORKTREES` as well as both profile Setup specs (`SYSP_REQ_TD_SETUP_ACTORS`, `SYSP_REQ_GEN_PROFILE_GENERIC_SETUP`). | The rule applies to both `Crew1` during Setup and any later `Crew2`+ addition, and explains why it matters: Jarvis propagates resource descriptions into every worktree's auto-generated resource catalog instruction. | — |
| Specify required semantic elements rather than mandating one rigid literal string (with the field-suggested wording as an example), and enforce all three elements as the Setup reuse compatibility check (blocking without editing or recreating a held resource). | Ensures compatible descriptions (including reused entries during Setup) always prevent the stall without brittle exact-string coupling or mutating held resources. Live migration of already-existing resources remains out of scope. | — |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| Input (field suggestion, 2026-12-28): pattern `"<crew> worktree (<worktree path>) and its execution crew; held by Project Manager for the full Contract to exclude external Actors — <crew> members never acquire <crew>"`. | Propagated by Jarvis into every worktree's auto-generated resource catalog instruction so crew Actors see the ownership rule directly. | `5d3df01` |
| Place the concise requirement + example pattern in both `profiles/tool-dev/setup-admin.md` and `profiles/generic/setup-admin.md` directly on the existing `Declare compatible Crew1, ... resources without acquiring them.` sentence. | Keeps both templates compact and consistent without adding a separate section or duplicating role-card rules. | — |

### Design Review

| Suggestion | Drops | Architect decision | Reason | Commit |
|---|---|---|---|---|
| none | — | accept | Confirmed: design is already minimal (single concise clause on the existing resource-declaration sentence in both Setup templates, semantic three-element reuse compatibility check, no rigid literal string, and no brittle prose-wording tests). | 96a0252 |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| `profiles/tool-dev/setup-admin.md`, `profiles/generic/setup-admin.md` | Confirmed `tool-dev/setup-admin.md:85-87` and `generic/setup-admin.md:78-80` still carry only `Declare compatible Crew1, release and integration branch, and release-slot resources without acquiring them.` | Implementation and Example Sync update this sentence in both templates with the three required description elements, example pattern, and reuse compatibility blocker (no edit/recreate of a held resource). | `b2b687c` |
| Live Jarvis resource catalog (`.github/instructions/jarvis-resources.catalog.instructions.md`, `jarvis_listResources`) | Confirmed verbatim propagation: both `Crew1` (held by `Project Manager` for K66) and `Crew2` currently say `Worktree crew Crew<N> (<path>); one Contract at a time.` — missing holder and self-acquisition prohibition. No live resource modified. | Confirms the root cause directly. Per ADR, live migration of existing resources stays out of scope; a future fresh Setup with the updated templates will block on this legacy description instead of reusing it silently. | `b2b687c` |
| Tests, scripts, parsers, and workflows (`tests/`, `scripts/`, `.github/workflows/`) | No change required. Case-insensitive grep found 0 references to `Declare compatible`, `jarvis_createResource`, `release-slot`, `resources.catalog`, or `resource.*description`. | Updating the resource description prose in both `setup-admin.md` templates affects no executable assertion, parser, script, manifest, or CI step. | `b2b687c` |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat` across 3 seeds | 37 unique Need IDs returned and individually dispositioned. | — |
| Architect | `python docs/docs-build.py clean`; `python -m unittest tests.test_ontology_and_needs_graph -v`; `git --no-pager diff --check` | Strict docs build and schema validation passed with 0 warnings (`doc_lacks_includes: passed`); 10/10 graph tests passed in 27.616 s; no whitespace errors. | — |
| Quality | Reproduced the three-seed Impact query; ran MECE (`same-document`) and Trace (`both`, depth 1) from each of the 37 recorded Needs; reviewed the Core/TD/GEN specification diff and inspected `jarvis_listResources` without changing any resource. | Impact matched 37/37 with no missing or extra IDs; no structural MECE or Trace findings. MECE lacks structured coverage data; topology does not prove Setup behavior. The specification and existing `Crew1` description exposed the compatibility gap below. `git diff --check 2dfd78c..2e5ac88` was clean. | `2e5ac88` |
| Architect | Round 1 rework: `python docs/docs-build.py clean`; `python -m unittest tests.test_ontology_and_needs_graph -v`; `git --no-pager diff --check` | Strict docs build and schema validation passed with 0 warnings (`doc_lacks_includes: passed`); 10/10 graph tests passed in 24.202 s; no whitespace errors. | — |
| Quality | Rechecked both changed Setup requirements and their verification criteria against the Round 1 finding and the observed legacy description; reviewed Architect's build and graph results and ran `git diff --check d297db0..4e46edf`. | Both profiles reject reuse of the legacy description, name missing elements, and leave a held resource untouched. No Need IDs, types, or links changed, so prior MECE/Trace scope and structural results still apply. Diff check clean; Setup execution and template verification remain downstream. | `4e46edf` |
| Admin | Inspect `profiles/tool-dev/setup-admin.md:70-115`, `profiles/generic/setup-admin.md:65-105`, and `.github/instructions/jarvis-resources.catalog.instructions.md`; call `jarvis_listResources` read-only; case-insensitive grep across `tests/`, `scripts/`, and `.github/workflows/`; `git diff --name-status 2dfd78c..HEAD`. | Confirmed exact sentence locations in both Setup templates, verbatim propagation of legacy `Crew1`/`Crew2` descriptions (missing holder and self-acquisition prohibition), 0 test/script/workflow hits, and clean branch scope (only Contract + 3 `.rst` spec files since `2dfd78c`). No live resources modified. | `b2b687c` |
| Developer | `python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; `git diff --check`. | 49/49 targeted tests passed in 17.221 s; `git diff --check` clean. Updated both `profiles/tool-dev/setup-admin.md` and `profiles/generic/setup-admin.md` with the three required `Crew1` description elements, example pattern, and explicit reuse compatibility blocker (no edit/recreate of held resources, no completion with nonconforming description). No live resources modified; no prose-wording test added per Coding Guideline #3. Full-suite acceptance and walkthrough remain with Tester. | `7cae36d` |
| Technical Writer | Updated `docs/operations.md`; inspected both `profiles/{tool-dev,generic}/setup-admin.md` diffs in `7cae36d`; `uv run python docs/docs-build.py clean` (filtered); `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; verified all 12 `doc` Needs and rendered `operations.html`; `git diff --check`. | Strict build passed (0 warnings, 0 schema warnings, `doc_lacks_includes: passed`); 49/49 targeted tests passed (18.172 s); all 12 `doc` Needs resolve `realized_by` and `includes`; rendered `operations.html` contains no Needs markup; both shipped Setup templates already synced in `7cae36d`; `diff --check` clean. | `7f633ea` |
| Tester | At `4e5c250`, `git diff --stat` and `--check 2dfd78c..HEAD`; inspect `profiles/`, `docs/operations.md`, and `docs/syspilot/` diffs; read-only `jarvis_listResources`; `python docs/docs-build.py clean`; `python docs/test_docs_build.py -v`; one `python -m unittest discover -s tests -v`; adversarial Markdown walkthrough across both `setup-admin.md` templates (fresh declaration, legacy `Crew1` description, partial description missing prohibition, conforming non-literal wording). | Strict build passed (121 sources, 0 warnings, 0 schema warnings, `doc_lacks_includes: passed`); `test_docs_build.py` passed 4/4 in 0.015s; full suite passed 95/95 in 74.471s (0 skips, 0 failures); `diff --check` clean. Both `profiles/{tool-dev,generic}/setup-admin.md` carry identical clauses requiring all three elements (worktree path, Project Manager full-Contract hold, `Crew1` members never acquire `Crew1`), matching `docs/operations.md` and Core/TD/GEN specs. Tabletop walkthrough: (a) fresh declaration prescribes all three elements; (b) observed legacy `Crew1` (`"Worktree crew Crew1 (...); one Contract at a time."`) contains only the path and lacks holder + self-acquisition prohibition, so both templates block naming both missing elements without editing/recreating a held resource; (c) partial path+holder description blocks naming the missing prohibition; (d) paraphrased description stating all three elements is reusable without edits. Non-blocking minor spacing typos noted in `actor_model.rst:141` (`Project    Manager`) and `generic/setup.rst:134` (`integration,    additively`). Walkthrough is static/tabletop, not a live Setup run. | `4e5c250` |
| Project Manager | `git merge-tree --write-tree development 785a371`; `git diff --stat d58d1bb 785a371`; `contract_stats.py crew-resource-description`; push to `origin/development` (User-authorized) | Clean squash (`d58d1bb`, byte-identical tree to `785a371`). Statistics saved locally to `.syspilot/stats/crew-resource-description-stat.md` (144 calls, 1081.0 AIU, 17m 20s wall clock). | `d58d1bb` |

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | Major | Architecture & Specification | Architect | Make all three description elements explicit compatibility criteria for reusing an existing crew resource in both Setup specs and their verification criteria. The Tool Development spec allows compatible reuse and both shipped Setup templates already use that path, but the spec change ties the new rule to declaration without saying how to assess an existing entry. `jarvis_listResources` showed that `Crew1` already names its worktree and says one Contract at a time, but omits both the holder and the prohibition on crew members acquiring it. If Setup treats that entry as compatible and leaves it intact, Jarvis still propagates the ambiguous wording that caused the stall. Specify that Setup cannot complete with a nonconforming description, without assuming permission to edit or recreate a held resource. This finding concerns Setup reuse, not a live migration of existing resources. (resolved @ 6a04e20) | `2e5ac88` |
| 2 | Approval | Architecture & Specification | Quality | Confirmed resolution at `6a04e20`: a conforming existing description can be reused, while missing elements block Setup in both profiles. No live resource migration is implied. | `4e46edf` |
| 1 | Approval | Infrastructure Impact | Quality | Confirmed both Setup declaration sites and that the Admin handoff changes only this Contract (`git diff --check f998d87..d5e4fa1` clean). The change belongs in Setup instructions, not Jarvis tooling or workflows; the legacy live entries demonstrate the reuse blocker but are not migration targets. Existing structural tests remain applicable, and the prose behavior is for the acceptance walkthrough. | `d5e4fa1` |
| 1 | Approval | Implementation | Quality | Both Setup templates implement the same three description elements and require a blocker naming any missing elements before reuse, without editing or recreating a held resource. The diff is limited to those template clauses and this Contract; `git diff --check dc8ff4a..eea7a46` is clean. Developer recorded 49/49 targeted tests passing; the acceptance walkthrough and full suite remain downstream. | `eea7a46` |
| 1 | Approval | User Documentation | Quality | Operations matches both Setup templates: it explains catalog propagation, lists the required description elements, and explains why Setup blocks reuse and leaves a held resource untouched. Verified the new text in the rendered article without Needs markup; reviewed the Writer's zero-warning build and link checks. `git diff --check 55a4e89..8b88f03` is clean. | `8b88f03` |
| 1 | Approval | Example Sync | Quality | Both shipped Setup templates retain the matching description and reuse clauses approved at `7cae36d`; verified that neither template changed after that commit. | `8b88f03` |
| 1 | — | Acceptance Testing | Quality | Approved: only this Contract changed after the tested commit `4e5c250`. Tester recorded a zero-warning build, 4/4 build-script tests, and 95/95 full-suite tests with no skips. The tabletop walkthrough covers fresh declaration, legacy and partial blockers, and valid paraphrasing in both profiles; it does not establish live Setup behavior. The noted spacing is editorial and does not affect the oracle. | `037f472` |
| 1 | — | User Validation | User | Accepted directly in chat. All non-closure Goals are checked. | `b57b967` |
