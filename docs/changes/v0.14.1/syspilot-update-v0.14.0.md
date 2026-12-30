# Update Contract: syspilot-update-v0.14.0

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/update.md`. Read the selected reference first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** —<br>
**Current blocker:** none<br>
**Created:** 2026-12-24<br>
**Assigned crew:** Crew1<br>
**Branch:** `feature/syspilot-update-v0.14.0`<br>
**Operation Mode:** user-guided<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-24 03:54 | Project Manager | User | Drafted `v0.14.0` Update Contract on `feature/syspilot-update-v0.14.0` (`a2c61d9`) from pre-`v0.14.0` baseline `37a2b19` to tagged release `v0.14.0` (`ca1955c`). Ready for `Intent & Release` check. |
| 2026-12-24 04:07 | Project Manager | Admin@Crew1 | User checked `Intent & Release` (`checked @ cdb071e`) and released the Update Contract in `user-guided` mode. Proceed with `Delta and Pin Check` (walk the User through each non-mechanical decision in chat; no target edits before `Delta and Pin Check` is `checked @ <sha>` by User). |
| 2026-12-26 17:38 | User | Developer@Crew1 | Checked `Delta and Pin Check` (`checked @ 3c9ce6b`, User replied `"1 ja 2 bei allen 4"`). Apply approved delta: update `docs/Syspilot Actors/index.md` roster to `Research@Lab`; copy `syspilot.needs-check` verbatim from `ca1955c` into `C:\workspace\actor-context\syspilot\skills\syspilot.needs-check\`; and send own-memory link requests to `Quality@Crew1`, `Tester@Crew1`, `Quality@Crew2`, and `Tester@Crew2` (no direct edit of another Actor's `context.md`). Retain all documented deviations. Leave `.syspilot/project.toml` for Admin's `Verified Baseline`. |
| 2026-12-26 17:41 | Developer@Crew1 | Quality@Crew1 | Applied approved `v0.14.0` delta: updated `docs/Syspilot Actors/index.md` (`000e914`), installed `syspilot.needs-check` verbatim from `ca1955c` into `C:\workspace\actor-context\syspilot\skills\syspilot.needs-check\` (`4e02363` in `actor-context`), and queued own-memory link requests to `Quality@Crew1`, `Tester@Crew1`, `Quality@Crew2`, and `Tester@Crew2`. 48/48 targeted tests and strict docs build pass; `.syspilot/project.toml` left for Admin. |
| 2026-12-26 17:43 | Quality@Crew1 | Tester@Crew1 | Checked `Apply Update` (`checked @ 000e914`, reviewed at `fff1b66`; `Quality@Crew1` indexed `syspilot.needs-check` at `actor-context` `46c7979`). Proceed with `Revalidation`. |
| 2026-12-26 17:46 | Tester@Crew1 | Quality@Crew1 | Review `Revalidation` at `0d2955f`; strict build (121 sources, 0 warnings), `test_docs_build.py` (4/4), full suite (94/94, 0 skips), installed `syspilot.needs-check` byte-identity/`--help`, and own `context.md` indexing pass. |
| 2026-12-26 17:47 | Quality@Crew1 | Admin@Crew1 | Checked `Revalidation` (`checked @ 0d2955f`, reviewed at `4a817af`). Proceed with `Verified Baseline` (`.syspilot/project.toml` -> `v0.14.0` / `ca1955c`). |
| 2026-12-26 17:48 | Admin@Crew1 | Quality@Crew1 | Review `Verified Baseline` (`done @ 3d21ee5`): `.syspilot/project.toml` records `source_tag = "v0.14.0"`, `source_commit = "ca1955cddc8a64e65041ffb375b0929e373f3b2f"`, `flight_profile = "tool-dev"`, all 6 `installed_contracts`, and `baseline_status = "verified"`. |
| 2026-12-26 17:49 | Quality@Crew1 | Project Manager@ | Checked `Verified Baseline` (`checked @ 3d21ee5`, reviewed at `bcba52b`). All execution and verification Goals are checked; handing off for `Integration & Closure`. |
| 2026-12-26 17:59 | Project Manager | — | Squash-integrated `feature/syspilot-update-v0.14.0` (`5c45597`) into `development` as `74a64eb` (disjoint from `65cfe7e`, `890b2d9`, and `60ef4db`; all preserved). Verified all 4 Actors (`Quality@Crew1`, `Tester@Crew1`, `Quality@Crew2`, `Tester@Crew2`) indexed `syspilot.needs-check`. Recorded statistics (`.syspilot/stats/syspilot-update-v0.14.0-stat.md`: 267 calls / 2660.5 AIU total, 80 calls / 941.8 AIU in `Crew1`). User authorized push to `origin/development`; released `Crew1` and `development` locks. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | released |
| development | Project Manager | released |

## Intent

**Intent:** Move Syspilot's own `tool-dev` installation from the untagged pre-`v0.14.0` baseline (`37a2b193bb32950b8de722c36a22034d7ebb931e`) to the published `v0.14.0` release tag (`ca1955cddc8a64e65041ffb375b0929e373f3b2f`), exercising the polished Update Contract workflow on Syspilot itself.<br>
**Oracle:** Reviewed delta and approved decisions are applied against `v0.14.0` (`ca1955c`), deviations carry their reasons, `.syspilot/project.toml` records the verified `v0.14.0` tag and commit, and the strict documentation build and full test suite pass.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Profile, target, branch and outcome are recorded; User releases the Contract. | User | checked @ cdb071e |
| **Delta and Pin Check** | Admin | Baseline evidence is assessed and the exact target is verified; the complete per-artifact delta, dependent checks and proposed deviations are recorded and approved before target edits. Unknown baseline evidence has a User decision. | User | checked @ 3c9ce6b |
| **Apply Update** | Developer | Approved decisions are applied against the target, deviations have reasons, dependent checks are migrated, and historical records remain unchanged. | Quality | checked @ 000e914 |
| **Revalidation** | Tester | Agreed checks pass; failures and exact-base comparisons are recorded and unresolved failures block. | Quality | checked @ 0d2955f |
| **Verified Baseline** | Admin | After Apply Update and Revalidation are checked and agreed checks succeed, the installed baseline records the exact verified target pin and approved selections. | Quality | checked @ 3d21ee5 |
| **Integration & Closure** | Project Manager | All other Goals are checked; integration, remote disposition and resource release are recorded. | — | done @ 74a64eb |

## Records

### Governing References

Local governing files exist (`docs/Syspilot Contracts/update.md` and `docs/Syspilot Contracts/contract-documents.md`).

| Target repository | Tag | Resolved commit | update.md source path | contract-documents.md source path | User approval |
|---|---|---|---|---|---|

### Baseline and Target

**Installed profile and selections:** `tool-dev`; installed Contracts: `contract-documents.md`, `change.md`, `update.md`, `release.md`, `process-change.md`, `model-considerations.md`<br>
**Baseline source:** `https://github.com/enthali/syspilot`, `source_tag = ""`, `source_commit = "37a2b193bb32950b8de722c36a22034d7ebb931e"` (recorded in `.syspilot/project.toml`, `baseline_status = "verified"`)<br>
**Update branch base:** `a2c61d9e434ab24b235b8c65eac66a0ecb09c0dd`<br>
**Target source:** `https://github.com/enthali/syspilot`, tag `v0.14.0` (annotated tag `54c57b74b9a4acd31855b525df90fc2ed49374f6`), resolved commit `ca1955cddc8a64e65041ffb375b0929e373f3b2f` (confirmed via `origin` remote and `git branch -a --contains`: on `main`, `origin/main`, `development`, `origin/development`).

