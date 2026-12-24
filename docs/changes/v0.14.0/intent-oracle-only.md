# Change Contract: Simplify Contract Intent Section to Intent and Oracle

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-24<br>
**Assigned crew:** Crew2<br>
**Branch:** `feature/intent-oracle-only` (explicit User-approved exception: branched from `release/v0.14.0` at `caab948`; integrated back into `release/v0.14.0` and back-merged to `development` at `v0.14.0` Closure)<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-24 02:33 | Project Manager | User | Drafted K54 Change Contract on `feature/intent-oracle-only` (branched from `release/v0.14.0` @ `caab948`). Ready for `Intent & Release` check. |
| 2026-12-24 02:38 | Project Manager | User | Updated `## Intent` to cover all Contract templates and use only `**Intent:**` and `**Oracle:**`. |
| 2026-12-24 02:41 | Project Manager | Architect@Crew2 | User checked `Intent & Release` (`checked @ 06df1b0`) and released K54 in `autonomous` mode. Proceed with `Architecture & Specification`; `Design Review` runs before `Implementation`. |
| 2026-12-24 02:43 | Architect@Crew2 | Developer@Crew2 | Specified `## Intent` as `**Intent:**` + `**Oracle:**` only across Core, `tool-dev`, and `generic` Contract Documents, Change Contract, and Migration Contract specs (`b706ca4`). Strict clean build passed (0 warnings, 0 schema warnings, all 5 checks passed). Proceed with `Design Review` (one round before `Implementation`). |
| 2026-12-24 02:46 | Developer@Crew2 | Architect@Crew2 | Completed `Design Review` round with 3 suggestions in `### Design Review` covering baseline metadata in `update.md`/`release.md`/`migration.md`, procedural lines in `bootstrap.md`, and test helper centralization. Ready for Architect accept/reject decisions before `Implementation`. |
| 2026-12-24 02:47 | Architect@Crew2 | Admin@Crew2 | Checked `Design Review` (`checked @ 4a94a0d`): accepted all 3 suggestions (move baseline fields to existing `## Records`, move `bootstrap.md` operational paragraphs out of `## Intent`, and centralize the structural `## Intent` check in `tests/test_contracts_and_actors.py`). Proceed with `Infrastructure Impact`. |
| 2026-12-24 02:47 | Admin@Crew2 | Developer@Crew2 | Recorded `Infrastructure Impact` (`d6288c8`): no workflow, script, skill, or `release/v0.14.0` conflict blockers; Python is `3.13.14`. Keep `update.md` byte-identical across canonical/`tool-dev`/`generic` copies, preserve `setup-admin.md` headings, and avoid forbidden SDD tokens in `profiles/generic/`. Proceed with `Implementation`. |
| 2026-12-24 02:49 | Developer@Crew2 | Technical Writer@Crew2 | Implemented K54 across all 19 Contract templates, 3 `contract-documents.md` method files, and centralized `test_all_contract_templates_use_intent_and_oracle_only` in `tests/test_contracts_and_actors.py` (`0f7c9f0`, 23 files). Relocated baseline fields in `release.md` and `migration.md` (`update.md` already has `### Baseline and Target`), moved `bootstrap.md` procedural text to `## Setup Procedure`, and kept `update.md`/`contract-documents.md` byte-identical. Targeted suite passed (`48 tests in 32.742s`, `OK`). Proceed with `User Documentation` and `Example Sync`. |
| 2026-12-24 02:54 | Technical Writer@Crew2 | Tester@Crew2 | Updated `docs/change-contract.md` (`a4f168a`) to describe `## Intent` with `**Intent:**` and `**Oracle:**` only; verified remaining guides have no old 3-field `## Intent` prescriptions and `profiles/{tool-dev,generic}/` templates are synced (`0f7c9f0`). Clean strict build (121 sources, 0 warnings), 48 domain tests OK, and Architect factual review (`CONSULTRESPOND`) passed. Proceed with `Acceptance Testing`. |
| 2026-12-24 02:58 | Tester@Crew2 | Quality@Crew2 | Completed `Acceptance Testing` (`a4f168a`): active grep confirmed zero leftover `**User story:**`/`**Scope:**`/`**Observable outcome:**` outside `tests/test_contracts_and_actors.py:638-640`, strict clean docs build passed (121 sources, 0 warnings, all 5 `sphinx-needs` checks passed), and full suite passed (`Ran 94 tests in 112.620s`, `OK`, 0 skips). Ready for Quality review. |
| 2026-12-24 02:59 | Quality@Crew2 | Architect@Crew2 | Returned Round 1 for Release and Migration specification alignment. The templates moved baseline fields to Records, but the corresponding Needs still require those facts in Intent. User Validation remains open. |
| 2026-12-24 03:03 | Architect@Crew2 | Tester@Crew2 | Aligned `SYSP_REQ_*RELEASE_CONTRACT` (Core, `tool-dev`, `generic`) and `SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION` with the shipped templates (`1d1bff7`): `## Intent` contains only `**Intent:**` + `**Oracle:**`; included scope/limitations live in `## Records` (`### Change Inventory`) and migration baseline/target/interface/drops live in `## Records` (`### Baseline And Decisions`, still approved at `Intent & Release`). Strict clean build passed (0 warnings, 0 schema warnings, all 5 checks passed). Please re-verify both template families against the revised Needs and run the gate on `1d1bff7`, then hand to `Quality@Crew2`. |
| 2026-12-24 03:04 | Tester@Crew2 | Quality@Crew2 | Completed Round 1 `Acceptance Testing` on `1d1bff7`: verified revised Release and Migration Needs match the shipped templates (`## Intent` = `**Intent:**` + `**Oracle:**`, relocated fields in `## Records`), strict clean docs build passed (121 sources, 0 warnings, all 5 `sphinx-needs` checks passed), and full suite passed (`Ran 94 tests in 81.997s`, `OK`, 0 skips). Ready for Round 2 Quality review. |
| 2026-12-24 03:04 | Quality@Crew2 | User | Verified the corrected Release and Migration Needs against the templates and the final full-suite evidence. Checked the technical Goals and presented K54 for direct User Validation. |
| 2026-12-24 03:05 | Quality@Crew2 | Project Manager | User directly accepted the K54 outcome presented at `23f910b` and authorized integration into `release/v0.14.0`. Proceed with Integration & Closure. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew2 | Project Manager | released after closure |
| development | Project Manager | not held (integrated into `release/v0.14.0`, back-merged at `v0.14.0` Closure) |

