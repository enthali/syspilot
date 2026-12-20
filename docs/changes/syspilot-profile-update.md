# Update Contract: syspilot-profile-update

**Status:** closed<br>
**Definitions:** [Governing References](#governing-references). Read the selected reference first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager@<br>
**Current blocker:** none<br>
**Created:** 2026-12-20<br>
**Assigned crew:** Crew1<br>
**Branch:** `feature/syspilot-profile-update`<br>
**Operation Mode:** user-guided<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-20 22:20 | Project Manager | User | Created K42 Update Contract on `feature/syspilot-profile-update` using the User-approved K41 read-only `Governing References` pair at `37a2b193bb32950b8de722c36a22034d7ebb931e`. Ready for `Intent & Release` check. |
| 2026-12-20 22:22 | Project Manager | Admin@Crew1 | User checked `Intent & Release` (`checked @ 3a8ff8d`) and released K42 in `user-guided` mode. Proceed with `Delta and Pin Check`; no target edits before User approval of the complete Delta table. |
| 2026-12-20 22:25 | Admin@Crew1 | User | Review the Delta and unknown baseline at `1f178c7`; decisions remain pending and no target edits are authorized until the complete table is checked. |
| 2026-12-20 22:31 | User | Developer@Crew1 | Checked `Delta and Pin Check` at `1f178c7`, with the recorded decisions: retain workspace skill scripts, add Process Change and workspace Retro, permit narrow baseline and license ignore exceptions, and proceed with the unknown baseline and untagged pin. Apply the approved table. |
| 2026-12-20 23:22 | Developer@Crew1 | Quality@Crew1 | Applied approved K42 delta at `9863d0c`; added `myst_heading_anchors = 3` in `docs/conf.py` so installed unchanged `update.md` builds cleanly under strict Sphinx. Targeted checks and strict docs build pass; `.syspilot/project.toml` left for Admin's `Verified Baseline`. |
| 2026-12-20 23:25 | Quality@Crew1 | Tester@Crew1 | Checked `Apply Update` (`checked @ 9863d0c`, reviewed at `d5488a6`). Proceed with `Revalidation`. |
| 2026-12-20 23:28 | Tester@Crew1 | Quality@Crew1 | Review `Revalidation` at `d37a2d8`; strict build (0 warnings), `test_docs_build.py` (4/4), and full suite (77/77, 0 skips) pass. |
| 2026-12-20 23:31 | Quality@Crew1 | Admin@Crew1 | Checked `Revalidation` (`checked @ d37a2d8`, reviewed at `bfa4cb1`). Proceed with `Verified Baseline` (`.syspilot/project.toml`). |
| 2026-12-20 23:30 | Admin@Crew1 | Quality@Crew1 | Review `Verified Baseline` at `858e86f`; `.syspilot/project.toml` records the verified untagged pin `37a2b193bb32950b8de722c36a22034d7ebb931e` and approved selections. |
| 2026-12-20 23:33 | Quality@Crew1 | Project Manager@ | Checked `Verified Baseline` (`checked @ 858e86f`, reviewed at `797f767`). All execution and verification Goals are checked; handing off for `Integration & Closure`. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | release after closure push |
| development | Project Manager | held for integration and push; release after closure push |

## Intent

**Installed profile:** `tool-dev` (dogfooding Syspilot's own working artifacts under `docs/Syspilot Contracts/`, `docs/Syspilot Actors/`, `.github/skills/`, and `.github/instructions/`; no `.syspilot/project.toml` baseline file exists yet).<br>
**Target release:** `https://github.com/enthali/syspilot`, unreleased pre-`v0.14.0` `development` commit `37a2b193bb32950b8de722c36a22034d7ebb931e` (User-approved target pin to trial K41 on Syspilot before releasing `v0.14.0`).<br>
**Observable outcome:** Syspilot's working Contracts, role cards, skills, and instructions match the pinned `profiles/tool-dev/` package except for explicitly approved, reasoned deviations recorded in `### Delta and Decisions`. Historical Contracts and Release records remain unchanged. Dependent tests, parsers, and workflows are migrated directly where needed. The strict documentation build and full test suite pass, and the verified baseline pin is recorded after checks succeed.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Profile, target, branch and outcome are recorded; User releases the Contract. | User | checked @ 3a8ff8d |
| **Delta and Pin Check** | Admin | Baseline evidence is assessed and the exact target is verified; the complete per-artifact delta, dependent checks and proposed deviations are recorded and approved before target edits. Unknown baseline evidence has a User decision. | User | checked @ 1f178c7 |
| **Apply Update** | Developer | Approved decisions are applied against the target, deviations have reasons, dependent checks are migrated, and historical records remain unchanged. | Quality | checked @ 9863d0c |
| **Revalidation** | Tester | Agreed checks pass; failures and exact-base comparisons are recorded and unresolved failures block. | Quality | checked @ d37a2d8 |
| **Verified Baseline** | Admin | After Apply Update and Revalidation are checked and agreed checks succeed, the installed baseline records the exact verified target pin and approved selections. | Quality | checked @ 858e86f |
| **Integration & Closure** | Project Manager | All other Goals are checked; integration, remote disposition and resource release are recorded. | — | done @ e9df9a5 |

## Records

### Governing References

For an approved read-only pair:

| Target repository | Tag | Resolved commit | update.md source path | contract-documents.md source path | User approval |
|---|---|---|---|---|---|
| `https://github.com/enthali/syspilot` | none (unreleased pre-`v0.14.0` `development` pin) | `37a2b193bb32950b8de722c36a22034d7ebb931e` | `profiles/tool-dev/contracts/update.md` | `profiles/tool-dev/contracts/contract-documents.md` | Approved by User on 2026-12-20 (`user-guided`, target pin `37a2b19`) |

### Baseline and Target

**Installed profile and selections:** `tool-dev` working copies under `docs/Syspilot Contracts/`, `docs/Syspilot Actors/`, `.github/skills/`, `.github/instructions/`, `docs/Syspilot Ontology/` and `docs/` scaffold files, as enumerated below. Previous selection and omission intent is not recorded.<br>
**Baseline source:** Unknown / unrecorded: `.syspilot/project.toml` is absent, and `git log --all -- .syspilot/project.toml` found no committed record. Current/target equality does not establish old upstream identity or intent; User must decide how to proceed without it.<br>
**Update branch base:** `37a2b193bb32950b8de722c36a22034d7ebb931e`<br>
**Target source:** `https://github.com/enthali/syspilot`, pre-release commit `37a2b193bb32950b8de722c36a22034d7ebb931e`; no release tag. The local `origin` fetch URL matches, the local `origin/development` ref is exactly this commit, and the parent of the initial Update record `3a8ff8d` is that commit. This verifies the local pin and branch base, not the current remote ref.

### Delta and Decisions

`U` means installed upstream source and prior selection are unknown, not
unchanged. Current and target comparisons are against the branch base and
the pinned `profiles/tool-dev/` tree. Target-only inputs below are not
evidence of earlier intentional omissions. `tests` references are suggested
revalidation, not passing results.

User decisions on 2026-12-20: proceed with unknown baseline; approve the
recommendations and retain current workspace skill scripts; add Process Change
and Retro in the workspace; allow narrow `.gitignore` exceptions for
`.syspilot/project.toml` and `.syspilot/LICENSE`, recording no tag and the
exact pre-release commit. Preserve the current Project Manager card's Migration
wording along with its branch tailoring. The verified baseline remains gated by
successful checks. Project Manager reported no portfolio or policy concern;
the Subagents threshold 30 matches `93af963` on `development`.

| Artifact / destination | Installed upstream state | Current state | Target upstream state | Impact / dependent checks | Recommendation | User decision / deviation reason |
|---|---|---|---|---|---|---|
| `contracts/contract-documents.md` → `docs/Syspilot Contracts/contract-documents.md` | U | Present, identical | Contract method | Contract structure tests | Retain unchanged | Approved; see User decisions above. |
| `contracts/change.md` → `docs/Syspilot Contracts/change.md` | U | Differs: project paths, branch locks, Example Sync and Syspilot-specific oracles | Generic Change template | `tests/test_contracts_and_actors.py`; graph and project workflow | Retain local tailoring as deviation; substituting branch placeholders alone does not preserve Example Sync | Approved; see User decisions above. |
| `contracts/release.md` → `docs/Syspilot Contracts/release.md` | U | Differs: Syspilot release gates, publication target, branches and evidence | Generic Release template | `.github/workflows/release.yml`, `scripts/check_release_version.py`, `tests/test_release_scripts.py`; mandatory PM gate consultation and Quality review | Retain local publication tailoring as deviation; verify workflow parity | Approved; see User decisions above. |
| `contracts/model-considerations.md` → `docs/Syspilot Contracts/model-considerations.md` | U | Differs: local path and Subagents minimum 35 | Profile minimum 30 and generic path | Model selection policy and `tests/test_flight_profiles.py` | Adopt profile threshold 30 with project-specific Definitions path; confirm impact with PM | Approved; see User decisions above. |
| `contracts/update.md` → `docs/Syspilot Contracts/update.md` | U | Absent | New registered Update template | Governing references and registry; `tests/test_contracts_and_actors.py` | Install unchanged; instances choose their Definitions path | Approved; see User decisions above. |
| `contracts/process-change.md` → `docs/Syspilot Contracts/process-change.md` | U; omission intent unknown | Absent | Optional manifest Contract | Registry and documentation build | Add and register | Approved; see User decisions above. |
| `contracts/index.md` → `docs/Syspilot Contracts/index.md` | U | Project registry has four entries; local wording | Profile registry has six entries including Update and Process Change | Sphinx toctree; selections and links | Preserve generated project registry wording; add selected entries | Approved; see User decisions above. |
| `actors/Admin.md` → `docs/Syspilot Actors/Admin.md` | U | Differs: `main` publication and lock | Generic release branch | Release process, role references | Retain project-specific branch/lock deviation | Approved; see User decisions above. |
| `actors/Architect.md` → `docs/Syspilot Actors/Architect.md` | U | Identical | Profile card | Role checks | Retain | Approved; see User decisions above. |
| `actors/Developer.md` → `docs/Syspilot Actors/Developer.md` | U | Identical | Profile card | `tests/test_contracts_and_actors.py` | Retain | Approved; see User decisions above. |
| `actors/Project Manager.md` → `docs/Syspilot Actors/Project Manager.md` | U | Differs: `development`/`main` and local Migration wording | Generic integration/release branching | Branch and Release closure process | Retain project-specific branch and Migration wording | Approved; see User decisions above. |
| `actors/Quality.md` → `docs/Syspilot Actors/Quality.md` | U | Identical | Profile card | Role checks | Retain | Approved; see User decisions above. |
| `actors/Research.md` → `docs/Syspilot Actors/Research.md` | U | Identical | Profile card | Role checks | Retain | Approved; see User decisions above. |
| `actors/Technical Writer.md` → `docs/Syspilot Actors/Technical Writer.md` | U | Differs: release-notes path and both shipped profiles | Generic project documentation and selected profile | Example Sync and documentation | Retain local two-profile responsibility and notes path | Approved; see User decisions above. |
| `actors/Tester.md` → `docs/Syspilot Actors/Tester.md` | U | Identical | Profile card | Role checks | Retain | Approved; see User decisions above. |
| `actors/index.md` → `docs/Syspilot Actors/index.md` | U | Generated local registry differs | Package index, explicitly not installed | Sphinx roster and local actor routing | Retain project registry, not package index | Approved; see User decisions above. |
| `skills/syspilot.contract-statistics/SKILL.md` → `.github/skills/syspilot.contract-statistics/SKILL.md` | U | Workspace path instructions | Actor-folder path and `--project-root` guidance | `docs/contract-statistics.md`, local skill invocation | Retain workspace-specific invocation as deviation until a coordinated runtime migration | Approved; see User decisions above. |
| `skills/syspilot.contract-statistics/scripts/contract_stats.py` → matching `.github/skills/` path | U | Differs: `--repo`, no `--project-root` | Actor-scoped runtime also accepts `--project-root` | `tests/test_contract_statistics.py`; start gates, crew and Quality phase parser | Retain workspace script as a deviation | Approved; see User decisions above. |
| `skills/syspilot.impact-python/SKILL.md` → matching `.github/skills/` path | U | Workspace path instructions | Actor-folder path and `--project-root` guidance | Impact users and guides | Retain workspace-specific instructions unless Actor-skill migration is approved | Approved; see User decisions above. |
| `skills/syspilot.impact-python/scripts/get_need_links.py` → matching `.github/skills/` path | U | Resolves project relative to script | Uses caller cwd or `--project-root` | `tests/test_impact_query.py`; MECE/Trace imports; all three runtime topologies | Retain workspace script as a deviation | Approved; see User decisions above. |
| `skills/syspilot.mece/SKILL.md` → matching `.github/skills/` path | U | Workspace paths | Actor-folder paths and sibling fallback | Quality reviews and instructions | Retain workspace-specific instructions unless Actor-skill migration is approved | Approved; see User decisions above. |
| `skills/syspilot.mece/scripts/analyze_mece.py` → matching `.github/skills/` path | U | Workspace-root and workspace Impact import | Caller-root and installed sibling/fallback | `tests/test_quality_analyzers.py`; `syspilot.mece` skill | Retain workspace script as a deviation | Approved; see User decisions above. |
| `skills/syspilot.ontology/SKILL.md` → matching `.github/skills/` path | U | Identical | Ontology guidance | Ontology authoring | Retain | Approved; see User decisions above. |
| `skills/syspilot.retro/SKILL.md` → `.github/skills/syspilot.retro/SKILL.md` | U; omission intent unknown | Absent | New profile skill | Workspace vs Actor skill placement and discovery | Add in workspace | Approved; see User decisions above. |
| `skills/syspilot.trace/SKILL.md` → matching `.github/skills/` path | U | Workspace paths | Actor-folder paths and sibling fallback | Quality reviews and instructions | Retain workspace-specific instructions unless Actor-skill migration is approved | Approved; see User decisions above. |
| `skills/syspilot.trace/scripts/analyze_trace.py` → matching `.github/skills/` path | U | Workspace-root and workspace Impact import | Caller-root and installed sibling/fallback | `tests/test_quality_analyzers.py`; `syspilot.trace` skill | Retain workspace script as a deviation | Approved; see User decisions above. |
| Configured Actor skill location | U | `.vscode/syspilot.code-workspace` names `C:\workspace\actor-context\syspilot`; its shared `skills` directory is absent | Profile Setup targets `<jarvis-actors-folder>/skills/` | Shared external state, actor skill indexing, main and Crew worktrees | Retain existing workspace skill topology for this update unless User explicitly approves a coordinated external migration; do not overwrite Actor memory | Approved; see User decisions above. |
| `instructions/syspilot.contract-handling.instructions.md` → `.github/instructions/syspilot.contract-handling.instructions.md` | U | Identical | Profile instruction | Actor handoff and status rules | Retain | Approved; see User decisions above. |
| `ontology/ontology.toml` → `docs/Syspilot Ontology/ontology.toml` | U | Seven-type active project ontology; no `design`/`details` | Eight-type starter includes `design`, `details` and their checks | `docs/conf.py`, strict build, `tests/test_ontology_and_needs_graph.py`, analysis skills | Retain active project ontology as deviation; replacing it changes the product graph and schema obligations | Approved; see User decisions above. |
| `ontology/ontology.md` → `docs/Syspilot Ontology/ontology.md` | U | Project-specific seven-type reference | Eight-type starter reference | Documentation and ontology consistency | Retain with active ontology; update only if ontology decision changes | Approved; see User decisions above. |
| `scaffold/coding-guidelines.md` → `docs/coding-guidelines.md` | U | Identical | Starter guidelines | Developer/Tester and role-copy checks | Retain | Approved; see User decisions above. |
| `scaffold/docs-build.py` → `docs/docs-build.py` | U | Identical | Starter build runner | `docs/test_docs_build.py`, CI | Retain | Approved; see User decisions above. |
| `scaffold/requirements.txt` → `docs/requirements.txt` | U | Identical | Starter dependencies | Strict build and `.github/workflows/release.yml` | Retain | Approved; see User decisions above. |
| `profile.toml` | U | Package-only manifest | Six target Contracts | Defines selectable Contracts | Retain as pinned package source, not installed output | Approved; see User decisions above. |
| `profile.md` | U | Package-only card | Target profile description | Profile selection | Retain as package source, not installed output | Approved; see User decisions above. |
| `setup-admin.md` | U | Package-only Setup source | Target Setup Contract | Setup is not this Update | Do not install as a working Contract | Approved; see User decisions above. |
| `seeds/Admin.md` | U | Package-only seed | Target bootstrap seed | Existing Admin memory | Do not overwrite memory | Approved; see User decisions above. |
| `seeds/Architect.md` | U | Package-only seed | Target bootstrap seed | Existing Architect memory | Do not overwrite memory | Approved; see User decisions above. |
| `seeds/Developer.md` | U | Package-only seed | Target bootstrap seed | Existing Developer memory | Do not overwrite memory | Approved; see User decisions above. |
| `seeds/Project Manager.md` | U | Package-only seed | Target bootstrap seed | Existing Project Manager memory | Do not overwrite memory | Approved; see User decisions above. |
| `seeds/Quality.md` | U | Package-only seed | Target bootstrap seed | Existing Quality memory | Do not overwrite memory | Approved; see User decisions above. |
| `seeds/Research.md` | U | Package-only seed | Target bootstrap seed | Existing Research memory | Do not overwrite memory | Approved; see User decisions above. |
| `seeds/Technical Writer.md` | U | Package-only seed | Target bootstrap seed | Existing Technical Writer memory | Do not overwrite memory | Approved; see User decisions above. |
| `seeds/Tester.md` | U | Package-only seed | Target bootstrap seed | Existing Tester memory | Do not overwrite memory | Approved; see User decisions above. |
| `seeds/index.md` | U | Package-only index | Target seed inventory | Existing Actor memory | Retain as package source; do not install as memory | Approved; see User decisions above. |
| `.syspilot/project.toml` | U; no historical tracked record found | Absent; `.gitignore` ignores `.syspilot/` | Verified pin and selections required after checks; target is untagged | Persistence, source-tag representation, `.gitignore`; no force-add | Narrowly scoped ignore exception; record no tag and the exact pre-release commit, with no verified status before checks | Approved; see User decisions above. |
| Root `LICENSE` → `.syspilot/LICENSE` | U | Root `LICENSE` present; `.syspilot/LICENSE` absent and ignored | Pinned root `LICENSE`; no root `NOTICE` in target tree | License preservation and ignored required destination | Retain root license; create and track pinned copy with a narrow ignore exception | Approved; see User decisions above. |
| `NOTICE` → `.syspilot/NOTICE` | U | No root `NOTICE` or recorded installed copy | No root `NOTICE` in pinned tree | Conditional license asset | No copy for this pin | Approved; see User decisions above. |
| Other tracked workspace instructions and Jarvis skills | U | Jarvis instructions and `jarvis-*` skills are local, outside target profile | No corresponding tool-dev artifact | Actor kernel, resource catalog and unrelated workflows | Preserve; not deletions implied by this profile | Approved; see User decisions above. |
| Dependent tests, parsers, guides and workflow | U | Existing checks describe local roles, Change and Release, local skill paths, ontology and publication | Target package is not itself an installed-project migration | `tests/test_contracts_and_actors.py`, `test_flight_profiles.py`, `test_impact_query.py`, `test_quality_analyzers.py`, `test_contract_statistics.py`, `test_ontology_and_needs_graph.py`, `test_release_scripts.py`, `docs/test_docs_build.py`, guides, release workflow | Migrate only checks and callers affected by approved choices directly; no shim by default. Run strict build and full suite; investigate suspected inherited failures on exact base. | Approved; see User decisions above. |

### Verification

| Check / command | Target result and evidence | Commit |
|---|---|---|
| Read-only inventory at `22c37e4`: `git rev-parse --verify`, `git show`, branch-parent and local origin ref inspection; compare every target package file with its candidate working path by SHA-256; inspect manifests, Setup, registries, role cards, ontology, tests, workflow, workspace configuration and ignore rules. | Exact local target and base `37a2b19`; both governing source files exist at that pin and match the checked-out files. Prior installed source and selections remain unknown. User decisions remain open; no target edits, end-to-end update or checks claimed. | `22c37e4` |
| Developer (`Apply Update`): byte comparison of copied artifacts (`update.md`, `process-change.md`, `syspilot.retro/SKILL.md`, `.syspilot/LICENSE`); `git check-ignore -v --no-index .syspilot/project.toml .syspilot/LICENSE .syspilot/stats/example.txt`; `python -m unittest discover -s tests -p test_contracts_and_actors.py -v`; `python -m unittest discover -s tests -p test_flight_profiles.py -v`; `python -m sphinx -E -a -b html docs docs\_build\html -W --keep-going`; `python -m unittest discover -s tests -p test_ontology_and_needs_graph.py -v`; `git diff --check`. | All 4 copied artifacts match pinned target byte-for-byte; ignore exceptions expose only `.syspilot/project.toml` and `.syspilot/LICENSE` while `.syspilot/stats/example.txt` remains ignored. Initial strict build failed on `myst.xref_missing` for `#governing-references` in `docs/Syspilot Contracts/update.md:53`; resolved by setting `myst_heading_anchors = 3` in `docs/conf.py` to keep `update.md` unchanged. Final strict build passed with 0 warnings and 0 schema warnings; 15 Contract/Actor, 27 profile, and 10 ontology/graph tests passed; diff check clean. Retained deviations, historical records, and `.syspilot/project.toml` (for Admin's `Verified Baseline`) left intact. Full-suite Revalidation remains with Tester. | `9863d0c` |
| Quality (`Apply Update`): byte-for-byte `git diff --no-index` on `update.md`, `process-change.md`, `syspilot.retro/SKILL.md`, `.syspilot/LICENSE`, and `model-considerations.md`; `git check-ignore -v --no-index .syspilot/project.toml .syspilot/LICENSE .syspilot/stats/example.txt`; `python docs/docs-build.py clean`; `test_contracts_and_actors.py` (15), `test_flight_profiles.py` (27), `test_ontology_and_needs_graph.py` (10); `git diff --check`. | 4 copied artifacts byte-identical; `model-considerations.md` differs only in approved project `Definitions` path; `.gitignore` exposes only `.syspilot/project.toml` and `.syspilot/LICENSE`; `docs/conf.py` `myst_heading_anchors = 3` documented per coding guideline 2; strict build (0 warnings), 52 targeted tests, and `git diff --check` pass. | `d5488a6` |
| Tester (`Revalidation`): at `ff06876`, byte-compare `update.md`, `process-change.md`, `syspilot.retro/SKILL.md`, and `.syspilot/LICENSE` against `37a2b19`; diff `model-considerations.md` against `profiles/tool-dev/contracts/model-considerations.md`; `git check-ignore -v --no-index .syspilot/project.toml .syspilot/LICENSE .syspilot/stats/example.txt .syspilot/other.txt`; `git diff --stat` and `--name-status` on `docs/changes` and `docs/releases` vs `37a2b19`; `git diff --check`; `python docs/docs-build.py clean`; `python docs/test_docs_build.py -v`; `python -m unittest discover -s tests -v`. | All 4 copied artifacts match `37a2b19` byte-for-byte; `model-considerations.md` differs only in the approved project `Definitions` path (`docs/Syspilot Contracts/model-considerations.md`); `.gitignore` exposes only `.syspilot/project.toml` and `.syspilot/LICENSE` while `.syspilot/stats/example.txt` and `.syspilot/other.txt` remain ignored; no historical Contracts or Release records changed; diff check clean. Strict build passed (91 sources, 0 schema warnings); `test_docs_build.py` passed 4/4 in 0.054s; full suite passed 77/77 in 113.631s with 0 skips and 0 failures. No inherited failures observed. `.syspilot/project.toml` remains absent for Admin's `Verified Baseline`. | `ff06876` |
| Quality (`Revalidation`): review Tester's full-suite (`77/77` in 113.631s, 0 skips), `test_docs_build.py` (`4/4`), strict build (91 sources, 0 warnings), historical-record preservation, and `.gitignore` evidence at `bfa4cb1`. | Recorded evidence is complete, consistent with Quality's `Apply Update` checks, and confirms 0 failures; `Revalidation` approved. | `bfa4cb1` |
| Admin (`Verified Baseline`): parse `.syspilot/project.toml` with `tomllib`; verify `git check-ignore -v --no-index .syspilot/project.toml .syspilot/LICENSE .syspilot/stats/example.txt`; confirm `git ls-files -- .syspilot/` and compare `.syspilot/LICENSE` against `37a2b193bb32950b8de722c36a22034d7ebb931e:LICENSE`. | TOML valid with `schema_version = 1`, `source_tag = ""`, `source_commit = "37a2b193bb32950b8de722c36a22034d7ebb931e"`, `flight_profile = "tool-dev"`, `project_name = "Syspilot"`, `release_branch = "main"`, `integration_branch = "development"`, 6 `installed_contracts` matching `docs/Syspilot Contracts/index.md`, and `baseline_status = "verified"`. Only `.syspilot/project.toml` and `.syspilot/LICENSE` are tracked/unignored; `.syspilot/stats/example.txt` remains ignored; `.syspilot/LICENSE` matches pinned `LICENSE`. | `858e86f` |
| Quality (`Verified Baseline`): parse `.syspilot/project.toml` with `tomllib`, check `git ls-files -- .syspilot/`, and run `git diff --check` at `797f767`. | Valid TOML recording `source_commit = "37a2b193bb32950b8de722c36a22034d7ebb931e"`, `source_tag = ""`, `flight_profile = "tool-dev"`, 6 `installed_contracts`, and `baseline_status = "verified"`; only `.syspilot/LICENSE` and `.syspilot/project.toml` tracked under `.syspilot/`; `git diff --check` clean. | `797f767` |

### Failure Disposition

| Failure / check | Exact branch base and comparable conditions | Base result / evidence | Classification | Project Manager disposition |
|---|---|---|---|---|

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | Approval | Apply Update | Quality | Approved (`checked @ 9863d0c`). All approved K42 decisions applied cleanly: `update.md`, `process-change.md`, `syspilot.retro/SKILL.md`, and `.syspilot/LICENSE` are byte-identical to pinned target; `model-considerations.md` adopts Subagents threshold 30 with approved project `Definitions` path; `docs/Syspilot Contracts/index.md` registers `update` and `process-change`; `.gitignore` exposes only `.syspilot/project.toml` and `.syspilot/LICENSE`; `docs/conf.py` `myst_heading_anchors = 3` (documented per coding guideline 2) enables strict build without modifying `update.md`. Historical records untouched; `.syspilot/project.toml` deferred to `Verified Baseline`. | `d5488a6` |
| 2 | Approval | Revalidation | Quality | Approved (`checked @ d37a2d8`). Full test suite (`77/77` in 113.631s, 0 skips, 0 failures), `test_docs_build.py` (`4/4`), strict Sphinx build (91 sources, 0 schema warnings), `.gitignore` checks, and historical Contract/Release preservation vs `37a2b19` all pass. | `bfa4cb1` |
| 3 | Approval | Verified Baseline | Quality | Approved (`checked @ 858e86f`). `.syspilot/project.toml` parses cleanly and records `source_commit = "37a2b193bb32950b8de722c36a22034d7ebb931e"`, `source_tag = ""`, `flight_profile = "tool-dev"`, 6 `installed_contracts`, and `baseline_status = "verified"`; only `.syspilot/LICENSE` and `.syspilot/project.toml` are tracked under `.syspilot/`. | `797f767` |

### Closure

| Verified baseline commit | Integration / remote disposition | Resource release | Evidence |
|---|---|---|---|
| `37a2b193bb32950b8de722c36a22034d7ebb931e` (pre-`v0.14.0` `development`, no tag; recorded in `.syspilot/project.toml` at `858e86f`) | Squash commit `e9df9a5` (identical diff to `37a2b19..c5b4e23`) pushed to `origin/development` with User approval; closure commit follows on `development`. | `Crew1` and `development` released after closure push. | All prior Goals checked (`3a8ff8d`, `1f178c7`, `9863d0c`, `d37a2d8`, `858e86f`), strict docs build (91 sources, 0 warnings), 4/4 `test_docs_build.py`, 77/77 full test suite (0 skips). Local statistics in `.syspilot/stats/syspilot-profile-update-stat.md` (start gate `22c37e4`; 447.1 AIU, 113 calls, 30m 06s active time). |