### Delta and Decisions

`git diff --stat 37a2b19 ca1955c -- profiles/tool-dev`: 19 files changed (`+920 / -93`). Non-profile changes between `37a2b19` and `ca1955c`: 182 files (specs, guides, workflows, release notes, archived Changes, and tests).

| Artifact / destination | Installed upstream state | Current state | Target upstream state | Impact / dependent checks | Recommendation | User decision / deviation reason |
|---|---|---|---|---|---|---|
| Already matching `v0.14.0` target (`contract-documents.md`, `update.md`, `process-change.md`, `syspilot.contract-handling.instructions.md`, `actors/{Architect,Developer,Quality,Research,Tester}.md`, `scaffold/{coding-guidelines.md,docs-build.py,requirements.txt}`, `skills/{syspilot.ontology,syspilot.retro}/SKILL.md`, `.syspilot/LICENSE`) | Known (`37a2b19`) | Byte-identical to `ca1955c` | Changed or same in `v0.14.0` | Existing byte-equality tests in `test_contracts_and_actors.py` and `test_flight_profiles.py` | Retain unchanged | Approved (retain unchanged) |
| `contracts/change.md` → `docs/Syspilot Contracts/change.md` | Known (`37a2b19`) | Differs only in local tailoring (`development`/`main`, local `Definitions` path, `Example Sync`, `doc`/`includes`, `available strict build`, `Markdown walkthroughs`). **Already includes** K52 (`Design Review`, `Look-back`) and K54 (`**Intent:**` / `**Oracle:**`, lines 56–57) | Updated for K52 (`Design Review`, `Look-back`) and K54 (`Intent:` / `Oracle:` only) | `test_contracts_and_actors.py` (`assert_change_template_shape`) | Retain local tailoring as a documented deviation (no K54 edit needed) | Approved (retain local tailoring) |
| `contracts/{release,model-considerations,index}.md` → `docs/Syspilot Contracts/` | Known (`37a2b19`) | Local tailoring (Syspilot GitHub Release-only target, local `Definitions` path, 6-entry registry) | Generic templates / package index | `test_release_scripts.py`, `test_flight_profiles.py`, `release.yml` | Retain local tailoring as documented deviations (local `model-considerations.md` already uses `Subagents` min `30`) | Approved (retain local tailoring) |
| `actors/{Admin,Project Manager,Technical Writer}.md` → `docs/Syspilot Actors/` | Known (`37a2b19`) | Local tailoring (`main`/`development` branches, release-notes path, two-profile ownership) | Generic branch/profile wording | Declared in `profiles/tool-dev/actors/index.md` `## Deviations` | Retain local tailoring as documented deviations | Approved (retain local tailoring) |
| `actors/index.md` → `docs/Syspilot Actors/index.md` | Known (`37a2b19`) | Local roster still lists `Research` as a root Actor | Updated for `Research@Lab` | Sphinx roster documentation | **Update** the roster sentence in `docs/Syspilot Actors/index.md` to reflect `Research@Lab` (keep local `Actor Model` wording) | Approved by User (`"1 ja"`, 2026-12-26) |
| `ontology/{ontology.toml,ontology.md}` → `docs/Syspilot Ontology/` | Known (`37a2b19`) | Active 7-type project ontology (no `design`/`details`; has `AREA_CORE`, `doc_lacks_includes`, `relates_to`) | 8-type starter ontology (includes `design`/`details`) | `docs/conf.py`, strict build, `test_ontology_and_needs_graph.py` | Retain active 7-type project ontology as documented deviation | Approved (retain local 7-type ontology deviation) |
| `skills/{syspilot.contract-statistics,syspilot.impact-python,syspilot.mece,syspilot.trace}/` → `.github/skills/` | Known (`37a2b19`) | Workspace-local scripts/instructions; `SKILL.md` `requirements:` frontmatter already matches `v0.14.0` (`SYSP_REQ_TD_*`) | Actor-folder `<jarvis-actors-folder>/skills/` + `--project-root` | `test_contract_statistics.py`, `test_impact_query.py`, `test_quality_analyzers.py` | Retain workspace-local skill runtime as documented deviation (frontmatter already synced) | Approved (retain workspace-local runtime deviation) |
| `skills/syspilot.needs-check/{SKILL.md,scripts/check_contract_needs.py}` → `C:\workspace\actor-context\syspilot\skills\syspilot.needs-check\` | Absent at `37a2b19` | Absent locally and in `<jarvis-actors-folder>/skills/` (`skills/` dir does not exist yet) | **New optional read-only skill** in `tool-dev` (`v0.14.0`) | `test_quality_analyzers.py` tests `profiles/tool-dev/skills/syspilot.needs-check/`; external `actor-context` repo; owning Actors must update their own `context.md` | Install verbatim into `<jarvis-actors-folder>/skills/syspilot.needs-check/`; request `Quality` and `Tester` to index it under `## Actor-Skills` in their own `context.md` | Approved by User (`"2 bei allen 4"`, 2026-12-26): install verbatim and request `Quality@Crew1`, `Tester@Crew1`, `Quality@Crew2`, and `Tester@Crew2` to link it in their own `context.md` |
| `NOTICE` → `.syspilot/NOTICE` | Absent at `37a2b19` | Absent | Absent at `v0.14.0` | Conditional license asset | No copy needed | Approved (no copy) |
| Package-only files (`profile.toml`, `profile.md`, `setup-admin.md`, `seeds/*.md`) | Known (`37a2b19`) | Package sources only, not installed working files | Updated `setup-admin.md` (`Research@Lab`, `jarvis_core_createActor`, optional PM note) and `profile.md` | Not copied into working folders or Actor memory | Retain as package sources only | Approved (package sources only) |
| `.syspilot/project.toml` | `source_tag = ""`, `source_commit = "37a2b19..."`, `baseline_status = "verified"` | Tracked via narrow `.gitignore` exception | Target pin `source_tag = "v0.14.0"`, `source_commit = "ca1955c..."` | Verified only after Apply Update + Revalidation pass | Update to `source_tag = "v0.14.0"` and `source_commit = "ca1955cddc8a64e65041ffb375b0929e373f3b2f"` during `Verified Baseline` | Approved (update after checks pass) |

