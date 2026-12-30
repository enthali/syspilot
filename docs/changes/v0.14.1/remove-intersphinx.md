# Change Contract: remove-intersphinx

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-26<br>
**Assigned crew:** Crew2<br>
**Branch:** feature/remove-intersphinx<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-26 15:36 | Project Manager | Project Manager | Drafted Change Contract on `feature/remove-intersphinx` from `development` (`890b2d9`). Awaiting User `Intent & Release` check before handoff to `Architect@Crew2`. |
| 2026-12-26 15:37 | Project Manager | Architect@Crew2 | User checked `Intent & Release` @ `264f664` (`Operation Mode: autonomous`). Handed off for `Architecture & Specification`. |
| 2026-12-26 15:39 | Architect@Crew2 | Developer@Crew2 | Completed `Architecture & Specification` (`56c4d25`): no specification Needs require changes; confirmed zero `:py:`/intersphinx cross-references in active `docs/`. Scope is limited to `docs/conf.py` and `docs/operations.md:352`. Proceed with `Design Review` (one round before `Implementation`). |
| 2026-12-26 17:16 | Developer@Crew2 | Architect@Crew2 | Completed `Design Review` (`none`): removing the unused extension from `docs/conf.py` and the obsolete sentence from `docs/operations.md:352` is already minimal. Ready for Architect decision before `Infrastructure Impact`. |
| 2026-12-26 17:16 | Architect@Crew2 | Admin@Crew2 | Checked `Design Review` (`checked @ 9ebe51f`): agreed with `none` — the two-file removal is already minimal. Proceed with `Infrastructure Impact`. |
| 2026-12-26 17:17 | Admin@Crew2 | Developer@Crew2 | Recorded `Infrastructure Impact` (`ef9bf3d`): confirmed changes are limited to `docs/conf.py` (lines 25, 114–118) and `docs/operations.md` (line 352, Technical Writer); zero references in workflows, scripts, tests, `docs/requirements.txt`, `profiles/`, or `docs/Syspilot Contracts/`, Python is `3.13.14`, and no overlap with `Crew1`. Proceed with `Implementation`. |
| 2026-12-26 17:18 | Developer@Crew2 | Technical Writer@Crew2 | Removed `'sphinx.ext.intersphinx'` and `intersphinx_mapping` from `docs/conf.py` (`1375ac8`). Clean strict Sphinx build passed (121 sources, 0 warnings, 0 schema warnings, all 5 `sphinx-needs` checks passed, no intersphinx inventory loaded) and `OntologySchemaTests` passed (`3 tests in 0.060s`, `OK`). Proceed with `User Documentation` (`docs/operations.md:352`) and `Example Sync` confirmation. |
| 2026-12-26 17:20 | Technical Writer@Crew2 | Tester@Crew2 | Removed the obsolete `docs.python.org` network-access sentence from `docs/operations.md` (`3d9056a`), confirmed `profiles/{tool-dev,generic}/` need no edits (`Example Sync` `n/a`), verified zero active `intersphinx`/`docs.python.org`/`network access` hits, clean strict build (121 sources, 0 warnings), 48 domain tests OK, and Architect factual review (`CONSULTRESPOND`). Proceed with `Acceptance Testing`. |
| 2026-12-26 17:23 | Tester@Crew2 | Quality@Crew2 | Completed `Acceptance Testing` (`3d9056a`): confirmed two-file diff (`docs/conf.py`, `docs/operations.md`), `profiles/` untouched, `docs/conf.py` is the sole `conf.py`, zero active `intersphinx`/`docs.python.org`/`network access` hits (`git grep` exit `1`), strict clean docs build passed (121 sources, 0 warnings, no intersphinx inventory loaded, all 5 `sphinx-needs` checks passed), and full suite passed (`Ran 94 tests in 89.800s`, `OK`, 0 skips). Ready for Quality review. |
| 2026-12-26 17:23 | Quality@Crew2 | User | Checked the technical Goals against the two-file change and final test evidence. Presented the outcome for direct User Validation. |
| 2026-12-26 17:27 | Quality@Crew2 | Project Manager | User directly accepted the outcome presented at `7dbf55e` and authorized integration into `development`. Proceed with Integration & Closure. |
| 2026-12-26 17:28 | Project Manager | — | Squash-integrated `feature/remove-intersphinx` (`4fc4574`) into `development` as `266f562` (byte-identical tree verified). Recorded statistics (`.syspilot/stats/remove-intersphinx-stat.md`: 107 calls, 641.7 AIU, 32m 44s active time, 79% before / 21% from first handover to Quality). User authorized push to `origin/development`; released `Crew2` and `development` locks. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew2 | Project Manager | released |
| development | Project Manager | released |

