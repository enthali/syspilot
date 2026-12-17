# Change Contract: verification-diet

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
| 2026-12-12 | 17:16 | Project Manager | Architect@Crew1 | User approved Contract release after Stage 1 Retro; handing over on `Crew1` (`autonomous` mode) for specification and test-consolidation architecture. |
| 2026-12-12 | 17:27 | Architect@Crew1 | Quality@Crew1 | Completed verification specifications and 7-module `tests/` consolidation architecture; added Quality-owned `Coding guidelines` row per consultation and handing over to `Quality@Crew1` before `Developer@Crew1`. |
| 2026-12-12 | 17:32 | Quality@Crew1 | Developer@Crew1 | Added the User-approved Rule 3 sentence to the canonical Coding Guidelines; strict docs build passed with zero warnings. |
| 2026-12-12 | 17:39 | Developer@Crew1 | Technical Writer@Crew1 | Consolidated `tests/` into 7 domain modules, updated canonical Developer/Tester/Change verification rules, and measured the seven-domain suite at 10.202 s with 60 tests OK; the single full-suite gate remains for Tester. |
| 2026-12-12 | 17:45 | Technical Writer@Crew1 | Tester@Crew1 | Updated `docs/change-contract.md` (`SYSP_DOC_CHANGE_CONTRACT`, linking Rule 3 of `docs/coding-guidelines.md`) and synced `profiles/{tool-dev,generic}/` (`actors/{Developer,Tester}.md`, `contracts/change.md`, `scaffold/coding-guidelines.md`); `Architect@Crew1` and `Quality@Crew1` reviews clear, strict docs build (0 warnings), and `test_contracts_and_actors` + `test_flight_profiles` (13 OK in 1.106 s) pass; handing over for Tester acceptance and the single full-suite gate. |
| 2026-12-12 | 17:52 | Tester@Crew1 | Developer@Crew1 | The strengthened domain suite passes 63 tests in 13.146 s, strict docs and 27 MECE/Trace runs are clean, and six acceptance regressions are killed; the Developer-owned Implementation section still says `pending` despite its complete artifact row, so acceptance is handed back to reconcile that Contract state. |
| 2026-12-12 | 17:54 | Developer@Crew1 | Tester@Crew1 | Reconciled the Developer-owned Contract state: the completed Implementation row and evidence now have section status `complete`; no implementation work remains. |
| 2026-12-12 | 17:56 | Tester@Crew1 | Quality@Crew1 | Revalidated the Contract-only correction with a clean strict build and retained the 63-test sub-15-second full-suite evidence because no executable artifact changed; acceptance is complete. |
| 2026-12-12 | 17:57 | Quality@Crew1 | Developer@Crew1 | Blocked validation: executable ontology and crew-selection coverage was removed without equivalent domain checks. |
| 2026-12-12 | 18:14 | Developer@Crew1 | Quality@Crew1 | Restored a strict seeded ontology build plus one batched 14-case failure fixture, and the archive/delete plus body-only crew-selection regressions inside the existing seven domains; 53 targeted tests pass in 13.909 s. |
| 2026-12-12 | 18:17 | Quality@Crew1 | Developer@Crew1 | Re-review confirmed the fixtures run, but required output checks are still missing and the installed statistics CLI check was lost; Tester acceptance predates the changed suite. |
| 2026-12-12 | 18:25 | Developer@Crew1 | Tester@Crew1 | Strengthened required outputs and real behavior checks: per-ID exports plus Need-associated diagnostics, real archive/delete and body-only records, and installed CLI `cwd`/`--project-root`; the repaired 7-domain suite passes 49 tests in 12.792 s, and the full-discovery gate is now Tester's. |
| 2026-12-12 | 18:28 | Tester@Crew1 | Quality@Crew1 | Re-established the authoritative gate on `62b88fa`: 49 full-discovery tests pass in 11.887 s (12.099 s process wall time), and the strict build is clean; the repaired output and installed-CLI scenarios pass for Quality confirmation. |
| 2026-12-12 | 18:29 | Quality@Crew1 | Developer@Crew1 | Confirmed per-ID exports, real archive/delete and body-only reports, and installed CLI coverage; two isolated controls still pass without diagnostic association or active-worktree discovery. |
| 2026-12-12 | 18:33 | Developer@Crew1 | Tester@Crew1 | Scoped each ontology diagnostic to its own offending Need and added a real linked worktree outside the historical namespace to the generated-record fixture; the repaired 7-domain suite passes 49 tests in 12.755 s, and Tester must renew full-discovery acceptance. |
| 2026-12-12 | 18:35 | Tester@Crew1 | Developer@Crew1 | The final suite passes all 49 tests but exceeds the Contract's `< 15 s` outcome at 15.449 s (15.659 s process wall); strict docs remain clean, and Developer must reduce runtime while retaining every repaired assertion. |
| 2026-12-12 | 18:40 | Developer@Crew1 | Tester@Crew1 | Removed only redundant branch-switch and second-worktree setup while retaining real rename/delete commits, one real linked worktree, generated-record assertions, and installed CLI checks; full discovery passes 49 tests in 13.561 s (13.806 s process wall), and strict docs remain clean. |
| 2026-12-12 | 18:41 | Tester@Crew1 | Quality@Crew1 | Renewed the authoritative gate on `4c42a37`: 49 full-discovery tests pass in 11.941 s (12.169 s process wall), strict docs remain warning-free, and the retained direct output, active linked-worktree, record-scope, and installed-CLI scenarios pass for Quality's final confirmation. |
| 2026-12-12 | 18:43 | Quality@Crew1 | User | Recorded `proceed` with no open Quality issues and sent the judgment and supporting evidence directly to the Project Manager; User validation remains pending. |
| 2026-12-12 | 19:47 | User | Project Manager | User approved and accepted the verified outcome for Closure, squash integration, and push to origin/development. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | released |
| development | Project Manager | released |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User agreed on the three-pillar `verification-diet` scope in `autonomous` mode with `Architect@Crew1` on 2026-12-12 and directed starting it immediately after `flight-profiles` merged into `development`.