### Verification

| Check / command | Target result and evidence | Commit |
|---|---|---|
| Admin (`Delta and Pin Check`): `git remote get-url origin`; `git rev-parse --verify refs/tags/v0.14.0^{commit}`; `git ls-remote --tags origin v0.14.0`; `git branch -a --contains ca1955c`; `git diff --stat 37a2b19 ca1955c -- profiles/tool-dev`; blob-level compare of all 34 mapped files + `LICENSE`/`NOTICE`; re-verified `change.md`, `release.md`, `model-considerations.md`, `contracts/index.md`, `actors/index.md`, and `.github/skills/syspilot.*` directly against worktree files. | Baseline `37a2b19` and target tag `v0.14.0` → `ca1955c` verified from commit objects. 19 profile files changed (`+920/-93`); 182 non-profile files changed. Corrected `change.md` row: local `docs/Syspilot Contracts/change.md` already has K54 `**Intent:**`/`**Oracle:**` (lines 56–57); `release.md` also already has K54 `**Intent:**`/`**Oracle:**` (lines 68–69). **2** real non-mechanical decisions remain for User walkthrough (`docs/Syspilot Actors/index.md` `Research@Lab`, optional `.github/skills/syspilot.needs-check/`). No target edits performed. | `017992c` |
| Developer (`Apply Update`): `git show ca1955c:profiles/tool-dev/skills/syspilot.needs-check/{SKILL.md,scripts/check_contract_needs.py}` byte-checked into `C:\workspace\actor-context\syspilot\skills\syspilot.needs-check\`; `python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; `python -m sphinx -E -a -b html docs docs\_build\html -W --keep-going`; `git diff --check`; `jarvis_sendMessage` to `Quality@Crew1`, `Tester@Crew1`, `Quality@Crew2`, `Tester@Crew2`. | Updated `docs/Syspilot Actors/index.md` roster to `Research@Lab` (`000e914`). Installed `syspilot.needs-check` verbatim in `actor-context` (`4e02363`; `SKILL.md` 5127 B `sha256=5601e65a...`, `scripts/check_contract_needs.py` 27396 B `sha256=d03b0cb6...`). Own-memory link requests queued to all 4 Actors (dispatch only; Actor confirmations pending). 48/48 targeted tests passed in 19.070 s; strict docs build passed (0 warnings, 0 schema warnings, `doc_lacks_includes: passed`); `git diff --check` clean. Deviations retained; `.syspilot/project.toml` left for Admin's `Verified Baseline`. Full-suite Revalidation remains with Tester. | `000e914` |
| Quality (`Apply Update`): `git show 000e914`; `git diff a2c61d9..fff1b66 --stat`; byte-for-byte comparison of installed `C:\workspace\actor-context\syspilot\skills\syspilot.needs-check\{SKILL.md,scripts/check_contract_needs.py}` against `ca1955c`; `python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`; `git diff --check`; own `actor-context` index update (`46c7979`). | `docs/Syspilot Actors/index.md` matches approved `Research@Lab` decision; both installed `syspilot.needs-check` files match `ca1955c` byte-for-byte (`SKILL.md` 5127 B `sha256:5601e65a76cc`, `scripts/check_contract_needs.py` 27396 B `sha256:d03b0cb6e4af`); `Quality@Crew1` indexed the skill under `## Actor-Skills` (`actor-context` `46c7979`); 48/48 targeted tests passed in 25.153s; `git diff --check` clean; `.syspilot/project.toml` untouched for Admin's `Verified Baseline`. Other 3 Actors' own-memory confirmations remain pending (separate from repository diff). | `fff1b66` |
| Tester (`Revalidation`): at `4802723`, `git diff --stat` and `--check a2c61d9..HEAD`; inspect `docs/Syspilot Actors/index.md` and `.syspilot/project.toml`; byte-compare installed `C:\workspace\actor-context\syspilot\skills\syspilot.needs-check\{SKILL.md,scripts/check_contract_needs.py}` against `ca1955c` and smoke-check `--help`; `python docs/docs-build.py clean`; `python docs/test_docs_build.py -v`; one `python -m unittest discover -s tests -v`. | Only `docs/Syspilot Actors/index.md` (updated for `Research@Lab`) and `docs/changes/syspilot-update-v0.14.0.md` changed since `a2c61d9`; `.syspilot/project.toml` untouched for Admin's `Verified Baseline`; `diff --check` clean. Both installed `syspilot.needs-check` files match `ca1955c` byte-for-byte (`SKILL.md` 5127 B `sha256=5601e65a76cc`, `scripts/check_contract_needs.py` 27396 B `sha256=d03b0cb6e4af`), `--help` exits 0, and `Tester@Crew1` indexed `[syspilot.needs-check](../../skills/syspilot.needs-check/SKILL.md)` in its own `context.md`. Strict build passed (121 sources, 0 warnings, 0 schema warnings, `doc_lacks_includes: passed`); `test_docs_build.py` passed 4/4 in 0.018s; full suite passed 94/94 in 97.521s (0 skips, 0 failures). No inherited failures observed. | `4802723` |
| Quality (`Revalidation`): review Tester's full-suite (`94/94` in 97.521s, 0 skips), `test_docs_build.py` (`4/4`), strict build (121 sources, 0 warnings, `doc_lacks_includes: passed`), installed skill byte-identity/`--help`, and `git diff --check a2c61d9..HEAD` evidence at `4a817af`. | Recorded evidence is complete, consistent with Quality's `Apply Update` checks, and confirms 0 failures; `Revalidation` approved. | `4a817af` |
| Admin (`Verified Baseline`): parse `.syspilot/project.toml` with `tomllib` and assert target pin; verify `git check-ignore -v --no-index .syspilot/project.toml .syspilot/LICENSE .syspilot/stats/example.txt`; confirm `git ls-files -- .syspilot/` and compare `.syspilot/LICENSE` against `ca1955c:LICENSE`. | TOML valid with `schema_version = 1`, `source_tag = "v0.14.0"`, `source_commit = "ca1955cddc8a64e65041ffb375b0929e373f3b2f"`, `flight_profile = "tool-dev"`, `project_name = "Syspilot"`, `release_branch = "main"`, `integration_branch = "development"`, 6 `installed_contracts`, and `baseline_status = "verified"`. Only `.syspilot/project.toml` and `.syspilot/LICENSE` are unignored/tracked; `.syspilot/stats/example.txt` stays ignored; `.syspilot/LICENSE` matches `ca1955c:LICENSE` byte-for-byte. | `3d21ee5` |
| Quality (`Verified Baseline`): parse `.syspilot/project.toml` with `tomllib` and assert `v0.14.0` / `ca1955cddc8a64e65041ffb375b0929e373f3b2f` / `verified`; check `git ls-files -- .syspilot/` and `git diff --check` at `bcba52b`. | Valid TOML recording `source_tag = "v0.14.0"`, `source_commit = "ca1955cddc8a64e65041ffb375b0929e373f3b2f"`, `flight_profile = "tool-dev"`, 6 `installed_contracts`, and `baseline_status = "verified"`; only `.syspilot/LICENSE` and `.syspilot/project.toml` tracked under `.syspilot/`; `git diff --check` clean. | `bcba52b` |

