# Change Contract: Setup Fixes from Live Install Test (K50)

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager@<br>
**Current blocker:** none<br>
**Created:** 2026-12-23<br>
**Assigned crew:** Crew1<br>
**Branch:** `feature/setup-install-test-fixes`<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-23 09:45 | Project Manager | User | Drafted K50 Change Contract on `feature/setup-install-test-fixes` (`f2ccdc1`) with the three findings from the live `flightcrew14` install test. Ready for `Intent & Release` check. |
| 2026-12-23 09:49 | Project Manager | Architect@Crew1 | User checked `Intent & Release` (`checked @ f958ffc`) and released K50 in `autonomous` mode. Proceed with `Architecture & Specification`; Developer follows with `Design Review`. |
| 2026-12-23 09:56 | Architect@Crew1 | Developer@Crew1 | Specification, Impact (53 unique Need IDs), ADR/DDR, and verification evidence committed at `dfcdb92`. Proceed with `Design Review` in `### Design Review`, then return to `Architect@Crew1` before `Implementation`. |
| 2026-12-23 10:04 | Developer@Crew1 | Architect@Crew1 | Recorded 2 `Design Review` suggestions at `2ef1dc9` (inline `Research@Lab` in existing Actor sentence reusing existing worktree checks; keep legacy alias `jarvis_createActor` once per `setup-admin.md`). Ready for Architect accept/reject decisions. |
| 2026-12-23 10:05 | Architect@Crew1 | Admin@Crew1 | Accepted both `Design Review` suggestions and updated DDR at `afca0eb`. Confirm `Infrastructure Impact` before `Implementation`. |
| 2026-12-23 10:04 | Admin@Crew1 | Quality@Crew1 | Review `Infrastructure Impact` (`done @ 8a1a279`) alongside `Architecture & Specification` (`done @ dfcdb92`). Flagged stale `Research` root-Actor wording in `profiles/{tool-dev,generic}/actors/index.md`. |
| 2026-12-23 10:07 | Quality@Crew1 | Developer@Crew1 | Checked `Architecture & Specification` (`checked @ dfcdb92`) and `Infrastructure Impact` (`checked @ 8a1a279`), reviewed at `778a999`. Proceed with `Implementation` (including flagged `profiles/{tool-dev,generic}/actors/index.md` roster wording or leave for `Example Sync`). |
| 2026-12-23 10:09 | Developer@Crew1 | Quality@Crew1 | Review `Implementation` at `b2d8832`: updated both `setup-admin.md` templates (`Research@Lab`, deferred-tool check + `jarvis_core_createActor` with single legacy alias, optional one-sentence `model-considerations` hint), both `profiles/{tool-dev,generic}/actors/index.md` roster lines, and `tests/test_contracts_and_actors.py:296`. 42/42 targeted tests pass and `git diff --check` is clean. |
| 2026-12-23 10:10 | Quality@Crew1 | Technical Writer@Crew1 | Checked `Implementation` (`checked @ b2d8832`, reviewed at `3193e4d`). Proceed with `User Documentation` and `Example Sync`. |
| 2026-12-23 10:10 | Technical Writer@Crew1 | Quality@Crew1 | Review `User Documentation` (`done @ 7eb0172`) and `Example Sync` (`done @ b2d8832`). |
| 2026-12-23 10:12 | Quality@Crew1 | Tester@Crew1 | Checked `User Documentation` (`checked @ 7eb0172`) and `Example Sync` (`checked @ b2d8832`), reviewed at `d1235a6`. Proceed with `Acceptance Testing`. |
| 2026-12-23 10:12 | Tester@Crew1 | Quality@Crew1 | Review `Acceptance Testing` at `7f2734d`; strict build (0 warnings), `test_docs_build.py` (4/4), full suite (88/88, 0 skips), and template/grep checks pass. |
| 2026-12-23 10:15 | Quality@Crew1 | Project Manager@ | Checked `Acceptance Testing` (`checked @ 7f2734d`) and User accepted `User Validation` (`checked @ b7c2ede`). Handing off for `Integration & Closure`. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | release after closure push |
| development | Project Manager | held for integration and push; release after closure push |

## Intent