### Goal

Eliminate brittle Markdown-prose test bloat and multi-minute full-suite waits across Syspilot Core and shipped Flight Profiles (`profiles/tool-dev/`, `profiles/generic/`) through three pillars:
1. **Consolidate & prune `tests/` into ~7–8 domain-focused modules (target full-suite runtime < 10–15 s):**
   - Test **executable Python behavior** (preferring in-process imports + minimal CLI smoke tests for `get_need_links.py`, `analyze_mece.py`, `analyze_trace.py`, `contract_stats.py`, `docs-build.py`, `check_release_version.py`, `check_release_record.py`) and **machine-checkable structural invariants** (`profile.toml` schema, layout completeness, `shared_core_files` byte-identity, rendered `{skills relpath}` link resolution, forbidden-path checks, placeholder consistency, and `needs.json` graph checks reading the already-built `docs/_build/html/needs.json` rather than spawning nested `sphinx-build` runs).
   - Delete historical Change-slug / tombstone test files (`retire_release_actor`, `ontology_reference_cleanup`, `adoption_feedback`, `setup_contract_feedback`, `setup_feedback_2`, etc.) and pure prose-wording substring assertions (`assertIn(...)`) on Markdown files.
2. **Sharpen verification roles & Contract rules (`docs/Syspilot Actors/Tester.md`, `docs/Syspilot Contracts/change.md`, `docs/coding-guidelines.md`, corresponding `docs/syspilot/` requirements, and `profiles/{tool-dev,generic}/` within their clone-and-own boundaries — noting `Quality` owns `docs/coding-guidelines.md` with User agreement):**
   - Clarify that automated Python tests cover executable code and machine-checkable structural invariants, never prose restatements of Markdown rules.
   - When a Change modifies Markdown processes/runbooks/contracts without executable code changes, `Developer` unit tests are not fabricated as prose regexes (`not applicable` or structural-only where appropriate), and `Tester` performs an **adversarial scenario walkthrough / dry-run trace** against edge cases alongside fast structural invariant checks.
3. **Single full-suite gate instead of repeated full discovery runs:**
   - Actors run only fast targeted checks (`~1–2 s` module + `docs/docs-build.py clean` when specs/docs change) while iterating; the consolidated full suite runs once at the `Tester` verification gate.

### Value

Today `tests/` has grown append-only to 31 files / 586 tests / ~7,400 lines, taking 2–4+ minutes per full discovery run (up to ~15 minutes per review loop). Roughly 260 Setup/Contract tests assert exact English prose substrings in Markdown, violating `docs/coding-guidelines.md` Rule 3 (*tests are not competing statements of the rule*) while catching zero real Setup logic contradictions. Consolidating to ~7–8 fast domain modules (< 15 s) and sharpening Markdown verification rules restores fast feedback loops and focuses automated tests on real code and structural invariants.

### Scope

- Product specifications and verification criteria for verification roles, Change Contract verification, and coding guidelines (`docs/syspilot/`).
- `docs/Syspilot Actors/Tester.md`, `docs/Syspilot Contracts/change.md`, `docs/coding-guidelines.md` (with `Quality@Crew1` ownership / alignment), and corresponding files in `profiles/tool-dev/` and `profiles/generic/` within their clone-and-own boundaries.
- Consolidation and pruning of `tests/` into ~7–8 domain-focused modules covering executable Python behavior and machine-checkable structural invariants with target full-suite runtime `< 15 s`.
- User-facing documentation (`docs/change-contract.md`, `docs/operations.md`, `docs/methodology.md`, or other guides identified by impact analysis).

### Observable Outcome

- `tests/` contains ~7–8 domain-focused modules (no historical Change-slug/tombstone files and no pure Markdown-prose substring assertions), covering executable Python tools and machine-checkable structural invariants, and `uv run python -m unittest discover -s tests` completes cleanly in `< 15 s` (measured and recorded).
- `Tester.md`, `change.md`, `coding-guidelines.md`, specifications, and `profiles/{tool-dev,generic}/` clearly state the code/structural-invariant vs. adversarial-walkthrough boundary and single full-suite gate at `Tester`.
- Strict documentation build (`uv run python docs/docs-build.py clean`) passes with 0 warnings, MECE/Trace checks pass, and the consolidated full test suite passes.

## Artifacts, Ownership And Process Gates

