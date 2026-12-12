# Change Contract: generic-migration-contract

**Status:** closed<br>
**Process:** docs/Syspilot Contracts/change.md. Read it first; its rules apply to this Contract.<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-12<br>
**Assigned crew:** Crew2<br>
- **Operation Mode**: autonomous (with initial interactive design clarification between User and `Architect@Crew2`)

- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.

## Handover log

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-12 | 17:26 | Project Manager | Architect@Crew2 | User approved Contract release (`autonomous`, with initial interactive design clarification between User and `Architect@Crew2` before locking the specification); handing over on `Crew2`. |
| 2026-12-12 | 17:40 | Architect@Crew2 | Technical Writer@Crew2 | Completed interactive design clarification with User, updated `docs/syspilot/profiles/generic/index.rst` (`SYSP_REQ_PROFILE_GENERIC_MIGRATION` and `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP` plus package/setup updates), verified clean strict build + MECE/Trace (`0` findings), and handing over for `profiles/generic/` Contract, seed, and profile-card authoring before `Developer@Crew2`. |
| 2026-12-12 | 17:46 | Technical Writer@Crew2 | Developer@Crew2 | Created `profiles/generic/contracts/migration.md` and updated `profiles/generic/profile.md`, `contracts/index.md`, and `seeds/{Architect,Developer,Quality,index}.md` per `SYSP_REQ_PROFILE_GENERIC_*`; Architect factual review (`CONSULTRESPOND` + 3 alignments applied), forbidden-term grep, and clean Sphinx build (0 warnings) pass. |
| 2026-12-12 | 17:49 | Developer@Crew2 | Tester@Crew2 | Added the clean-room `syspilot.migration-map` Actor-Skill, Generic Setup wiring, and 11 focused CLI/structure tests; dedicated tests and strict documentation build pass, so executable behavior and profile invariants are ready for acceptance verification. |
| 2026-12-12 | 17:51 | Tester@Crew2 | Quality@Crew2 | Verified 11/11 focused executable tests, strict docs (0 warnings), clean MECE/Trace, an installed-skill run from an unrelated cwd, and all five adversarial Migration Contract walkthrough branches. |
| 2026-12-12 | 17:53 | Quality@Crew2 | Developer@Crew2 | Quality found reproducible CLI defects and verification gaps; returning for remediation before User validation. |
| 2026-12-12 | 17:55 | Developer@Crew2 | Tester@Crew2 | Reworked Tarjan SCC and wave traversal iteratively for deep graphs, escaped Markdown table cells, and added structural Migration/Setup tests; 14 focused tests, compilation, strict docs, and whitespace checks pass. |
| 2026-12-12 | 17:57 | Tester@Crew2 | Quality@Crew2 | Re-ran 14/14 focused acceptance and strict docs; added separate executable evidence for oracle self-qualification and post-qualification defective-port rejection, with the PM-coordinated legacy suite left untouched. |
| 2026-12-12 | 20:07 | Quality@Crew2 | Developer@Crew2 | Project Manager merged the consolidated test base; three suite reconciliation items remain open. |
| 2026-12-12 | 20:09 | Developer@Crew2 | Tester@Crew2 | Updated Generic Contract inventory and seed-skill expectations, folded migration regressions into `tests/test_flight_profiles.py`, removed the eighth standalone module, and passed 29/29 consolidated profile/Contract tests. |
| 2026-12-12 | 20:11 | Tester@Crew2 | Quality@Crew2 | Ran the single repository full-suite gate: `unittest discover -s tests -v` passed all 63 tests in 23.435 seconds; consolidated blocker cleared. |
| 2026-12-12 | 20:13 | Quality@Crew2 | User | Quality recorded `proceed` with no open issues and communicated the evidence directly to Project Manager; User validation is pending. |
| 2026-12-12 | 20:20 | User | Project Manager | User accepted the verified outcome (`Approved`); Project Manager proceeds to statistics, squash-integration, and closure. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew2 | Project Manager | released |
| development | Project Manager | released |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User directed on 2026-12-12 building a clean-room Syspilot-native **Migration Contract** inside `profiles/generic/` under Syspilot's own MIT License (preserving `Co-authored-by: Dr. Hubertus Becker <hubertus@hubertusbecker.com>` at integration)

### Goal

