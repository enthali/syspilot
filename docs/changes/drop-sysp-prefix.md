# Change Contract: drop-sysp-prefix

**Status:** active<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-30<br>
**Assigned crew:** Crew2<br>
**Branch:** feature/drop-sysp-prefix<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-30 03:06 | Project Manager | User | Drafted on `feature/drop-sysp-prefix` from `development` (`848f8bf`). |
| 2026-12-30 03:06 | Project Manager | Architect@Crew2 | User released the Contract (`checked @ ac1f79f`, `autonomous`). Proceed with `Architecture & Specification`. |
| 2026-12-30 03:09 | Architect@Crew2 | Developer@Crew2 | Completed `Architecture & Specification` (`beceaee`): verified 614 built Needs (`610` `SYSP_*`, `ROOT_SYSPILOT`, `AREA_CORE`/`AREA_GENERIC`/`AREA_TOOL_DEV`) with `0` rename collisions, mapped all `79` active files (`57` `.rst`, `18` `.md` excl. `releasenotes.md`, `4` `.py`), and specified negative-guard preservation in `tests/`. Proceed with `Design Review` (one round before `Implementation`). |
| 2026-12-30 03:09 | Developer@Crew2 | Architect@Crew2 | Completed `Design Review` (`none`): atomic 1:1 rename (`SYSP_` → stripped, `ROOT_SYSPILOT` → `ROOT`) across all 79 active files with preserved negative guards is already minimal. Ready for Architect decision before `Infrastructure Impact`. |
| 2026-12-30 03:10 | Architect@Crew2 | Admin@Crew2 | Checked `Design Review` (`checked @ a521c29`): agreed with `none` — the atomic 1:1 rename with preserved negative guards is already minimal. Proceed with `Infrastructure Impact`. |
| 2026-12-30 03:10 | Admin@Crew2 | Developer@Crew2 | Recorded `Infrastructure Impact` (`ac8ecd4`): zero `SYSP_`/`ROOT_SYSPILOT` hits in workflows, scripts, Sphinx configs, Contracts, or `setup-admin.md`; Python is `3.13.14`. Verified exact test-file lines (preserving negative guards) and flagged 3 overlapping `.rst` files with concurrent `Crew1` (`feature/crew-resource-description`) for integration. Proceed with `Implementation`. |
| 2026-12-30 03:16 | Developer@Crew2 | Technical Writer@Crew2 | Completed atomic `Implementation` (`447f2e3`, 81 files): stripped `SYSP_` and renamed `ROOT_SYSPILOT` → `ROOT` across specs, 16 `SKILL.md` files, `docs/change-contract.md`, `docs/namingconventions.md`, and 4 test files (preserving all 4 negative leak guards). Per `Architect@Crew2` `CONSULTRESPOND`, added `id_regex = "^[A-Z0-9_]{4,}"` to both `ontology.toml` files and replaced stripped illustrative examples in `needs_check.rst` with `ACME_` / `ACME_REQ_FOO`. Strict clean build passed (121 sources, 0 warnings, 0 schema warnings, all 5 checks passed) and targeted tests passed (`75 tests in 88.032s`, `OK`). Proceed with `User Documentation` and `Example Sync`. |
| 2026-12-30 03:18 | Technical Writer@Crew2 | Tester@Crew2 | Verified `User Documentation` and `Example Sync` at `447f2e3` with no additional doc edits needed: only the 4 intentional negative leak guards in `tests/` match `SYSP_`/`ROOT_SYSPILOT`, `docs/change-contract.md`, `docs/namingconventions.md`, `profiles/{tool-dev,generic}/skills/*/SKILL.md`, and both `ontology.toml` files are coherent, clean strict build (121 sources, 0 warnings), 49 domain tests OK, and Architect factual review (`CONSULTRESPOND`) passed. Proceed with `Acceptance Testing`. |
| 2026-12-30 03:20 | Tester@Crew2 | Quality@Crew2 | Completed `Acceptance Testing` (`447f2e3`): verified exact 1:1 Need-ID bijection (`development` vs. `HEAD` `needs.json`: `614` -> `614`, `0` collisions, `0` bad IDs/links, `ROOT` tracks all 3 `AREA_*`), all `16` Syspilot `SKILL.md` frontmatter IDs resolve, only the 4 intentional negative leak guards match `SYSP_`/`ROOT_SYSPILOT`, historical files untouched, strict clean docs build passed (121 sources, 0 warnings, schema 0 warnings, all 5 `sphinx-needs` checks passed), and full suite passed (`Ran 95 tests in 68.304s`, `OK`, 0 skips). Ready for Quality review. |
| 2026-12-30 03:22 | Quality@Crew2 | Architect@Crew2 | Confirmed the ID bijection and strict build evidence. Returned for compatibility of the new `ROOT` ID with the shipped Needs Check oracle; an explicit Impact row for `ROOT` is not recognized. |
| 2026-12-30 03:24 | Architect@Crew2 | Developer@Crew2 | Updated `docs/syspilot/tool-dev/skills/needs_check.rst` (`f089911`) to recognize exact `base | head` Need IDs in the `### Impact` table's first column (matching `### Verification`, with no hardcoded `ROOT` ID). Clean strict build passed (0 warnings, 0 schema warnings, all 5 checks passed). Please implement the minimal match in `profiles/tool-dev/skills/syspilot.needs-check/scripts/check_contract_needs.py` plus focused `ROOT` exact-row / omission tests in `tests/test_quality_analyzers.py`, then hand to `Tester@Crew2` for the gate before returning to `Quality@Crew2`. |
| 2026-12-30 03:25 | Developer@Crew2 | Tester@Crew2 | Implemented exact `base | head` Need ID matching in `check_contract_needs.py` (`cdb5119`, no hardcoded `ROOT` ID) and added `ROOT` exact-row (exit `0`) and omitted-`ROOT` (exit `1`) regression tests in `tests/test_quality_analyzers.py`. Targeted suite passed (`16 tests in 21.901s`, `OK`). Proceed with `Acceptance Testing` and the full-suite gate before returning to `Quality@Crew2`. |
| 2026-12-30 03:27 | Tester@Crew2 | Quality@Crew2 | Completed Round 1 `Acceptance Testing` (`cdb5119`): reviewed `f089911` + `cdb5119` diffs (generic `base \| head` exact-ID matching in `### Impact` with zero hardcoded `ROOT`), strict clean docs build passed (121 sources, 0 warnings, schema 0 warnings, all 5 `sphinx-needs` checks passed), and full suite passed (`Ran 95 tests in 73.354s`, `OK`, 0 skips). Ready for Round 2 Quality review. |
| 2026-12-30 03:27 | Quality@Crew2 | Developer@Crew2 | Confirmed literal `ROOT` works and omission fails. Returned the implementation because mixed-case words can falsely count as exact Need IDs. |
| 2026-12-30 03:28 | Developer@Crew2 | Tester@Crew2 | Resolved Round 2 `Implementation` finding (`0ebd52c`): added `a-z` to both lookarounds in `_iter_exact_known_ids` so `projectROOT` and `ROOTcause` no longer match `ROOT`, and added negative controls for both in `tests/test_quality_analyzers.py`. Targeted suite passed (`16 tests in 7.380s`, `OK`). Proceed with `Acceptance Testing` and the full-suite gate. |
| 2026-12-30 03:30 | Tester@Crew2 | Quality@Crew2 | Completed Round 2 `Acceptance Testing` (`0ebd52c`): inspected regex lookaround fix and negative controls (`projectROOT`, `ROOTcause` rejected as `ROOT: impact-omitted-changed-need:`), and passed final full-suite gate (`Ran 95 tests in 65.405s`, `OK`, 0 skips). Ready for Round 3 Quality review. |
| 2026-12-30 03:31 | Quality@Crew2 | Architect@Crew2 | Checked the executable correction and test gate. Returned for a specification-only correction: the new Impact rule does not match Verification for bare IDs. |
| 2026-12-30 03:33 | Architect@Crew2 | Quality@Crew2 | Resolved Round 3 spec-only finding (`6e423e6`): removed the Verification parity claim from `docs/syspilot/tool-dev/skills/needs_check.rst` (stating whole-token `base \| head` lookup applies to `### Impact` only) and updated the `### Impact` row for `check_contract_needs.py`. Filtered clean build passed (0 warnings, 0 schema warnings, all 5 checks passed); `git diff --check` clean. Ready for final Quality check and `User Validation`. |
| 2026-12-30 03:33 | Quality@Crew2 | User | Approved the technical outcome and presented the 614-ID migration, including `ROOT` compatibility, for direct User Validation. |
| 2026-12-30 03:44 | Quality@Crew2 | Project Manager | User directly accepted `348abe5` for integration into `development`. Proceed with `Integration & Closure`. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew2 | Project Manager | held |
| development | Project Manager | not held |