**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User approved Contract release on 2026-12-12 | approved |
| Version control | yes | Project Manager | Branch `feature/verification-diet` created from `development` at `2856a8d` in `Crew1`; squash-integrated into `development` at `bce5193` and `development` pushed to `origin` after the closure commit | merged |
| Infrastructure impact | not applicable: `.github/workflows/release.yml` runs `unittest discover -s tests` without hardcoding individual test filenames; no workflow, CI, or packaging artifact changes (reassess if any CI pin surfaces during impact analysis) | Admin | — | not applicable |
| Product specification and architecture decisions | yes | Architect | Updated `SYSP_AC_DEVELOPER_1`, `SYSP_REQ_DEVELOPER`, `SYSP_VC_DEVELOPER_1`, `SYSP_REQ_TESTER`, `SYSP_VC_TESTER_1..2`, `SYSP_REQ_CHANGE_VERIFICATION`, and `SYSP_VC_CHANGE_VERIFICATION_1..2`; 28 Impact IDs plus manual implementation/profile/test artifacts dispositioned; `docs/test_docs_build.py` (4/4), strict `docs-build.py clean` (0 warnings), MECE, and Trace passed | complete |
| Coding guidelines | yes | Quality | User approved the exact Rule 3 addition in the Quality chat on 2026-12-12: automated tests verify executable behavior and machine-checkable structural invariants, not explanatory prose wording. Updated the canonical `docs/coding-guidelines.md` without project-specific references or Needs markup; `.venv\Scripts\python.exe docs\docs-build.py clean` passed with zero warnings. Profile copies remain for Example sync. | complete |
| User-facing documentation | yes | Technical Writer | Updated `docs/change-contract.md` (`SYSP_DOC_CHANGE_CONTRACT`, linking Rule 3 of `docs/coding-guidelines.md`) and confirmed `docs/product-model.md`, `docs/operations.md`, `docs/methodology.md`, and `docs/syspilot/documentation/index.rst` need no change; `Architect@Crew1` and `Quality@Crew1` factual reviews clear; strict build 0 warnings and 13 structural tests pass | complete |
| Example sync | yes | Technical Writer | Synced `profiles/{tool-dev,generic}/actors/{Developer,Tester}.md` (byte-identical to canonical), `profiles/{tool-dev,generic}/scaffold/coding-guidelines.md` (byte-identical to canonical `docs/coding-guidelines.md`), and `profiles/{tool-dev,generic}/contracts/change.md` (keeping profile direct-provenance/User-handoff and Markdown-limits rules); strict build 0 warnings and 13 structural tests pass | complete |
| Implementation and unit verification | yes | Developer | Canonical role/Change verification rules updated; `tests/` has exactly 7 domain modules; targeted seven-domain command and measured 10.202 s result recorded | complete |
| Acceptance test design and results | yes | Tester | Repaired direct-output/worktree/CLI scenarios pass, and the authoritative 49-test full-discovery gate completes in 11.941 s below the `< 15 s` observable budget | complete |
| Quality review | yes | Quality | `proceed`: reviewed final Tester gate, confirmed warning-to-Need and linked-worktree regression controls, and found no open quality issues | complete |
| User validation and approval | yes | User | User approved and accepted the verified outcome on 2026-12-12 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, crew-filtered checkout statistics run, and squash integration at `bce5193` recorded; pushing `development` to `origin` and detaching/releasing `Crew1` and `development` follow this closure commit | complete |

## Architecture And Specification

**Status:** complete

### Affected Artifacts

Impact query: `SYSP_US_DEVELOPER, SYSP_REQ_DEVELOPER, SYSP_REQ_TESTER, SYSP_REQ_CHANGE_VERIFICATION, SYSP_REQ_CODING_GUIDELINES`; direction `both`; depth `1` (`--flat --no-build` after `uv run python docs/docs-build.py clean`)