Add a clean-room, Syspilot-native optional **Migration Contract** (`profiles/generic/contracts/migration.md`) and a lean Actor-scoped dependency-order helper skill (`profiles/generic/skills/syspilot.migration-map/`) to the **Generic Flight Profile** (`profiles/generic/`), licensed under Syspilot's own MIT License:
1. **Syspilot-native two-part Migration Contract (`profiles/generic/contracts/migration.md`):**
   - Follows Syspilot's two-part Contract standard (`Part 1` durable process rules + slim `Part 2` runtime tracking template with `**Process:**`, `**Assigned crew:**`, and `## Resources`).
   - Uses the eight existing Syspilot roles with clear artifact ownership rather than a rigid 8-gate workflow policeman:
     - **Research:** Feasibility assessment (source census, portable-test count, rough effort band, intentional drops, and verdict: migrate / do not migrate / build oracle first).
     - **Tester:** Behavioral Oracle / Differential Judge (mechanical test harness comparing original and port over the same external interface, supporting byte-capable inputs/arguments, validated against the original and intentionally defective variants, plus explicit accepted divergences).
     - **Architect:** Target architecture, translation policy & dependency map (target layout, library/ecosystem replacements, handling of constructs without direct equivalents, and batch order using `syspilot.migration-map`).
     - **Developer:** Incremental port in dependency order, clean build, parity fixes, and post-parity cleanup of deferred markers.
     - **Technical Writer:** User-facing documentation for the ported target (optional/tailorable).
     - **Quality:** Holistic independent verification of behavioral parity, evidence completeness, and open issues (`proceed`).
     - **User & Project Manager:** `Contract release`, key User decision gates (e.g., proceed after feasibility/oracle, accepted divergences, final `User validation`), and `Closure` (including `syspilot.contract-statistics`).
2. **Clean-room Actor-scoped skill (`profiles/generic/skills/syspilot.migration-map/`):**
   - Standard-library Python script (`migration_map.py`) computing deterministic topological migration batches (Tarjan SCCs for cycles), source-to-target manifest mapping, and disk completion status (`done` / `missing` / `empty`), resolving paths from `Path.cwd()` (with optional `--project-root`).
   - Installed into `<jarvis-actors-folder>/skills/syspilot.migration-map/` (never `.github/skills/`) and referenced via `{skills relpath}` in the relevant `profiles/generic/seeds/` starter seeds when the profile is installed.
3. **Profile integration & lean verification:**
   - Wire `migration.md` and `syspilot.migration-map` into `profiles/generic/profile.toml`, `profiles/generic/profile.md`, `profiles/generic/contracts/index.md`, `profiles/generic/setup-admin.md`, and `docs/syspilot/profiles/generic/index.rst`.
   - Add lean, fast tests to the durable flight-profile domain module (`tests/test_flight_profiles.py`) testing executable `migration_map.py` behavior and `profiles/generic/` structural invariants without brittle Markdown-prose substring assertions.

### Value

Projects adopting the ontology-free **Generic Flight Profile** gain a clean, idiomatic, MIT-licensed Syspilot Migration Contract that uses the original program as a behavioral oracle and leverages existing Syspilot roles and Actor-scoped skills without external OSS dependencies or workflow-linter overhead.

### Scope

- Profile specification in `docs/syspilot/profiles/generic/index.rst`.
- `profiles/generic/contracts/migration.md`, `profiles/generic/contracts/index.md`, `profiles/generic/profile.toml`, `profiles/generic/profile.md`, `profiles/generic/setup-admin.md`, and affected `profiles/generic/seeds/`.
- Clean-room skill `profiles/generic/skills/syspilot.migration-map/{SKILL.md,scripts/migration_map.py}`.
- `tests/test_flight_profiles.py` coverage for `migration_map.py` executable behavior and `profiles/generic/` structural invariants.
- Preserve `Co-authored-by: Dr. Hubertus Becker <hubertus@hubertusbecker.com>` in the squash-integration commit on `development`.

### Observable Outcome

- `profiles/generic/` ships a clean-room two-part `migration.md` Contract and `syspilot.migration-map` Actor-scoped skill under Syspilot's MIT License, wired cleanly into `profile.toml`, `profile.md`, `contracts/index.md`, `setup-admin.md`, `seeds/`, and `docs/syspilot/profiles/generic/index.rst`.
- `uv run python -m unittest tests.test_generic_migration` verifies `migration_map.py` behavior (DAG ordering, cycle SCCs, manifest generation, disk status, invalid-input failures, `cwd`/`--project-root` resolution) and `profiles/generic/` structural invariants quickly and cleanly.
- Strict documentation build (`uv run python docs/docs-build.py clean`) passes with 0 warnings and MECE/Trace checks on `docs/syspilot/profiles/generic/` pass cleanly.

## Artifacts, Ownership And Process Gates