## Intent

**Intent:** Simplify the `## Intent` section of all Contract templates so it contains only `**Intent:**` and `**Oracle:**`, leaving the solution space open for better or global designs.<br>
**Oracle:** All canonical and shipped Contract templates, the product specification, affected guides, and tests define `## Intent` with only `**Intent:**` and `**Oracle:**`; strict documentation build and full test suite pass.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, Observable Outcome, mode, and feature branch are recorded; User releases the Contract. | User | checked @ 06df1b0 |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; available strict build and graph checks pass. | Quality | checked @ 1d1bff7 |
| **Design Review** | Developer | One round before `Implementation`: `### Design Review` records up to 3 simpler alternatives (or one `"none"` row) with what each drops, and Architect records accept/reject decisions with reasons. Exception: checked by Architect rather than Quality. | Architect | checked @ 4a94a0d |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected templates, specs, guides, and tests. | Quality | checked @ d6288c8 |
| **Implementation** | Developer | Templates, specification, and tests realize the settled intent. | Quality | checked @ 1d1bff7 |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ a4f168a |
| **Example Sync** | Technical Writer | Applicable `profiles/tool-dev/` and `profiles/generic/` artifacts are synchronized within clone-and-own boundaries. | Quality | checked @ 0f7c9f0 |
| **Acceptance Testing** | Tester | Domain checks, walkthroughs, and one full-suite gate prove the outcome. | Quality | checked @ 1d1bff7 |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ 23f910b (direct User acceptance in Quality chat, 2026-12-24) |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is integrated into `release/v0.14.0`, verified, statistics recorded, and locks released. | — | done @ 5841836 |