**User story:** As a maintainer setting up a new Syspilot project, I want `Research` to get its own `Lab` worktree, Setup to check deferred Jarvis tools before blocking, and the Project Manager to mention optional `model-considerations` after Setup, so that a fresh installation works smoothly without avoidable blockers or misplaced Actors.<br>
**Scope:** Apply the three findings from the live `flightcrew14` install test across both shipped Flight Profiles (`profiles/tool-dev/` and `profiles/generic/`), their affected requirements/docs, and tests:
1. **`Research@Lab` worktree:** Create or retain `Research` in its own `Lab` Git worktree (`Research@Lab`) instead of as a root Actor (matching Syspilot's own working layout).
2. **Deferred-tool check & exact tool name:** Before blocking on a missing Jarvis tool during Setup, search deferred tools (e.g. via tool search); reference the exact tool name `jarvis_core_createActor` alongside the legacy alias note where needed.
3. **Optional `model-considerations` hint:** Add a one-sentence optional note for the Project Manager after Setup / ontology review mentioning `model-considerations` (best run after the first Change with own statistics, or when model drift / offering changes occur).<br>
**Observable outcome:** Both `setup-admin.md` templates place `Research` in the `Lab` worktree (`Research@Lab`), instruct checking deferred tools and naming `jarvis_core_createActor`, and provide the optional one-sentence `model-considerations` note after Setup; affected specs, guides, and tests agree; strict docs build and full test suite pass.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Goal, Value, Scope, Observable Outcome, mode, and feature branch are recorded; User releases the Contract. | User | checked @ f958ffc |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; available strict build and graph checks pass. | Quality | checked @ dfcdb92 |
| **Design Review** | Developer | One round before `Implementation`: `### Design Review` records up to 3 simpler alternatives (or `none`) with what each drops, and Architect records accept/reject decisions with reasons. Prototype deviation: checked by Architect rather than Quality. | Architect | checked @ afca0eb |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure and Setup tests. | Quality | checked @ 8a1a279 |
| **Implementation** | Developer | Code/templates realize the specification. | Quality | checked @ b2d8832 |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ 7eb0172 |
| **Example Sync** | Technical Writer | Applicable `profiles/tool-dev/` and `profiles/generic/` artifacts are synchronized within clone-and-own boundaries. | Quality | checked @ b2d8832 |
| **Acceptance Testing** | Tester | Domain checks, adversarial Markdown walkthroughs, and one full-suite gate prove the outcome. | Quality | checked @ 7f2734d |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ b7c2ede |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | done @ 49deb90 |

## Records

### Closure

User acceptance is recorded at `b7c2ede` and handed off at `87d71b2`.
Squash integration `49deb90` has the same diff as `f2ccdc1..87d71b2`
and was pushed to `origin/development` with User approval. Combined
strict docs build passed; `docs/getting-started.md` was synced to the
simplified install prompt from `b05ace4` so
`ContractStructureTests` passes cleanly alongside K51. Usage statistics
were recorded locally in `.syspilot/stats/setup-install-test-fixes-stat.md`
(start gate `142d88c`; 744.2 AIU, 130 calls, 37m 13s active time).

### Impact

Impact query: `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat` for seeds `SYSP_REQ_ACTOR_WORKTREES`, `SYSP_REQ_SETUP_TOOLS`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_SETUP_HANDOFF`, `SYSP_REQ_PROFILE_GENERIC_SETUP`, and `SYSP_REQ_CONTRACT_STATISTICS_SKILL`, unioned with the seeds (53 unique Need IDs).

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `SYSP_REQ_ACTOR_WORKTREES` | Changed | Updates root count to 2 (`Project Manager`, root `Admin`) and places `Research@Lab` in `<repo>.worktrees/Lab` without a Resource Mutex lock. | — |
| `SYSP_VC_ACTOR_WORKTREES_1` | Changed | Aligns verification oracle with 2 root Actors, `Research@Lab`, and 6 `Role@Crew1` Actors. | — |
| `SYSP_VC_ACTOR_WORKTREES_2` | Unchanged | Single-main-window rule and stale-buffer caution remain unchanged. | — |
| `SYSP_REQ_SETUP_TOOLS` | Changed | Checks deferred tools before blocking and uses exact tool name `jarvis_core_createActor` (legacy alias `jarvis_createActor`). | — |
| `SYSP_VC_SETUP_TOOLS_1` | Unchanged | Reusing suitable host tools unchanged remains valid. | — |
| `SYSP_VC_SETUP_TOOLS_2` | Unchanged | Authorized provisioning and fresh verification remain valid. | — |
| `SYSP_VC_SETUP_TOOLS_3` | Unchanged | Still requires surfacing remaining missing session tools as concrete blockers. | — |
| `SYSP_REQ_SETUP_ACTORS` | Changed | Places `Research@Lab` in `<repo>.worktrees/Lab` (no `Lab` mutex/env), checks deferred tools with `jarvis_core_createActor`, restricts manual `ACTORS +` fallback to the 2 root Actors, and verifies both `Lab` and `Crew1` worktrees. | — |
| `SYSP_VC_SETUP_ACTORS_1` | Unchanged | Preservation of existing Actors remains valid. | — |
| `SYSP_VC_SETUP_ACTORS_2` | Unchanged | Seed resolution rules remain valid (`Research.md` carries no skill links). | — |
| `SYSP_VC_SETUP_ACTORS_3` | Unchanged | Before-scan vs discovery distinction remains valid. | — |
| `SYSP_VC_SETUP_ACTORS_4` | Changed | Manual `ACTORS +` fallback applies only to root `Admin` and `Project Manager`; missing `jarvis_core_createActor` after deferred-tool check blocks for `Research@Lab` and `Crew1`. | — |
| `SYSP_VC_SETUP_ACTORS_5` | Unchanged | Continuation and consented onboarding message restrictions remain valid. | — |
| `SYSP_VC_SETUP_ACTORS_6` | Unchanged | Enclosing Git worktree `git check-ignore` probing remains valid. | — |
| `SYSP_VC_SETUP_ACTORS_7` | Changed | Lists 2 root Actors, `Research@Lab`, and 6 `Crew1` Actors. | — |
| `SYSP_VC_SETUP_ACTORS_8` | Unchanged | Auto-open session setting control remains valid. | — |
| `SYSP_VC_SETUP_ACTORS_9` | Unchanged | No `model:` writes during Setup; optional hint does not change agent files. | — |
| `SYSP_VC_SETUP_ACTORS_10` | Unchanged | Rendered single-line seed contract remains valid (`Research.md` has no skill links). | — |
| `SYSP_VC_SETUP_ACTORS_11` | Unchanged | Read-only pre-existing Actor inspection remains valid. | — |
| `SYSP_VC_SETUP_ACTORS_12` | Changed | Covers creating `Research@Lab` via `jarvis_core_createActor` alongside `Crew1` without a `Lab` mutex or docs env. | — |
| `SYSP_REQ_SETUP_HANDOFF` | Changed | Adds one optional sentence mentioning `model-considerations.md` (when installed) after Setup / ontology review. | — |
| `SYSP_VC_SETUP_HANDOFF_1` | Unchanged | Integration-before-handoff order remains valid. | — |
| `SYSP_VC_SETUP_HANDOFF_2` | Unchanged | Ontology fit / Change authority remains valid. | — |
| `SYSP_VC_SETUP_HANDOFF_3` | Changed | Includes the optional one-sentence `model-considerations` note when installed. | — |
| `SYSP_REQ_PROFILE_GENERIC_SETUP` | Changed | Mirrors 2 root Actors, `Research@Lab`, deferred-tool check with `jarvis_core_createActor`, and optional `model-considerations` note without ontology-fit prompt. | — |
| `SYSP_VC_PROFILE_GENERIC_SETUP_1` | Unchanged | Ontology-free Setup structure remains valid. | — |
| `SYSP_VC_PROFILE_GENERIC_SETUP_2` | Changed | Aligns Actor count, `Research@Lab`, deferred-tool check, and `jarvis_core_createActor`. | — |
| `SYSP_VC_PROFILE_GENERIC_SETUP_3` | Changed | Includes the optional one-sentence `model-considerations` note when installed. | — |
| `SYSP_REQ_CONTRACT_STATISTICS_SKILL` | Changed | Drops `Research` from the parenthetical example of main-checkout root Actors (`Project Manager and root Admin`); crew-filter logic unchanged. | — |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_1` | Unchanged | Start-gate detection remains valid. | — |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_2` | Unchanged | Same-contract window logic remains valid. | — |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_3` | Unchanged | Invalid-input failure behavior remains valid. | — |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_4` | Unchanged | Output path containment remains valid. | — |
| `SYSP_VC_CONTRACT_STATISTICS_SKILL_5` | Unchanged | Crew-filtered `cwd` matching still covers active linked worktrees including `Lab`. | — |
| `SYSP_REQ_ACTOR_MODEL` | Unchanged | Parent eight-role Actor model remains valid. | — |
| `SYSP_REQ_SETUP` | Unchanged | High-level Setup boundary delegates worktree/tool/handoff details to specialized Needs. | — |
| `SYSP_US_ACTOR_MODEL` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_CONTRACT_STATISTICS` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_PROFILE_GENERIC` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_PROFILE_TOOL_DEV` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_DOC_BRANCHING` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_CHANGE_CONTRACT` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_CONTRACT_STATISTICS` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_CUSTOMIZATION` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_GETTING_STARTED` | Guide update; Need unchanged | Technical Writer aligns root/`Research@Lab` placement, deferred tools / `jarvis_core_createActor`, and optional `model-considerations` hint; `includes` unchanged. | — |
| `SYSP_DOC_METHODOLOGY` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_OPERATIONS` | Guide update; Need unchanged | Technical Writer aligns root/`Research@Lab` placement, deferred tools / `jarvis_core_createActor`, and optional `model-considerations` hint; `includes` unchanged. | — |
| `SYSP_DOC_PORTAL` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_PRODUCT_MODEL` | Guide update; Need unchanged | Technical Writer updates root vs `Lab` vs `Crew1` description; `includes` unchanged. | — |
| `SYSP_DOC_PROFILE_GENERIC` | Guide review; Need unchanged | Technical Writer confirms Generic profile description stays accurate; `includes` unchanged. | — |
| `SYSP_DOC_PROFILE_TOOL_DEV` | Guide review; Need unchanged | Technical Writer confirms Tool Development profile description stays accurate; `includes` unchanged. | — |
| `SYSP_DOC_README` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |
| `SYSP_DOC_UPGRADE` | Guide review; Need unchanged | Technical Writer reviews coherence; `includes` unchanged. | — |

Directly identified artifacts outside the graph:

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `profiles/tool-dev/setup-admin.md` | Changed (Implementation / Example Sync) | Realizes 2 root Actors + `Research@Lab`, deferred-tool check + `jarvis_core_createActor` (legacy alias note), root-only manual fallback, `Lab` + `Crew1` worktree check, and optional one-sentence `model-considerations` note in `Handoff`. | `b2d8832` |
| `profiles/generic/setup-admin.md` | Changed (Implementation / Example Sync) | Mirrors the same three fixes in the ontology-free Generic Setup template. | `b2d8832` |
| `tests/test_contracts_and_actors.py` | Changed (Implementation / Acceptance Testing) | Update line 296 selector from ``"`jarvis_createActor`"`` to match `jarvis_core_createActor` (keeping legacy-alias/invariants coverage in the durable module; no standalone test file). | `b2d8832` |
| `docs/getting-started.md`, `docs/operations.md`, `docs/product-model.md`, `docs/contract-statistics.md`, `docs/upgrade.md` | Changed (User Documentation) | Technical Writer updates root vs `Research@Lab` vs `Crew1` placement, deferred-tool check / `jarvis_core_createActor` (legacy alias noted once), root-only `ACTORS +` fallback, and optional one-sentence `model-considerations.md` note. | `7eb0172` |
| `profiles/bootstrap.md` | Unchanged | Does not mention `Research`, `Lab`, or `jarvis_createActor`; unaffected by the three fixes. | — |
| `profiles/tool-dev/seeds/Research.md`, `profiles/generic/seeds/Research.md` | Unchanged | Contain no skill links, so moving `Research` into `<repo>.worktrees/Lab` requires no `../skills` vs `../../skills` adjustment. | — |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Place `Research@Lab` in `<repo>.worktrees/Lab` without a `Lab` Resource Mutex lock or dedicated documentation environment. | Matches Syspilot's own working layout while keeping setup minimal: `Research` runs isolated pre-Change probes and holds no Contract lock. Confirmed by User on 2026-12-23. | — |
| Keep `model-considerations` strictly as one optional sentence in the Project Manager handoff when installed. | Preserves `SYSP_VC_SETUP_ACTORS_9`: no `model:` edits and no separate `model-considerations` prompt/gate during Setup. | — |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| Reference `jarvis_core_createActor` as the exact tool name with `(legacy alias: jarvis_createActor)` stated once per `setup-admin.md`, and check deferred tools (e.g. via tool search) before blocking on any missing Jarvis tool. | Updated per accepted `Design Review` suggestion: matches the registered Jarvis tool name while avoiding repeated alias qualifiers (Coding Guideline #3). | — |
| Apply manual `ACTORS +` fallback only to the 2 root Actors (`Admin`, `Project Manager`); block on missing `jarvis_core_createActor` for `Research@Lab` and `Crew1` worktree Actors. | `jarvis.newActor` has no worktree parameter and rejects `@` in names, so `Research@Lab` shares the same worktree-creation constraint as `Crew1`. | — |
| Keep `tests/test_contracts_and_actors.py` updated in place (line 296 selector matching ``"`jarvis_core_createActor`"`` only) without adding a standalone `tests/test_*.py` file. | Updated per accepted `Design Review` suggestion: avoids parallel-crew collisions and keeps structural Setup assertions clean in the existing durable domain module. | — |

### Design Review

| Suggestion | Drops | Architect decision | Reason | Commit |
|---|---|---|---|---|
| State `Research@Lab` inside the existing Actor-creation sentence in both `setup-admin.md` files (e.g. `root Admin and Project Manager, Research@Lab in <repo>.worktrees/Lab (no mutex/env), plus ... in Crew1`) and reuse the existing enclosing-worktree and `git worktree list` checks without adding a separate `Lab`-only verification paragraph. | Drops duplicated per-worktree verification prose in both `setup-admin.md` files. | accept | Keeps both `setup-admin.md` templates compact while satisfying `SYSP_REQ_SETUP_ACTORS` (verify both `Lab` and `Crew1` in the existing worktree check sentence without adding a separate paragraph). | 2ef1dc9 |
| Keep the legacy alias `(legacy alias: jarvis_createActor)` only once in each `setup-admin.md` (at the first `jarvis_core_createActor` reference), and update `tests/test_contracts_and_actors.py:296` to match ``"`jarvis_core_createActor`"`` only. | Drops repeated alias qualifiers across the fallback clause and test selector (Coding Guideline #3). | accept | Follows Coding Guidelines Rule 3 (avoid repeating alias qualifiers) and keeps the structural test selector minimal; DDR updated above. | 2ef1dc9 |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| `profiles/tool-dev/setup-admin.md`, `profiles/generic/setup-admin.md` | Confirmed lines 77–78/89/94 (`tool-dev`) and 70–71/82/87 (`generic`) still place `Research` as a root Actor and name `jarvis_createActor` in the main creation sentence (`#jarvis_core_createActor` in the Crew1 blocker sentence). | Implementation updates both templates per accepted DDR (2 root Actors + `Research@Lab`, deferred-tool check + `jarvis_core_createActor`, legacy alias stated once, root-only manual fallback, optional one-sentence `model-considerations` note). | `76a3a44` |
| `profiles/tool-dev/actors/index.md`, `profiles/generic/actors/index.md` | Additional surfaces found outside `### Impact`: `tool-dev/actors/index.md:17-18` and `generic/actors/index.md:10-11` still state `root Project Manager, Research, and Admin, plus ... @Crew1`. | Flagged for `Example Sync` / `Implementation` to update the roster sentence to reflect `Research@Lab` alongside `setup-admin.md`. | `76a3a44` |
| `tests/test_contracts_and_actors.py` | Confirmed line 296 searches `actor_rules.split(". ")` for ``"`jarvis_createActor`"`` and checks `("without", "`initialMessage`", "opening chats")`. | Must be updated to ``"`jarvis_core_createActor`"`` when `setup-admin.md` changes, per accepted Design Review DDR. No standalone test file needed. | `76a3a44` |
| `profiles/*/seeds/Research.md`, `profiles/bootstrap.md` | No change required. Both `Research.md` seeds contain only `# Research` and `{role card path}` (no skill links); `bootstrap.md` does not mention `Research`, `Lab`, or `jarvis_createActor`. | Moving `Research` to `<repo>.worktrees/Lab` needs no seed path adjustment or Bootstrap change. | `76a3a44` |
| `contract_stats.py`, `profile.toml`, workflows, scripts | No change required. `contract_stats.py:217-232` `in_repository` matches all active worktrees from `git worktree list --porcelain` plus `<repo>.worktrees/`, and `in_crew_scope` intentionally scopes to main checkout + the named crew. | Adding `Research@Lab` requires no parser, manifest, CI, or script change. | `76a3a44` |---|

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat` across 6 seeds | 53 unique Need IDs returned and individually dispositioned. | — |
| Architect | `python docs/docs-build.py clean`; `python -m unittest tests.test_ontology_and_needs_graph tests.test_contracts_and_actors tests.test_flight_profiles -v`; `git --no-pager diff --check` | Strict docs build and schema validation passed with 0 warnings; 52 tests passed in 22.038 s; no whitespace errors. | — |
| Admin | Grep `profiles/` and `tests/` for `jarvis_createActor`, `jarvis_core_createActor`, and `Research`; inspect `tests/test_contracts_and_actors.py:270-320`, both `seeds/Research.md`, and `.github/skills/syspilot.contract-statistics/scripts/contract_stats.py:200-245`; `git diff --name-status f958ffc..HEAD`. | Confirmed `setup-admin.md` lines and `test_contracts_and_actors.py:296` selector; confirmed `Research.md` seeds have no skill links and `contract_stats.py` needs no change; flagged stale `Research` root-Actor wording in `profiles/tool-dev/actors/index.md:17-18` and `profiles/generic/actors/index.md:10-11`. | `76a3a44` |
| Quality | Reproduced 6-seed Impact union vs `### Impact` (53/53); MECE (`SYSP_REQ_SETUP_ACTORS` `same-document`) and Trace (`SYSP_REQ_SETUP_ACTORS` `both`, depth 1); `python -m unittest tests.test_ontology_and_needs_graph tests.test_contracts_and_actors tests.test_flight_profiles -v`; `git diff --check`; `git diff f958ffc..HEAD --stat` at `778a999`. | 53/53 Impact candidates match (0 missing, 0 extra); 0 MECE/Trace structural findings; 52/52 tests pass; `git diff --check` clean; `Design Review` (`checked @ afca0eb`) and `### Infrastructure & Tooling` (incl. flagged `profiles/{tool-dev,generic}/actors/index.md`) confirmed. | `778a999` |
| Developer | `python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; `git diff --check`. | 42/42 targeted tests passed in 6.070 s; `git diff --check` clean. Updated both `setup-admin.md` templates per accepted DDR/Design Review (2 root Actors + `Research@Lab` in `<repo>.worktrees/Lab` with no `Lab` mutex/env; deferred-tool check before blocking; `jarvis_core_createActor` with `(legacy alias: jarvis_createActor)` once per file; root-only `ACTORS +` fallback; optional one-sentence `model-considerations.md` note in `Handoff`), updated both `profiles/{tool-dev,generic}/actors/index.md` roster lines, and updated `tests/test_contracts_and_actors.py:296` selector to ``"`jarvis_core_createActor`"``. Full-suite acceptance remains with Tester. | `b2d8832` |
| Quality | Inspect `git show b2d8832`; run `python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v` and `git diff --check` at `3193e4d`. | Both `setup-admin.md` templates, both `profiles/{tool-dev,generic}/actors/index.md` roster lines, and `tests/test_contracts_and_actors.py:296` realize the accepted DDR/Design Review; 42/42 targeted tests pass; `git diff --check` clean; coding guidelines 1–3 satisfied. | `3193e4d` |
| Technical Writer | `uv run python docs/docs-build.py clean`; `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; inspect 5 `doc` Needs and rendered HTML articles (`getting-started`, `operations`, `product-model`, `contract-statistics`, `upgrade`); `git diff --check`. | Strict build passed (91 sources, 0 warnings, 0 schema warnings, `doc_lacks_includes: passed`); 42/42 domain tests passed; all 5 `doc` Needs resolve `realized_by` and `includes`; 5 rendered guide articles contain no Needs markup; `diff --check` clean. Both profile `setup-admin.md` templates and `actors/index.md` roster lines are already synced in `b2d8832`. | `7eb0172` |
| Quality | `git show 7eb0172`; `python docs/docs-build.py clean`; `git diff --check`; check 5 rendered HTML guides (`contract-statistics`, `getting-started`, `operations`, `product-model`, `upgrade`) for Needs markup at `d1235a6`. | All 5 guides accurately reflect `Research@Lab`, deferred-tool check + `jarvis_core_createActor`, root-only manual fallback, and optional one-sentence `model-considerations` hint; strict build passed (91 sources, 0 warnings, 0 schema warnings, `doc_lacks_includes: passed`); `git diff --check` clean; 0 Needs markup hits in rendered HTML; `Example Sync` (`b2d8832`) confirmed. | `d1235a6` |
| Tester | At `849b874`, `git diff --stat` and `--check f958ffc..HEAD`; inspect `profiles/` and `tests/` diffs; grep `profiles/` and updated guides for `jarvis_createActor` / stale `Research` root wording; `python docs/docs-build.py clean`; `python docs/test_docs_build.py -v`; one `python -m unittest discover -s tests -v`. | Both `setup-admin.md` templates and `actors/index.md` rosters realize `Research@Lab` (no `Lab` mutex/env), deferred-tool check + `jarvis_core_createActor` (single legacy alias per file), root-only `ACTORS +` fallback, and optional one-sentence `model-considerations.md` note; no stale `Research` root-Actor wording found (`docs/operations.md` retains one Bootstrap `jarvis_createActor` reference outside K50 scope). Strict build passed (91 sources, 0 schema warnings, `doc_lacks_includes: passed`); `test_docs_build.py` passed 4/4 in 0.007s; full suite passed 88/88 in 39.461s (0 skips, 0 failures); `diff --check` clean. Walkthrough is static/template-based, not a live second Setup run. | `849b874` |
| Quality | Review Tester's full-suite (`88/88` pass, 0 skips), `test_docs_build.py` (`4/4`), strict build (91 sources, 0 schema warnings), grep/template checks, and `git diff --check f958ffc..HEAD` at `bccdbac`. | Recorded evidence is complete, consistent with Quality's prior checks, and explicitly bounds static/template walkthrough limits; `Acceptance Testing` approved. | `bccdbac` |
| User | User Validation of K50 Setup fixes (`Research@Lab`, deferred-tool check / `jarvis_core_createActor`, optional `model-considerations` hint) from Crew1 worktree (`docs/_build/html/`). | Accepted (`checked @ b7c2ede`). | `b7c2ede` |

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | Approval | Architecture & Specification | Quality | Approved (`checked @ dfcdb92`). 53/53 Impact candidates and directly identified surfaces dispositioned; ADR/DDR specify `Research@Lab`, deferred-tool check + `jarvis_core_createActor` (legacy alias once), and optional one-sentence `model-considerations` hint; `Design Review` (`checked @ afca0eb`) accepted; MECE (`SYSP_REQ_SETUP_ACTORS` = 11 peers) and Trace (`SYSP_REQ_SETUP_ACTORS` = 17 edges) show 0 structural findings; 52/52 tests pass. Limits: `semantic-content-review-required` resolved for architecture; `structured-coverage-data-unavailable` remains until implementation and acceptance. | `778a999` |
| 1 | Approval | Infrastructure Impact | Quality | Approved (`checked @ 8a1a279`). `### Infrastructure & Tooling` confirms `setup-admin.md` lines, `test_contracts_and_actors.py:296` selector, unchanged `Research.md` seeds / `bootstrap.md` / `contract_stats.py`, and flags stale `Research` root-Actor wording in `profiles/{tool-dev,generic}/actors/index.md`. | `778a999` |
| 2 | Approval | Implementation | Quality | Approved (`checked @ b2d8832`). Both `setup-admin.md` templates, both `profiles/{tool-dev,generic}/actors/index.md` roster lines, and `tests/test_contracts_and_actors.py:296` realize the accepted DDR/Design Review cleanly; 42/42 tests pass; coding guidelines 1–3 satisfied. | `3193e4d` |
| 3 | Approval | User Documentation | Quality | Approved (`checked @ 7eb0172`). All 5 updated guides (`contract-statistics`, `getting-started`, `operations`, `product-model`, `upgrade`) match the specification; strict build passes (91 sources, 0 warnings, 0 schema warnings, `doc_lacks_includes: passed`) with 0 Needs markup in rendered HTML. | `d1235a6` |
| 3 | Approval | Example Sync | Quality | Approved (`checked @ b2d8832`). Both `profiles/{tool-dev,generic}/setup-admin.md` templates and `profiles/{tool-dev,generic}/actors/index.md` roster lines agree with the specification within clone-and-own boundaries. | `d1235a6` |
| 4 | Approval | Acceptance Testing | Quality | Approved (`checked @ 7f2734d`). Full suite (`88/88` in 39.461s, 0 skips), `test_docs_build.py` (`4/4`), strict build (`0` schema warnings, `doc_lacks_includes: passed`), template/grep checks, and `git diff --check` pass. | `bccdbac` |