## Intent

**Intent:** Remove unused `sphinx.ext.intersphinx` configuration and its `docs.python.org` network dependency from Syspilot's documentation build, as requested by the User on 2026-12-26.<br>
**Oracle:** `sphinx.ext.intersphinx` and `intersphinx_mapping` are removed from `docs/conf.py`, active documentation no longer states that the strict build requires `docs.python.org` network access, no other `conf.py` or profile scaffold carries `intersphinx`, and the clean strict Sphinx build and relevant tests pass without loading intersphinx.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Goal, Value, Scope, Observable Outcome, mode, and feature branch are recorded; User releases the Contract. | User | checked @ 264f664 |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; available strict build and graph checks pass. | Quality | checked @ 56c4d25 |
| **Design Review** | Developer | One round before `Implementation` (independent of `Infrastructure Impact`, sequential under single-writer `Current responsibility`): `### Design Review` records up to 3 simpler alternatives (or one row reading `"none"` when none are proposed) with what each drops, and Architect records accept/reject decisions with reasons. `n/a (reason)` is reserved for skipping the Goal itself. Exception: checked by Architect rather than Quality. | Architect | checked @ 9ebe51f |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure and tooling. | Quality | checked @ ef9bf3d |
| **Implementation** | Developer | Code/templates realize the specification. | Quality | checked @ 1375ac8 |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ 3d9056a |
| **Example Sync** | Technical Writer | Applicable `profiles/tool-dev/` and `profiles/generic/` artifacts are synchronized within clone-and-own boundaries. | Quality | n/a (no `conf.py` scaffold and zero `intersphinx`/`docs.python.org` references in `profiles/tool-dev/` or `profiles/generic/`) |
| **Acceptance Testing** | Tester | Domain checks, adversarial Markdown walkthroughs, and one full-suite gate prove the outcome. | Quality | checked @ 3d9056a |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ 7dbf55e (direct User acceptance in Quality chat, 2026-12-26) |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | done @ 266f562 |

## Records

### Impact

Impact query: `uv run python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat --no-build` for `<ID>` in `{SYSP_DOC_OPERATIONS, SYSP_REQ_RELEASE_PREFLIGHT}` (using built `docs/_build/html/needs_id/`).

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `SYSP_DOC_OPERATIONS` | updated (prose only) | Realizes `docs/operations.md`; removed the obsolete `docs.python.org` network-access sentence at line 352. No Need edit required. | `3d9056a` |
| `SYSP_REQ_RELEASE_PREFLIGHT`, `SYSP_VC_RELEASE_PREFLIGHT_1`, `SYSP_VC_RELEASE_PREFLIGHT_2` | unchanged | Do not prescribe `intersphinx` or `docs.python.org` network access. | `56c4d25` |
| `SYSP_REQ_RELEASE_CONTRACT`, `SYSP_US_RELEASE_CONTRACT`, `SYSP_DOC_BRANCHING` | unchanged | No `intersphinx` or `docs.python.org` dependency. | `56c4d25` |
| `SYSP_REQ_ACTOR_SKILLS_PLACEMENT`, `SYSP_REQ_ACTOR_WORKTREES`, `SYSP_REQ_CONTRACT_GOALS`, `SYSP_REQ_CONTRACT_STATE`, `SYSP_REQ_CONTRACT_STATISTICS_CLOSURE`, `SYSP_REQ_FLIGHT_PROFILE_PACKAGE`, `SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE`, `SYSP_REQ_GEN_PROFILE_GENERIC_SETUP`, `SYSP_REQ_MODEL_CONSIDERATIONS`, `SYSP_REQ_RELEASE_AUTHORIZATION`, `SYSP_REQ_RELEASE_CLOSURE`, `SYSP_REQ_RELEASE_INVENTORY`, `SYSP_REQ_RELEASE_PUBLICATION`, `SYSP_REQ_RELEASE_RECORD_REVIEW`, `SYSP_REQ_RELEASE_REVALIDATION`, `SYSP_REQ_RELEASE_VERSION`, `SYSP_REQ_SETUP`, `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_REQ_SETUP_ADMIN_TRANSFER`, `SYSP_REQ_SETUP_CONTINUATION`, `SYSP_REQ_SETUP_CONTINUATION_REQUEST`, `SYSP_REQ_SETUP_JARVIS`, `SYSP_REQ_SETUP_SOURCE`, `SYSP_REQ_SETUP_STATISTICS`, `SYSP_REQ_TD_ADMIN`, `SYSP_REQ_TD_CODING_GUIDELINES`, `SYSP_REQ_TD_ONTOLOGY_LINK_OBLIGATIONS`, `SYSP_REQ_TD_PROFILE_TOOL_DEV_PACKAGE`, `SYSP_REQ_TD_SETUP_ACTORS`, `SYSP_REQ_TD_SETUP_BRANCHES`, `SYSP_REQ_TD_SETUP_CONTINUATION_RECEIPT`, `SYSP_REQ_TD_SETUP_GATES`, `SYSP_REQ_TD_SETUP_HANDOFF`, `SYSP_REQ_TD_SETUP_INSTALLATION`, `SYSP_REQ_TD_SETUP_ONTOLOGY`, `SYSP_REQ_TD_SETUP_SCRIPT`, `SYSP_REQ_TD_SETUP_TOOLS`, `SYSP_REQ_TD_SETUP_UPDATES`, `SYSP_REQ_UPDATE_CONTRACT` | unchanged | Reported by depth-1 query on `SYSP_DOC_OPERATIONS`; unrelated to `intersphinx` or `docs.python.org`. | `56c4d25` |
| *Outside script reach:* `docs/conf.py` | removed | Removed `'sphinx.ext.intersphinx'` and the `# -- Intersphinx Configuration --` / `intersphinx_mapping` block (7 lines deleted). | `1375ac8` |
| *Outside script reach:* `docs/operations.md` | updated | Removed the obsolete sentence at line 352 stating the strict build needs network access to `docs.python.org` and reflowed the following sentence. | `3d9056a` |
| *Outside script reach:* `profiles/tool-dev/`, `profiles/generic/` | unchanged | Grep confirmed zero `intersphinx` or `docs.python.org` references and no `conf.py` in either profile scaffold (`Example Sync` has no edits needed). | `56c4d25` |
| *Historical records:* `docs/changes/v0.10.0/release-contract-preflight.md`, `docs/releases/v0.10.0.md`–`v0.13.0.md` | unchanged (historical) | Closed records describing past builds when intersphinx was active. | `56c4d25` |