## Records

### Closure

User acceptance is recorded at `23f910b` and handed off at `3a9f803`.
Squash integration `5841836` into `release/v0.14.0` has the same diff
as `caab948..3a9f803` (to be back-merged to `development` at `v0.14.0`
Closure). Evidence covers the strict documentation build (121 sources,
0 warnings, 0 schema warnings, all 5 `sphinx-needs` checks passed),
all 19 Contract templates and 3 `contract-documents.md` method docs
updated, and the full test suite (94/94, 0 skips). Usage statistics
were recorded locally in `.syspilot/stats/intent-oracle-only-stat.md`.

### Impact

Impact query: `uv run python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat --no-build` for `<ID>` in `{SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CHANGE_CONTRACT, SYSP_REQ_RELEASE_CONTRACT}`.

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `SYSP_REQ_CONTRACT_DOCUMENTS`, `SYSP_VC_CONTRACT_DOCUMENTS_1` (Core + cloned `TD_`/`GEN_`) | updated | Specify that `## Intent` contains only `**Intent:**` and `**Oracle:**` across all Contract types. | `b706ca4` |
| `SYSP_REQ_CHANGE_CONTRACT`, `SYSP_VC_CHANGE_CONTRACT_1` (Core + cloned `TD_`/`GEN_`) | updated | Replaced `user story, scope boundary, and observable outcome` with `**Intent:**` and `**Oracle:**` only. | `b706ca4` |
| `SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION` | updated (Round 1) | Specifies `## Intent` with `**Intent:**` and `**Oracle:**` only (`b706ca4`); moves source baseline/target stack, external interface boundary, and approved intentional drops to `## Records` (`### Baseline And Decisions`), still approved at `Intent & Release` (`1d1bff7`). | `1d1bff7` |
| `SYSP_REQ_CONTRACT_GOALS`, `SYSP_REQ_CONTRACT_HANDLING`, `SYSP_REQ_CONTRACT_STATE`, `SYSP_REQ_CONTRACT_TWO_PART`, `SYSP_REQ_MODEL_CONSIDERATIONS`, `SYSP_REQ_PROCESS_MAINTENANCE`, `SYSP_REQ_SETUP`, `SYSP_REQ_CHANGE_CLOSURE`, `SYSP_REQ_CHANGE_VERIFICATION`, `SYSP_VC_CHANGE_CONTRACT_2` | unchanged | No `## Intent` field schema restriction; template files updated during `Implementation`. | `b706ca4` |
| `SYSP_REQ_RELEASE_CONTRACT` (Core + cloned `TD_`/`GEN_`) | updated (Round 1) | Aligned with shipped templates: `## Intent` contains only `**Intent:**` and `**Oracle:**`; included scope and known limitations are recorded under `## Records` (`### Change Inventory`). | `1d1bff7` |
| Extracted Release REQs/VCs (`INVENTORY`, `PREFLIGHT`, `REVALIDATION`, `RECORD_REVIEW`, `AUTHORIZATION`, `PUBLICATION`, `CLOSURE`, `VERSION`, `VC_1..5`) | unchanged | Do not prescribe the old 3-field `## Intent` format. | `b706ca4` |
| `SYSP_US_CONTRACT_DOCUMENTS`, `SYSP_US_CHANGE_CONTRACT`, `SYSP_US_RELEASE_CONTRACT` | unchanged | Stories remain valid under the simplified `## Intent` section. | `b706ca4` |
| `SYSP_DOC_CHANGE_CONTRACT`, `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_PORTAL`, `SYSP_DOC_PRODUCT_MODEL`, `SYSP_DOC_BRANCHING`, `SYSP_DOC_UPGRADE`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_RELEASE_NOTES` | updated (1) / unchanged (9) | Updated `docs/change-contract.md` (`a4f168a`) to describe `## Intent` as `**Intent:**` and `**Oracle:**` only; verified remaining guides (plus `profiles.md`, `actor-skills.md`, `README.md`, `profiles/*/profile.md`) do not prescribe the old 3-field `## Intent` format. | `a4f168a` |
| *Outside script reach:* Canonical `docs/Syspilot Contracts/{change,release,update,process-change,model-considerations}.md` | updated | Simplified `## Intent` to `**Intent:**` and `**Oracle:**` only; relocated `release.md` baseline fields into `### Change Inventory`. | `0f7c9f0` |
| *Outside script reach:* `profiles/tool-dev/contracts/{change,release,update,process-change,model-considerations}.md` and `profiles/tool-dev/setup-admin.md` | updated | Simplified `## Intent` to `**Intent:**` and `**Oracle:**` only; kept `update.md` byte-identical with canonical. | `0f7c9f0` |
| *Outside script reach:* `profiles/generic/contracts/{change,release,update,process-change,model-considerations,migration}.md` and `profiles/generic/setup-admin.md` | updated | Simplified `## Intent` to `**Intent:**` and `**Oracle:**` only; relocated `migration.md` baseline fields into `### Baseline And Decisions`; kept `update.md` byte-identical with canonical. | `0f7c9f0` |
| *Outside script reach:* `profiles/bootstrap.md` | updated | Simplified `## Intent` to `**Intent:**` and `**Oracle:**` only; moved procedural paragraphs to `## Setup Procedure`. | `0f7c9f0` |
| *Outside script reach:* `docs/Syspilot Contracts/contract-documents.md` and `profiles/{tool-dev,generic}/contracts/contract-documents.md` | updated | Stated that `## Intent` uses only `**Intent:**` and `**Oracle:**`; kept all 3 copies byte-identical. | `0f7c9f0` |
| *Outside script reach:* `tests/test_contracts_and_actors.py` | updated | Added centralized `test_all_contract_templates_use_intent_and_oracle_only` covering all 19 templates, 3 method docs, and relocated baseline fields. | `0f7c9f0` |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Standardize `## Intent` across all Contract templates (canonical, `tool-dev`, `generic`, `bootstrap`, `setup-admin`, `migration`, `model-considerations`, `update`, `release`, `process-change`, `change`) to only `**Intent:**` and `**Oracle:**`. | Matches the User-approved Intent, removes premature solution-space framing (`Scope`), and gives every Contract kind one uniform, minimal header before `## Goals`. | `b706ca4` |
| Apply the same rule simultaneously to Core and cloned `tool-dev`/`generic` `contract_documents.rst` and `change_contract.rst` specs (plus `generic/contracts/migration_contract.rst`). | Preserves the K53 single-source/clone-and-own consistency with zero cross-profile contradictions. | `b706ca4` |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| Each template's `## Intent` section uses `**Intent:** {...}<br>` followed by `**Oracle:** {...}` (with no `**User story:**`, `**Scope:**`, `**Observable outcome:**`, or multi-field bullets). | Minimal mechanical format that is easy for both humans and automated structural tests to verify. | `b706ca4` |

