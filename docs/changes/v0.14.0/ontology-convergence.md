# Change Contract: Ontology Convergence (Mandatory Area, doc_lacks_includes, Optional relates_to)

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-22<br>
**Assigned crew:** Crew2<br>
**Branch:** `feature/ontology-convergence`<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-22 09:29 | Project Manager | User | Drafted K46 Change Contract on `feature/ontology-convergence` (`a4d75e6`) for F-11.1 (`area` mandatory) and F-11.2 (`doc_lacks_includes`, optional `relates_to`). F-11.3 (`test` Needs / `:realized_by:`) deferred to `v0.15.0`. Ready for `Intent & Release` check. |
| 2026-12-22 10:29 | Project Manager | Architect@Crew2 | User checked `Intent & Release` (`checked @ 59c3ecc`) and released K46 in `autonomous` mode. Proceed with `Architecture & Specification` (F-11.1 + F-11.2; leave `update.md` and `syspilot.needs-check` to concurrent K45 in `Crew1`). |
| 2026-12-22 10:33 | Architect@Crew2 | Admin@Crew2 | Converged both `ontology.toml` files and updated `SYSP_REQ_ONTOLOGY_LINK_OBLIGATIONS`, `SYSP_VC_ONTOLOGY_LINK_OBLIGATIONS_1`, `SYSP_VC_ONTOLOGY_LOCATION_3`, `SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY`, `SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_1/3`, `root.rst`, and `SYSP_DOC_CODING_GUIDELINES` (`ddf9345`). Strict clean build passed with 0 warnings (including `doc_lacks_includes`). Proceed with `Infrastructure Impact`. |
| 2026-12-22 10:32 | Admin@Crew2 | Developer@Crew2 | Recorded `Infrastructure Impact` (`33a1f4f`): no workflow or `DOMAIN_TESTS` changes needed; Python is `3.13.14`. Update `tests/test_ontology_and_needs_graph.py` (`extra_links`, Mermaid edge check coordinated with Technical Writer's `ontology.md` update, `AREA_CORE` flat fixture, negative `story -> root` and `doc_lacks_includes`, positive `relates_to`). Flagged disjoint-hunk overlap with concurrent K45 (`Crew1`) in `docs/syspilot/profiles/tool-dev/index.rst` for integration. Proceed with `Implementation`. |
| 2026-12-22 10:35 | Developer@Crew2 | Technical Writer@Crew2 | Updated `tests/test_ontology_and_needs_graph.py` (`0c09d05`): added `relates_to` to `extra_links`, moved `SAMPLE` flat fixture to `AREA_CORE`, added positive `relates_to` (`story -> story`) export check, negative direct `story -> root` (`tracked_by_story_parent`), and negative `doc` missing `:includes:` (`doc_lacks_includes`). All 10 tests pass (`25.340s`). Note: `test_profile_page_describes_schema_without_needs_directives` still expects the pre-update Mermaid edges; hand back to `Developer@Crew2` after updating `profiles/tool-dev/ontology/ontology.md` so the expected edge set is updated cleanly. Proceed with `User Documentation` and `Example Sync`. |
| 2026-12-22 10:36 | Technical Writer@Crew2 | Developer@Crew2 | Updated both `ontology.md` references, `profiles/tool-dev/profile.md`, `docs/customization.md`, and `docs/operations.md` (`b8c3db9`); verified `profiles/generic/` unchanged. Clean strict build (0 warnings, `doc_lacks_includes: passed`), 42 domain tests, and Architect factual review passed. Handing back to update the expected Mermaid edge set in `test_profile_page_describes_schema_without_needs_directives`. |
| 2026-12-22 10:37 | Developer@Crew2 | Tester@Crew2 | Updated expected Mermaid edges in `test_profile_page_describes_schema_without_needs_directives` (`284d47e`: removed `("story", "tracked_by", "root")`, added `("story", "relates_to", "story")`). `OntologySchemaTests` passed (`3 tests in 0.003s`). Proceed with `Acceptance Testing` and the full-suite gate. |
| 2026-12-22 10:38 | Tester@Crew2 | Quality@Crew2 | Completed `Acceptance Testing` (`284d47e`): confirmed out-of-scope files untouched, strict clean docs build passed (91 sources, 0 warnings, `doc_lacks_includes: passed`), reviewed negative/positive coverage in `tests/test_ontology_and_needs_graph.py`, and passed full suite (`Ran 88 tests in 45.761s`, `OK`, 0 skips). Ready for Quality review. |
| 2026-12-22 10:40 | Quality@Crew2 | Admin@Crew2 | Round 1 withheld final approval. Reconcile the K45 overlap record and oracle, then route the two automated evidence gaps to Developer and Tester. Independent probes confirmed the shipped warning works in both ontologies. |
| 2026-12-22 10:40 | Admin@Crew2 | Developer@Crew2 | Reconciled K45 overlap record (`docs/operations.md` and `docs/syspilot/profiles/tool-dev/index.rst`, disjoint hunks) and updated `Infrastructure Impact` oracle with `Project Manager@` approval (`2dca5f2`). Proceed with Quality Round 1 `Implementation` finding (two-area starter fixture and `doc_lacks_includes` assertion for both ontologies in `tests/test_ontology_and_needs_graph.py`), then hand to `Tester@Crew2` to rerun the final gate. |
| 2026-12-22 10:42 | Developer@Crew2 | Tester@Crew2 | Resolved Round 1 `Implementation` finding (`d7cbce3`): `test_product_area_membership_in_both_ontologies` now builds a two-area fixture (`AREA_CORE` tracking `SAMPLE_US_REL`, `SAMPLE_AREA` tracking `SAMPLE_US`) and asserts `doc_lacks_includes` rejects `SMP_DOC_NO_INCLUDES` in both `OWN` and `PROFILE`. Targeted suite passed (`10 tests in 34.038s`). Proceed with `Acceptance Testing` and the final full-suite gate. |
| 2026-12-22 10:43 | Tester@Crew2 | Quality@Crew2 | Completed Round 1 `Acceptance Testing` (`d7cbce3`): verified two-area build fixture (`AREA_CORE` + `SAMPLE_AREA`) and `doc_lacks_includes` rejection (`SMP_DOC_NO_INCLUDES`) in both `OWN` and `PROFILE` ontologies, and ran final full-suite gate (`Ran 88 tests in 61.149s`, `OK`, 0 skips). Ready for Round 2 Quality review. |
| 2026-12-22 10:45 | Quality@Crew2 | User | Checked the remaining technical Goals; all Round 1 findings are resolved. Presenting the converged ontologies and final gate from Crew2 for direct User Validation. |
| 2026-12-22 11:26 | User | Project Manager | Accepted the outcome presented at `b88f783` directly in the Quality chat and requested that validation be recorded. Integration & Closure is open; verify both shared K45 files at integration. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew2 | Project Manager | release after closure push |
| development | Project Manager | held for integration and push; release after closure push |

## Intent

**User story:** As a Syspilot or `tool-dev` project maintainer, I want one uniform ontology hierarchy (`root <- area <- story`), a warning when a `doc` Need lacks `:includes:`, and an optional `relates_to` link between Stories, so that projects like Jarvis can converge directly onto the shared standard ontology without special-case shapes.<br>
**Scope:** Apply Jarvis field-feedback convergence items F-11.1 and F-11.2 to both Syspilot's active ontology (`docs/Syspilot Ontology/ontology.toml`, `ontology.md`) and the shipped `tool-dev` starter ontology (`profiles/tool-dev/ontology/ontology.toml`, `ontology.md`):

- **F-11.1 (mandatory `area`):** Require every `story` to be tracked by an `area`, and every `area` by `root` (`root <- area <- story`). Document a single `AREA_CORE` node as the simple convention for small/flat projects. Update `tracked_by_story_parent` schema so direct `story -> root` fails strict build validation.
- **F-11.2 (`doc_lacks_includes` and `relates_to`):** Add `doc_lacks_includes = "type == 'doc' and not includes"` to `[needs.warnings]`, and add optional `relates_to` to `[[needs.extra_links]]` (no warning obligation) for `story -> story` cross-references.

Update affected specification requirements, documentation, and ontology tests (including adapting flat-project fixtures to use `AREA_CORE`). Leave `update.md`, `syspilot.needs-check`, and `profiles/generic/` untouched (concurrent K45 in `Crew1` owns `update.md` and `syspilot.needs-check`). Keep `VC_` and `test` Needs unchanged (deferred to `v0.15.0` test strategy, K47).<br>
**Observable outcome:** Both ontologies require `area` between `root` and `story`, enforce `doc_lacks_includes`, and declare optional `relates_to`; all existing Syspilot Needs pass the updated strict build with zero warnings; tests confirm direct `story -> root` and `doc` without `:includes:` fail while `AREA_CORE` and optional `relates_to` pass; full test suite passes.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Goal, Value, Scope, Observable Outcome, mode, and feature branch are recorded; User releases the Contract. | User | checked @ 59c3ecc |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Both ontologies, schema rules, warning rules, optional `relates_to`, and affected spec requirements match the settled intent; strict build and graph checks pass. | Quality | checked @ ca68353 |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected ontology tests, build checks, shared files with disjoint hunks against concurrent K45 (`Crew1`) (`docs/operations.md`, `docs/syspilot/profiles/tool-dev/index.rst`), confirmation that excluded paths (`update.md`, `syspilot.needs-check`, `profiles/generic/`) are untouched, and merge verification at integration. | Quality | checked @ 5d56100 |
| **Implementation** | Developer | Affected fixtures and tests in existing domain modules (`tests/test_ontology_and_needs_graph.py`, `tests/test_flight_profiles.py`) realize the updated schema and warning rules without creating standalone test files. | Quality | checked @ d7cbce3 |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ ca68353 |
| **Example Sync** | Technical Writer | `profiles/tool-dev/ontology/` and `profiles/tool-dev/profile.md` agree with the specification; `profiles/generic/` remains unchanged. | Quality | checked @ ca68353 |
| **Acceptance Testing** | Tester | Domain checks, negative schema/warning walkthroughs (direct `story -> root`, `doc` missing `:includes:`), and one full-suite gate prove the outcome. | Quality | checked @ d7cbce3 |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ b88f783 |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | done @ ef261d2 |

## Records

### Closure

User acceptance is recorded at `b88f783` and handed off at `9241fe5`.
Squash integration `ef261d2` has the same diff as `a4d75e6..9241fe5`
and was pushed to `origin/development` with User approval. Shared files
with concurrent K45 (`docs/operations.md` and
`docs/syspilot/profiles/tool-dev/index.rst`) auto-merged cleanly on
disjoint hunks; combined strict documentation build and full test suite
passed (88/88, 0 skips). Usage statistics were recorded locally in
`.syspilot/stats/ontology-convergence-stat.md` (start gate `93b6754`;
502.7 AIU, 136 calls, 37m 35s active time).

### Impact

Impact query: `uv run python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat --no-build` for `<ID>` in `{SYSP_US_ONTOLOGY_MANAGEMENT, SYSP_REQ_ONTOLOGY_LINK_OBLIGATIONS, SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY}`.

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `AREA_TOOL_DEV` | unchanged | Parent area tracking `SYSP_US_ONTOLOGY_MANAGEMENT`; already tracked by `ROOT_SYSPILOT`. | `ddf9345` |
| `SYSP_US_ONTOLOGY_MANAGEMENT` | unchanged | Existing story already covers maintaining and validating the ontology schema. | `ddf9345` |
| `SYSP_AC_ONTOLOGY_MANAGEMENT_1` | unchanged | Existing AC remains satisfied under the converged ontology. | `ddf9345` |
| `SYSP_REQ_ONTOLOGY_SCHEMA` | unchanged | Ontology skill reads the active `needs_from_toml` dynamically; no hardcoded link/type list change needed. | `ddf9345` |
| `SYSP_REQ_ONTOLOGY_EDITING` | unchanged | Contract-owned editing rules unchanged. | `ddf9345` |
| `SYSP_REQ_ONTOLOGY_LOCATION` | unchanged | Ontology location rules unchanged. | `ddf9345` |
| `SYSP_REQ_ONTOLOGY_LINK_OBLIGATIONS` | updated | Requires `story -> area` (single `AREA_CORE` for small/flat projects), adds `doc_lacks_includes`, and marks `relates_to` (`story -> story`) optional. | `ddf9345` |
| `SYSP_VC_ONTOLOGY_LINK_OBLIGATIONS_1` | updated | Verifies rejection of direct `story -> root` and `doc` without `:includes:`, plus passing single-`AREA_CORE` and optional `relates_to` fixtures. | `ddf9345` |
| `SYSP_VC_ONTOLOGY_LINK_OBLIGATIONS_2` | unchanged | Existing build-passes-with-zero-warnings VC holds (verified by clean build). | `ddf9345` |
| `SYSP_US_PROFILE_TOOL_DEV` | unchanged | Story unchanged; `tool-dev` ontology converges under it. | `ddf9345` |
| `SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY` | updated | Extra-link count updated from 7 to 8 to include optional `relates_to`. | `ddf9345` |
| `SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_1` | updated | Updated from 7 to 8 directed extra links (including optional `relates_to`). | `ddf9345` |
| `SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_2` | unchanged | `ontology.md` remains hand-written MyST with Mermaid and zero Needs markup; sync content in `Example Sync`. | `ddf9345` |
| `SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_3` | updated | Flat fixture wording aligned to single-`AREA_CORE` convention and multi-area projects. | `ddf9345` |
| `SYSP_DOC_SYSPILOT_ONTOLOGY` | updated | Updated `docs/Syspilot Ontology/ontology.md` catalogue, Mermaid diagram, link table, and required-links table for mandatory `area` (`AREA_CORE`), `doc_lacks_includes`, and optional `relates_to`. | `b8c3db9` |
| `SYSP_DOC_PROFILE_TOOL_DEV` | updated | Updated `profiles/tool-dev/profile.md` from "optional Product Areas" to "Product Areas"; `profiles/generic/` unchanged. | `b8c3db9` |
| `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_UPGRADE` | updated (2) / unchanged (2) | Updated `docs/customization.md` and `docs/operations.md` for mandatory `area` (`AREA_CORE`), `doc` outgoing `includes`, and optional `relates_to` / `specializes`; checked `getting-started.md` and `upgrade.md` (no conflicting statements). | `b8c3db9` |
| *Outside script reach:* `docs/Syspilot Ontology/ontology.toml` | updated | Tightened `tracked_by_story_parent` to `const = "area"`, added `doc_lacks_includes` warning, added optional `relates_to` extra link. | `ddf9345` |
| *Outside script reach:* `profiles/tool-dev/ontology/ontology.toml` | updated | Tightened `tracked_by_story_parent` to `const = "area"`, added `doc_lacks_includes` warning, added optional `relates_to` extra link. | `ddf9345` |
| *Outside script reach:* `docs/syspilot/root.rst` | updated | Replaced "link its Stories directly to its Root" with single `AREA_CORE` convention. | `ddf9345` |
| *Outside script reach:* `docs/syspilot/documentation/index.rst` (`SYSP_DOC_CODING_GUIDELINES`) | updated | Added `:includes: SYSP_REQ_CODING_GUIDELINES` (previously the sole `doc` Need lacking `:includes:`). | `ddf9345` |
| *Outside script reach:* `docs/syspilot/requirements/req_ontology_management.rst` (`SYSP_VC_ONTOLOGY_LOCATION_3`) | updated | Aligned fixture wording with uniform `root <- area <- story` (single `AREA_CORE` for small/flat projects). | `ddf9345` |
| *Outside script reach:* `docs/Syspilot Ontology/ontology.md`, `profiles/tool-dev/ontology/ontology.md`, `profiles/tool-dev/profile.md` | updated | Hand-maintained Markdown ontology references and profile card updated for mandatory `area` (`AREA_CORE`), `doc_lacks_includes`, and optional `relates_to` (`User Documentation` / `Example Sync`). | `b8c3db9` |
| *Outside script reach:* `tests/test_ontology_and_needs_graph.py`, `tests/test_flight_profiles.py` | planned (Admin / Developer / Tester) | Adapt flat-project fixtures to `AREA_CORE`, update link count/set checks, and add negative checks for direct `story -> root` and `doc` lacking `:includes:` plus positive check for optional `relates_to`. | — |
| *Explicitly excluded:* `update.md`, `syspilot.needs-check`, `profiles/generic/` | out of scope | Owned by concurrent K45 (`Crew1`) or ontology-free (`generic`). | — |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Require `root <- area <- story` uniformly across both Syspilot and `tool-dev` ontologies, using a single `AREA_CORE` node for small/flat projects. | Eliminates the dual-parent branch in `tracked_by_story_parent` so projects like Jarvis converge onto one uniform graph shape. | `ddf9345` |
| Enforce `doc_lacks_includes` in `[needs.warnings]` and add `:includes: SYSP_REQ_CODING_GUIDELINES` to `SYSP_DOC_CODING_GUIDELINES`. | Makes every `doc` Need trace to at least one requirement; `SYSP_DOC_CODING_GUIDELINES` was the only existing `doc` Need without `:includes:`. | `ddf9345` |
| Leave `relates_to` (`story -> story`) without a `[needs.warnings]` obligation or endpoint schema rule. | Matches the Contract scope (optional cross-reference) and existing `specializes` / `includes` precedent in both ontologies. | `ddf9345` |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| Set `tracked_by_story_parent` to `validate = { network = { tracked_by = { items = { local = { properties = { type = { const = "area" } } } } } } }` with message `"a story must be tracked by a product area"`. | Direct `story -> root` links now fail strict schema validation with a clear diagnostic. | `ddf9345` |
| Add `doc_lacks_includes = "type == 'doc' and not includes"` to `[needs.warnings]` in both ontologies. | Uses Sphinx-Needs built-in warning checks so missing `:includes:` fails strict builds uniformly. | `ddf9345` |
| Add `[[needs.extra_links]]` with `option = "relates_to"`, `incoming = "is related to"`, `outgoing = "relates to"`. | Declares the optional Story cross-reference cleanly with bidirectional export support for Impact/Trace. | `ddf9345` |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| `docs/Syspilot Ontology/ontology.toml` & `profiles/tool-dev/ontology/ontology.toml` | Already updated (`ddf9345`) | Both active and starter ontologies updated together; `docs/conf.py` uses a literal `needs_from_toml` binding. | `ddf9345` |
| `.github/workflows/` | No change | Grep confirmed zero references to `ontology`, `needs_from_toml`, `extra_links`, `doc_lacks_includes`, or `relates_to`; local `uv run python --version` is `Python 3.13.14` (matches CI Python `3.13` floor). | — |
| `tests/test_ontology_and_needs_graph.py` | Required follow-up (Developer) | `OntologySchemaTests.test_profile_schema_is_the_complete_eight_type_model` (line 128) asserts the exact 7-element `extra_links` set (add `"relates_to"`); `test_profile_page_describes_schema_without_needs_directives` (lines 145–156) asserts exact Mermaid edges including `("story", "tracked_by", "root")` and omitting `relates_to` (coordinate with Technical Writer's `ontology.md` update); `SeededOntologyBuildTests.test_product_area_membership_in_both_ontologies` (lines 194–205) still expects `story -> SAMPLE_ROOT` to pass (adapt to `AREA_CORE`, add negative checks for `story -> root` and `doc` lacking `:includes:`, and add positive check for optional `relates_to`). | — |
| `tests/test_contracts_and_actors.py` | No change | Closed-world `DOMAIN_TESTS` (7 modules) requires no change when new checks stay inside `tests/test_ontology_and_needs_graph.py` (and `tests/test_flight_profiles.py` if needed). | — |
| `tests/test_flight_profiles.py`, `tests/test_impact_query.py`, `tests/test_quality_analyzers.py` | No change expected | Grep confirmed no hardcoded `7`-link count or `story -> root` assertions against the shipped ontologies (`test_quality_analyzers.py` `flat_project` uses its own inline synthetic `ont.toml`). | — |
| `profiles/generic/` | No change | Out of scope; `generic` uses no Sphinx-Needs. | — |
| Concurrent K45 (`Crew1`, `feature/update-and-needs-check-polish`) | Two shared files (disjoint hunks); merge check at integration | Re-checked `git diff --name-only development...HEAD` on both crews: both edit `docs/operations.md` (K45 lines 268–293 vs. K46 lines 431–433) and `docs/syspilot/profiles/tool-dev/index.rst` (K45 lines 400–441 vs. K46 lines 183–222). All hunks are disjoint and should merge cleanly; verify during integration. Excluded K46 paths (`update.md`, `syspilot.needs-check`, `profiles/generic/`) and `tests/test_ontology_and_needs_graph.py` have zero overlap. Oracle updated per `Project Manager@` `CONSULTRESPOND` (2026-12-22). | — |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| User | Direct validation in the Crew2 Quality chat of the mandatory area hierarchy, missing-`includes` warning, optional Story `relates_to` link, and final acceptance evidence. | Accepted outcome and requested that validation be recorded. | `b88f783` |
| Architect | `uv run python docs/docs-build.py clean; git diff --check` | Strict HTML build passed (91 sources, 0 warnings, schema validation 0 warnings); `story_lacks_incoming_validates`, `story_lacks_incoming_implements`, `req_lacks_incoming_verifies`, `req_lacks_outgoing_implements`, and `doc_lacks_includes` all passed; `git diff --check` clean. | `ddf9345` |
| Developer | `uv run python -m unittest tests.test_ontology_and_needs_graph -v; git diff --check` | `Ran 10 tests in 25.340s` (`OK`); `git diff --check` clean. Verified 8-link `extra_links` (with `relates_to`), `AREA_CORE` flat fixture, `relates_to`/`relates_to_back` exports in both ontologies, negative direct `story -> root` (`tracked_by_story_parent`), and negative `doc` missing `:includes:` (`doc_lacks_includes`). Mermaid edge assertion in `test_profile_page_describes_schema_without_needs_directives` awaits Technical Writer's `profiles/tool-dev/ontology/ontology.md` update. | `0c09d05` |
| Technical Writer | `uv run python docs/docs-build.py clean; uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles; git diff --check; git diff --name-only development -- profiles/generic/`; `CONSULT` factual review by `Architect@Crew2` | Strict build passed (91 sources, 0 warnings, schema 0 warnings, `doc_lacks_includes: passed`); `Ran 42 tests in 3.943s` (`OK`); `git diff --check` clean; `profiles/generic/` unchanged; no Needs markup in realized guides; `Architect@Crew2` confirmed `b8c3db9` factually accurate against `ddf9345` (`CONSULTRESPOND`, no corrections needed). | `b8c3db9` |
| Developer | `uv run python -m unittest tests.test_ontology_and_needs_graph.OntologySchemaTests -v; git diff --check` | `Ran 3 tests in 0.003s` (`OK`); `git diff --check` clean. Updated Mermaid edge assertion in `test_profile_page_describes_schema_without_needs_directives` to match `profiles/tool-dev/ontology/ontology.md` (`b8c3db9`). | `284d47e` |
| Tester | `git diff --name-only development...HEAD -- profiles/generic/ profiles/tool-dev/contracts/update.md profiles/tool-dev/skills/syspilot.needs-check/`; `uv run python docs/docs-build.py clean; git diff --check`; `uv run python -m unittest discover -s tests -v`; diff inspection of both `ontology.toml` files and `tests/test_ontology_and_needs_graph.py` | Out-of-scope files untouched. Strict clean HTML build passed (91 sources, 0 warnings, schema validation 0 warnings, all 5 `sphinx-needs` checks passed including `doc_lacks_includes`). Both ontologies enforce `tracked_by_story_parent` (`const = "area"`), `doc_lacks_includes`, and optional `relates_to`; tests cover `AREA_CORE`, `relates_to`/`relates_to_back` exports, direct `story -> root` rejection, and `doc` lacking `:includes:` rejection. Full suite `Ran 88 tests in 45.761s` (`OK`, 0 failures, 0 errors, 0 skips). | `284d47e` |
| Developer | `uv run python -m unittest tests.test_ontology_and_needs_graph -v; git diff --check` | `Ran 10 tests in 34.038s` (`OK`); `git diff --check` clean. Round 1 fix verified: `test_product_area_membership_in_both_ontologies` tests a two-area fixture (`AREA_CORE` + `SAMPLE_AREA`) and asserts `doc_lacks_includes` fails for `SMP_DOC_NO_INCLUDES` in both `OWN` and `PROFILE`. | `d7cbce3` |
| Tester | Round 1 re-verification: inspected `d7cbce3` diff in `tests/test_ontology_and_needs_graph.py`; `uv run python -m unittest discover -s tests -v` | Confirmed two-area build (`AREA_CORE` tracking `SAMPLE_US_REL`, `SAMPLE_AREA` tracking `SAMPLE_US`) with `tracked_by_back`/impact depth 1–2 assertions and `doc_lacks_includes` rejecting `SMP_DOC_NO_INCLUDES` across both `OWN` and `PROFILE`. Full suite `Ran 88 tests in 61.149s` (`OK`, 0 failures, 0 errors, 0 skips). | `d7cbce3` |

### Quality Review

- **MECE:** `analyze_mece.py <ID> --scope same-document` for the 23 Impact Need roots, including the three directly edited Needs (`ROOT_SYSPILOT`, `SYSP_DOC_CODING_GUIDELINES`, `SYSP_VC_ONTOLOGY_LOCATION_3`); 52 unique examined Needs, no structural findings. The link-obligations Requirement's peers are Editing, Location, and Schema; the profile ontology Requirement's peers are Needs Check, Package, Retro, and Update. Link obligations own graph validation; ontology packaging owns the starter inventory; Location owns how the bound ontology is found and documented. No overlap in the changed obligations; the build-evidence gaps are recorded below. The analyzer has no structured coverage data; semantic review was focused on the changed obligations.
- **Trace:** `analyze_trace.py <ID> --direction both --depth 1` for the same roots; 99 unique nodes, no structural findings or unresolved targets. The link-obligations Requirement implements Ontology Management, is verified by its two VCs, and is included by Customization, Operations, and Ontology documentation. The starter ontology Requirement traces separately to the Tool Development Story, its three VCs, and four guides. Coding Guidelines documentation now includes its own Requirement. Related Story links are optional cross-references, not substitutes for `tracked_by`; `doc_lacks_includes` checks presence only, not endpoint types or semantic relevance. Unchanged neighborhood relationships did not drive the verdict.
- **Verification:** All reported Impact IDs have dispositions. The final executable commit `284d47e` is covered by the Tester's 88-test gate; only Contract edits follow. Independent isolated strict builds of both shipped ontology copies rejected the same `doc` with no `includes`; removing the warning from each temporary copy made the corresponding build pass. Both K45 shared files identified below currently have disjoint hunks; excluded K46 paths are unchanged.
- **Round 2:** Only the Contract and existing ontology test module changed, so the prior MECE and Trace results still apply. The corrected strict fixture checks two distinct populated areas and their impact edges, and asserts that the named missing-`includes` warning identifies the malformed `doc` in both ontologies. Reviewed the Tester's 88 passing tests with zero skips on final executable commit `d7cbce3`; only Contract edits follow. Confirmed both K45 files still have disjoint hunks, excluded paths remain untouched, and Admin recorded the Project Manager-approved integration check.

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | major | Infrastructure Impact | Admin | The oracle says zero K45 overlap, but both branches edit `docs/operations.md` as well as `docs/syspilot/profiles/tool-dev/index.rst`. The hunks are disjoint at review time. Record both shared files and obtain Project Manager agreement on the oracle and integration check rather than claiming zero overlap. | `ca68353` |
| 1 | major | Implementation | Developer | Coding Guideline #1: the `grouped` strict-build fixture removes `AREA_CORE` and adds just `SAMPLE_AREA`, so it is still a one-area project and does not verify the multi-area starter build promised by `SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_3`. The real Syspilot graph covers multiple areas only with the active ontology. Also, the `doc_lacks_includes` negative diagnostic is only asserted in the starter-only build; make the existing two-ontology fixture assert the warning for both copies so removal from the active ontology cannot pass unnoticed. | `ca68353` |
| 1 | major | Acceptance Testing | Tester | Coding Guideline #1: verify strict starter build with two populated areas and missing-`includes` rejection for both shipped ontologies in the final suite. The current gate passes but does not prove those behaviors; rerun it on the corrected executable commit. | `ca68353` |
| 2 | — | Technical Goals | Quality | Final approval: proceed to User Validation. Round 1 findings are resolved; merge verification of the two shared K45 files remains a Project Manager integration check. | `5d56100` |