## Intent

**Intent:** Remove the redundant `SYSP_` product prefix from all active Need IDs and rename `ROOT_SYSPILOT` to `ROOT`, as requested by the User for `v0.14.1` so downstream projects adopting or renaming Syspilot specifications do not carry an unnecessary namespace prefix.<br>
**Oracle:** No active specification Need, link, skill frontmatter, active documentation page, or positive test reference carries `SYSP_` or `ROOT_SYSPILOT`; historical records remain unchanged; the strict documentation build, schema validation, all 5 sphinx-needs checks, and full test suite pass with zero collisions.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, Oracle, mode, and feature branch are recorded; User releases the Contract. | User | checked @ ac1f79f |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; available strict build and graph checks pass. | Quality | checked @ 6e423e6 |
| **Design Review** | Developer | One round before `Implementation` (independent of `Infrastructure Impact`, sequential under single-writer `Current responsibility`): `### Design Review` records up to 3 simpler alternatives (or one row reading `"none"` when none are proposed) with what each drops, and Architect records accept/reject decisions with reasons. `n/a (reason)` is reserved for skipping the Goal itself. Exception: checked by Architect rather than Quality. | Architect | checked @ a521c29 |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure and tooling. | Quality | checked @ ac8ecd4 |
| **Implementation** | Developer | Code/templates realize the specification. | Quality | checked @ 0ebd52c |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ 447f2e3 |
| **Example Sync** | Technical Writer | Applicable `profiles/tool-dev/` and `profiles/generic/` artifacts are synchronized within clone-and-own boundaries. | Quality | checked @ 447f2e3 |
| **Acceptance Testing** | Tester | Domain checks, adversarial Markdown walkthroughs, and one full-suite gate prove the outcome. | Quality | checked @ 0ebd52c |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ 348abe5 |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | open |

