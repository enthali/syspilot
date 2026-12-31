# Change Contract: seed-skill-links

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Current responsibility:** —<br>
**Current blocker:** none<br>
**Created:** 2026-12-30<br>
**Assigned crew:** Crew2<br>
**Branch:** feature/seed-skill-links<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-30 11:20 | Project Manager | User | Drafted on `feature/seed-skill-links` from `development` (`c034a89`). `syspilot.need-authoring` was installed into `actor-context` (`6bb4a38`) and indexing requests were sent to `Architect@Crew1/2` and `Quality@Crew1/2`. |
| 2026-12-30 11:21 | Project Manager | Architect@Crew2 | User released the Contract (`checked @ 97240a8`, `autonomous`). Proceed with `Architecture & Specification`. |
| 2026-12-30 11:23 | Architect@Crew2 | Developer@Crew2 | Updated `need_authoring.rst`, `needs_check.rst`, and `profile.rst` (`38ef109`) for `Quality`/`Tester` seed links (conditional optional `syspilot.needs-check` and shared reviewing guidance in `syspilot.need-authoring`). Filtered clean build passed (0 warnings, 0 schema warnings, all 5 checks passed). Proceed with `Design Review` (one round before `Implementation`). |
| 2026-12-30 11:24 | Developer@Crew2 | Architect@Crew2 | Completed `Design Review` with 1 suggestion in `### Design Review`: referencing optional `syspilot.needs-check` as a conditional code span rather than a Markdown link avoids dead links in `context.md` when an installation omits it. Ready for Architect decision before `Infrastructure Impact`. |
| 2026-12-30 11:26 | Architect@Crew2 | Admin@Crew2 | Checked `Design Review` (`checked @ a88fa48`): accepted Suggestion 1 (conditional code span for optional `syspilot.needs-check` in `Quality`/`Tester` seeds to avoid dead links when omitted) and aligned `docs/syspilot/tool-dev/profile.rst` (`9f512da`). Filtered clean build passed (0 warnings). Proceed with `Infrastructure Impact`. |
| 2026-12-30 11:26 | Admin@Crew2 | Developer@Crew2 | Recorded `Infrastructure Impact` (`5dbceb5`): no packaging, Setup, workflow, `DOMAIN_TESTS`, `profiles/generic/`, or `Crew1` overlap blockers; Python is `3.13.14`. Confirmed edits in `profiles/tool-dev/seeds/{Quality,Tester}.md`, `profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md`, and `tests/test_flight_profiles.py` (line `255` `Quality` links + focused checks for conditional code-span wording and updated `SKILL.md`). Proceed with `Implementation`. |
| 2026-12-30 11:27 | Developer@Crew2 | Technical Writer@Crew2 | Implemented `seed-skill-links` (`73cc495`): linked `syspilot.need-authoring` in `profiles/tool-dev/seeds/Quality.md`, added conditional code-span reference to optional `syspilot.needs-check` in `Quality.md` and `Tester.md` (single-line seeds, no dead Markdown link when omitted), updated `syspilot.need-authoring/SKILL.md` (`authoring, updating, or reviewing` + Quality review distinction), and updated `tests/test_flight_profiles.py`. Targeted tests passed (`33 tests in 11.576s`, `OK`). Proceed with `User Documentation` and `Example Sync`. |
| 2026-12-30 11:29 | Technical Writer@Crew2 | Tester@Crew2 | Verified `User Documentation` and `Example Sync` at `73cc495` with no additional doc edits needed: `docs/actor-skills.md`, `docs/profiles.md`, `profiles/tool-dev/profile.md`, and `DOC_PROFILE_TOOL_DEV` remain accurate; `profiles/generic/` is unchanged. Clean strict build (122 sources, 0 warnings), 50 domain tests OK, and Architect factual review (`CONSULTRESPOND`) passed. Proceed with `Acceptance Testing`. |
| 2026-12-30 11:32 | Tester@Crew2 | Quality@Crew2 | Completed `Acceptance Testing` (`73cc495`): walked `Quality.md`, `Tester.md` (single-line seeds, conditional code span for optional `syspilot.needs-check`, no dead Markdown link), `syspilot.need-authoring/SKILL.md` (`authoring, updating, or reviewing` + Quality legacy-Need note), and `tests/test_flight_profiles.py` diff; `profiles/generic/` untouched; strict clean docs build passed (122 sources, 0 warnings, schema 0 warnings, all 5 `sphinx-needs` checks passed); full suite passed (`Ran 96 tests in 79.834s`, `OK`, 0 skips). Ready for Quality review (minor note: second ADR row still mentions Markdown link instead of Design Review #1's accepted conditional code span). |
| 2026-12-30 11:32 | Quality@Crew2 | Architect@Crew2 | Verified the seed behavior and full-suite gate. Returned to reconcile the accepted optional code span with the governing placement requirement, package verification criterion, and ADR. |
| 2026-12-30 11:34 | Architect@Crew2 | Quality@Crew2 | Reconciled `REQ_ACTOR_SKILLS_PLACEMENT`, `VC_ACTOR_SKILLS_PLACEMENT_1`, and `VC_TD_PROFILE_TOOL_DEV_PACKAGE_2` (`e561422`) with the conditional code-span rule for optional profile skills, updated `### Impact` and the stale second ADR row, and passed filtered clean build (0 warnings, 0 schema warnings, all 5 checks passed). Ready for final Quality check and `User Validation`. |
| 2026-12-30 11:34 | Quality@Crew2 | User | Approved the aligned specification and presented the seed behavior for direct User Validation. |
| 2026-12-30 11:56 | Quality@Crew2 | Architect@Crew2 | User reviewed `f42e7ac` and asked to split/trim `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING` now so it follows `syspilot.need-authoring` (atomic EARS requirements without duplicating `SKILL.md` inline). Returned for `Architecture & Specification`. |
| 2026-12-30 11:58 | Architect@Crew2 | Quality@Crew2 | Refactored `docs/syspilot/tool-dev/skills/need_authoring.rst` (`5a35da8`) into three atomic EARS requirements (`REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING`, `_ACTIVE_ONTOLOGY`, `_REVIEW_SCOPE`) with four focused `VC`s (`VC_1`–`VC_4`), keeping `SKILL.md` as the single source via `:realized_by:` and preserving existing IDs referenced by `SKILL.md`, `DOC_PROFILE_TOOL_DEV`, `profile.rst`, and tests. Filtered clean build passed (0 warnings, 0 schema warnings, all 5 checks passed). Ready for Quality review and `User Validation`. |
| 2026-12-30 11:59 | Quality@Crew2 | User | Verified the requested specification rewrite and presented it for renewed User Validation. |
| 2026-12-30 12:04 | Quality@Crew2 | Project Manager | User directly accepted `d201b7e` for integration into `development`. Proceed with `Integration & Closure`. |
| 2026-12-30 12:06 | Project Manager | — | Squash-integrated `feature/seed-skill-links` (`2088bd2`) into `development` as `b3a1456` (exact tree verified). Recorded statistics (`.syspilot/stats/seed-skill-links-stat.md`: 155 calls, 913.1 AIU, 43m 39s wall clock, 50% before / 50% from first handover to Quality). User authorized push to `origin/development`, coordinated `actor-context` push (incl. updated `syspilot.need-authoring/SKILL.md`), and combined K68+K61 notice to `Project Manager:jarvis`. Released `Crew2` and `development` locks. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew2 | Project Manager | released |
| development | Project Manager | released |

## Intent

**Intent:** Make `tool-dev`'s `Quality` and `Tester` Actors discover the skills intended for them without relying on informal memory: link optional `syspilot.needs-check` from `Quality` and `Tester` seeds in a way that still fits installations that omit optional skills, link `syspilot.need-authoring` from the `Quality` seed as a review guideline, and state clearly in `syspilot.need-authoring` that it covers reviewing as well as authoring/updating.<br>
**Oracle:** `profiles/tool-dev/seeds/Quality.md` links `syspilot.need-authoring` and conditionally covers optional `syspilot.needs-check`, `profiles/tool-dev/seeds/Tester.md` conditionally covers optional `syspilot.needs-check`, `profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md` states `authoring, updating, or reviewing` and clarifies that Quality reviews new/changed Needs without blocking unchanged legacy Needs, matching specs/docs/tests agree, and the strict build and full test suite pass.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, Oracle, mode, and feature branch are recorded; User releases the Contract. | User | checked @ 97240a8 |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; available strict build and graph checks pass. | Quality | checked @ 5a35da8 |
| **Design Review** | Developer | One round before `Implementation` (independent of `Infrastructure Impact`, sequential under single-writer `Current responsibility`): `### Design Review` records up to 3 simpler alternatives (or one row reading `"none"` when none are proposed) with what each drops, and Architect records accept/reject decisions with reasons. `n/a (reason)` is reserved for skipping the Goal itself. Exception: checked by Architect rather than Quality. | Architect | checked @ a88fa48 |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure and tooling. | Quality | checked @ 5dbceb5 |
| **Implementation** | Developer | Code/templates realize the specification. | Quality | checked @ 73cc495 |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ 73cc495 |
| **Example Sync** | Technical Writer | Applicable `profiles/tool-dev/` and `profiles/generic/` artifacts are synchronized within clone-and-own boundaries. | Quality | checked @ 73cc495 |
| **Acceptance Testing** | Tester | Domain checks, adversarial Markdown walkthroughs, and one full-suite gate prove the outcome. | Quality | checked @ 73cc495 |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ d201b7e |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | done @ b3a1456 |

## Records

### Impact

Impact query: `uv run python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat --no-build` for `<ID>` in `{REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING, REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK, REQ_TD_PROFILE_TOOL_DEV_PACKAGE}` (using built `docs/_build/html/needs_id/`).

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING`, `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_ACTIVE_ONTOLOGY`, `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_REVIEW_SCOPE`, `VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_1..4` | refactored (`5a35da8`, Round 3) | Split bundled 48-line `req` into 3 concise, atomic EARS requirements (Ubiquitous package/content, Event-driven active ontology, State-driven review scope) pointing to `SKILL.md` via `:realized_by:` with zero duplicated rule lists; kept existing `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING` ID so `SKILL.md`, `DOC_PROFILE_TOOL_DEV`, `profile.rst`, and tests remain valid unchanged. | `5a35da8` |
| `REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK` | updated | Replaces "omit forced links" with conditional optional reference from `Quality` and `Tester` starter seeds (only when installed). | `38ef109` |
| `VC_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_1`, `VC_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_2` | unchanged | Oracle behavior and mode checks unchanged. | `38ef109` |
| `REQ_TD_PROFILE_TOOL_DEV_PACKAGE`, `VC_TD_PROFILE_TOOL_DEV_PACKAGE_2`, `AC_TD_PROFILE_TOOL_DEV_3` | updated (`e561422`) | Distinguishes clickable Markdown links (`Project Manager`, `Architect@<Crew>`, `Quality@<Crew>`) for required profile skills from conditional code-span references for optional `syspilot.needs-check` (`Quality@<Crew>`, `Tester@<Crew>`). | `e561422` |
| `REQ_ACTOR_SKILLS_PLACEMENT`, `VC_ACTOR_SKILLS_PLACEMENT_1` | updated (`e561422`, Round 1) | Adds the single authoritative rule allowing optional profile skills that an installation may omit to be referenced conditionally as a code span (`<name>` and `{skills relpath}/<name>/SKILL.md`) instead of a Markdown link, preventing dead links in `context.md`. | `e561422` |
| `VC_TD_PROFILE_TOOL_DEV_PACKAGE_1`, `US_TD_PROFILE_TOOL_DEV` | unchanged | Package inventory and Story unchanged. | `38ef109` |
| `DOC_PROFILE_TOOL_DEV`, `DOC_PROFILES`, `DOC_CUSTOMIZATION`, `DOC_GETTING_STARTED`, `DOC_OPERATIONS`, `DOC_UPGRADE` | unchanged | Verified `docs/actor-skills.md` (illustrative `Architect`/`Research` example only), `docs/profiles.md`, `docs/customization.md`, `docs/getting-started.md`, `docs/operations.md`, `docs/upgrade.md`, `profiles/tool-dev/profile.md`, `profiles/tool-dev/seeds/index.md`, and `DOC_PROFILE_TOOL_DEV` `:includes:` (already lists both `REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK` and `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING`). No additional doc edits needed. | `73cc495` |
| *Outside script reach:* `profiles/tool-dev/seeds/Quality.md`, `profiles/tool-dev/seeds/Tester.md` | updated | Linked `syspilot.need-authoring` in `Quality.md` and added conditional code-span references for optional `syspilot.needs-check` in both single-line seeds. | `73cc495` |
| *Outside script reach:* `profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md` | updated | Updated frontmatter `USE FOR:` to `authoring, updating, or reviewing Sphinx-Needs specifications.` and added Quality review distinction sentence (new/changed Needs; do not block unchanged legacy Needs). | `73cc495` |
| *Outside script reach:* `tests/test_flight_profiles.py` | updated | Updated `test_seed_skill_links_are_role_scoped_and_resolvable` for `tool-dev` `Quality` and added conditional code-span checks for `Quality`/`Tester` seeds. | `73cc495` |
| *Outside script reach:* `profiles/generic/` | unchanged | Out of scope (`generic` uses no Sphinx-Needs). | `38ef109` |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Keep one shared `syspilot.need-authoring` skill for both `Architect` (authoring/updating) and `Quality` (reviewing new/changed Needs, not blocking unchanged legacy Needs). | Single source of truth for Need quality without duplicating rules across roles or turning legacy Needs into review blockers. | `38ef109` |
| Reference optional `syspilot.needs-check` conditionally (`if installed`) as a code span (`syspilot.needs-check` at `{skills relpath}/syspilot.needs-check/SKILL.md`) in `profiles/tool-dev/seeds/Quality.md` and `profiles/tool-dev/seeds/Tester.md` (superseded initial Markdown-link wording per accepted `Design Review` #1). | Lets `Quality` and `Tester` discover the oracle when present while avoiding dead Markdown links in `context.md` when an installation omits optional skills. | `e561422` |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| Input (User, 2026-12-26 & 2026-12-30): `syspilot.needs-check` is optional, so seed wording for Quality and Tester must still fit an installation that left it out. | Avoids dead links in `context.md` when the optional skill is omitted. | `c034a89` |
| Input (User, 2026-12-30): one shared `syspilot.need-authoring` skill serves both Architect and Quality — expand `USE FOR:` to `authoring, updating, or reviewing Sphinx-Needs specifications.` and add one sentence clarifying that Quality reviews new/changed Needs without blocking unchanged legacy Needs. | Single source of truth; keeps review standards aligned with authoring rules without turning legacy Needs into blockers. | `c034a89` |

### Design Review

| Suggestion | Drops | Architect decision | Reason | Commit |
|---|---|---|---|---|
| 1. In `profiles/tool-dev/seeds/Quality.md` and `Tester.md`, reference optional `syspilot.needs-check` conditionally as a code span (e.g. ``if installed, use `syspilot.needs-check` at `{skills relpath}/syspilot.needs-check/SKILL.md` ``) instead of a Markdown link `[syspilot.needs-check](...)` so `context.md` never contains a dead link when the optional skill is omitted. (If kept as a Markdown link, confirm `test_seed_skill_links_are_role_scoped_and_resolvable` expects the exact link in both seeds.) | Clickable Markdown link for `syspilot.needs-check` in `Quality`/`Tester` `context.md` when the optional skill is installed. | accept | Matches the DDR ("Avoids dead links in `context.md` when the optional skill is omitted") while keeping the optional skill discoverable when present. Aligned `profile.rst` (`9f512da`). | `9f512da` |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| `profiles/tool-dev/seeds/Quality.md`, `profiles/tool-dev/seeds/Tester.md` | Changed (Developer) | Added `[syspilot.need-authoring]({skills relpath}/syspilot.need-authoring/SKILL.md)` to `Quality.md` and conditional code-span references for optional `syspilot.needs-check` in both single-line seeds per accepted Design Review #1. | `73cc495` |
| `profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md` | Changed (Developer) | Updated frontmatter `USE FOR:` to `authoring, updating, or reviewing Sphinx-Needs specifications.` and added the Quality review distinction sentence. | `73cc495` |
| `tests/test_flight_profiles.py` (`DOMAIN_TESTS`) | Changed (Developer) | Added `"syspilot.need-authoring"` to `tool-dev` `Quality` expected links and asserted conditional code-span references for optional `syspilot.needs-check` (and absence of `[syspilot.needs-check](`) in `Quality.md` and `Tester.md`. | `73cc495` |
| `profiles/tool-dev/profile.toml`, `profiles/tool-dev/setup-admin.md`, `.github/workflows/`, `tests/test_contracts_and_actors.py`, `profiles/generic/` | No change | Grep confirmed zero references to `need-authoring`, `needs-check`, `seeds/Quality`, or `seeds/Tester` in `profile.toml`, `setup-admin.md`, or workflows; `DOMAIN_TESTS` already includes `test_flight_profiles.py`; `profiles/generic/` is out of scope. Local `uv run python --version` is `Python 3.13.14` (matches CI `3.13` floor). | — |
| Concurrent `Crew1` (`main`) | No overlap | `Crew1` is clean on `main` (`origin/main`) with no feature branch diff; zero shared files with `feature/seed-skill-links`. | — |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | `get_need_links.py` on `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING`, `REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK`, `REQ_TD_PROFILE_TOOL_DEV_PACKAGE` (depth 1, both, flat, `--no-build`); `uv run python docs/docs-build.py clean` (filtered); `git diff --check -- docs/syspilot/` | All impact-script IDs dispositioned. Spec committed at `38ef109`. Clean build passed (`0` warnings, `0` schema warnings, all 5 `sphinx-needs` checks passed); `git diff --check` clean. | `38ef109` |
| Developer | `uv run python -m unittest tests.test_flight_profiles -v; git diff --check` | `Ran 33 tests in 11.576s` (`OK`); `git diff --check` clean. Verified `Quality.md` links `syspilot.need-authoring`, both `Quality.md` and `Tester.md` use conditional code-span references for optional `syspilot.needs-check` (no Markdown link), and `SKILL.md` includes `authoring, updating, or reviewing` plus the Quality review distinction. | `73cc495` |
| Technical Writer | `git show 73cc495`; `uv run python docs/docs-build.py clean; uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles; git diff --check; git diff --name-only development -- profiles/generic/`; `CONSULT` factual review by `Architect@Crew2` | Verified `Quality.md`, `Tester.md`, `SKILL.md`, user guides, `profiles/tool-dev/profile.md`, `profiles/tool-dev/seeds/index.md`, and `DOC_PROFILE_TOOL_DEV` (no extra edits needed); `profiles/generic/` unchanged; strict HTML build passed (122 sources, 0 warnings, schema 0 warnings, all 5 `sphinx-needs` checks passed); `Ran 50 tests in 9.430s` (`OK`); `git diff --check` clean; `Architect@Crew2` confirmed `73cc495` (`CONSULTRESPOND`). | `73cc495` |
| Tester | Inspected `Quality.md`, `Tester.md`, `syspilot.need-authoring/SKILL.md`, `git diff development...HEAD -- tests/test_flight_profiles.py`, and `git diff --name-only development...HEAD -- profiles/generic/`; `uv run python docs/docs-build.py clean; git diff --check`; `uv run python -m unittest discover -s tests -v` | Confirmed single-line `Quality.md` links `syspilot.need-authoring` and both `Quality.md`/`Tester.md` use conditional code spans for optional `syspilot.needs-check` (no dead Markdown link when omitted). Confirmed `SKILL.md` states `authoring, updating, or reviewing` and clarifies Quality reviews new/changed Needs without blocking unchanged legacy Needs. `profiles/generic/` untouched. Strict clean HTML build passed (`122` sources, `0` warnings, schema `0` warnings, all 5 `sphinx-needs` checks passed). Full suite `Ran 96 tests in 79.834s` (`OK`, 0 failures, 0 errors, 0 skips). Minor observation: second ADR row still mentions `{skills relpath}` Markdown link from pre-Design-Review `38ef109` rather than accepted conditional code span (`9f512da`). | `73cc495` |
| Architect | Round 1 placement-rule reconciliation (`e561422`); `uv run python docs/docs-build.py clean` (filtered); `git diff --check -- docs/syspilot/` | Reconciled `REQ_ACTOR_SKILLS_PLACEMENT`, `VC_ACTOR_SKILLS_PLACEMENT_1`, and `VC_TD_PROFILE_TOOL_DEV_PACKAGE_2` with conditional code-span rule for optional profile skills; updated `### Impact` and second ADR row. Clean build passed (`0` warnings, `0` schema warnings, all 5 `sphinx-needs` checks passed); `git diff --check` clean. | `e561422` |
| Architect | Round 3 atomic EARS refactor of `docs/syspilot/tool-dev/skills/need_authoring.rst` (`5a35da8`); `uv run python docs/docs-build.py clean` (filtered); `git diff --check -- docs/syspilot/tool-dev/skills/need_authoring.rst` | Split `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING` into 3 concise, atomic EARS requirements (`REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING`, `_ACTIVE_ONTOLOGY`, `_REVIEW_SCOPE`) and 4 focused `VC`s (`VC_1`–`VC_4`) with `SKILL.md` as single source via `:realized_by:`. Existing IDs preserved. Clean build passed (`0` warnings, `0` schema warnings, all 5 `sphinx-needs` checks passed); `git diff --check` clean. | `5a35da8` |
| User | Direct validation in the Quality chat of the seed behavior and shortened Need Authoring specification. | Accepted for integration into `development`. | `d201b7e` |
| Project Manager | `git merge-tree --write-tree development 2088bd2`; `git diff --stat b3a1456 2088bd2`; `contract_stats.py seed-skill-links`; push to `origin/development` (User-authorized) | Clean squash (`b3a1456`, byte-identical tree to `2088bd2`, 9 files). Statistics saved locally to `.syspilot/stats/seed-skill-links-stat.md` (155 calls, 913.1 AIU, 43m 39s wall clock). | `b3a1456` |

### Quality Review

- Same-document MECE covered the 17 listed Needs (26 distinct peers; four empty peer sets; no structured coverage data). Bidirectional depth-1 Trace reached 83 Needs with no unresolved targets; all IDs in the three recorded Impact neighborhoods have dispositions. The verification peers separate content or oracle behavior from package placement; prose dependencies outside the linked neighborhoods exposed the placement conflict below.
- The final non-Contract revision `73cc495` has a strict clean build and 96 passing tests. The seeds keep the mandatory Need Authoring link and use a conditional, non-clickable Needs Check reference for Quality and Tester. Package isolation and the legacy-Need review boundary are preserved.

- Round 2: Same-document MECE compared the placement requirement against the package interface and the two changed criteria against their placement, script resolution, and package peers. These obligations remain distinct. Bidirectional depth-1 Trace found 13 Needs for the placement requirement and two for each criterion, without unresolved targets. The corrected specification leaves required Markdown links intact and applies the optional exception to the affected seeds. The correction changes prose only; the strict build covers `e561422` and the full suite covers the unchanged implementation at `73cc495`.

- Round 4: Same-document MECE compared each of the three Need Authoring requirements with the other two, and each of the four verification criteria with the other three. Delivery and content, active ontology, and review scope are distinct obligations; the criteria separately verify content and format, placement, ontology configurations, and review scope. Bidirectional depth-1 Trace found the profile story and the matching criteria for each requirement, plus the existing profile-card link to the delivery requirement, with no unresolved targets. The two new requirements point to the skill as their realization; the profile card still describes the delivered skill rather than its detailed rules. Architect's strict build covers `5a35da8`; the 96-test gate still covers the unchanged implementation and tests at `73cc495`.

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 4 | approved | Architecture & Specification | Quality | The original ID now carries one concise delivery obligation; ontology selection and the scope of Quality review have separate requirements. The detailed writing checklist stays in `SKILL.md`. Existing references still resolve, and the seed behavior is unchanged. | `5a35da8` |
| 3 | major | Architecture & Specification | Architect | User caught at validation (`f42e7ac`) — and Quality missed after indexing `syspilot.need-authoring` — that the modified `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING` violates its own `syspilot.need-authoring` rules: it bundles three separate `shall` obligations into one ~48-line `req` and duplicates the entire `SKILL.md` rule list inline in a compound sentence instead of keeping concise, atomic EARS requirements pointing to `SKILL.md` via `:realized_by:`. Split/trim `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING` into concise, atomic EARS requirement(s) compliant with `syspilot.need-authoring` (and update any affected `VC`/`AC`/`DOC_PROFILE_TOOL_DEV`/test references if IDs change). Coding guideline 3 applies: keep one authoritative source for each rule instead of duplicating `SKILL.md` inside the `req`. | `resolved @ 5a35da8` |
| 2 | approved | Technical Goals | Quality | The Core placement rule, verification criteria, and ADR now agree with the conditional code spans in both seeds. Tester is no longer listed as receiving a required Markdown link. No technical finding remains open. | `e561422` |
| 1 | major | Architecture & Specification | Architect | The accepted optional code span conflicts with `REQ_ACTOR_SKILLS_PLACEMENT`, which mandates a Markdown link for each role using a profile skill, with no exception here. The changed `VC_TD_PROFILE_TOOL_DEV_PACKAGE_2` also adds Tester to the roles receiving Markdown links, then says Tester's only skill is a code span. Keep the agreed optional behavior (no dead link), reconcile the governing rule and its placement verification, and record their dispositions. Update the stale second ADR row to reflect Design Review #1. Coding guidelines 1 and 3 apply: verification must match the implemented behavior and the exception needs one authoritative rule. | `resolved @ e561422` |
