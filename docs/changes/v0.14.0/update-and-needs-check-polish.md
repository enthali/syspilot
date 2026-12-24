# Change Contract: Update Contract UX/Mechanics Polish and Needs-Check Waiver Parity

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager@<br>
**Current blocker:** none<br>
**Created:** 2026-12-22<br>
**Assigned crew:** Crew1<br>
**Branch:** `feature/update-and-needs-check-polish`<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-22 09:29 | Project Manager | User | Drafted K45 Change Contract on `feature/update-and-needs-check-polish` (`a4d75e6`) incorporating Jarvis field feedback F-3..F-10 (plus User trusted-repository rule) and F-12. Ready for `Intent & Release` check. |
| 2026-12-22 10:29 | Project Manager | Architect@Crew1 | User checked `Intent & Release` (`checked @ 7ffea94`) and released K45 in `autonomous` mode. Proceed with `Architecture & Specification` (F-3..F-10 + F-12; leave ontologies to concurrent K46 in `Crew2`). |
| 2026-12-22 10:33 | Architect@Crew1 | Admin@Crew1 | Specification, Impact (20 unique Need IDs), ADR/DDR, and verification evidence committed at `a9069af`. Confirm `Infrastructure Impact` across templates, `syspilot.needs-check`, tests, and zero overlap with concurrent K46 (`Crew2`) before Implementation. |
| 2026-12-22 10:33 | Admin@Crew1 | Quality@Crew1 | Review `Infrastructure Impact` (`done @ d63c037`) alongside `Architecture & Specification` (`done @ a9069af`). Zero ontology overlap with K46 (`Crew2`); flagged disjoint shared edit in `docs/syspilot/profiles/tool-dev/index.rst`. |
| 2026-12-22 10:36 | Quality@Crew1 | Developer@Crew1 | Checked `Architecture & Specification` (`checked @ a9069af`) and `Infrastructure Impact` (`checked @ d63c037`), reviewed at `dc4187a`. Proceed with `Implementation`. |
| 2026-12-22 10:38 | Developer@Crew1 | Quality@Crew1 | Review `Implementation` at `314f86c`: applied F-3..F-10 (plus trusted-repository rule) across all three byte-identical `update.md` templates, tightened F-12 waiver/SHA regexes and `SKILL.md` in `syspilot.needs-check`, and extended existing tests in `tests/test_contracts_and_actors.py` and `tests/test_quality_analyzers.py`. 58/58 targeted tests pass and `git diff --check` is clean. |
| 2026-12-22 10:40 | Quality@Crew1 | Technical Writer@Crew1 | Checked `Implementation` (`checked @ 314f86c`, reviewed at `688b625`). Proceed with `User Documentation` and `Example Sync`. |
| 2026-12-22 10:39 | Technical Writer@Crew1 | Quality@Crew1 | Review `User Documentation` (`done @ 4dd2593`) and `Example Sync` (`done @ 314f86c`). |
| 2026-12-22 10:41 | Quality@Crew1 | Tester@Crew1 | Checked `User Documentation` (`checked @ 4dd2593`) and `Example Sync` (`checked @ 314f86c`), reviewed at `8ed956e`. Proceed with `Acceptance Testing`. |
| 2026-12-22 10:42 | Tester@Crew1 | Quality@Crew1 | Review `Acceptance Testing` at `f61d168`; strict build (0 warnings), `test_docs_build.py` (4/4), full suite (88/88, 0 skips), template byte-identity, and adversarial F-12 regex checks pass. |
| 2026-12-22 10:45 | Quality@Crew1 | Project Manager@ | Checked `Acceptance Testing` (`checked @ f61d168`) and User accepted `User Validation` (`checked @ 8baff3d`). Handing off for `Integration & Closure`. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | release after closure push |
| development | Project Manager | held for integration and push; release after closure push |

## Intent

**User story:** As a project maintainer updating an installed Flight Profile or running `syspilot.needs-check`, I want clear, safe Update Contract mechanics (guided User decisions, trusted source repository, profile-scoped deltas, untagged pin rules, and strict waiver checking), so that updates stay fast, predictable, and unambiguous without duplicate repo scripts.<br>
**Scope:** Apply Jarvis field feedback from its first `tool-dev` Update Contract run to both shipped `update.md` templates (`profiles/tool-dev/contracts/update.md`, `profiles/generic/contracts/update.md`), Syspilot's local `docs/Syspilot Contracts/update.md`, and `profiles/tool-dev/skills/syspilot.needs-check/`:

- **F-3 (`Definitions` placeholder):** Specify the exact installed substitution (`docs/<Project name> Contracts/update.md`) alongside the fallback (`[Governing References](#governing-references)`).
- **F-4 (untagged target pin & trusted source):** Require explicit User approval for an untagged pin, record `source_tag = ""` plus the exact 40-character commit, and verify which branch/ref contains it. Explicitly require the configured trusted repository (e.g. `github.com/enthali/syspilot`) as the update source for adopting projects, not a convenient local sibling checkout.
- **F-5 (artifact category):** Add **`project-owned equivalent`** alongside installed, package-only, and intentionally omitted artifacts, with a short behavior-comparison duty.
- **F-6 (delta scope & grouping):** Start with `git diff --stat <baseline> <target> -- profiles/<id>`, summarize non-profile changes in one line, and allow grouped rows for unchanged-upstream items with retained local deviations.
- **F-7 (approval locus):** Name `Delta and Pin Check` = `checked @ <sha>` (by User) as the single authoritative approval gate, presented and recorded by `Admin` before handing to `Developer`; per-row `User decision / deviation reason` records the artifact decisions.
- **F-8 (User-owned parameters):** State that upstream changes to User-owned parameters (such as `Min Index` in `model-considerations.md`) always require an explicit User decision, never a default 1:1 adoption.
- **F-9 (commit-object reads):** Require reading `Governing References` and baseline sources from the pinned commit object (`git show` / `git archive`), never from an unchecked working tree.
- **F-10 (guided User walkthrough):** Require `Admin` to walk the User through every non-mechanical Update decision in chat with background, diff context, concrete implications, and a clear recommendation (one by one when several exist), rather than dumping only a raw delta table or bulk approval form.
- **F-12 (`syspilot.needs-check` waiver parity):** Tighten the `after-validation` waiver regex to require a non-empty reason in parentheses with no nested parentheses (reject bare `n/a`, empty `n/a ()`, and nested parens), and document the `{7,40}` lowercase hex expectation for `checked @ <sha>` in `SKILL.md` and the specification.

Update affected specification requirements, documentation, and existing domain tests (`tests/test_contracts_and_actors.py`, `tests/test_quality_analyzers.py`). Leave ontologies untouched (concurrent K46 in `Crew2` owns ontology convergence).<br>
**Observable outcome:** Both profile `update.md` templates and Syspilot's local `docs/Syspilot Contracts/update.md` reflect F-3..F-10 (including the trusted-repository rule); `syspilot.needs-check` enforces the strict waiver check and documents `{7,40}` hex SHA length; affected docs, spec, and tests agree; strict documentation build and full test suite pass.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Goal, Value, Scope, Observable Outcome, mode, and feature branch are recorded; User releases the Contract. | User | checked @ 7ffea94 |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected `update.md` and `syspilot.needs-check` requirements match the settled intent; strict build and graph checks pass. | Quality | checked @ a9069af |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected templates, skills, tests, and zero overlap with concurrent K46 (`Crew2`). | Quality | checked @ d63c037 |
| **Implementation** | Developer | Both profile `update.md` templates, local `docs/Syspilot Contracts/update.md`, `syspilot.needs-check`, and focused tests in existing domain modules realize the specification. | Quality | checked @ 314f86c |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ 4dd2593 |
| **Example Sync** | Technical Writer | Both profile descriptions and `profiles/tool-dev/` / `profiles/generic/` Update templates agree with the specification within clone-and-own boundaries. | Quality | checked @ 314f86c |
| **Acceptance Testing** | Tester | Domain checks, adversarial waiver/pin/walkthrough tests, and one full-suite gate prove the outcome. | Quality | checked @ f61d168 |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ 8baff3d |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | done @ 6616d7e |

## Records

### Closure

User acceptance is recorded at `8baff3d` and handed off at `6a81c37`.
Squash integration `6616d7e` has the same diff as `a4d75e6..6a81c37`
and was pushed to `origin/development` with User approval. Shared files
with concurrent K46 (`docs/operations.md` and
`docs/syspilot/profiles/tool-dev/index.rst`) auto-merged cleanly on
disjoint hunks; combined strict documentation build and full test suite
passed (88/88, 0 skips). Usage statistics were recorded locally in
`.syspilot/stats/update-and-needs-check-polish-stat.md` (start gate
`156bec3`; 613.1 AIU, 108 calls, 25m 06s active time).