## Records

### Impact

Impact query: `uv run python .github/skills/syspilot.impact-python/scripts/get_need_links.py ROOT_SYSPILOT --direction in --depth 2 --flat --no-build` (3 Areas + 39 Stories) plus built `needs.json` collision census (**614 total Needs**: `610` `SYSP_*`, `ROOT_SYSPILOT`, `AREA_CORE`, `AREA_GENERIC`, `AREA_TOOL_DEV`; **0 collisions** when stripping `SYSP_` and renaming `ROOT_SYSPILOT` → `ROOT`; **0 embedded** `SYSP_` substrings).

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `ROOT_SYSPILOT` (`docs/syspilot/root.rst` + 3 `AREA_*` `:tracked_by:` lines) | renamed → `ROOT` | Removed redundant product suffix from the single graph root anchor. | `447f2e3` |
| `AREA_CORE`, `AREA_GENERIC`, `AREA_TOOL_DEV` | updated | Already omit `SYSP_`; their `:tracked_by: ROOT_SYSPILOT` updated to `:tracked_by: ROOT`. | `447f2e3` |
| All `610` `SYSP_*` Needs (`39` Stories + all `REQ`/`AC`/`VC`/`DOC` Needs across `56` remaining `.rst` files under `docs/syspilot/`) | renamed (`SYSP_` stripped) | Exact 1:1 bijection verified against `needs.json` (`0` collisions). Covers `core/`, `tool-dev/`, `generic/`, and `documentation/index.rst`. | `447f2e3` |
| *Outside script reach:* `.github/skills/syspilot.{contract-statistics,impact-python,mece,ontology,retro,trace}/SKILL.md` (6 files) | updated | Stripped `SYSP_` from `requirements:` frontmatter references so every ID resolves to the renamed graph. | `447f2e3` |
| *Outside script reach:* `profiles/tool-dev/skills/syspilot.{contract-statistics,impact-python,mece,needs-check,ontology,retro,trace}/SKILL.md` (7 files) and `profiles/generic/skills/syspilot.{contract-statistics,migration-map,retro}/SKILL.md` (3 files) | updated | Stripped `SYSP_` from `requirements:` frontmatter references (`10` profile skill files total). | `447f2e3` |
| *Outside script reach:* `docs/namingconventions.md` | updated | Updated convention templates and examples from `SYSP_<TYPE>_<SLUG>` / `SYSP_<TYPE>_<AREA>_<SLUG>` and `ROOT_SYSPILOT` to `<TYPE>_<SLUG>` / `<TYPE>_<AREA>_<SLUG>` and `ROOT`. | `447f2e3` |
| *Outside script reach:* `docs/change-contract.md` | updated | Updated `SYSP_REQ_CONTRACT_GOALS` → `REQ_CONTRACT_GOALS`. | `447f2e3` |
| *Outside script reach:* `docs/Syspilot Ontology/ontology.toml`, `profiles/tool-dev/ontology/ontology.toml` | updated | Added `id_regex = "^[A-Z0-9_]{4,}"` under `[needs]` per `Architect@Crew2` `CONSULTRESPOND` so 4-character `ROOT` is accepted by Sphinx-Needs (default minimum is 5). | `447f2e3` |
| *Outside script reach:* `tests/test_flight_profiles.py` (2 matches), `tests/test_ontology_and_needs_graph.py` (14 matches), `tests/test_contracts_and_actors.py` (2 matches), `tests/test_quality_analyzers.py` (7 matches) | updated | Updated positive `SYSP_*` / `ROOT_SYSPILOT` references and preserved all 4 negative leak guards per DDR. | `447f2e3` |
| *Outside script reach:* `profiles/tool-dev/skills/syspilot.needs-check/scripts/check_contract_needs.py` | updated (`cdb5119` / `0ebd52c`) | Extended `extract_impact_references` (`_iter_exact_known_ids`) to also recognize exact `base \| head` Need IDs as whole tokens in the `### Impact` table's first column (no hardcoded `ROOT`; `### Verification` behavior unchanged). | `0ebd52c` |
| *Historical records:* `docs/changes/**`, `docs/releases/**`, `docs/releasenotes.md` | unchanged (historical) | Closed historical records remain immutable; this active Contract (`docs/changes/drop-sysp-prefix.md`) retains its recorded IDs. | `beceaee` |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Apply the exact deterministic mapping `ROOT_SYSPILOT` → `ROOT` and leading `SYSP_` → `""` across all `79` active files (`57` `.rst`, `18` `.md` excl. `docs/releasenotes.md`, `4` `.py`) in one atomic `Implementation` commit. | Verified `0` collisions across all `614` built Needs; atomic execution keeps the strict build, `SKILL.md` frontmatter, docs, and tests consistent without half-migrated states. | `beceaee` |
| Keep `AREA_CORE`, `AREA_GENERIC`, `AREA_TOOL_DEV` and the clone-and-own area codes (`TD_`, `GEN_`) unchanged. | Only the redundant `SYSP_` product prefix and `ROOT_SYSPILOT` suffix are removed; `TD_` / `GEN_` remain required to prevent clone-and-own collisions across Flight Profiles. | `beceaee` |
| Leave historical `docs/changes/**`, `docs/releases/**`, and `docs/releasenotes.md` unchanged. | Closed historical records describe the IDs that existed when those Changes and Releases ran. | `beceaee` |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| Input (User, 2026-12-30): remove `SYSP_` across active IDs (`<TYPE>_<SLUG>` / `<TYPE>_<AREA>_<SLUG>`) and rename `ROOT_SYSPILOT` to `ROOT`; ship in `v0.14.1`. | Eliminates redundant product-prefix noise and simplifies downstream derivation/renaming. | `848f8bf` |
| **Negative-guard preservation in `tests/`:** (a) `tests/test_contracts_and_actors.py` role-card and `coding-guidelines.md` guards must still reject leaked Need IDs (replace bare `SYSP_REQ_` / `SYSP_` with regex matching unprefixed IDs such as `r"\b(?:US|REQ|AC|VC|DOC)_[A-Z0-9_]+"`, or retain `SYSP_` alongside it); (b) `tests/test_ontology_and_needs_graph.py` `ontology.md` guard must replace `assertNotIn("SYSP_REQ_", page)` with `assertNotRegex(page, r"\bREQ_[A-Z0-9_]+")`; (c) `tests/test_quality_analyzers.py` keeps `assertNotIn("SYSP_", script_source)` intact as a no-hardcoded-prefix check. | Naive global replacement of `SYSP_` would silently weaken or break negative leak guards. | `beceaee` |
| Add `id_regex = "^[A-Z0-9_]{4,}"` under `[needs]` in both `docs/Syspilot Ontology/ontology.toml` and `profiles/tool-dev/ontology/ontology.toml`; replace stripped illustrative namespace examples in `docs/syspilot/tool-dev/skills/needs_check.rst` with `ACME_` / `ACME_REQ_FOO`. | Sphinx-Needs' default `id_regex` (`^[A-Z0-9_]{5,}`) rejects 4-character `ROOT`; confirmed via `Architect@Crew2` `CONSULTRESPOND`. | `447f2e3` |