**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User approved Contract release on 2026-12-12 (`autonomous`, with initial interactive clarification with `Architect@Crew2`) | approved |
| Version control | yes | Project Manager | Branch `feature/generic-migration-contract` created from `development` at `2856a8d` in `Crew2`; squash-integrated into `development` at `effcb68` (with `Co-authored-by: Dr. Hubertus Becker <hubertus@hubertusbecker.com>`) and `development` pushed to `origin` after the closure commit | merged |
| Infrastructure impact | not applicable: adds a self-contained Contract and pure-Python stdlib skill inside `profiles/generic/` under existing MIT License; no workflow, CI, or Core packaging artifact changes | Admin | — | not applicable |
| Product specification and architecture decisions | yes | Architect | Updated `SYSP_US_PROFILE_GENERIC`, `SYSP_AC_PROFILE_GENERIC_1`, `SYSP_REQ_PROFILE_GENERIC_PACKAGE`, `SYSP_VC_PROFILE_GENERIC_PACKAGE_1`, `SYSP_REQ_PROFILE_GENERIC_SETUP`, and `SYSP_VC_PROFILE_GENERIC_SETUP_2`, and added `SYSP_AC_PROFILE_GENERIC_4`, `SYSP_REQ_PROFILE_GENERIC_MIGRATION`, `SYSP_VC_PROFILE_GENERIC_MIGRATION_1`, `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP`, and `SYSP_VC_PROFILE_GENERIC_MIGRATION_MAP_1` in `docs/syspilot/profiles/generic/index.rst`; all 16 Impact IDs plus realizing paths dispositioned; strict `docs-build.py clean` (0 warnings), MECE, and Trace passed | complete |
| User-facing documentation | yes | Technical Writer | Updated `profiles/generic/profile.md` (`SYSP_DOC_PROFILE_GENERIC`) to describe the optional Migration Contract and `syspilot.migration-map` Actor-Skill; `Architect@Crew2` factual review recorded (`CONSULTRESPOND`); `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings | complete |
| Example sync | yes | Technical Writer | Created `profiles/generic/contracts/migration.md` and updated `profiles/generic/contracts/index.md` and `profiles/generic/seeds/{Architect,Developer,Quality,index}.md` following two-part Contract conventions and `profiles/generic/` clone-and-own boundaries; `Architect@Crew2` factual review recorded; forbidden-term grep (0 matches) and `.venv\Scripts\python.exe docs/docs-build.py clean` (0 warnings) passed | complete |
| Implementation and unit verification | yes | Developer | Added clean-room `profiles/generic/skills/syspilot.migration-map/`, updated Generic Setup wiring, and folded migration coverage into `tests/test_flight_profiles.py`; 29/29 consolidated profile/Contract tests, Python compilation, strict documentation build, and whitespace checks pass after iterative deep-graph and Markdown/structure remediations | complete |
| Acceptance test design and results | yes | Tester | 14 focused executable/structure tests, installed Actor-Skill invocation, binary/deep-graph/Markdown behavior, strict docs, MECE/Trace, distinct oracle-qualification plus defective-port acceptance evidence, and the single 63-test full-suite gate verified and recorded | complete |
| Quality review | yes | Quality | Confirmed local remediation and consolidated 63/63 suite evidence on the reconciled base; strict docs passed and no quality issue remains | complete |
| User validation and approval | yes | User | User accepted the verified outcome on 2026-12-12 (`Approved`) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, statistics run, and squash integration at `effcb68` recorded; pushing `development` to `origin` and detaching/releasing `Crew2` and `development` follow this closure commit | complete |

## Architecture And Specification

**Status:** complete

### Affected Artifacts

Impact query: `SYSP_US_PROFILE_GENERIC, SYSP_REQ_PROFILE_GENERIC_PACKAGE, SYSP_REQ_PROFILE_GENERIC_SETUP`; direction `both`; depth `1` (`--flat --no-build` after `uv run python docs/docs-build.py clean`)

| Artifact | Change | Rationale |
|---|---|---|
| `ROOT_SYSPILOT` | no change | Root graph anchor; `:tracked_by:` link from `SYSP_US_PROFILE_GENERIC` is unchanged. |
| `SYSP_US_PROFILE_GENERIC` | modified | Reflects the optional Migration Contract and Actor-scoped helper skills while preserving zero Python, `uv`, Sphinx-Needs, or ontology Setup gates (`docs/syspilot/profiles/generic/index.rst`). |
| `SYSP_AC_PROFILE_GENERIC_1` | modified | References `SYSP_REQ_PROFILE_GENERIC_PACKAGE`, `SYSP_REQ_PROFILE_GENERIC_MIGRATION`, and `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP` as canonical authorities without duplicating the 8-role seed-link partition (`docs/syspilot/profiles/generic/index.rst`). |
| `SYSP_AC_PROFILE_GENERIC_2` | no change | Lean Stage 2 Setup without Python, `uv`, `.venv`, `docs/conf.py`, or ontology checks remains unchanged. |
| `SYSP_AC_PROFILE_GENERIC_3` | no change | Ontology-free obligation check across installed `generic` Role Cards and Contracts remains unchanged (`migration.md` inherits this constraint). |
| `SYSP_AC_PROFILE_GENERIC_4` | added | Validates `SYSP_US_PROFILE_GENERIC` for behavioral-oracle Migration Contract execution (`docs/changes/migration-<name>.md`) and `syspilot.migration-map` wave planning (`docs/syspilot/profiles/generic/index.rst`). |
| `SYSP_REQ_PROFILE_GENERIC_PACKAGE` | modified | Canonical package authority: 5 flat ontology-free Contracts (`+ migration.md` with `{integration branch}`), 2 Actor-scoped skills (`syspilot.contract-statistics` and `syspilot.migration-map`), and single-source seed skill-link partition (`Project Manager` -> `syspilot.contract-statistics`; `Architect`, `Developer`, `Quality` -> `syspilot.migration-map`). |
| `SYSP_VC_PROFILE_GENERIC_PACKAGE_1` | modified | Verifies self-contained `profiles/generic/` layout (5 Contracts + `index.md`, 2 skills, and seed bindings per `SYSP_REQ_PROFILE_GENERIC_PACKAGE`) and absence of SDD assets. |
| `SYSP_VC_PROFILE_GENERIC_PACKAGE_2` | no change | Zero-SDD-obligation check across `profiles/generic/actors/`, `seeds/`, and `contracts/` automatically covers new `migration.md` and updated `seeds/`. |
| `SYSP_REQ_PROFILE_GENERIC_SETUP` | modified | Adds optional `migration.md` selection with `{integration branch}` substitution, installs all `generic` profile skills under `<jarvis-actors-folder>/skills/` (zero in `.github/skills/`), and renders single-line seeds per `SYSP_REQ_PROFILE_GENERIC_PACKAGE` without adding any Python or SDD Setup gate. |
| `SYSP_VC_PROFILE_GENERIC_SETUP_1` | no change | Preserves the strict check that `profiles/generic/setup-admin.md` contains no `Python`, `uv`, `sphinx-build`, `docs-build.py`, `.venv`, `docs/conf.py`, or ontology step. |
| `SYSP_VC_PROFILE_GENERIC_SETUP_2` | modified | Verifies `flight_profile = "generic"`, optional `migration.md` branch substitution, installation of all `generic` profile skills under `<jarvis-actors-folder>/skills/`, and rendered seeds matching `SYSP_REQ_PROFILE_GENERIC_PACKAGE`. |
| `SYSP_VC_PROFILE_GENERIC_SETUP_3` | no change | Ontology-free Setup integration and handoff message to `Project Manager` are unchanged. |
| `SYSP_REQ_PROFILE_GENERIC_MIGRATION` | added | Specifies the clean-room, ontology-free two-part Migration Contract (`profiles/generic/contracts/migration.md`), `docs/changes/migration-<name>.md` instance location, crew worktree execution (including root `Project Manager` and root `Research` committing in `<repo>.worktrees/<crew>`), two User-owned gates plus feasibility/drop/divergence escalations, and single-owner role artifacts. |
| `SYSP_VC_PROFILE_GENERIC_MIGRATION_1` | added | Verifies `SYSP_REQ_PROFILE_GENERIC_MIGRATION` via machine-checkable structural invariants and a recorded adversarial scenario walkthrough (no brittle Markdown-prose substring regexes). |
| `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP` | added | Specifies the clean-room Actor-scoped `syspilot.migration-map` skill (`SKILL.md` + pure Python 3 stdlib `scripts/migration_map.py`) CLI, JSON manifest validation, `Path.cwd()` / `--project-root` containment, deterministic Tarjan SCC + topological wave calculation, MECE byte-safe `missing` / `empty` / `done` status and `ready` flag, `markdown` / `json` output, and `--require-done`. |
| `SYSP_VC_PROFILE_GENERIC_MIGRATION_MAP_1` | added | Verifies `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP` via executable behavior tests in `tests/test_flight_profiles.py`. |
| `SYSP_DOC_PROFILE_GENERIC` | no change | `docs/syspilot/documentation/index.rst` already `:includes:` `SYSP_REQ_PROFILE_GENERIC_PACKAGE` and `SYSP_REQ_PROFILE_GENERIC_SETUP` (`:realized_by: profiles/generic/profile.md`), passing all schema checks while keeping `docs/syspilot/documentation/index.rst` untouched per PM's parallel-crew file-confinement guardrail. |
| `SYSP_DOC_GETTING_STARTED` | no change | `docs/getting-started.md` already names migrations as a `generic` example without hardcoding `generic` Contract or skill counts. |
| `SYSP_DOC_CUSTOMIZATION` | no change | `docs/customization.md` already names migrations under `profiles/generic/` without hardcoding `generic` Contract or skill counts. |
| `SYSP_DOC_OPERATIONS` | no change | `docs/operations.md` describes `generic` Stage 2 Setup and `syspilot.contract-statistics` without excluding additional profile skills. |
| `profiles/generic/profile.md` | modified | Technical Writer (`User-facing documentation`): present the optional Migration Contract and `syspilot.migration-map` Actor-Skill alongside `Contract Statistics Actor-Skill`, preserving existing profile-card boundaries (`Python, \`uv\`, Sphinx-Needs, a \`.venv\`, an ontology, and a documentation build are not required at Setup; Actor-scoped helper scripts use standard-library Python 3 when invoked`). |
| `profiles/generic/contracts/migration.md`, `profiles/generic/contracts/index.md` | added / modified | Technical Writer (`Example sync`): author clean-room two-part `migration.md` per `SYSP_REQ_PROFILE_GENERIC_MIGRATION` (zero SDD/Needs terms, zero owner names in Part 2 section headings, `{integration branch}` placeholder, `Contract release` and `User validation and approval` gates, `syspilot.contract-statistics` at closure) and add `migration` to `{toctree}` in `profiles/generic/contracts/index.md`. |
| `profiles/generic/seeds/Architect.md`, `profiles/generic/seeds/Developer.md`, `profiles/generic/seeds/Quality.md`, `profiles/generic/seeds/index.md` | modified | Technical Writer (`Example sync`): append `Use [syspilot.migration-map]({skills relpath}/syspilot.migration-map/SKILL.md).` on the single physical line of `Architect.md`, `Developer.md`, and `Quality.md`, and generalize `seeds/index.md` prose from Project Manager's single link to shared Actor-Skill links; leave the other 5 seeds untouched. |
| `profiles/generic/actors/*`, `profiles/generic/contracts/{contract-documents,change,release,process-change}.md`, `profiles/generic/scaffold/*` | no change | Existing ontology-free role cards, sibling Contracts, and scaffold files already support `migration.md` without modification and stay byte-aligned with Core/`Crew1`. |
| `profiles/generic/profile.toml`, `profiles/generic/setup-admin.md` | no change / modified | Developer (`Implementation and unit verification`): keep `profile.toml`'s 6-key schema valid; update `setup-admin.md` Phase 1 step 8 (`Migration` optional), Phase 2 `Contracts` (`{integration branch}` substituted in `change.md`, `release.md`, and `migration.md`), Phase 2 skill copy (`skills/` -> `<jarvis-actors-folder>/skills/` for both `syspilot.contract-statistics` and `syspilot.migration-map`, zero in `.github/skills/`), and Phase 3 seed summary **without** introducing forbidden case-insensitive substrings (`python`, ` uv `, `sphinx-needs`, `sphinx-build`, `docs-build.py`, `.venv`, `docs/conf.py`) per `SYSP_VC_PROFILE_GENERIC_SETUP_1`. |
| `profiles/generic/skills/syspilot.migration-map/SKILL.md`, `profiles/generic/skills/syspilot.migration-map/scripts/migration_map.py` | added | Developer (`Implementation and unit verification`): clean-room MIT-licensed Actor-Skill and pure Python 3 standard-library script implementing `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP`. |
| `tests/test_flight_profiles.py` | modified | Developer & Tester: executable tests for `migration_map.py` and machine-checkable structural invariants for `profiles/generic/` (`SYSP_VC_PROFILE_GENERIC_PACKAGE_1..2`, `SYSP_VC_PROFILE_GENERIC_SETUP_1..2`, `SYSP_VC_PROFILE_GENERIC_MIGRATION_1`, `SYSP_VC_PROFILE_GENERIC_MIGRATION_MAP_1`) folded into the durable flight-profile domain after `verification-diet` integration. |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| **Interactive User design clarification (`ask_user` on 2026-12-12)** | User confirmed all 4 design choices before locking specifications: (1) **2 User-owned gates** (`Contract release` + `User validation and approval`, with immediate blocker escalation to `Project Manager`/`User` on feasibility != `migrate`, unapproved scope drops, or unapproved behavioral divergences); (2) **language-agnostic JSON manifest** (`units` with `id`, `source`, `target`, `deps`) driving deterministic Tarjan SCCs, topological waves, and byte-safe `missing`/`empty`/`done` + `ready` status without heuristic per-language regex import parsers; (3) **unconditional installation** of both `generic` skills into `<jarvis-actors-folder>/skills/` (never auto-loaded in Jarvis `>= 0.42.0`) with static 1-line `{skills relpath}` links in `Architect`, `Developer`, and `Quality` seeds; (4) concrete Migration Contract instances at **`docs/changes/migration-<name>.md`**, which `syspilot.contract-statistics` (`locate_contract` + `Contract release`) supports out-of-the-box with zero Core changes. |
| **Root `Research` worktree execution rule in `migration.md`** | Because `Research` is a root Actor (alongside `Project Manager` and `Admin`) while Migration Contract instances live on the crew feature branch inside `<repo>.worktrees/<crew>` (`Assigned crew: <crew>` held by `Project Manager`), `SYSP_REQ_PROFILE_GENERIC_MIGRATION` explicitly specifies that root `Project Manager` and root `Research` read and commit `docs/changes/migration-<name>.md` in the assigned crew worktree while keeping the main checkout on `{integration branch}`. |
| **Single-authority & `setup-admin.md` SDD-gate boundary** | Per Coding Guidelines Rule 3, `SYSP_REQ_PROFILE_GENERIC_PACKAGE` is the single authority for the `profiles/generic/` file and seed-link inventory; `SYSP_AC_PROFILE_GENERIC_1`, `SYSP_VC_PROFILE_GENERIC_PACKAGE_1`, `SYSP_REQ_PROFILE_GENERIC_SETUP`, and `SYSP_VC_PROFILE_GENERIC_SETUP_2` cite it rather than repeating the 8-role partition. `setup-admin.md` copies `skills/` as files without running or naming Python at Setup time, preserving `SYSP_VC_PROFILE_GENERIC_SETUP_1`. |
| **Execution order (`Technical Writer@Crew2` -> `Developer@Crew2` -> `Tester@Crew2` -> `Quality@Crew2`) and consolidated test note** | Handing off to `Technical Writer@Crew2` before `Developer@Crew2` placed `migration.md`, `contracts/index.md`, `profile.md`, and updated `seeds/` on disk first. After `verification-diet` integrated `477cbd7`, Developer reconciled Generic Contract and seed-skill expectations and folded all migration regressions into the durable `tests/test_flight_profiles.py` domain, restoring the seven-module suite boundary. |
| **Strict build, MECE, Trace, and diff verification** | `uv run python docs/docs-build.py clean` passed with `0` warnings and all 4 `sphinx-needs` link-obligation checks green; `analyze_mece.py` (`same-document` and `all-type`) reported `0` findings across all 11 modified/added Needs (`SYSP_US_PROFILE_GENERIC`, `SYSP_AC_PROFILE_GENERIC_1`, `SYSP_AC_PROFILE_GENERIC_4`, `SYSP_REQ_PROFILE_GENERIC_PACKAGE`, `SYSP_VC_PROFILE_GENERIC_PACKAGE_1`, `SYSP_REQ_PROFILE_GENERIC_SETUP`, `SYSP_VC_PROFILE_GENERIC_SETUP_2`, `SYSP_REQ_PROFILE_GENERIC_MIGRATION`, `SYSP_VC_PROFILE_GENERIC_MIGRATION_1`, `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP`, `SYSP_VC_PROFILE_GENERIC_MIGRATION_MAP_1`) and semantic peer review confirmed clean separation between package inventory, Setup runbook, Migration Contract process, and `migration_map.py` CLI behavior; `analyze_trace.py --direction both --depth 2` reported `0` findings / `0` unresolved targets across all 11 Needs; `git diff --check` exited `0`. |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| `profiles/generic/profile.md` | `SYSP_DOC_PROFILE_GENERIC` (`docs/syspilot/documentation/index.rst`) | `SYSP_REQ_PROFILE_GENERIC_PACKAGE`, `SYSP_REQ_PROFILE_GENERIC_SETUP` | complete |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| `profiles/generic/profile.md`, `profiles/generic/contracts/{migration,index}.md`, and `profiles/generic/seeds/{Architect,Developer,Quality,index}.md` | `Architect@Crew2` | Is this accurate and understandable for the intended user? | Confirmed factually accurate by `Architect@Crew2` via `CONSULTRESPOND` against `SYSP_REQ_PROFILE_GENERIC_PACKAGE`, `SYSP_REQ_PROFILE_GENERIC_MIGRATION`, and `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP`, with all 3 requested alignments applied |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `profiles/generic/profile.md` | Updated to present the optional Migration Contract and both `Contract Statistics Actor-Skill (syspilot.contract-statistics)` and `Migration Map Actor-Skill (syspilot.migration-map)`, noting standard-library Python 3 for Actor-scoped helper scripts while keeping Setup free of Python/SDD requirements | `Architect@Crew2` factual review (`CONSULTRESPOND`); `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings; `git diff --check` exit 0 |

## Example Sync

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| `profiles/generic/contracts/migration.md` | Created clean-room two-part Migration Contract (`# Migration Process` + `# Migration Contract: {NAME}`) with `docs/changes/migration-<name>.md` instance path, crew-worktree commit rule for root `Project Manager`/`Research`, single-owner artifact table with zero role names in Part 2 headings, 2 User gates + 3 escalation triggers, behavioral oracle self-test, `syspilot.migration-map` wave tracking, and `syspilot.contract-statistics` closure | `Architect@Crew2` factual review (`CONSULTRESPOND` + 3 alignments); zero forbidden SDD terms; `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings; `git diff --check` exit 0 |
| `profiles/generic/contracts/index.md` | Added `migration` to `{toctree}` | `Architect@Crew2` factual review (`CONSULTRESPOND`); `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings |
| `profiles/generic/seeds/Architect.md`, `profiles/generic/seeds/Developer.md`, `profiles/generic/seeds/Quality.md`, `profiles/generic/seeds/index.md` | Appended `Use [syspilot.migration-map]({skills relpath}/syspilot.migration-map/SKILL.md).` on the single physical line of `Architect`, `Developer`, and `Quality` seeds and updated `seeds/index.md` for shared Actor-Skill links | `Architect@Crew2` factual review (`CONSULTRESPOND`); zero forbidden SDD terms; `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Resolve migration batches as Tarjan SCC condensation waves | Treat each cycle as one deterministic batch, assign `wave = 0` or `1 + max(external dependency wave)`, and gate readiness on the component's external dependencies | Reject every dependency cycle; duplicate a mutable per-run ordering table; use a third-party graph package | SCCs preserve useful progress around cycles without renaming units or adding a dependency; lexical iteration gives reproducible output with the Python standard library only |
| Keep valid graph depth and Markdown values independent of renderer limits | Use iterative Tarjan traversal and Kahn condensation-wave processing, plus escaped Markdown cells for delimiters and line breaks | Impose an undocumented recursion/depth cap; reject valid IDs; use HTML in table cells | A 1,100-unit chain now reaches wave 1099, and a valid delimiter/newline-bearing ID retains both batch and manifest table shapes without invalid-input side effects |
| Classify completion directly from target bytes and validated root-relative paths | Read each target as bytes, classify `missing` / `empty` / `done`, and resolve source/target paths beneath `Path.cwd()` or `--project-root` | Decode text and catch failures; permit paths outside the project; infer status from metadata | Byte reads handle binary targets safely, and filesystem containment plus explicit existence checks produce actionable stderr failures without silent path escape or decoding |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `profiles/generic/skills/syspilot.migration-map/SKILL.md`, `profiles/generic/skills/syspilot.migration-map/scripts/migration_map.py` | Added Actor-scoped skill documentation and standard-library CLI for strict JSON input validation, iterative Tarjan SCC waves, deterministic manifest/Markdown output, target status, readiness, and `--require-done` | `.venv\Scripts\python.exe -m unittest tests.test_generic_migration -v`: 14/14 passed, including a 1,100-unit chain and escaped delimiter/newline ID; `.venv\Scripts\python.exe -m compileall -q ...`: exit 0; `git diff --check`: exit 0 |
| `profiles/generic/setup-admin.md` | Wired optional `migration.md`, branch substitution, all Actor-scoped profile skills, and the three migration-map seed links without forbidden setup toolchain terms | Focused structural tests passed; `.venv\Scripts\python.exe docs/docs-build.py clean`: succeeded with 0 warnings and schema validation 0 warnings |
| `tests/test_flight_profiles.py` | Added executable and structural migration coverage for DAG/SCC waves, deep valid graphs, statuses including binary bytes, readiness, Markdown table shape, output schemas, root resolution, required completion, invalid inputs, profile inventory, Setup wiring, Migration template structure, and forbidden-term boundaries while reconciling the consolidated Generic inventory and role-scoped seed expectations | `.venv\Scripts\python.exe -m unittest tests.test_flight_profiles tests.test_contracts_and_actors -v`: 29/29 passed; seven-module registry check passed |