| Artifact | Change | Rationale |
|---|---|---|
| `ROOT_SYSPILOT` | no change | Root product anchor; story links remain intact. |
| `SYSP_US_DEVELOPER` | no change | Story intent ("prove the implementation with focused verification") already matches targeted verification. |
| `SYSP_AC_DEVELOPER_1` | modified | Clarifies that completed implementation work provides targeted automated verification for changed executable or machine-checkable behavior, or a reasoned non-applicability record when only explanatory or process prose changed (`docs/syspilot/userstories/us_developer.rst`). |
| `SYSP_REQ_DEVELOPER` | modified | Replaces unconditional unit-test creation with targeted automated unit checks while iterating for changed executable or machine-checkable behavior, or a reasoned non-applicability statement when only explanatory/process prose changed (`docs/syspilot/requirements/req_developer.rst`). |
| `SYSP_VC_DEVELOPER_1` | modified | Verifies that Developer evidence records targeted unit-check commands/results or reasoned non-applicability (`docs/syspilot/requirements/req_developer.rst`). |
| `SYSP_VC_DEVELOPER_2` | no change | Escalation boundary for specification conflicts and simpler alternatives is unchanged. |
| `SYSP_VC_DEVELOPER_3` | no change | Path-free coding-guidelines duty on `Developer.md` remains required and unchanged. |
| `SYSP_US_TESTER` | no change | Story intent (independent black-box challenge exposing loopholes and edge cases) is unchanged and strengthened by adversarial walkthroughs. |
| `SYSP_REQ_TESTER` | modified | Specifies durable domain-module requirement tests for executable/machine-checkable behavior, recorded adversarial scenario walkthroughs for unautomated process/document behavior, and execution of the Change's single full-suite gate (`docs/syspilot/requirements/req_tester.rst`). |
| `SYSP_VC_TESTER_1` | modified | Verifies black-box scenario coverage via domain-organized automated tests or recorded adversarial walkthroughs as applicable (`docs/syspilot/requirements/req_tester.rst`). |
| `SYSP_VC_TESTER_2` | modified | Verifies recorded targeted and single full-suite gate commands/results, applicable walkthrough traces, and User-validation means (`docs/syspilot/requirements/req_tester.rst`). |
| `SYSP_VC_TESTER_3` | no change | Returning unclear/inconsistent specifications to their owner is unchanged. |
| `SYSP_VC_TESTER_4` | no change | Path-free coding-guidelines duty on `Tester.md` remains required and unchanged. |
| `SYSP_REQ_ACTOR_MODEL` | no change | Governs project-neutral and positive-wording role cards (`Developer.md`, `Tester.md`). |
| `SYSP_US_CHANGE_CONTRACT` | no change | Story-level Change Contract traceability goal is unchanged. |
| `SYSP_REQ_CHANGE_CONTRACT` | no change | Crew lock, worktree branching, and inherited Contract rules remain unchanged. |
| `SYSP_REQ_CHANGE_VERIFICATION` | modified | Aligns Change verification with `SYSP_REQ_DEVELOPER`, `SYSP_REQ_TESTER`, and `SYSP_REQ_CODING_GUIDELINES`: targeted checks while iterating, single full-suite gate at `Tester`, automation scoped to executable/machine-checkable structural behavior, and Tester walkthrough + Quality review for unautomated Markdown (`docs/syspilot/requirements/req_change_contract.rst`). |
| `SYSP_VC_CHANGE_VERIFICATION_1` | modified | Verifies producer attribution across Developer targeted checks (or non-applicability) and Tester domain checks, walkthroughs, and single full-suite gate (`docs/syspilot/requirements/req_change_contract.rst`). |
| `SYSP_VC_CHANGE_VERIFICATION_2` | modified | Scopes missing-automation open issues to applicable executable/structural checks and pairs Tester's applicable walkthrough with Quality's review for unautomated Markdown (`docs/syspilot/requirements/req_change_contract.rst`). |
| `SYSP_VC_CHANGE_VERIFICATION_3` | no change | Current Quality judgment and open-issue state rules are unchanged. |
| `SYSP_VC_CHANGE_VERIFICATION_4` | no change | Quality's duty to review recorded results before executing checks itself is unchanged. |
| `SYSP_US_QUALITY` | no change | Independent Quality judgment story is unchanged. |
| `SYSP_REQ_CODING_GUIDELINES` | no change | Fixes ownership, numbered citable structure, single-source authority ("no other artifact restates them"), and genericness while delegating rule wording to Quality + User agreement (`docs/syspilot/requirements/req_quality.rst`). |
| `SYSP_VC_CODING_GUIDELINES_1` | no change | Visibility, ownership header, and numbered citable rule verification remain unchanged. |
| `SYSP_VC_CODING_GUIDELINES_2` | no change | Genericness check (no Needs markup or Syspilot folder/Need/tool/process references) governs the Rule 3 addition unchanged. |
| `SYSP_DOC_CODING_GUIDELINES` | no change | Ownership map entry in `docs/syspilot/documentation/index.rst` already points to `docs/coding-guidelines.md` and includes `SYSP_REQ_CODING_GUIDELINES`. |
| `SYSP_DOC_CHANGE_CONTRACT` | no change | Ownership map entry in `docs/syspilot/documentation/index.rst` already includes `SYSP_REQ_CHANGE_VERIFICATION`, `SYSP_REQ_DEVELOPER`, and `SYSP_REQ_TESTER`; realized guide `docs/change-contract.md` is dispositioned below. |
| `SYSP_DOC_PRODUCT_MODEL` | no change | Ownership map entry in `docs/syspilot/documentation/index.rst` already includes `SYSP_REQ_DEVELOPER`, `SYSP_REQ_TESTER`, and `SYSP_REQ_QUALITY`; realized guide `docs/product-model.md` is dispositioned below. |
| `docs/coding-guidelines.md` | modified | Quality-owned canonical guidelines (`Coding guidelines` row): append User-agreed generic sentence to Rule 3 clarifying that automated tests verify executable behavior and machine-checkable structural invariants, not the wording of explanatory prose. |
| `docs/Syspilot Actors/Developer.md`, `docs/Syspilot Actors/Tester.md` | modified | Developer-owned canonical role cards: express targeted unit checks / reasoned non-applicability (`Developer.md`) and durable domain-module requirement tests, adversarial scenario walkthroughs for unautomated behavior, and the Change's single full-suite gate (`Tester.md`) in positive, project-neutral wording without restating Coding Guidelines Rule 3 or naming repository paths. |
| `docs/Syspilot Contracts/change.md` | modified | Developer-owned realization of `SYSP_REQ_CHANGE_VERIFICATION`: update `Contract Rules` (`Quality review` / `Open Quality Issues` / verification scope) and canonical template rows (`Implementation and unit verification`, `Acceptance test design and results`) to reflect targeted iteration checks, reasoned non-applicability for prose-only changes, adversarial walkthroughs, and the single full-suite gate at `Tester`. |
| `profiles/tool-dev/actors/Developer.md`, `profiles/tool-dev/actors/Tester.md`, `profiles/tool-dev/contracts/change.md`, `profiles/tool-dev/scaffold/coding-guidelines.md` | modified | Technical Writer-owned `Example sync`: keep `Developer.md` and `Tester.md` identical to `docs/Syspilot Actors/` (no new entry in `profiles/tool-dev/actors/index.md` `Deviations`), align `contracts/change.md` within `tool-dev` placeholders, and copy canonical `docs/coding-guidelines.md` verbatim to `scaffold/coding-guidelines.md`. |
| `profiles/generic/actors/Developer.md`, `profiles/generic/actors/Tester.md`, `profiles/generic/contracts/change.md`, `profiles/generic/scaffold/coding-guidelines.md` | modified | Technical Writer-owned `Example sync`: synchronize ontology-free `Developer.md`, `Tester.md`, and `contracts/change.md`, and copy canonical `docs/coding-guidelines.md` verbatim to `scaffold/coding-guidelines.md`. |
| `docs/change-contract.md`, `docs/product-model.md` (and `docs/operations.md` / `docs/methodology.md` if affected) | modified | Technical Writer-owned `User-facing documentation`: align user-facing explanations of Developer/Tester verification duties, walkthroughs for prose artifacts, and the single full-suite gate. |
| `docs/test_docs_build.py` | no change | Retained at `docs/test_docs_build.py` (`4` unit tests in `0.005 s`) because `.github/workflows/release.yml` and `docs/Syspilot Contracts/release.md` execute it directly before `docs/docs-build.py clean`. |
| `tests/test_impact_query.py`, `tests/test_quality_analyzers.py`, `tests/test_contract_statistics.py`, `tests/test_release_scripts.py`, `tests/test_flight_profiles.py`, `tests/test_contracts_and_actors.py`, `tests/test_ontology_and_needs_graph.py` | added | Developer-owned consolidation into 7 durable domain modules (`test_contract_statistics.py` rewritten in place; 6 new domain modules replacing scattered files) covering executable Python behavior and machine-checkable structural invariants within a `< 15 s` full-suite budget. |
| Legacy Change-slug/prose test modules and `tests/setup_record_rules.py` (`30` `test_*.py` files + `setup_record_rules.py`) | removed | Delete Change-slug/tombstone files, Markdown explanatory-prose `assertIn` suites, and the test-only `setup_record_rules.py` parser (`test_setup_gate_fixtures.py`) after migrating executable and structural checks into the 7 domain modules. |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| **Single-authority boundary between `docs/coding-guidelines.md` and role/contract specifications** | Per `SYSP_REQ_CODING_GUIDELINES` ("the page is the authoritative source of the rules, and no other artifact restates them"), the rule governing what automated tests assert lives once in `docs/coding-guidelines.md` Rule 3 (owned by `Quality` with User agreement; `Quality@Crew1` `CONSULTRESPOND` 2026-12-12T16:18:46.460Z proposed: *"Automated tests verify executable behavior and machine-checkable structural invariants, not the wording of explanatory prose."*). `SYSP_REQ_DEVELOPER`, `SYSP_REQ_TESTER`, and `SYSP_REQ_CHANGE_VERIFICATION` specify role/process duties (applicability, targeted iteration checks vs. single full-suite gate at `Tester`, durable domain modules, and adversarial scenario walkthroughs for unautomated behavior) and reference `SYSP_REQ_CODING_GUIDELINES` without duplicating Rule 3. |
| **Sequencing `Quality@Crew1` (`Coding guidelines` row) before `Developer@Crew1` and `Technical Writer@Crew1`** | Per `Quality@Crew1` consultation (`2026-12-12T16:18:46.460Z`), `Coding guidelines` is tracked as an explicit Quality-owned artifact row so `Quality@Crew1` confirms User agreement and commits canonical `docs/coding-guidelines.md` first; `profiles/{tool-dev,generic}/scaffold/coding-guidelines.md` and `tests/test_flight_profiles.py` then consume the settled canonical file without independent edits. |
| **Role-card constraints (`SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_DEVELOPER_3`, `SYSP_VC_TESTER_4`, `SYSP_VC_FLIGHT_PROFILE_PACKAGE_3`)** | Updated `Developer.md` and `Tester.md` must state required behavior in positive wording, remain project-neutral and ontology-free (naming no repository paths such as `tests/` or `docs/coding-guidelines.md`), preserve the exact coding-guidelines duty sentence, and stay identical across `docs/Syspilot Actors/`, `profiles/tool-dev/actors/`, and `profiles/generic/actors/`. |
| **7-module `tests/` domain architecture and `< 15 s` runtime budget** | Consolidate `tests/` into exactly 7 domain modules (`test_impact_query.py`, `test_quality_analyzers.py`, `test_contract_statistics.py`, `test_release_scripts.py`, `test_flight_profiles.py`, `test_contracts_and_actors.py`, `test_ontology_and_needs_graph.py`) with zero helper/tombstone leftovers: (1) executable tools (`get_need_links.py`, `analyze_mece.py`, `analyze_trace.py`, `contract_stats.py`, `check_release_version.py`, `check_release_record.py`) prefer in-process imports plus minimal CLI smoke tests; (2) `test_flight_profiles.py` checks `profile.toml` schema, file layout, `shared_core_files` and `coding-guidelines.md` byte-identity, `SYSP_VC_CODING_GUIDELINES_1..2` structure/genericness (without pinning full prose sentences of Rules 1–3), seed path/`{skills relpath}` resolution, clean-break skill placement, `generic` SDD-freedom, and `README.md`/`getting-started.md` Bootstrap entry-point parity; (3) `test_contracts_and_actors.py` checks Part 1/Part 2 Contract headers/sections, profile placeholders, handling-instruction byte-identity, role-card structure, and `profiles/tool-dev/actors/index.md` deviations; (4) `test_ontology_and_needs_graph.py` reads already-built `docs/_build/html/needs.json` for Syspilot graph/`:realized_by:` invariants and replaces the 19-subprocess `sphinx-build` loop in `test_acceptance_ontology_example.py` with static `ontology.toml`/Mermaid checks plus at most 1 positive sample build (`SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_2..3`, `SYSP_VC_ONTOLOGY_LINK_OBLIGATIONS_2`) and 1 combined `--keep-going` negative sample build covering all 6 missing-link and 8 wrong-endpoint-type cases in a single invocation (`SYSP_VC_ONTOLOGY_LINK_OBLIGATIONS_1`). |
| **CI and Release Preflight compatibility (`Infrastructure impact: not applicable`)** | Inspected `.github/workflows/release.yml` and `docs/Syspilot Contracts/release.md`: both run `uv run python docs/test_docs_build.py -v`, `uv run python docs/docs-build.py clean`, and `uv run python -m unittest discover -s tests -v` in that exact order without hardcoding `tests/test_*.py` filenames. Keeping `docs/test_docs_build.py` in place and reading `docs/_build/html/needs.json` (with `skipTest` fallback only when unbuilt locally) preserves full CI and Release compatibility. |
| **Build, runner test, MECE, and Trace verification** | `uv run python docs/test_docs_build.py -v` passed (`4/4` in `0.005 s`); `uv run python docs/docs-build.py clean` passed with `0` warnings and all `sphinx-needs` link-obligation checks green; `analyze_mece.py` (`same-document` and `all-type`) reported `0` structural findings across all 9 modified Needs and semantic review confirmed clean role/process partitioning; `analyze_trace.py --direction both --depth 2` reported `0` unresolved targets across all 9 modified Needs. |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| `docs/change-contract.md` | `SYSP_DOC_CHANGE_CONTRACT` (`docs/syspilot/documentation/index.rst`) | Existing `:includes:` cover `SYSP_REQ_CHANGE_VERIFICATION`, `SYSP_REQ_DEVELOPER`, `SYSP_REQ_TESTER`, `SYSP_REQ_QUALITY` | complete |
| `docs/product-model.md`, `docs/operations.md`, `docs/methodology.md` | `SYSP_DOC_PRODUCT_MODEL`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_METHODOLOGY` (`docs/syspilot/documentation/index.rst`) | Reassessed; existing prose remains accurate with no change needed | complete (no change needed) |
| `docs/coding-guidelines.md`, `profiles/tool-dev/profile.md`, `profiles/generic/profile.md` | `SYSP_DOC_CODING_GUIDELINES`, `SYSP_DOC_PROFILE_TOOL_DEV`, `SYSP_DOC_PROFILE_GENERIC` (`docs/syspilot/documentation/index.rst`) | Existing `:includes:` cover `SYSP_REQ_CODING_GUIDELINES`, `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE`, `SYSP_REQ_PROFILE_GENERIC_PACKAGE`; profile cards remain accurate | complete (no change needed) |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| `docs/change-contract.md`, `profiles/{tool-dev,generic}/contracts/change.md`, `profiles/{tool-dev,generic}/actors/{Developer,Tester}.md` | `Architect@Crew1` | Is this accurate and understandable for the intended user? | Approved (`CONSULTRESPOND` 2026-12-12): replaced verbatim Rule 3 sentence in `docs/change-contract.md` with link to `docs/coding-guidelines.md` Rule 3, restored direct-provenance/User-handoff, Markdown-limits, and issue-removal sentences in both profile `change.md` files, and confirmed no edits needed in `docs/product-model.md`, `docs/operations.md`, `docs/methodology.md`, or `docs/syspilot/documentation/index.rst` |
| `profiles/{tool-dev,generic}/scaffold/coding-guidelines.md`, `Quality review` / `Open Quality Issues` rules in `docs/change-contract.md` and `profiles/{tool-dev,generic}/contracts/change.md` | `Quality@Crew1` | Does the synced Coding Guidelines copy and Change verification wording match Quality's owned rule? | Confirmed (`CONSULTRESPOND` 2026-12-12): verified SHA-256 equality of canonical and both profile `coding-guidelines.md` copies and alignment with `SYSP_REQ_CHANGE_VERIFICATION`; flagged verbatim Rule 3 sentence in `docs/change-contract.md`, replaced with reference |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/change-contract.md` | Updated `## Quality Checks the Whole Outcome` to reference Rule 3 of `docs/coding-guidelines.md` and describe Developer targeted checks / reasoned non-applicability, Tester durable domain checks / adversarial walkthroughs / single full-suite gate, and Quality review of recorded commands, results, and walkthroughs | `uv run python docs/docs-build.py clean`: 0 warnings, `build succeeded.`; `Architect@Crew1` and `Quality@Crew1` factual reviews clear |