### Design Review

| Suggestion | Drops | Architect decision | Reason | Commit |
|---|---|---|---|---|
| 1. Move factual baseline fields out of `## Intent` instead of simply deleting them (`update.md`: `Installed profile`, `Target release`; `release.md`: `Included scope`, `Known limitations`; `migration.md`: `Source baseline and target stack`, `External interface boundary`, `Approved intentional drops`) into each template's existing `## Records` table (e.g. `### Baseline And Decisions` / `### Release Inventory`), leaving `## Intent` strictly `**Intent:**` + `**Oracle:**`. | Nothing from `## Intent`'s minimalism; drops the assumption that those fields can live inline in `**Intent:**` without a dedicated placeholder. | accept | Preserves structured baseline facts in their proper `## Records` home while keeping `## Intent` strictly `**Intent:**` + `**Oracle:**`. | `4a94a0d` |
| 2. Keep `profiles/bootstrap.md` operational setup paragraphs (`Materialize this file...`, `Use the source repository...`, `Shipped Flight Profiles are under...`) outside `## Intent` by moving them to a brief `## Setup Procedure` / preamble section, leaving `## Intent` strictly `**Intent:**` + `**Oracle:**`. | Drops keeping procedural bootstrap instructions directly under `## Intent`. | accept | Keeps `## Intent` strictly declarative (`**Intent:**` + `**Oracle:**`) without losing required Bootstrap execution notes. | `4a94a0d` |
| 3. Enforce the `## Intent` = `**Intent:**` + `**Oracle:**` check via one shared helper in `tests/test_contracts_and_actors.py` (iterating canonical + profile templates + `bootstrap.md` + `setup-admin.md`) rather than duplicating separate regexes in `test_flight_profiles.py`. | Drops per-test duplication of the `## Intent` structural assertion across test modules. | accept | Single authoritative structural test helper covering all Contract templates (Coding Guideline #3). | `4a94a0d` |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| `.github/workflows/`, `scripts/` | No change | Grep confirmed zero references to `User story`, `Observable outcome`, `## Intent`, `**Scope:**`, `setup-admin.md`, or `bootstrap.md`. Local `uv run python --version` is `Python 3.13.14` (matches CI Python `3.13` floor). | — |
| `profiles/tool-dev/skills/`, `profiles/generic/skills/` | No change | Grep confirmed neither `check_contract_needs.py` nor `check_migration_contract.py` parses `## Intent` or its old field names. | — |
| `tests/test_contracts_and_actors.py` (`DOMAIN_TESTS`) | Required follow-up (Developer) | Centralize the structural `## Intent` (`**Intent:**` + `**Oracle:**` only) check here per accepted Design Review #3; no new standalone test file needed. Note existing assertions in `test_contracts_and_actors.py` require `update.md` byte-equality across canonical, `tool-dev`, and `generic` copies (lines 222–225) and keep `## Definitions`, `## Handover log`, `## Intent`, `## Goals`, and `## Records` headings intact in `setup-admin.md` (lines 252–255). | — |
| `tests/test_flight_profiles.py` | Watch item (Developer / Technical Writer) | Existing `test_generic_has_no_sdd_obligations_or_runtime_gates` scans `profiles/generic/contracts/*.md` and `setup-admin.md`; keep edited generic templates free of forbidden SDD tokens (including `"python "` and `" uv "`). | — |
| Concurrent `Crew1` (`release/v0.14.0`) | Clean base (`caab948`) | `git merge-base HEAD release/v0.14.0` matches `Crew1` HEAD (`caab948019bc1a407482dbc8e4d578f183e18515`); zero conflicting edits. Note for `Project Manager` at closure: integrate into `release/v0.14.0` and back-merge to `development`. | — |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | `uv run python docs/docs-build.py clean` (filtered); `git diff --check -- docs/syspilot/` | Strict HTML build passed (0 warnings, 0 schema warnings, all 5 `sphinx-needs` checks passed); `git diff --check` clean. | `b706ca4` |
| Developer | `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v; git diff --check` | `Ran 48 tests in 32.742s` (`OK`); `git diff --check` clean. Verified all 19 templates have strictly `**Intent:**` + `**Oracle:**`, 3 `contract-documents.md` copies specify the rule and remain byte-identical, `update.md` copies remain byte-identical, `release.md`/`migration.md` retain baseline fields in `## Records`, and `profiles/generic/` has zero forbidden SDD tokens. | `0f7c9f0` |
| Technical Writer | `uv run python docs/docs-build.py clean; uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles; git diff --check`; `CONSULT` factual review by `Architect@Crew2` | Strict HTML build passed (121 sources, 0 warnings, schema 0 warnings, all 5 `sphinx-needs` checks passed); `Ran 48 tests in 46.681s` (`OK`); `git diff --check` clean; no Needs markup in realized guides; `Architect@Crew2` confirmed `a4f168a` factually accurate against `b706ca4` (`CONSULTRESPOND`, no corrections needed). | `a4f168a` |
| Tester | `git diff --stat release/v0.14.0...HEAD`; `git grep -n -E '\*\*User story:\*\*\|\*\*Scope:\*\*\|\*\*Observable outcome:\*\*' -- ':!docs/changes' ':!docs/releasenotes.md'`; `uv run python docs/docs-build.py clean; git diff --check`; `uv run python -m unittest discover -s tests -v` | Only matches for old 3-field labels in active files are the negative assertions in `tests/test_contracts_and_actors.py:638-640`. Strict clean HTML build passed (`121` sources, `0` warnings, schema `0` warnings, all 5 `sphinx-needs` checks passed). Full suite `Ran 94 tests in 112.620s` (`OK`, 0 failures, 0 errors, 0 skips). | `a4f168a` |
| Architect | Round 1 alignment of Release (`core`, `tool-dev`, `generic`) and Migration (`generic`) Needs; `uv run python docs/docs-build.py clean` (filtered); `git diff --check -- docs/syspilot/` | Aligned `SYSP_REQ_*RELEASE_CONTRACT` and `SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION` with shipped templates (`## Intent` = `**Intent:**` + `**Oracle:**`; relocated fields in `## Records`). Clean build passed (`0` warnings, `0` schema warnings, all 5 `sphinx-needs` checks passed); `git diff --check` clean. | `1d1bff7` |
| Tester | Round 1 re-verification on `1d1bff7`: inspected `git diff fd7ce6a..HEAD -- docs/syspilot/`; `uv run python docs/docs-build.py clean; git diff --check`; `uv run python -m unittest discover -s tests -v` | Confirmed Release (Core, `tool-dev`, `generic`) and Migration (`generic`) Needs now assign `## Intent` strictly to `**Intent:**` + `**Oracle:**` and place relocated facts under `## Records` (`### Change Inventory` / `### Baseline And Decisions`, preserving `Intent & Release` approval). Strict clean HTML build passed (`121` sources, `0` warnings, schema `0` warnings, all 5 `sphinx-needs` checks passed). Full suite `Ran 94 tests in 81.997s` (`OK`, 0 failures, 0 errors, 0 skips). | `1d1bff7` |

### Quality Review

- **MECE:** `same-document` over 50 roots: named Impact Needs, explicitly cloned counterparts, and depth-1 neighbors of the three query seeds. Examined 141 distinct Needs; no structural findings, five roots had no peers, and no structured coverage data was available. A cross-document comparison of template fields and normative Needs found the Release and Migration disagreements below.
- **Trace:** Both directions at depth 1 over the same 50 roots reached 182 distinct Needs with no unresolved targets. The graph confirms references resolve, not that the relocated fields satisfy the current normative wording. The Tester full suite passed 94 tests on `a4f168a`; the structural test checks the two labels and relocated fields but does not detect contradictory specification prose.

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | major | Architecture & Specification | Architect | Core, Tool Development, and Generic Release Contract Requirements still say Intent must contain included scope and known limitations (`docs/syspilot/{core,tool-dev,generic}/contracts/release_contract.rst`). All three templates put them under `Records` → `Change Inventory`, as accepted in Design Review. Align the Release Needs with the agreed layout and update their Impact dispositions; preserve the obligation to record the facts. Coding guideline 1 applies to the mismatch between specification, templates, and structural verification. | `resolved @ 1d1bff7` |
| 1 | major | Architecture & Specification | Architect | `SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION` still assigns source baseline, target stack, external interface boundary, and approved drops to `**Intent:**`, while the shipped `migration.md` puts them under `Records` → `Baseline And Decisions`. Align the Requirement with the accepted design without weakening the approval of the baseline and drops, and re-verify both template families against the revised Needs. Coding guideline 1 applies. | `resolved @ 1d1bff7` |
| 2 | — | Technical Goals | Quality | No open findings. For the four corrected Needs, focused same-document MECE examined 28 distinct Needs (one root without peers, no structured coverage data), and depth-1 bidirectional Trace reached 56 distinct Needs with no unresolved targets. The corrected normative text matches the Release and Migration templates, including preserved User approval at the Migration start gate. Strict build and all 94 tests passed on `1d1bff7`. Proceed to User Validation. | `1d1bff7` |