## Acceptance Testing

**Status:** passed

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| The installed migration-map Actor-Skill computes deterministic ready/status evidence from an unrelated working directory and supports deep/escaped values | `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP`, `SYSP_VC_PROFILE_GENERIC_MIGRATION_MAP_1`, Observable Outcome | pass | `.venv\Scripts\python.exe -m unittest tests.test_generic_migration -v`: 14/14 passed, including a 1,100-unit chain reaching wave 1099 and delimiter/newline Markdown row-shape preservation; the prior installed-copy probe also observed wave 0 `done`, wave 1 `ready`, and `--require-done` exit 1 from an unrelated cwd |
| A feasible migration reaches parity, Quality judgment, User validation, and closure through explicit single-owner handoffs | `SYSP_AC_PROFILE_GENERIC_4`, `SYSP_VC_PROFILE_GENERIC_MIGRATION_1` | pass | Tabletop walkthrough: approved release -> Research `migrate` -> Tester baseline/oracle self-test -> Architect wave plan -> Developer done waves and parity -> Tester black-box/full-suite acceptance -> Quality proceed -> User validation -> Project Manager closure; each transition is represented by an artifact row and the singular `Current responsibility` header |
| A non-migrate feasibility verdict or unapproved drop blocks before porting | `SYSP_REQ_PROFILE_GENERIC_MIGRATION`, `SYSP_VC_PROFILE_GENERIC_MIGRATION_1` | pass | Tabletop mutation: substitute `build oracle first` / `do not migrate` or a capability outside Approved Intentional Drops; Part 1 requires immediate `Current blocker` escalation to Project Manager for a User decision, and port rows remain unreachable |
| The behavioral oracle qualifies before it is trusted | `SYSP_REQ_PROFILE_GENERIC_MIGRATION`, `SYSP_VC_PROFILE_GENERIC_MIGRATION_1` | pass | Executable byte-capable fixture: a comparator accepted the original baseline (`ff 00 + result`) and rejected an intentionally corrupted variant; this proves only oracle qualification and leaves port evaluation as a separate step |
| A qualified behavioral oracle rejects a defective port | `SYSP_REQ_PROFILE_GENERIC_MIGRATION`, `SYSP_VC_PROFILE_GENERIC_MIGRATION_1` | pass | After the qualification assertions above passed, the same unchanged comparator rejected a separate `bad-port` byte result; parity remains incomplete and acceptance cannot proceed |
| Cyclic units remain one deterministic batch and an unapproved behavioral divergence blocks | `SYSP_VC_PROFILE_GENERIC_MIGRATION_1`, `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP`, `SYSP_VC_PROFILE_GENERIC_MIGRATION_MAP_1` | pass | `test_cycles_are_tarjan_components_and_external_dependencies_gate_ready` passes: `left`/`right` are one cyclic SCC and readiness follows external dependencies; tabletop divergence mutation triggers immediate Project Manager escalation and a User decision before Quality can proceed |
| The revised profile specification remains buildable and trace-consistent | Observable Outcome | pass | `.venv\Scripts\python.exe docs/docs-build.py clean`: succeeded with 0 warnings; same-document MECE and bidirectional depth-1 Trace on `SYSP_AC_PROFILE_GENERIC_4`, `SYSP_REQ_PROFILE_GENERIC_MIGRATION`, `SYSP_VC_PROFILE_GENERIC_MIGRATION_1`, `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP`, and `SYSP_VC_PROFILE_GENERIC_MIGRATION_MAP_1`: `findings: []`; `git diff --check` exit 0. Walkthrough limit: no concrete original/ported system exists yet, so Contract behavior is verified as a tabletop process; live oracle parity remains owned by each future Migration Contract |
| The consolidated repository suite passes on the intended integrated branch state | Observable Outcome, consolidated flight-profile gate | pass | `.venv\Scripts\python.exe -m unittest discover -s tests -v`: 63/63 passed in 23.435 seconds, including the seven-domain suite boundary, Generic inventory/role-scope checks, and all migration-map regressions |