### Impact

Impact query: `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat` for seeds `SYSP_REQ_UPDATE_CONTRACT`, `SYSP_REQ_PROFILE_TOOL_DEV_UPDATE`, `SYSP_REQ_PROFILE_GENERIC_UPDATE`, and `SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK`, unioned with the seeds (20 unique Need IDs).

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `SYSP_REQ_UPDATE_CONTRACT` | Changed | Adds F-3..F-10 and the trusted-repository rule to the shared Core Update method. | — |
| `SYSP_VC_UPDATE_CONTRACT_1` | Changed | Extends the walkthrough oracle to cover `project-owned equivalent`, User-owned parameter changes, untagged pin, profile-scoped diff, commit-object reads, trusted repository, guided chat walkthrough, and `Delta and Pin Check` = `checked @ <sha>`. | — |
| `SYSP_VC_UPDATE_CONTRACT_2` | Unchanged | Inherited-failure separation and verified-pin recording rules remain unchanged. | — |
| `SYSP_VC_UPDATE_CONTRACT_3` | Unchanged | Already covers the approved read-only pinned pair, single trusted repository/tag/commit, both paths, User approval, stop conditions, and absence of early edits. | — |
| `SYSP_REQ_PROFILE_TOOL_DEV_UPDATE` | Unchanged | Delegates the shared Update method to `SYSP_REQ_UPDATE_CONTRACT`; profile-specific ontology/tooling scope remains accurate. | — |
| `SYSP_VC_PROFILE_TOOL_DEV_UPDATE_1` | Unchanged | Already verifies manifest/registry registration and shared-method alignment via the template. | — |
| `SYSP_REQ_PROFILE_GENERIC_UPDATE` | Unchanged | Delegates the shared Update method to `SYSP_REQ_UPDATE_CONTRACT`; ontology-free scope remains accurate. | — |
| `SYSP_VC_PROFILE_GENERIC_UPDATE_1` | Unchanged | Already verifies manifest/registry registration and shared-method alignment without ontology obligations. | — |
| `SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK` | Changed | Tightens F-12 `after-validation` waiver syntax to `n/a (<reason>)` with non-empty reason and no nested parens, and states `{7,40}` lowercase hex for `checked @ <sha>`. | — |
| `SYSP_VC_PROFILE_TOOL_DEV_NEEDS_CHECK_1` | Unchanged | Dynamic ontology, wildcards, coverage, and exit-code checks are unchanged. | — |
| `SYSP_VC_PROFILE_TOOL_DEV_NEEDS_CHECK_2` | Changed | Requires adversarial coverage of bare `n/a`, empty `n/a ()`, nested parens, and `checked @ <sha>` length/format expectations. | — |
| `SYSP_DOC_GETTING_STARTED` | Guide review; Need unchanged | Technical Writer checks whether Update reference wording needs alignment; `includes` unchanged. | — |
| `SYSP_DOC_OPERATIONS` | Guide update; Need unchanged | Technical Writer aligns Update guidance (trusted repository, untagged pin, commit-object reads, guided walkthrough, single approval gate); `includes` unchanged. | — |
| `SYSP_DOC_UPGRADE` | Guide review; Need unchanged | Technical Writer keeps checklist aligned with Operations; `includes` unchanged. | — |
| `SYSP_DOC_PROFILE_TOOL_DEV` | Guide update; Need unchanged | Technical Writer checks Tool Development profile description for `syspilot.needs-check` / Update fidelity; `includes` unchanged. | — |
| `SYSP_DOC_PROFILE_GENERIC` | Guide review; Need unchanged | Technical Writer checks Generic profile description for Update fidelity; `includes` unchanged. | — |
| `SYSP_REQ_CONTRACT_TWO_PART` | Unchanged | Two-part Definitions + Template structure remains valid. | — |
| `SYSP_US_CONTRACT_DOCUMENTS` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_PROFILE_TOOL_DEV` | Unchanged | Parent User Story remains valid. | — |
| `SYSP_US_PROFILE_GENERIC` | Unchanged | Parent User Story remains valid. | — |

Directly identified artifacts outside the graph:

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `profiles/tool-dev/contracts/update.md` | Changed (Implementation / Example Sync) | Realizes F-3..F-10 and the trusted-repository rule in Tool Development's shipped Update template. | `314f86c` |
| `profiles/generic/contracts/update.md` | Changed (Implementation / Example Sync) | Realizes F-3..F-10 and the trusted-repository rule in Generic's shipped ontology-free Update template. | `314f86c` |
| `docs/Syspilot Contracts/update.md` | Changed (Implementation) | Aligns Syspilot's local Update template with F-3..F-10 and the trusted-repository rule (preserving byte-aligned wording where applicable). | `314f86c` |
| `profiles/tool-dev/skills/syspilot.needs-check/scripts/check_contract_needs.py` | Changed (Implementation) | Tightens the `after-validation` waiver regex (`n/a (<reason>)`, non-empty, no nested parentheses) and lowercase `{7,40}` hex SHA check. | `314f86c` |
| `profiles/tool-dev/skills/syspilot.needs-check/SKILL.md` | Changed (Implementation) | Documents the tightened waiver syntax and `{7,40}` lowercase hex `checked @ <sha>` expectation. | `314f86c` |
| `tests/test_contracts_and_actors.py` | Changed (Implementation / Acceptance Testing) | Extends existing contract template tests to verify F-3..F-10 wording across all three `update.md` templates without adding a standalone test file. | `314f86c` |
| `tests/test_quality_analyzers.py` | Changed (Implementation / Acceptance Testing) | Extends existing `syspilot.needs-check` tests for bare `n/a`, empty `n/a ()`, nested parens, valid `n/a (<reason>)`, and `checked @ <sha>` length/format cases. | `314f86c` |
| `docs/operations.md`, `docs/upgrade.md`, `docs/getting-started.md`, `profiles/*/profile.md` | Updated (`operations.md`, `upgrade.md`); reviewed unchanged (`getting-started.md`, `profiles/*/profile.md`) | Technical Writer aligned Operations and Upgrade with F-3..F-10 and the trusted-repository rule; Getting Started and both profile cards already match the specification. | `4dd2593` |
| `docs/Syspilot Ontology/`, `profiles/tool-dev/ontology/` | Out of scope (untouched) | Concurrent K46 in `Crew2` owns ontology convergence. | — |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Centralize F-3..F-10 and the trusted-repository rule in `SYSP_REQ_UPDATE_CONTRACT` rather than duplicating them into `SYSP_REQ_PROFILE_TOOL_DEV_UPDATE` and `SYSP_REQ_PROFILE_GENERIC_UPDATE`. | Preserves single-authority specification discipline: both profile Needs already specialize the Core Update rule, and each profile owns its own concrete `update.md` template. | — |
| Keep both ontologies untouched in K45. | Avoids merge conflicts with concurrent K46 in `Crew2`, which owns ontology convergence. | — |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| Apply identical F-3..F-10 structural wording to all three `update.md` templates (`profiles/tool-dev/contracts/update.md`, `profiles/generic/contracts/update.md`, `docs/Syspilot Contracts/update.md`), keeping `profiles/generic/` ontology-free. | Matches current template parity and ensures local and shipped templates behave identically while respecting each profile's clone-and-own boundary. | — |
| `syspilot.needs-check` waiver regex: `^n/a\s*\([^()]*\S[^()]*\)$` (case-insensitive) for `after-validation`. | Requires a non-empty, non-whitespace reason inside parentheses and forbids nested parentheses; cleanly rejects bare `n/a`, empty/whitespace `n/a ( )`, and `n/a (a (b))`. | — |
| Document `checked @ <sha>` as 7 to 40 lowercase hex characters in both `SKILL.md` and `SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK`. | Gives adopters an unambiguous contract matching standard short-to-full Git SHAs; note `check_contract_needs.py` currently compiles the SHA regex with `re.IGNORECASE` (`[0-9a-f]{7,40}`), so Developer may align or preserve case matching while adding tests per K45 scope. | — |
| Fold all new tests into existing `tests/test_contracts_and_actors.py` and `tests/test_quality_analyzers.py`. | Avoids standalone `tests/test_<slug>.py` files that collide across parallel crews. | — |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| Three `update.md` templates (`profiles/tool-dev/contracts/update.md`, `profiles/generic/contracts/update.md`, `docs/Syspilot Contracts/update.md`) | Currently byte-identical (`git diff --no-index` empty). Implementation applies F-3..F-10 and the trusted-repository rule across all three; `profile.toml`, `contracts/index.md`, and Setup need no change. | Preserves existing manifest/registry/Setup boundaries while keeping local and shipped templates aligned and `profiles/generic/` ontology-free. | `cc45a92` |
| `profiles/tool-dev/skills/syspilot.needs-check/` | No workspace copy exists at `.github/skills/syspilot.needs-check/`. In `scripts/check_contract_needs.py`, line 554 uses `^n/a(?:\s*\(.*\))?$` (`re.IGNORECASE`), allowing bare `n/a`, empty `n/a ()`, and nested parens; line 556 uses `^checked\s*@\s*[0-9a-f]{7,40}$` with `re.IGNORECASE` (accepting uppercase hex). | Implementation must tighten line 554 per the DDR (`^n/a\s*\([^()]*\S[^()]*\)$`), align line 556 case handling with the `{7,40}` lowercase hex contract in `SKILL.md` / `SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK` (or explicitly note the choice), and update `SKILL.md`. | `cc45a92` |
| Domain test modules (`tests/test_contracts_and_actors.py`, `tests/test_quality_analyzers.py`, `tests/test_flight_profiles.py`) | Extend existing `test_profile_update_contracts_expose_review_gates_and_delta_records` (`test_contracts_and_actors.py:148`, which currently checks only the two `profiles/` templates, not `docs/Syspilot Contracts/update.md`) and `test_modes_status_mapping_and_waiver` (`test_quality_analyzers.py:398`). `test_flight_profiles.py` needs no change. | Keeps all additions inside the 7-domain suite boundary (`SuiteBoundaryTests`) and avoids creating a new standalone test file. | `cc45a92` |
| Concurrent K46 (`Crew2`, `feature/ontology-convergence` at `5a7198c`) overlap | Zero overlap on ontologies (`docs/Syspilot Ontology/ontology.toml` and `profiles/tool-dev/ontology/ontology.toml` are untouched in K45). **Shared file:** both K45 and K46 modify `docs/syspilot/profiles/tool-dev/index.rst` in disjoint line ranges (K45 lines ~397–443; K46 lines ~180–225). | Disjoint hunks should merge cleanly at integration, but Project Manager should note the shared file during closure/rebase. | `cc45a92` |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | `python docs/docs-build.py clean`; `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat` on `SYSP_REQ_UPDATE_CONTRACT`, `SYSP_REQ_PROFILE_TOOL_DEV_UPDATE`, `SYSP_REQ_PROFILE_GENERIC_UPDATE`, and `SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK`. | 20 unique Need IDs returned and individually dispositioned; both ontologies left untouched per K46 boundary. | — |
| Architect | `python docs/docs-build.py clean`; `python -m unittest tests.test_ontology_and_needs_graph -v`; `git diff --check`. | Strict docs build and schema validation passed with 0 warnings; 10 tests passed in 26.068 s; no whitespace errors. | — |
| Admin | `git diff --name-status 7ffea94..HEAD`; `git diff --no-index --stat` across all three `update.md` templates; inspect `profiles/tool-dev/skills/syspilot.needs-check/` (`SKILL.md` and `scripts/check_contract_needs.py:554-556`); check `Test-Path .github/skills/syspilot.needs-check`; inspect `tests/test_contracts_and_actors.py:148`, `tests/test_quality_analyzers.py:398`, `tests/test_flight_profiles.py`; read-only compare `Crew2` (`feature/ontology-convergence` at `5a7198c`) diff against `development`. | All three `update.md` files are byte-identical; no workspace `syspilot.needs-check` exists; confirmed waiver and SHA regexes in `check_contract_needs.py`; confirmed zero ontology overlap with K46 and flagged the disjoint shared edit in `docs/syspilot/profiles/tool-dev/index.rst`. | `cc45a92` |
| Quality | Reproduced 4-seed Impact union vs `### Impact` (20/20); `python docs/docs-build.py clean`; `python -m unittest tests.test_ontology_and_needs_graph -v`; `git diff --check`; `git diff 7ffea94..HEAD --stat -- "docs/Syspilot Ontology/" "profiles/tool-dev/ontology/"`; MECE (`same-document`) and Trace (`both`, depth 1) on `SYSP_REQ_UPDATE_CONTRACT` and `SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK`; review `### Infrastructure & Tooling` at `dc4187a`. | 20/20 Impact candidates match (0 missing, 0 extra); strict build (91 sources, 0 warnings, 0 schema warnings) and 10/10 ontology tests passed; `git diff --check` clean; ontologies untouched; 0 MECE/Trace structural findings; all `### Infrastructure & Tooling` entries and K46 disjointness confirmed. | `dc4187a` |
| Developer | `python -m unittest tests.test_contracts_and_actors tests.test_quality_analyzers tests.test_flight_profiles -v`; `git diff --check`. | 58/58 targeted tests passed in 14.626 s; `git diff --check` clean. All three `update.md` templates are byte-identical and realize F-3..F-10 plus the trusted-repository rule (`profiles/generic/` stays ontology-free); `check_contract_needs.py` enforces `^n/a\s*\([^()]*\S[^()]*\)$` (`re.IGNORECASE`) and `^checked\s*@\s*[0-9a-f]{7,40}$` (lowercase hex); `SKILL.md` updated; existing tests extended in `test_contracts_and_actors.py` and `test_quality_analyzers.py`. Both ontologies remain untouched. Full-suite acceptance remains with Tester. | `314f86c` |
| Quality | Inspect `git show 314f86c -- profiles/tool-dev/contracts/update.md profiles/tool-dev/skills/syspilot.needs-check/ tests/test_contracts_and_actors.py tests/test_quality_analyzers.py`; verify byte-identity across all three `update.md` files; run `python -m unittest tests.test_contracts_and_actors tests.test_quality_analyzers tests.test_flight_profiles -v` and `git diff --check` at `688b625`. | All three `update.md` templates are byte-identical and realize F-3..F-10 + trusted-repository rule; `check_contract_needs.py` and `SKILL.md` realize F-12; 58/58 targeted tests pass; `git diff --check` clean; coding guidelines 1–3 satisfied. | `688b625` |
| Technical Writer | `uv run python docs/docs-build.py clean`; `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; `git diff --no-index` across all three `update.md` templates; inspect 5 `doc` Needs and rendered `operations.html`/`upgrade.html`/`getting-started.html` articles; review `profiles/tool-dev/profile.md` and `profiles/generic/profile.md`; `git diff --check`. | Strict build passed (91 sources, 0 warnings, 0 schema warnings); 42/42 domain tests passed; all three `update.md` templates are byte-identical; 5/5 `doc` Needs resolve `realized_by` and `includes`; rendered guide articles contain no Needs markup; both profile cards already match the specification (`profiles/tool-dev/profile.md` lists `Update` and optional `syspilot.needs-check`, `profiles/generic/profile.md` lists `Update` without ontology obligations). `diff --check` clean. | `4dd2593` |
| Quality | `git show 4dd2593 -- docs/operations.md docs/upgrade.md`; `python docs/docs-build.py clean`; `git diff --check`; check `operations.html`, `upgrade.html`, and `getting-started.html` for Needs markup at `8ed956e`. | `docs/operations.md` and `docs/upgrade.md` accurately align with F-3..F-10 and the trusted-repository rule; strict build passed (91 sources, 0 warnings, 0 schema warnings); `git diff --check` clean; 0 Needs markup hits in rendered HTML; `Example Sync` (`314f86c` templates + aligned profile cards) confirmed. | `8ed956e` |
| Tester | At `f13f778`, `git diff --stat` and `--check 7ffea94..HEAD`; verify ontologies untouched; `git diff --no-index` across all three `update.md` templates; inspect `profiles/tool-dev/skills/syspilot.needs-check/` and docs diffs; `python docs/docs-build.py clean`; `python docs/test_docs_build.py -v`; one `python -m unittest discover -s tests -v`; adversarial regex check on F-12 waiver and SHA patterns. | Strict build passed (91 sources, 0 schema warnings); `test_docs_build.py` passed 4/4 in 0.022s; full suite passed 88/88 in 66.287s (0 skips, 0 failures). All three `update.md` templates are byte-identical (`exit_codes=0,0`) and cover F-3..F-10 plus the trusted-repository rule (`profiles/generic/` remains ontology-free). Both ontologies are untouched; `diff --check` clean. F-12 waiver regex rejects bare `n/a`, empty `n/a ()`, whitespace-only `n/a (   )`, nested parens, unclosed parens, and extra text while accepting `n/a (<reason>)` case-insensitively; SHA regex accepts 7–40 lowercase hex and rejects length 6, length 41, uppercase/mixed hex, non-hex, and uppercase `CHECKED`. Note (non-blocking): Python `$` matches before a trailing `\n`, though table cells are single-line and stripped before matching. Update walkthrough rules are verified as template/doc invariants, not a live Update run. | `f13f778` |
| Quality | Review Tester's full-suite (`88/88` pass, 0 skips), `test_docs_build.py` (`4/4`), strict build (91 sources, 0 schema warnings), template byte-identity, ontology untouched check, adversarial F-12 regex check, and `git diff --check` at `d5aae7d`. | Recorded evidence is complete, consistent with Quality's prior checks, and explicitly bounds template/doc walkthrough limits; `Acceptance Testing` approved. | `d5aae7d` |
| User | User Validation of Update Contract polish (F-3..F-10 + trusted-repository rule) and `syspilot.needs-check` waiver parity (F-12) from Crew1 worktree (`docs/_build/html/`). | Accepted (`checked @ 8baff3d`). | `8baff3d` |

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | Approval | Architecture & Specification | Quality | Approved (`checked @ a9069af`). 20/20 Impact candidates and directly identified surfaces dispositioned; `req_update_contract.rst` (`SYSP_REQ_UPDATE_CONTRACT`, `SYSP_VC_UPDATE_CONTRACT_1`) and `profiles/tool-dev/index.rst` (`SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK`, `SYSP_VC_PROFILE_TOOL_DEV_NEEDS_CHECK_2`) specify F-3..F-10 (including trusted repository) and F-12; MECE (`SYSP_REQ_UPDATE_CONTRACT` = 0 same-doc peers, `SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK` = 4 peers) and Trace (`SYSP_REQ_UPDATE_CONTRACT` = 10 edges, `SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK` = 4 edges) show 0 structural findings; strict build and 10/10 tests pass. Limits: `semantic-content-review-required` resolved for specification; `no-comparable-peers-discovered` (`req_update_contract.rst`) and `structured-coverage-data-unavailable` remain until implementation and acceptance. | `dc4187a` |
| 1 | Approval | Infrastructure Impact | Quality | Approved (`checked @ d63c037`). `### Infrastructure & Tooling` confirms the three byte-identical `update.md` templates, `syspilot.needs-check` (`check_contract_needs.py:554-556` and `SKILL.md`), domain test targets (`test_contracts_and_actors.py`, `test_quality_analyzers.py`), and zero ontology overlap with concurrent K46 (`Crew2`, disjoint hunks in `docs/syspilot/profiles/tool-dev/index.rst`). | `dc4187a` |
| 2 | Approval | Implementation | Quality | Approved (`checked @ 314f86c`). Three byte-identical `update.md` templates realize F-3..F-10 + trusted-repository rule; `syspilot.needs-check` (`check_contract_needs.py`, `SKILL.md`) enforces F-12 `n/a (<reason>)` waiver and `{7,40}` lowercase hex `checked @ <sha>`; 58/58 targeted tests pass; coding guidelines 1–3 satisfied. | `688b625` |
| 3 | Approval | User Documentation | Quality | Approved (`checked @ 4dd2593`). `docs/operations.md` and `docs/upgrade.md` align with F-3..F-10 and the trusted-repository rule; strict build passes (91 sources, 0 warnings, 0 schema warnings) and rendered guides contain 0 Needs markup. | `8ed956e` |
| 3 | Approval | Example Sync | Quality | Approved (`checked @ 314f86c`). Both `profiles/tool-dev/contracts/update.md` and `profiles/generic/contracts/update.md` and both profile cards agree with the specification within clone-and-own boundaries. | `8ed956e` |
| 4 | Approval | Acceptance Testing | Quality | Approved (`checked @ f61d168`). Full suite (`88/88` in 66.287s, 0 skips), `test_docs_build.py` (`4/4`), strict build (`0` schema warnings), three-template byte-identity, untouched ontologies, adversarial F-12 waiver/SHA checks, and `git diff --check` pass. | `d5aae7d` |