### Failure Disposition

| Failure / check | Exact branch base and comparable conditions | Base result / evidence | Classification | Project Manager disposition |
|---|---|---|---|---|

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | Approval | Apply Update | Quality | Approved (`checked @ 000e914`). Approved `v0.14.0` delta applied cleanly: `docs/Syspilot Actors/index.md` updated for `Research@Lab`; `syspilot.needs-check` installed verbatim from `ca1955c` into `C:\workspace\actor-context\syspilot\skills\syspilot.needs-check\` (`actor-context` `4e02363`); `Quality@Crew1` indexed it (`actor-context` `46c7979`); documented deviations and `.syspilot/project.toml` (for `Verified Baseline`) left intact; 48/48 targeted tests pass; `git diff --check` clean. Note: `Tester@Crew1`, `Quality@Crew2`, and `Tester@Crew2` own-memory confirmations are separate Actor-owned updates. | `fff1b66` |
| 2 | Approval | Revalidation | Quality | Approved (`checked @ 0d2955f`). Full test suite (`94/94` in 97.521s, 0 skips, 0 failures), `test_docs_build.py` (`4/4`), strict docs build (121 sources, 0 warnings, `doc_lacks_includes: passed`), installed skill byte-identity/`--help`, and `git diff --check` all pass. | `4a817af` |
| 3 | Approval | Verified Baseline | Quality | Approved (`checked @ 3d21ee5`). `.syspilot/project.toml` parses cleanly and records `source_tag = "v0.14.0"`, `source_commit = "ca1955cddc8a64e65041ffb375b0929e373f3b2f"`, `flight_profile = "tool-dev"`, 6 `installed_contracts`, and `baseline_status = "verified"`; only `.syspilot/LICENSE` and `.syspilot/project.toml` are tracked under `.syspilot/`. | `bcba52b` |

### Closure

| Verified baseline commit | Integration / remote disposition | Resource release | Evidence |
|---|---|---|---|
| `3d21ee5` (`.syspilot/project.toml` → `v0.14.0` / `ca1955c`) | Squash-integrated as `74a64eb` on `development`; pushed to `origin/development` (User-authorized) | `Crew1` and `development` released | Statistics saved locally to `.syspilot/stats/syspilot-update-v0.14.0-stat.md` (267 calls / 2660.5 AIU total incl. concurrent PM window; `Crew1` 80 calls / 941.8 AIU). All 4 Actors indexed `syspilot.needs-check`. Disjoint merge preserved `65cfe7e` (`release.md`), `890b2d9` (`.gitignore`/workspace file), and `60ef4db` (`remove-intersphinx`). |