## Quality Review

**Status:** proceed

**Current judgment:** `proceed` to User validation. The consolidated suite passes on the reconciled branch with migration coverage retained.

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| MECE | Same-document same-type peers of the 11 modified or added Needs | Examined `SYSP_US_PROFILE_GENERIC` (no same-document story peers); `SYSP_AC_PROFILE_GENERIC_1` through `_4`; `SYSP_REQ_PROFILE_GENERIC_{PACKAGE,SETUP,MIGRATION,MIGRATION_MAP}`; and `SYSP_VC_PROFILE_GENERIC_{PACKAGE_1,PACKAGE_2,SETUP_1,SETUP_2,SETUP_3,MIGRATION_1,MIGRATION_MAP_1}`. Zero structural findings; rechecked the six peers of `SYSP_VC_PROFILE_GENERIC_MIGRATION_MAP_1` after its test reference changed. | Inventory, lean Setup, Migration process, and CLI remain distinguishable. | No structured coverage proof; scope excludes same-type peers in other documents. |
| Trace | Both directions, depth 1, from the 11 modified or added Needs | Starts listed under Architecture Decisions. Examined the MECE set plus `ROOT_SYSPILOT` and `SYSP_DOC_{GETTING_STARTED,CUSTOMIZATION,OPERATIONS,PROFILE_GENERIC}`; no structural findings. Rechecked the moved test reference and its edge to `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP`; no unresolved target. | The Migration template has structural verification; the CLI verification criterion points to the surviving flight-profile test module. | Named links alone do not verify realization or test coverage. |
| Verification evidence | Recorded gate at `2549733`, prior installed-copy probes, and final strict documentation build | Reviewed Tester's single consolidated run (63/63 in 23.435 seconds) and compared all 14 moved migration test methods, including the deep-chain and Markdown regressions. Independently ran `.venv\Scripts\python.exe docs/docs-build.py clean` because the final specification reference changed after the recorded strict build: 0 warnings. | The inventory, seed-link, and seven-module checks pass on the reconciled base. The installed-copy re-review still covers waves 0 through 1099 and escaped values in both tables; product code did not change in reconciliation. | Fixture and tabletop evidence do not establish parity for any real port; future Migration Contracts own that evidence. |

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | — | — |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

**Decision and evidence:** User replied `Approved` on 2026-12-12 after Quality `proceed` at `394807c` (63/63 tests in 23.435 s, strict docs 0 warnings, MECE/Trace clean).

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

**Final outcome:** Accepted by the User on 2026-12-12 and squash-integrated into `development` at `effcb68` (`feat: generic-migration-contract`, co-authored by Dr. Hubertus Becker). Adds the clean-room two-part Migration Contract and the `syspilot.migration-map` Actor-Skill to the generic Flight Profile; consolidated 63/63 suite passed in 23.435 s with strict docs at 0 warnings. Checkout statistics generated in `.syspilot/stats/generic-migration-contract-stat.md`; `development` pushed to `origin` and `Crew2`/`development` locks released immediately after this closure commit.