### Design Review

| Suggestion | Drops | Architect decision | Reason | Commit |
|---|---|---|---|---|
| none | — | agreed | The atomic 1:1 rename (`SYSP_` → stripped, `ROOT_SYSPILOT` → `ROOT`) across all 79 active files with preserved negative guards is already minimal. | `a521c29` |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| `.github/workflows/`, `.github/instructions/`, `scripts/` | No change | Grep confirmed zero `SYSP_` or `ROOT_SYSPILOT` references. Local `uv run python --version` is `Python 3.13.14` (matches CI `3.13` floor). | — |
| `docs/conf.py`, `docs/docs-build.py`, `docs/test_docs_build.py`, `docs/traceability/`, `docs/Syspilot Ontology/`, `profiles/tool-dev/ontology/` | No change | Grep confirmed zero `SYSP_` or `ROOT_SYSPILOT` references. | — |
| `docs/Syspilot Contracts/`, `profiles/bootstrap.md`, `profiles/{tool-dev,generic}/{contracts,scaffold}/`, `profiles/{tool-dev,generic}/setup-admin.md` | No change | Grep confirmed zero `SYSP_` or `ROOT_SYSPILOT` references (only the `10` profile `SKILL.md` frontmatter files listed in `### Impact` carry `SYSP_` IDs). | — |
| `tests/test_contracts_and_actors.py` (`DOMAIN_TESTS`) | Required follow-up (Developer) | Lines `46` and `709` are negative leak guards; preserve falsifiability against unprefixed IDs per DDR. No change to the closed-world `DOMAIN_TESTS` list. | — |
| `tests/test_flight_profiles.py` | Required follow-up (Developer) | Lines `313` and `1098` assert exact `requirements: [...]` strings; update in the same commit as the `SKILL.md` frontmatter renames. | — |
| `tests/test_ontology_and_needs_graph.py` | Required follow-up (Developer) | Line `177` is a negative leak guard (`assertNotIn("SYSP_REQ_", page)` → unprefixed regex per DDR); lines `455`, `461`, `491–497`, and `503–506` are positive ID assertions to rename. | — |
| `tests/test_quality_analyzers.py` | Required follow-up (Developer) | Line `326` (`assertNotIn("SYSP_", script_source)`) is a negative guard — keep intact; lines `106`, `324`, `821`, `823`, `846`, and `866` are positive fixtures/assertions to rename. | — |
| Concurrent `Crew1` (`feature/crew-resource-description`) | Overlapping `.rst` files (flag for integration) | `Crew1` modifies `docs/syspilot/core/actors/actor_model.rst` (`20` `SYSP_` hits), `docs/syspilot/generic/setup.rst` (`10` hits), and `docs/syspilot/tool-dev/setup.rst` (`154` hits). Whichever branch integrates second must rebase/resolve those three files and ensure no `SYSP_` IDs survive in active specs. `docs/operations.md` and `profiles/*/setup-admin.md` have `0` `SYSP_` hits. | — |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | `get_need_links.py ROOT_SYSPILOT --direction in --depth 2 --flat --no-build`; `needs.json` collision/embedded census; repo-wide grep for `SYSP_\|ROOT_SYSPILOT` (excl. `docs/changes/`, `docs/releases/`, `docs/_build/`) | `614` built Needs (`610` `SYSP_*`, `ROOT_SYSPILOT`, `3` `AREA_*`), `0` collisions, `0` embedded `SYSP_`. Mapped all `79` active files (`57` `.rst`, `18` `.md` excl. `releasenotes.md`, `4` `.py`) and verified exact negative-guard lines in `tests/`. | `beceaee` |
| Developer | `uv run python docs/docs-build.py clean; git diff --check`; `git grep -n -E 'SYSP_\|ROOT_SYSPILOT' -- ':!docs/changes' ':!docs/releases' ':!docs/releasenotes.md' ':!docs/_build'`; `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles tests.test_ontology_and_needs_graph tests.test_quality_analyzers -v` | Strict HTML build passed (121 sources, 0 warnings, schema validation 0 warnings, all 5 `sphinx-needs` checks passed); `git diff --check` clean; `git grep` shows only the 4 intentional negative leak guards in `tests/`; `Ran 75 tests in 88.032s` (`OK`). | `447f2e3` |
| Technical Writer | `git show 447f2e3 -- docs/change-contract.md docs/namingconventions.md "docs/Syspilot Ontology/ontology.toml" profiles/tool-dev/ontology/ontology.toml`; `git grep -n -E 'SYSP_\|ROOT_SYSPILOT' -- ':!docs/changes' ':!docs/releases' ':!docs/releasenotes.md' ':!docs/_build'`; `uv run python docs/docs-build.py clean; uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles; git diff --check`; `CONSULT` factual review by `Architect@Crew2` | Confirmed zero active `SYSP_` / `ROOT_SYSPILOT` hits outside the 4 negative leak guards in `tests/`; reviewed `docs/Syspilot Ontology/ontology.md`, `profiles/tool-dev/ontology/ontology.md`, `docs/customization.md`, and `docs/upgrade.md` (no conflicts); strict build passed (121 sources, 0 warnings, schema 0 warnings, all 5 `sphinx-needs` checks passed); `Ran 49 tests in 8.640s` (`OK`); `git diff --check` clean; `Architect@Crew2` confirmed `447f2e3` (`CONSULTRESPOND`, no additional doc/profile updates required). | `447f2e3` |
| Architect | Round 1 `needs_check.rst` spec fix (`f089911`); `uv run python docs/docs-build.py clean` (filtered); `git diff --check -- docs/syspilot/tool-dev/skills/needs_check.rst` | Specified exact `base | head` Need ID recognition in `### Impact` table's first column (matching `### Verification`, no hardcoded `ROOT`). Clean build passed (`0` warnings, `0` schema warnings, all 5 `sphinx-needs` checks passed); `git diff --check` clean. | `f089911` |
| Tester | `git grep -n -E 'SYSP_\|ROOT_SYSPILOT' -- ':!docs/changes' ':!docs/releases' ':!docs/releasenotes.md' ':!docs/_build'`; historical diff check vs `development`; `ontology.toml` `id_regex` diff; strict 1:1 Need-ID bijection check (`development` `.rst` vs `HEAD` `needs.json`) + `SKILL.md` frontmatter ID check; `uv run python docs/docs-build.py clean; git diff --check`; `uv run python -m unittest discover -s tests -v` | Only the 4 intentional negative leak guards match (`test_contracts_and_actors.py:48,714`, `test_ontology_and_needs_graph.py:177`, `test_quality_analyzers.py:326`). Historical records untouched (`docs/changes/drop-sysp-prefix.md` only). Both `ontology.toml` files add `id_regex = "^[A-Z0-9_]{4,}"`. Bijection: `614` -> `614`, `0` collisions, `0` missing/extra, `0` bad IDs or link values; `ROOT` tracks `['AREA_CORE', 'AREA_GENERIC', 'AREA_TOOL_DEV']`; all `16` Syspilot `SKILL.md` frontmatter IDs resolve (`0` missing). Strict clean HTML build passed (`121` sources, `0` warnings, schema `0` warnings, all 5 `sphinx-needs` checks passed). Full suite `Ran 95 tests in 68.304s` (`OK`, 0 failures, 0 errors, 0 skips). | `447f2e3` |
| Developer | `uv run python -m unittest tests.test_quality_analyzers -v; git diff --check` | `Ran 16 tests in 21.901s` (`OK`); `git diff --check` clean. Round 1 fix verified: `check_contract_needs.py` recognizes exact `base \| head` Need IDs in `### Impact` (e.g., changed `ROOT` with exact Impact row exits `0`; omitted changed `ROOT` exits `1` with `impact-omitted-changed-need`). | `cdb5119` |
| Tester | Round 1 re-verification: inspected `git diff 101ff9b..HEAD -- docs/syspilot/tool-dev/skills/needs_check.rst profiles/tool-dev/skills/syspilot.needs-check/scripts/check_contract_needs.py tests/test_quality_analyzers.py`; `uv run python docs/docs-build.py clean; git diff --check`; `uv run python -m unittest discover -s tests -v` | Confirmed `_iter_exact_known_ids` recognizes exact `base \| head` Need IDs in `### Impact` without hardcoding `ROOT`; regression covers changed `ROOT` exact row (exit `0`) and omitted changed `ROOT` (exit `1` with `impact-omitted-changed-need`). Strict clean HTML build passed (`121` sources, `0` warnings, schema `0` warnings, all 5 `sphinx-needs` checks passed). Full suite `Ran 95 tests in 73.354s` (`OK`, 0 failures, 0 errors, 0 skips). | `cdb5119` |
| Developer | `uv run python -m unittest tests.test_quality_analyzers -v; git diff --check` | `Ran 16 tests in 7.380s` (`OK`); `git diff --check` clean. Round 2 fix verified: `projectROOT` and `ROOTcause` both fail with `ROOT: impact-omitted-changed-need:` (exit `1`) while exact `ROOT` still passes (exit `0`). | `0ebd52c` |
| Tester | Round 2 re-verification: inspected `git diff 7ef7447..HEAD -- profiles/tool-dev/skills/syspilot.needs-check/scripts/check_contract_needs.py tests/test_quality_analyzers.py`; `uv run python -m unittest discover -s tests -v` | Confirmed `a-z` added to both lookarounds in `_iter_exact_known_ids` and negative controls reject `projectROOT` / `ROOTcause` (exit `1` with `ROOT: impact-omitted-changed-need:`). Full suite `Ran 95 tests in 65.405s` (`OK`, 0 failures, 0 errors, 0 skips). | `0ebd52c` |
| Architect | Round 3 spec-only fix (`6e423e6`); `uv run python docs/docs-build.py clean` (filtered); `git diff --check -- docs/syspilot/tool-dev/skills/needs_check.rst` | Removed Verification parity claim from `### Impact` bare-ID rule in `needs_check.rst` (states whole-token `base \| head` lookup applies to `### Impact` only). Clean build passed (`0` warnings, `0` schema warnings, all 5 `sphinx-needs` checks passed); `git diff --check` clean. | `6e423e6` |
| User | Direct validation in the Quality chat of the 614-ID migration, exact `ROOT` Impact matching, and recorded build and test results. | Accepted for integration into `development`. | `348abe5` |