Preliminary probe (PM, `890b2d9`): strict Sphinx build (`warningiserror=True`, `keep_going=True`, Sphinx v9.1.0) in a temporary output directory with `sphinx.ext.intersphinx` stripped and `intersphinx_mapping = {}` (`Intersphinx loaded: []`) passed with exit code 0 (121 sources, 0 schema warnings, all 5 sphinx-needs checks passed).

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Remove `sphinx.ext.intersphinx` and `intersphinx_mapping` from `docs/conf.py` without introducing a replacement extension or local inventory cache. | Repository-wide grep confirmed zero `:py:`/`intersphinx` cross-references in active docs and zero profile scaffold references; removing the unused extension eliminates the unnecessary `docs.python.org` network dependency and makes strict builds work offline (KISS). | `56c4d25` |
| Leave historical Change and Release records (`docs/changes/v0.10.0/release-contract-preflight.md`, `docs/releases/v0.10.0.md`–`v0.13.0.md`) unchanged. | They accurately record build requirements at the time those releases ran. | `56c4d25` |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|

### Design Review

| Suggestion | Drops | Architect decision | Reason | Commit |
|---|---|---|---|---|
| none | — | agreed | Removing the unused extension/mapping from `docs/conf.py` and the obsolete sentence from `docs/operations.md:352` is already minimal. | `9ebe51f` |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| `docs/conf.py` | Changed (Developer) | Removed `'sphinx.ext.intersphinx'` and `# -- Intersphinx Configuration --` / `intersphinx_mapping`. | `1375ac8` |
| `docs/operations.md` | Required follow-up (Technical Writer) | Directly confirmed line 352 states `"The strict build needs network access to `docs.python.org`."` Remove that sentence during `User Documentation`. | — |
| `.github/workflows/`, `scripts/`, `tests/`, `docs/docs-build.py`, `docs/test_docs_build.py`, `docs/requirements.txt`, `profiles/`, `docs/Syspilot Contracts/` | No change | Case-insensitive grep confirmed zero references to `intersphinx`, `docs.python.org`, or `network access`. `intersphinx` is a built-in Sphinx extension, so no dependency manifest change is needed. | — |
| Build runtime / CI (`release.yml`, `pages.yml`) | No change (benefit: offline build) | Local `uv run python --version` is `Python 3.13.14` (matches CI `3.13` floor). Both workflows run `uv run python docs/docs-build.py clean` and will no longer require `docs.python.org` network access once removed from `docs/conf.py`. | — |
| Concurrent `Crew1` (`feature/syspilot-update-v0.14.0`) | No overlap | `git -C Crew1 diff --name-only development...HEAD` lists only `docs/changes/syspilot-update-v0.14.0.md`; zero shared files with `feature/remove-intersphinx`. | — |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | Repo-wide case-insensitive grep for `intersphinx\|docs\.python\.org`; active `docs/` grep for `:(py:)?(class\|func\|mod\|meth\|exc\|data\|const\|obj):` (excluding `changes/`, `releases/`); `get_need_links.py` on `SYSP_DOC_OPERATIONS` and `SYSP_REQ_RELEASE_PREFLIGHT` (depth 1, both, flat, `--no-build`) | Active hits exist only in `docs/conf.py` (lines 25, 114–118) and `docs/operations.md` (line 352); zero Python intersphinx roles found in active docs; zero hits in `profiles/` or `docs/syspilot/`. All impact-script IDs dispositioned. | `56c4d25` |
| Developer | `uv run python docs/docs-build.py clean; git diff --check`; `uv run python -m unittest tests.test_ontology_and_needs_graph.OntologySchemaTests -v` | Strict HTML build passed (121 sources, 0 warnings, schema validation 0 warnings, all 5 `sphinx-needs` checks passed, no `loading intersphinx inventory` output); `git diff --check` clean; `Ran 3 tests in 0.060s` (`OK`). | `1375ac8` |
| Technical Writer | `uv run python docs/docs-build.py clean; uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles; git diff --check; git grep -in -E 'intersphinx\|docs\.python\.org\|network access' -- ':!docs/changes' ':!docs/releases'`; `CONSULT` factual review by `Architect@Crew2` | Strict HTML build passed (121 sources, 0 warnings, schema validation 0 warnings, all 5 `sphinx-needs` checks passed, no `loading intersphinx inventory` output); `Ran 48 tests in 15.680s` (`OK`); `git diff --check` clean; zero active hits (`exit 1`); `profiles/{tool-dev,generic}/` confirmed unchanged; no Needs markup in realized guides; `Architect@Crew2` confirmed `3d9056a` factually accurate against `56c4d25` / `1375ac8` (`CONSULTRESPOND`). | `3d9056a` |
| Tester | `git diff development...HEAD -- docs/conf.py docs/operations.md`; `git grep -in -E 'intersphinx\|docs\.python\.org\|network access' -- ':!docs/changes' ':!docs/releases'`; `git diff --name-only development...HEAD -- profiles/`; `git ls-files '*conf.py'`; `uv run python docs/docs-build.py clean; git diff --check`; `uv run python -m unittest discover -s tests -v` | Only `docs/conf.py` (extension + mapping removed) and `docs/operations.md` (network-access sentence removed) changed outside the Contract. Zero active hits (`exit 1`), `profiles/` untouched, `docs/conf.py` is the only tracked `conf.py`. Strict clean HTML build passed (`121` sources, `0` warnings, schema `0` warnings, all 5 `sphinx-needs` checks passed, no intersphinx inventory loaded). Full suite `Ran 94 tests in 89.800s` (`OK`, 0 failures, 0 errors, 0 skips). | `3d9056a` |
| Project Manager | `git diff 266f562 4fc4574 --stat`; `contract_stats.py remove-intersphinx`; push to `origin/development` (User-authorized) | Tree matches `4fc4574` exactly (0 diff). Statistics saved locally to `.syspilot/stats/remove-intersphinx-stat.md` (107 calls, 641.7 AIU, 32m 44s active). | `266f562` |

### Quality Review

- Same-document MECE started from the 46 Impact Needs and examined 103 distinct Needs. No structural findings; seven roots had no same-document peers, and structured coverage data was unavailable.
- Bidirectional depth-1 Trace from the same roots reached 202 distinct Needs, with no unresolved targets. Both Impact query neighborhoods are fully dispositioned. The source diff and rendered Operations guide confirm that the Python inventory dependency is gone and the release preflight failure rule is unchanged; the graph alone cannot establish this. No claim is made about offline dependency installation.

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | — | Technical Goals | Quality | No open findings. The only product changes remove the unused extension and mapping and update Operations. Profile scaffolds are unaffected; the strict build reported no inventory load or warnings, and all 94 tests passed. Proceed to User Validation. | `3d9056a` |