## Example Sync

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| `profiles/tool-dev/actors/{Developer,Tester}.md`, `profiles/generic/actors/{Developer,Tester}.md` | Synced role cards identically to `docs/Syspilot Actors/{Developer,Tester}.md` (no new `Deviations` row needed in `profiles/tool-dev/actors/index.md`) | Byte-for-byte parity check (`0` diff); `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`: 13 tests OK in 1.106 s |
| `profiles/tool-dev/scaffold/coding-guidelines.md`, `profiles/generic/scaffold/coding-guidelines.md` | Synced identically to `docs/coding-guidelines.md` (with Rule 3 sentence) | Byte-for-byte / SHA-256 parity confirmed with `Quality@Crew1`; `test_contracts_and_actors` OK |
| `profiles/tool-dev/contracts/change.md`, `profiles/generic/contracts/change.md` | Updated Part 1 `Quality review` and `Open Quality Issues` rules and Part 2 verification rows to match `SYSP_REQ_CHANGE_VERIFICATION` while retaining profile placeholders and direct-provenance/User-handoff/Markdown-limits clauses | `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`: 13 tests OK in 1.106 s; `uv run python docs/docs-build.py clean`: 0 warnings |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Test-domain boundary | Keep 7 durable modules keyed to executable tool behavior or machine-checkable repository structure | Preserve historical Change-named files, or retain one flat mega-suite | The domain layout maps directly to maintained product surfaces and avoids tombstone tests whose evidence expires with one Change |
| Test execution diet | Run the seven domain modules while iterating and target a consolidated result below 15 seconds; reserve the authoritative full `unittest discover` gate for Tester | Repeat full discovery after every edit, or split only by filename history | The measured Developer command completed 60 tests in 10.202 s while preserving executable/structural coverage and avoiding redundant multi-minute loops |
| Role/Contract authority | Canonical role cards define targeted Developer checks, durable Tester domains, walkthroughs for unautomated behavior, and one full-suite gate; Coding Guidelines Rule 3 remains the only test-content rule | Restate Rule 3 in every role/process or keep unconditional unit-test wording | Canonical role/process duties describe applicability and responsibility without competing with the Quality-owned testing rule |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Syspilot Actors/Developer.md`, `docs/Syspilot Actors/Tester.md`, `docs/Syspilot Contracts/change.md` | Updated canonical role and Change verification duties for targeted checks, reasoned non-applicability, domain-organized checks, adversarial walkthroughs, and one full-suite gate at Tester | `uv run python docs/docs-build.py clean`: 0 warnings; strict schema/link checks passed |
| `tests/` | Replaced 31 legacy modules/helper with exactly 7 durable domain modules (`impact_query`, `quality_analyzers`, `contract_statistics`, `release_scripts`, `flight_profiles`, `contracts_and_actors`, `ontology_and_needs_graph`); retained executable behavior and structural invariants, removed historical/prose-only suites | `uv run python -m unittest tests.test_impact_query tests.test_quality_analyzers tests.test_contract_statistics tests.test_release_scripts tests.test_flight_profiles tests.test_contracts_and_actors tests.test_ontology_and_needs_graph`: 60 tests OK in 10.202 s (`< 15 s`) |
| `tests/test_ontology_and_needs_graph.py`, `tests/test_contract_statistics.py` | Restored strict seeded-profile build and valid per-ID exports, a batched fixture scoped to each warning/Need record for all 6 mandatory-link and 8 endpoint-type diagnostics, real archive/delete/body-only records, and installed CLI resolution | Same seven-domain command: 49 tests OK in 12.755 s (`< 15 s`), with a real active linked worktree outside the historical namespace included in the generated matching-crew record |

## Acceptance Testing

**Status:** passed

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| `tests/` contains exactly seven durable domain modules and no helper or historical Change-slug tombstone | Observable Outcome, `SYSP_VC_TESTER_2` | pass | `SuiteBoundaryTests.test_tests_directory_contains_only_the_seven_durable_domains`; an injected eighth `test_retired_change.py` is detected |
| Role/profile sets, Developer/Tester cards, guidelines, shared profile files, command paths, and rendered root/crew skill links preserve their machine-checkable structure and exact declared copies | `SYSP_VC_TESTER_1`, `SYSP_REQ_CHANGE_VERIFICATION`, Flight Profile VCs | pass | Strengthened `test_contracts_and_actors.py` and `test_flight_profiles.py`; extra-role, role-byte, guideline-byte, and broken rendered-link mutations are killed |
| Impact, MECE, Trace, Contract Statistics, and Release tooling retain black-box executable and failure behavior; both installed profile copies of Contract Statistics resolve from `cwd` and `--project-root` | `SYSP_REQ_TESTER`, `SYSP_VC_ACTOR_SKILLS_PLACEMENT_2` | pass | Seven domain modules run; installed `tool-dev` and `generic` statistics copies each emit a 2-call record from outside the target; a script-root mutation is killed |
| Prose-only Markdown, mixed executable/prose, and missing-automation decisions follow the new verification boundary without fabricated wording tests | `SYSP_REQ_CHANGE_VERIFICATION`, `SYSP_VC_CHANGE_VERIFICATION_1..2` | pass | Adversarial walkthrough: a prose-only change records reasoned Developer N/A, Tester traces the process edge cases, and Quality reviews; a mixed Change automates executable/structural behavior, separately walks unautomated behavior, and runs one Tester full-suite gate; a missing executable/structural check remains an open Quality issue, while prose-only behavior does not manufacture a regex test. Current canonical + both profile `change.md` files expose all branches consistently. Limit: semantic prose quality remains Quality's review, not an automated assertion |
| New structural/runtime assertions discriminate defects rather than restate constants | `SYSP_VC_TESTER_1` | pass | 6/6 isolated mutations killed: extra domain file, extra role, role bytes, guideline bytes, rendered crew link, and installed statistics root |
| The specification and documentation surfaces build and retain traceability | Observable Outcome | pass | `uv run python docs/docs-build.py clean`: 0 warnings; `uv run python docs/test_docs_build.py -v`: 4 OK; MECE `same-document` + `all-type` and Trace `both`/depth 2 on all 9 modified Needs: 27 clean runs, 0 findings and 0 unresolved targets |
| The seeded ontology build exposes valid per-ID output and every batched diagnostic is associated with its intended Need | `SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_3`, `SYSP_VC_ONTOLOGY_LINK_OBLIGATIONS_1` | pass | `SeededOntologyBuildTests.test_seeded_build_and_batched_failures_share_one_fixture` reads valid `needs_id/<ID>.json` records for all required sample Needs and associates each of the 14 diagnostics with its expected Need ID |
| Real active, archived/deleted, and body-only Contract scopes preserve the specified record behavior, and installed statistics accepts both current-directory and explicit roots | `SYSP_REQ_CONTRACT_STATISTICS_SKILL`, `SYSP_VC_CONTRACT_STATISTICS_SKILL_4..5`, `SYSP_VC_ACTOR_SKILLS_PLACEMENT_2` | pass | `CrewScopeTests.test_crew_precedence_and_scope_boundaries` creates a real linked Crew1 worktree outside the historical namespace, verifies its distinct session appears in the generated matching-crew record while historical Crew2 is excluded, proves discovery failure removes the linked Crew1 row, commits move/delete history and a body-only Contract, verifies both resulting record scopes, and invokes the copied installed CLI with `cwd` and `--project-root` from outside the target |
| The final consolidated single full-suite gate meets the runtime budget | Observable Outcome, `SYSP_VC_TESTER_2` | pass | `uv run python -m unittest discover -s tests` on `4c42a37`: 49 tests OK in 11.941 s; process wall time 12.169 s, below 15 s |
| Developer-owned verification state is internally consistent and terminal before Quality | `SYSP_VC_CHANGE_VERIFICATION_1` | pass | The artifact row and `## Implementation And Unit Verification` now both carry terminal `complete` status; decisions, changed artifacts, 7-domain evidence, and 10.202 s timing are present. |