### Quality Review

- Independently verified the 614-ID bijection from base sources to the built graph and resolution of shipped skill requirements. Specification diffs match the mechanical rename except the two intentional namespace examples in `needs_check.rst`.
- Same-document MECE examined all 614 current Needs; 115 roots had no peers and structured coverage data was unavailable. Bidirectional depth-1 Trace reached all 614 Needs with no unresolved targets. These structural checks do not prove that downstream tools can interpret the renamed IDs.
- The recorded 95-test gate covers `447f2e3`. A focused check of the shipped Needs Check script using the actual Core ontology and a changed `ROOT` with an explicit Impact row reproduced `impact-omitted-changed-need`.

- Round 2 focused MECE and bidirectional depth-1 Trace covered `ROOT` and `REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK`. Neither had same-document peers or structured coverage data; Trace reached neighborhoods of four and five Needs respectively without unresolved targets. The full 95-test gate covered `cdb5119`; direct checker probes exposed the token-boundary case below.

- Round 3 changed no Need or links, so the prior MECE and Trace results still apply. Independent probes confirmed literal and punctuated `ROOT`, rejected omission, mixed-case substrings and path lookalikes, and preserved wildcard behavior. Tester's final 95-test gate covers `0ebd52c`.

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 4 | approved | Technical Goals | Quality | The spec now scopes exact snapshot-ID recognition to Impact, and the Impact record states that Verification is unchanged. The final correction only changes Need prose, not IDs, links, code or tests, so prior MECE/Trace and the 95-test gate remain applicable. Architect's strict documentation and graph checks passed on the corrected specification. No technical findings remain open. | `6e423e6` |
| 3 | minor | Architecture & Specification | Architect | The new Impact wording in `needs_check.rst` claims parity with Verification, but only Impact adds a standalone snapshot-ID lookup. With declared prefix `VC_`, a changed verified VC `CHECK` explicitly named in both tables is covered in Impact but reported as not named in Verification; `VC_CHECK` passes. `ROOT` has no Verification status rule, so this does not block the rename mechanically. Correct the new wording and current Impact record; leave baseline Verification behavior outside this Change. Coding guideline 2 applies: the new interface description misstates behavior. | `resolved @ 6e423e6` |
| 3 | — | Architecture & Specification | Quality | Look-back: Independent review confirmed the original root cause was prefix-derived extraction missing bare `ROOT`. Keep the generic Impact fix and negative tests; remove the new parity claim rather than expanding Verification's status gates. | `0ebd52c` |
| 3 | resolved | Implementation, Acceptance Testing | Quality | The executable portions of the Round 1 and Round 2 findings are resolved: explicit `ROOT` is recognized, omission is reported, and attached lowercase text on either side does not count. | `0ebd52c` |
| 2 | major | Implementation, Acceptance Testing | Developer | The newly added known-ID extraction does not enforce whole-token matching next to lowercase letters. With `ROOT` changed, an Impact row containing only `projectROOT` or only `ROOTcause` incorrectly passes `verification-only`, just like an explicit `ROOT` row. This hides an omitted changed Need. Enforce exact token matching and add negative controls for attached lowercase text on either side while preserving punctuation and existing wildcard behavior. Coding guideline 1 applies: the current tests do not distinguish exact matching from substring coverage. | `cdb5119` |
| 1 | major | Architecture & Specification, Implementation, Acceptance Testing | Architect | Renaming `ROOT_SYSPILOT` to `ROOT` makes the root unreportable by exact ID in the shipped Needs Check oracle. Both ontologies retain the declared `ROOT_` prefix, and `check_contract_needs.py` only extracts IDs with a declared prefix and trailing characters; even an explicit `ROOT` Impact row is ignored. Preserve the User-approved root name and settle compatibility with the generic checker without hardcoding Syspilot's ID. Verify a changed `ROOT` with an exact row succeeds and omission still fails, alongside existing namespace and wildcard checks. Coding guideline 1 applies to the missing verification of the renamed graph's consumer. | `447f2e3` |