## Quality Review

**Status:** complete

**Current judgment:** `proceed` to User validation. Tester ran the authoritative full suite on `4c42a37`: 49 tests passed in 11.941 s (12.169 s process wall time), with zero strict-build warnings. The later acceptance commit `df71497` changes only this Contract. The repaired checks detect missing per-ID output, wrong or unassociated Need diagnostics, and lost active-worktree sessions. The real archive/delete and body-only reports and installed CLI checks remain covered. This judgment establishes readiness, not User acceptance.

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| MECE | Same-document peers of the nine changed verification Needs and three ontology VCs affected by test removal | `analyze_mece.py <id> --scope same-document`: no structural findings. Compared ownership of targeted checks, acceptance, and review, and the distinctions among the ontology success and failure criteria. | Role responsibilities remain distinct. The project docs build, seeded-project build, and negative link-obligation checks are not equivalent. | No structured coverage measure; some seeds have no same-document peers. |
| Trace | Same twelve seeds, both directions, depth 1 | `analyze_trace.py <id> --direction both --depth 1`: no unresolved targets. The verification graph is unchanged by the test repair; cross-read the ontology VCs and revised checks. | The positive build checks per-ID exports. The negative build ties each of the 14 diagnostics to the intended Need within its own warning or schema error record. | Focused on changed verification and affected ontology criteria; links do not demonstrate test execution. |
| MECE and Trace follow-up | Same-document peers and both-direction depth-1 links for `SYSP_REQ_CONTRACT_STATISTICS_SKILL` and `SYSP_VC_ACTOR_SKILLS_PLACEMENT_2` | The unchanged graph has no reported structural findings or unresolved targets. Cross-read `SYSP_VC_CONTRACT_STATISTICS_SKILL_4..5` and the installed CLI criterion against the repaired statistics tests. | The real linked worktree outside the historical namespace now verifies active Git discovery separately from historical selection. The archive/delete and body-only reports and installed CLI checks remain in the final suite. | Structural checks do not prove the realization or its automated coverage. |
| Evidence and executable coverage review | Final tests at `4c42a37`, Tester acceptance at `df71497`, and the two previously surviving controls | Recorded acceptance establishes the runtime budget and strict build, but a passing gate alone cannot show whether the earlier control failures were fixed. Quality repeated focused controls: relocating the six required-link Need IDs outside their warning records now fails all six assertions; suppressing linked-worktree discovery fails the expected `Developer@Crew1` report row. | Both open issues are resolved. The unchanged Markdown walkthroughs and profile sync evidence remain applicable. | Controls changed no tracked files; Quality did not repeat full discovery. |

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | — | — |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

**Decision and evidence:** Accepted by the User on 2026-12-12 (`verificatin-diet approved`) after reviewing Quality@Crew1's `proceed` judgment at `0aa645e` (49 tests in 11.941 s test / 12.169 s wall, strict docs build 0 warnings, 7 domain modules).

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

**Final outcome:** Accepted by the User on 2026-12-12 and squash-integrated into `development` at `bce5193` (`feat: verification-diet`). Consolidated `tests/` from 31 append-only files into 7 domain-focused modules running 49 tests in 11.941 s (12.169 s wall clock), sharpened verification roles and Rule 3 in `docs/coding-guidelines.md`, and synced both shipped Flight Profiles. Checkout statistics generated in `.syspilot/stats/verification-diet-stat.md`; `development` pushed to `origin` and `Crew1`/`development` locks released immediately after this closure commit.
