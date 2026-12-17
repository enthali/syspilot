# Change Contract: setup-interaction-minimization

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
| 2026-12-12 | 20:50 | Project Manager | Architect@Crew1 | User approved Contract release (`user-guided`); handing over for the decision-point inventory of `bootstrap/setup.md` and both profile Setup procedures, impact query, and walking each decision point through with the User (consult Admin for preflight and consent points). |
| 2026-12-12 | 21:35 | Architect@Crew1 | Admin@Crew1 | Completed full Setup decision-point walkthrough with the User (and Admin consultation), updated Setup specifications (`us_setup.rst`, `req_setup.rst`, `profiles/generic/index.rst`), verified strict Sphinx build (0 warnings), MECE (0 findings), and Trace (0 unresolved targets); handing over for `Infrastructure impact` confirmation before `Developer@Crew1`. |
| 2026-12-12 | 21:59 | Admin@Crew1 | Architect@Crew1 | Audited `0fbdaeb` against repository tooling and Jarvis Core `0.42.0` (`e982795e`) in `user-guided` mode; confirmed CI/workflows/packaging/dependencies unchanged, recorded 5 Jarvis `0.42.0` runtime and `SuiteBoundaryTests` alignment items in `Infrastructure Impact` (with User-confirmed `inbox/` + `delivery-paused.json` alignment), and handing back to align Setup specifications and `Affected Artifacts` before final `Admin@Crew1` sign-off and `Developer@Crew1` handoff. |
| 2026-12-12 | 22:10 | Architect@Crew1 | Admin@Crew1 | Aligned `us_setup.rst`, `req_setup.rst`, `profiles/generic/index.rst`, and `Affected Artifacts` with all 5 User-confirmed Jarvis Core `0.42.0` (`e982795e`) and `SuiteBoundaryTests` findings (`inbox/` + `delivery-paused.json`, callable `jarvis_createActor`/`jarvis_listModels` vs. picker `#jarvis_core_*` + open-window guidance, ordinary-chat `{ created: true, path }` + disk readback vs. conditional `jarvis_listActors` loop, `<jarvis-actors-folder>/Admin/` clean-tree allowance, and 7-domain `tests/` boundary); re-verified strict Sphinx build (0 warnings), MECE (0 findings), Trace (0 unresolved), and `git diff --check`. Returning for final `Infrastructure impact` sign-off and `Developer@Crew1` handoff. |
| 2026-12-12 | 22:13 | Admin@Crew1 | Developer@Crew1 | Verified all 5 Jarvis Core `0.42.0` (`e982795e`) and `SuiteBoundaryTests` alignments in `9febdbd` (User-confirmed in `user-guided` mode; 0 remaining `queue.json`/`autodelivery.json` specification references), confirmed CI/workflows/packaging/dependencies unchanged, and marked `Infrastructure impact` `complete`. Handing over to rework `bootstrap/setup.md`, `profiles/{tool-dev,generic}/setup-admin.md`, and targeted structural tests. |
| 2026-12-12 | 22:19 | Project Manager | Developer@Crew1 | User confirmed in the Project Manager chat the Operation Mode change from `user-guided` to `autonomous` after the decision-point walkthrough; Developer@Crew1 retains `Current responsibility`. |
| 2026-12-12 | 23:09 | User | Project Manager | User approved the outcome; Project Manager records acceptance and runs the closure. |
| 2026-12-12 | 22:25 | Developer@Crew1 | Technical Writer@Crew1 | Reworked all three Setup runbooks and structural checks for the approved consolidated-confirmation flow; 31 targeted tests passed, strict documentation built with 0 warnings, and `git diff --check` is clean. User-facing and shipped-profile synchronization remain open for the Technical Writer. |
| 2026-12-12 | 22:33 | Technical Writer@Crew1 | Developer@Crew1 | Completed `User-facing documentation` (`README.md`, `getting-started.md`, `operations.md`, `branching.md`, `customization.md`, `model-considerations.md`) and `Example sync` (`profiles/{tool-dev,generic}/profile.md`); `Architect@Crew1` factual review approved, strict build (0 warnings) and 31 structural tests pass; returning to `Developer@Crew1` for 4 spec-vs-`edb4a2f` runbook mismatches found in Architect review (`--dry-run` before Stage 2 confirmation, `.github/agents/` `.gitignore` + `generic` clean-tree side effects, `bootstrap/setup.md` `.agent.md` readback / `profile.md` cards / fresh-Core reload loop, and root-only manual `+` fallback + `generic` 5-Contract TOML/no `{release branch}` on `migration.md`). |
| 2026-12-12 | 22:36 | Developer@Crew1 | Tester@Crew1 | Repaired all four Architect review mismatches in the Setup runbooks and strengthened the in-boundary structural checks; 31/31 targeted tests passed in 8.125 s, strict docs passed with 0 warnings, and `git diff --check` is clean. Implementation is ready for the authoritative acceptance gate and adversarial walkthroughs. |
| 2026-12-12 | 22:42 | Tester@Crew1 | Quality@Crew1 | Completed normal and adverse-path walkthroughs for both Setup variants; the 31 structural tests, 4 isolated mutation controls, strict build/graph checks, and authoritative 65-test full suite pass. |
| 2026-12-12 | 22:44 | Quality@Crew1 | Developer@Crew1 | Blocked User validation: the rewritten runbooks do not preserve several required handoff, branch, and verification conditions, and the added assertions pin explanatory wording. |
| 2026-12-12 | 22:47 | Developer@Crew1 | Technical Writer@Crew1 | Reordered Admin authority before any create/publish, restored local/remote branch tracking and conflict stops, made both verified seals and PM receipt explicit, and removed wording-only tests; 29/29 focused tests and strict docs pass. Read-only factual review confirmed commit-before-dispatch and verified-seal/PM-delivery gaps in `getting-started.md` and `operations.md`, ready for the Technical Writer's synchronization. |
| 2026-12-12 | 22:50 | Technical Writer@Crew1 | Tester@Crew1 | Synchronized `docs/getting-started.md` and `docs/operations.md` with `f1f64d9` (existing-Admin disposition, commit-before-`initialMessage`/inbox publish, `verified` seal + cross-read before integration, and separate `PM handoff` `Delivery` receipt via PM's refreshed `ACK` commit); `Architect@Crew1` factual review approved (0 findings), strict docs build (0 warnings), 29/29 structural tests, and `git diff --check` pass; handing over to `Tester@Crew1` for renewed acceptance and the full-suite gate. |
| 2026-12-12 | 22:53 | Tester@Crew1 | Quality@Crew1 | Renewed acceptance on the repaired final state: 29/29 focused tests and the 63-test authoritative full suite pass, strict docs and graph checks are clean, and the adverse authority/branch/seal/receipt walkthroughs pass. |
| 2026-12-12 | 22:55 | Quality@Crew1 | Developer@Crew1 | Confirmed three fixes and the Stage 2 sealing repair except for Generic's missing post-integration readback; User validation stays blocked. |
| 2026-12-12 | 22:56 | Developer@Crew1 | Tester@Crew1 | Restored Generic's integrated-record, baseline, and mandatory-gate readback before committing or sending the Project Manager handoff; 29/29 focused tests, strict docs, and whitespace checks pass. Renewed mismatch walkthrough is next. |
| 2026-12-12 | 22:58 | Tester@Crew1 | Quality@Crew1 | Re-ran the Generic integrated-record mismatch walkthrough and authoritative gate; 29/29 focused and 63/63 full tests pass, strict docs are clean, and Generic now stops on any post-integration gate, verified-state, metadata, or commit mismatch before transfer. |
| 2026-12-12 | 23:00 | Quality@Crew1 | User | Recorded `proceed` with no open Quality issues and sent the judgment and supporting evidence directly to the Project Manager; User validation remains pending. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | released |
| development | Project Manager | released |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User decision on 2026-12-12 (Kanban `k28`): run strictly user-guided so the User evaluates every decision point of both Setup variants directly with the Architect (and Admin), and aim at one consolidated plan confirmation after a short preflight.

### Goal

A normal Setup run needs one consolidated plan confirmation after a short preflight, with opinionated defaults, and no repeated questions.

### Value

Setup is the first contact of every adopter with Syspilot. Each avoidable question costs time and trust, and the two Setup variants (`bootstrap/setup.md` with the Tool-Dev and Generic profile Setup procedures) have grown their questions independently. A deliberate review lets the User decide, decision point by decision point, which prompt stays.

### Scope

- Inventory every decision point and prompt of `bootstrap/setup.md`, `profiles/tool-dev/setup-admin.md`, and `profiles/generic/setup-admin.md`.
- Classify each with the User as pre-decidable (opinionated default), exception-only (asked only on conflict, deviation, or missing permission), or required (kept, for example consent to install an extension).
- Rework the Setup procedures so that, after a short preflight, one consolidated plan is presented with proposed defaults for Flight Profile, branch model, Contract selection, and optional extras, followed by one confirmation; settled decisions are not asked again.
- Keep every verification and every required consent explicit; Setup stops and asks only for unresolved decisions, material deviations, conflicts, or ungranted permissions.
- Update the product specification, profile documentation, and Setup tests accordingly.
- Out of scope: new Flight Profiles, Model Considerations (`k26`), and changes to what Setup installs.

### Observable Outcome

- The User has seen and decided the classification of every decision point; the result is recorded in this Contract.
- A normal Setup of either profile reaches the end with one consolidated plan confirmation, zero repeated questions, and no skipped check or required consent.
- Deviations (existing Actors, existing branches, conflicting files, missing permission) still stop Setup with a specific question.
- The single full-suite gate and the strict documentation build pass.

## Artifacts, Ownership And Process Gates

**Status:** pending

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User approved Contract release on 2026-12-12 (`user-guided`) | approved |
| Version control | yes | Project Manager | Branch `setup-interaction-minimization` created from `development` at `22efc5d` in `Crew1`; squash-integrated into `development` at `3f0f98f` and `development` pushed to `origin` after the closure commit | merged |
| Infrastructure impact | yes | Admin | Confirmed `.github/workflows/release.yml`, `scripts/check_release_*.py`, and `requirements.txt` unchanged (release-revalidation trigger noted for `bootstrap/` and `profiles/`); verified all 5 Jarvis Core `0.42.0` (`e982795e`) and `SuiteBoundaryTests` alignments in `9febdbd` (User-confirmed on 2026-12-12) | complete |
| Product specification and architecture decisions | yes | Architect | Full decision-point inventory (`DP-00`–`DP-20`) and all 5 Jarvis Core `0.42.0` (`e982795e`) / `SuiteBoundaryTests` alignments confirmed with the User; `docs/syspilot/userstories/us_setup.rst`, `docs/syspilot/requirements/req_setup.rst`, and `docs/syspilot/profiles/generic/index.rst` updated; `python docs/docs-build.py clean` passed with 0 warnings; MECE (`same-document` + `all-type`, 0 findings) and Trace (`both`, depth 2, 0 unresolved targets) passed; `git diff --check` clean | completed |
| User-facing documentation | yes | Technical Writer | Updated `README.md`, `docs/getting-started.md`, `docs/operations.md`, `docs/branching.md`, `docs/customization.md`, and `docs/model-considerations.md` (including commit-before-`initialMessage`/existing-Admin disposition and `verified`-seal/separate `PM handoff` delivery boundaries); `Architect@Crew1` factual review approved; strict build 0 warnings, prompt parity, and 29/29 structural tests pass | complete |
| Example sync | yes | Technical Writer | Synced `profiles/tool-dev/profile.md` (4 Contracts default) and `profiles/generic/profile.md` (5 Contracts default, removed `optional model recommendations` claim), confirmed `profiles/*/scaffold/model-considerations.md` out of scope (`k26`), and aligned alongside `Developer@Crew1`'s `setup-admin.md` runbooks; strict build 0 warnings and 31 structural tests pass | complete |
| Implementation and unit verification | yes | Developer | All three Setup runbooks implement DP-00–DP-20 plus the four Quality blocking outcomes and Generic's post-integration readback; `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v` passed 29/29 tests in 3.971 s, `uv run python docs/docs-build.py clean` passed with 0 warnings, and `git diff --check` passed | complete |
| Acceptance test design and results | yes | Tester | Repaired authority, branch, verification-seal, receipt, guide, and Generic post-integration readback behavior has renewed adverse-path evidence; 29 focused and 63 full-suite tests pass with strict docs | complete |
| Quality review | yes | Quality | `proceed`: confirmed the final Generic handoff guard and reviewed the applicable Tester gate; no open Quality issues remain | complete |
| User validation and approval | yes | User | User approved the verified outcome on 2026-12-12 | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, statistics run, and squash integration at `3f0f98f` recorded; pushing `development` to `origin` and detaching/releasing `Crew1` and `development` follow this closure commit | complete |

## Architecture And Specification

**Status:** completed

### Affected Artifacts

Impact queries executed from `SYSP_REQ_SETUP` (`--direction both --depth 2 --flat`: 161 nodes, 331 edges, 0 unresolved) and `SYSP_REQ_PROFILE_GENERIC_SETUP` (`--direction both --depth 2 --flat`: 68 nodes, 95 edges, 0 unresolved).

| Artifact | Change | Rationale |
|---|---|---|
| `docs/syspilot/userstories/us_setup.rst` | modified | Updated `SYSP_AC_SETUP_1` and `SYSP_AC_SETUP_2` for auto-resolved tag, automatic Setup branch, direct `jarvis_createActor(..., model=...)` (`#jarvis_core_createActor`) + `jarvis_listModels` (`#jarvis_core_listModels`), ordinary-chat `{ created: true, path }` + disk readback vs. conditional `jarvis_listActors` loop, one `--dry-run`-backed Stage 2 plan confirmation, and pre-approved commit/merge |
| `docs/syspilot/requirements/req_setup.rst` | modified | Updated Setup requirements/VCs for all User-decided classifications and Jarvis Core `0.42.0` (`e982795e`) alignment: callable `jarvis_createActor`/`jarvis_listModels` vs. Chat tool-picker `#jarvis_core_createActor`/`#jarvis_core_listModels` (+ open-window blocker note), `.jarvis/messages/inbox/` atomic `.tmp`+`rename` publish & `delivery-paused.json` (replacing retired `queue.json`/`autodelivery.json`), ordinary-chat `{ created: true, path }` + disk readback vs. conditional `jarvis_listActors` loop, `<jarvis-actors-folder>/Admin/` clean-tree allowance, removal of Model Considerations from Setup, fresh-repo `master` -> `main` + `development` rule, and `.github/agents/` additive `.gitignore` handling |
| `docs/syspilot/profiles/generic/index.rst` | modified | Updated `SYSP_REQ_PROFILE_GENERIC_SETUP` and `SYSP_VC_PROFILE_GENERIC_SETUP_2` for the consolidated Stage 2 plan (all 5 Contracts by default, no Model Considerations), fresh-repo branch rule, `.github/agents/` & `<jarvis-actors-folder>/Admin/` clean-tree allowance, callable `jarvis_createActor` / `#jarvis_core_createActor` (+ open-window guidance), and `generic` parity (`git check-ignore`, post-merge `git ls-tree`, pre-existing Actor onboarding consent, root-only manual fallback) |
| `bootstrap/setup.md` | modified (Developer) | Simplify into crisp imperative runbook (no historical anecdotes/repetition); auto-create Setup branch; keep `jarvis-core >= 0.42.0` consent when missing; `jarvis-flow` default `install` in Bootstrap confirmation; `jarvis_listModels` (`#jarvis_core_listModels`) + direct `jarvis_createActor(..., model=...)` (`#jarvis_core_createActor`, dropping manual `Admin.agent.md` editing); verify `{ created: true, path }` + disk readback in ordinary chats (or ~5s / 3x `jarvis_listActors` + Reload-Window loop when `jarvis_listActors` is offered); align to `0.42.0` `.jarvis/messages/inbox/` atomic publish & untouched `.jarvis/messages/delivery-paused.json` |
| `profiles/tool-dev/setup-admin.md`, `profiles/generic/setup-admin.md` | modified (Developer) | Simplify into crisp imperative runbooks; allow Bootstrap Jarvis Core side effects (`# BEGIN JARVIS MANAGED` in `.gitignore`, `.github/agents/*.agent.md`, untracked `<jarvis-actors-folder>/Admin/`) in clean-tree / `Project preservation` checks; run preflight + `--dry-run` before 1 consolidated Stage 2 plan confirmation (project name `required` once; `tool-dev` Python 3.13+/`uv`/Sphinx-Needs 4.1.0+ `required`; all profile Contracts by default; coding guidelines default; fresh-repo `master` -> `main` + `development`; up-front commit/merge authorization; Model Considerations removed); additively ignore `.github/agents/`; note open-window rule on missing `#jarvis_core_createActor`; bring `generic` to parity on `git check-ignore`, `git ls-tree`, onboarding consent, and root-only manual fallback |
| `README.md`, `docs/getting-started.md`, `docs/operations.md`, `docs/branching.md`, `profiles/{tool-dev,generic}/profile.md` | modified (Technical Writer) | Identical auto-latest SemVer tag bootstrap prompt in `README.md` and `docs/getting-started.md`; document consolidated Stage 1 / Stage 2 confirmations, automatic Setup branch, fresh-repo `main`/`development` default, all-Contracts default, `0.42.0` `inbox/` & `delivery-paused.json`, and removal of Model Considerations from Setup |
| `tests/test_contracts_and_actors.py`, `tests/test_flight_profiles.py` | modified (Developer / Tester) | Align machine-checkable structural assertions within the 7-domain `tests/` suite boundary (`SuiteBoundaryTests`) and Coding Guidelines Rule 3 (no 8th test file, no explanatory-prose substring tests), plus Tester adversarial walkthroughs and single full-suite gate |
| `docs/syspilot/profiles/tool-dev/index.rst`, `docs/syspilot/requirements/req_flight_profiles.rst`, `profiles/*/scaffold/model-considerations.md` | unchanged (out of scope) | Package inventory and `k26` Model Considerations Contract conversion remain out of scope for this Change; Setup simply no longer prompts for or installs `model-considerations.md` |

### Decision-Point Inventory And User Classification

Every decision point across `README.md`/`docs/getting-started.md`, `bootstrap/setup.md`, `profiles/tool-dev/setup-admin.md`, and `profiles/generic/setup-admin.md` was walked through one by one with the User on 2026-12-12 (incorporating `Admin@Crew1`'s read-only preflight/consent consultation against Jarvis Core `0.42.0`):

| ID | Stage / Location | Decision point | User classification | Rule & rationale |
|---|---|---|---|---|
| DP-00 | Entry (`README.md` / `docs/getting-started.md`) | Release SemVer tag when omitted | `pre-decidable` | Automatically query and select the latest published SemVer tag of `enthali/syspilot` (no Release page required); `exception-only` if unreachable |
| DP-01 | Bootstrap P1.2 | Existing non-baseline Syspilot-like paths | `exception-only` | Confirmed `.syspilot/project.toml` blocks; other possible paths asked only when present |
| DP-02 | Bootstrap P1.3 | Dedicated Setup branch (`setup/syspilot-<tag>`) | `pre-decidable` | Always create automatically from verified clean `HEAD` without a branch-approval prompt (`exception-only` on collision/failure) |
| DP-03 | Bootstrap P1.5 | `enthali.jarvis-core >= 0.42.0` Marketplace install | `required` (conditional) | Separate explicit consent right in Step 5 only when missing or `< 0.42.0`; silent reuse when installed; unidentified host stays `exception-only` |
| DP-04 | Bootstrap P1.6 | Optional `enthali.jarvis-flow` when absent | `required` (in Bootstrap confirmation, default = `install`) | Silent reuse when installed; when absent, included in Bootstrap confirmation with ID, Marketplace, and target instance/profile, defaulting to `install`; refusal/failure never blocks |
| DP-05 | Bootstrap P1.8 | Flight Profile selection (`tool-dev`, `generic`, or external path) | `required` | Explicit choice in Bootstrap confirmation (with `.syspilot/setup-contract.md` opened in editor) |
| DP-06 | Bootstrap P1.9 | Window reload after fresh Core install / missing `jarvis_createActor` | `exception-only` | Asked only when needed tools remain unavailable (callable `jarvis_createActor`, Chat tool-picker `#jarvis_core_createActor`) |
| DP-07 | Bootstrap P2.1 / P2.6 | Pre-existing `Admin` & `.jarvis/messages/inbox/` publish consent | `exception-only` | Asked only when `Admin` pre-exists (atomic `.tmp`+`rename` JSON file under `.jarvis/messages/inbox/`); new `Admin` uses `jarvis_createActor` and verifies `{ created: true, path }` + disk readback in ordinary chats (running the ~5s / 3x `jarvis_listActors` + Reload-Window loop only when `jarvis_listActors` is offered) |
| DP-08 | Bootstrap P2.5 | New `Admin` bootstrap model | `pre-decidable` (simplified) | Call `jarvis_listModels` (`#jarvis_core_listModels`), pick recommended Terra (preferring base `gpt-<ver>-terra` over `-pro`/`:batch` on equal numeric version) or Sonnet, and pass `model` directly to `jarvis_createActor` (`#jarvis_core_createActor`, dropping manual `.github/agents/Admin.agent.md` editing/readback); `exception-only` if no suitable model exists |
| DP-09 | Admin P1.4 / `generic` P1.3 | Missing Admin Jarvis/session tools | `exception-only` | Blocker with tool-enablement guidance only when tools are missing |
| DP-10 | Admin P1.5 (`tool-dev` only) | Python 3.13+, `uv`, Sphinx-Needs 4.1.0+ & `.venv`/`Crew1/.venv` | `required` (in Stage 2 plan) | Explicitly state required versions and obtain User confirmation in the consolidated Stage 2 plan (including authorization for any missing host tool installation) |
| DP-11 | Admin P1.6 / `generic` P1.4 | Project name | `required` (in Stage 2 plan) | Explicitly confirm project name once (proposing folder name as default); remove duplicate second prompt in `tool-dev` P3.3 |
| DP-12 | Admin P1.6 / `generic` P1.6 | Coding guidelines path | `pre-decidable` (in Stage 2 plan) | Keep existing `docs/coding-guidelines.md` if present, otherwise seed `docs/coding-guidelines.md`; overridable in the plan; collision/invalid path `exception-only` |
| DP-13 | Admin P1.8 (`tool-dev` & `generic`) | `git check-ignore` on `.github/instructions/`, `.syspilot/LICENSE`/`NOTICE` | `exception-only` | Silent unless an existing `.gitignore` rule excludes an output; additively ignore `.github/agents/` (unless pre-tracked) and allow Bootstrap Jarvis Core side effects (`# BEGIN JARVIS MANAGED`, `.github/agents/*.agent.md`, untracked `<jarvis-actors-folder>/Admin/`) in clean-tree / `Project preservation` checks |
| DP-14 | Admin P1.9 / `generic` P1.5 | Branch topology (`{release branch}`, `{integration branch}`, `Crew1`) | `pre-decidable` (in Stage 2 plan) | Existing repo: detected trunk + `development` + `Crew1` (overridable; single-branch optional; conflicts `exception-only`). Fresh `git init` repo: rename `master` -> `main` if present and create `main` + `development` |
| DP-15 | Admin P3 / `generic` P1.8 | Contract selection | `pre-decidable` (in Stage 2 plan, default = **all** profile Contracts) | Default to installing all profile Contracts (`tool-dev`: 4; `generic`: 5 incl. `migration.md`), deselectable in the plan (`contract-documents.md` + `change.md` mandatory) |
| DP-16 | Admin P3 / `generic` P1.7 | Optional `Model Considerations` (`docs/model-considerations.md` + `Technical Writer@Crew1` model) | `removed` | Removed from Setup (will become its own Contract under `k26`); Admin Setup writes no `model:` lines |
| DP-17 | Admin P3.3 / `generic` P2 | Existing project files (`docs/conf.py`, `docs/index.rst`, deps) & collisions | `exception-only` | Silent when clean; any additive integrations or collisions discovered by `--dry-run` are surfaced in the consolidated Stage 2 plan for explicit approval |
| DP-18 | Admin P3 (`--dry-run` pause) & P6.3 / `generic` P4.2 (commit/merge) | Post-`--dry-run` pause & Phase 6 commit/merge prompt | `pre-decidable` (in Stage 2 plan) | Run `--dry-run` before the single Stage 2 plan confirmation; plan confirmation authorizes execution through commit, merge into `{integration branch}`, `Crew1` sync, and PM handoff without further normal-path stops (`exception-only` on failure/conflict) |
| DP-19 | Admin Actor setup & Resources | Manual root Actor creation, pre-existing Actor `jarvis_sendMessage` onboarding consent, `jarvis.resources.enabled`/collisions | `exception-only` | Silent on clean automated path; brought to full parity in `generic/setup-admin.md` |
| DP-20 | Admin P7 (`tool-dev` only) | Post-handoff `Project Manager` Example Ontology fit question | `kept` | Retained in `Project Manager` handoff guidance when Example Ontology was installed |

**Cross-cutting architecture directive (User-requested):** Rewrite `bootstrap/setup.md` and `profiles/{tool-dev,generic}/setup-admin.md` as crisp, imperative runbooks — removing historical anecdotes, repeated rules, and obsolete manual `.github/agents/Admin.agent.md` editing blocks while preserving every verification gate and consent boundary.

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Decision-point inventory & User classifications (`DP-00`–`DP-20`) | Walked through one by one and approved by the User on 2026-12-12 (`user-guided` mode); overall normal-path flow explicitly confirmed before specification edits |
| `Admin@Crew1` consultation & `Infrastructure Impact` alignment (`021a355`, Jarvis Core `0.42.0` `e982795e`) | Verified against Jarvis Core `0.42.0` source and confirmed with the User on 2026-12-12: Model B+ preserves `bootstrap/setup.md`'s profile-agnostic boundary; callable `jarvis_createActor` / `jarvis_listModels` vs. Chat picker `#jarvis_core_createActor` / `#jarvis_core_listModels` (+ open-window rule); ordinary-chat `{ created: true, path }` + disk readback vs. conditional `jarvis_listActors` loop; `.jarvis/messages/inbox/` atomic `.tmp`+`rename` publish & untouched `delivery-paused.json` (replacing retired `queue.json` & `autodelivery.json`); clean-tree allowance for `# BEGIN JARVIS MANAGED`, `.github/agents/*.agent.md`, and untracked `<jarvis-actors-folder>/Admin/`; `tests/` scoped to the 7 durable domains (`SuiteBoundaryTests`) |
| Strict documentation build & whitespace check | Re-verified after `0.42.0` alignment: `python docs/docs-build.py clean` passed with 0 warnings (`Schema validation completed with 0 warning(s)`); `git diff --check` exited 0 |
| MECE horizontal coverage (`same-document` & `all-type`) | Re-verified after `0.42.0` alignment: `SYSP_REQ_SETUP` (23 same-document / 88 all-type peers, 0 findings) and `SYSP_REQ_PROFILE_GENERIC_SETUP` (3 same-document / 88 all-type peers, 0 findings); semantic review confirmed no overlap, contradiction, or boundary collision |
| Trace relationship analysis (`--direction both --depth 2`) | Re-verified after `0.42.0` alignment: `SYSP_REQ_SETUP` (161 nodes, 331 edges, 0 unresolved) and `SYSP_REQ_PROFILE_GENERIC_SETUP` (68 nodes, 95 edges, 0 unresolved); semantic review confirmed all `story`/`ac`/`req`/`vc`/`doc` links remain consistent |

## Infrastructure Impact

**Status:** complete

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| `.github/workflows/release.yml`, `scripts/check_release_version.py`, `scripts/check_release_record.py`, `docs/requirements.txt`, `profiles/tool-dev/scaffold/requirements.txt` | No change | Verified at `0fbdaeb`/`9febdbd`: CI/release workflows, release scripts, and Sphinx-Needs dependency pins require no changes. Touching root `bootstrap/` and `profiles/` is a release-revalidation trigger at the next Release Contract. |
| Bootstrap `Admin` registration check vs. ordinary-chat tools (`DP-07`, `SYSP_AC_SETUP_2`, `SYSP_REQ_SETUP`, `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_VC_SETUP_CONTINUATION_14`) | Specification aligned (`9febdbd`); carry into `bootstrap/setup.md` | Verified in Jarvis Core `0.42.0` (`e982795e`, `extension.ts:394`, `engine/ahp/client.ts:154`, `docs/user guides/core.md:72-79`): `jarvis_listActors` is an Agent Host Actor-bound tool published *only* to Actor sessions and never offered in an ordinary initiating Copilot chat, whereas `jarvis_createActor` (`actorRuntime.ts:108`) awaits `actorScanner.rescan()` synchronously before returning `{ created: true, path }`. Specs aligned in `9febdbd`: ordinary Bootstrap chats lacking `jarvis_listActors` verify `{ created: true, path }` plus disk readback of `<jarvis-actors-folder>/Admin/{actor.yaml,context.md}` and `.github/agents/Admin.agent.md` (`name: "Admin"`, `model: "<selected>"`), running the `~5s` / `3x` `jarvis_listActors` + Reload-Window loop only when `jarvis_listActors` is offered (Stage 2 `Admin` has `jarvis_listActors` and verifies all 9 Actors). |
| Jarvis Core `0.42.0` callable tool `name` vs. picker `toolReferenceName` & open-window rule (`packages/core/package.json:413-456`, `docs/user guides/core.md:38`) | Specification aligned (`9febdbd`); carry into Setup runbooks | Verified in `packages/core/package.json` (`REQ_ENG_TOOLNS`, `REQ_ENG_TOOLREF`): model-callable LM tool `name` is `jarvis_createActor` and `jarvis_listModels`, while `jarvis_core_createActor` and `jarvis_core_listModels` are `toolReferenceName` (`#`-prompt references and Chat tool-picker labels), and extension LM tools reach an Actor chat (`Admin`) only while its workspace window running Jarvis is open. Specs aligned in `9febdbd`: recognize `jarvis_createActor` / `jarvis_listModels` as callable tool `name` and `#jarvis_core_createActor` / `#jarvis_core_listModels` as the Chat tool-picker reference (noting the open-window requirement in Stage 2 tool-blocker guidance). |
| Jarvis Core `0.42.0` message store & auto-delivery (`SYSP_REQ_SETUP_AUTODELIVERY`, `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_REQ_SETUP_ADMIN_QUEUE`, `SYSP_REQ_SETUP_CONTINUATION_RECEIPT`, `DP-07`) | Specification aligned (`9febdbd`); carry into `bootstrap/setup.md` | Verified in `engine/sessions/messageQueue.ts:116-148, 192-275, 300-318` and `docs/user guides/core.md:62-63`, User-confirmed on 2026-12-12, and aligned in `9febdbd` (0 remaining `queue.json` / `autodelivery.json` references in `docs/syspilot/`): Setup leaves `.jarvis/messages/delivery-paused.json` (and `jarvis.actors.openSessionOnCreate` / `jarvis.messages.deliveryMode`) untouched; `jarvis_createActor(..., initialMessage)` publishes `.jarvis/messages/inbox/${timestampSafe(ts)}-${uuid}.json` via hidden `.tmp` + `rename` (moved to `archive/` on consumption or deleted when `jarvis.messages.logging` is `false`); pre-existing `Admin` queueing (with User consent when `jarvis_sendMessage` is absent) publishes one atomic JSON file in `.jarvis/messages/inbox/` via hidden `.tmp` + `rename` + readback; diagnostics inspect `inbox/` (and `archive/` when logging is enabled) without claiming delivery before `Admin`'s committed acknowledgement. |
| Stage 2 initial clean-tree check vs. Bootstrap Actor directory (`req_setup.rst:1307`, `profiles/generic/index.rst:155`) | Specification aligned (`9febdbd`); carry into `setup-admin.md` | Verified in `engine/core/gitignoreManager.ts:73` and aligned in `9febdbd`: `# BEGIN JARVIS MANAGED` ignores `jarvis-*` and `.jarvis/{logs,messages,resources.yaml,resourcelogs,state,heartbeat.yaml,reminders.yaml}`, **not** `<jarvis-actors-folder>/Admin/` (added to `.gitignore` in Stage 2 Phase 4). Stage 2 Phase 1 clean-tree / `Project preservation` rules allow Bootstrap's untracked `<jarvis-actors-folder>/Admin/` alongside `# BEGIN JARVIS MANAGED` in `.gitignore` and `.github/agents/*.agent.md`. |
| `tests/` 7-domain suite boundary (`docs/changes/setup-interaction-minimization.md:92`) | `Affected Artifacts` aligned (`9febdbd`); enforce in `tests/` | Verified in `tests/test_contracts_and_actors.py:137` (`SuiteBoundaryTests`) and aligned in `9febdbd`: `tests/test_setup_contract.py` remains absent and structural checks stay within `tests/test_contracts_and_actors.py` and `tests/test_flight_profiles.py` (`docs/coding-guidelines.md` Rule 3). |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| `README.md` | `SYSP_DOC_README` | `SYSP_REQ_SETUP`, `SYSP_REQ_SETUP_SOURCE`, `SYSP_REQ_SETUP_BOOTSTRAP` | complete |
| `docs/getting-started.md` | `SYSP_DOC_GETTING_STARTED` | `SYSP_REQ_SETUP`, `SYSP_REQ_SETUP_SOURCE`, `SYSP_REQ_SETUP_BOOTSTRAP`, `SYSP_REQ_SETUP_INSTALLATION`, `SYSP_REQ_SETUP_BRANCHES`, `SYSP_REQ_SETUP_TOOLS`, `SYSP_REQ_SETUP_JARVIS`, `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_SETUP_HANDOFF`, `SYSP_REQ_PROFILE_GENERIC_SETUP` | complete |
| `docs/operations.md` | `SYSP_DOC_OPERATIONS` | `SYSP_REQ_SETUP`, `SYSP_REQ_SETUP_SOURCE`, `SYSP_REQ_SETUP_INSTALLATION`, `SYSP_REQ_SETUP_BRANCHES`, `SYSP_REQ_SETUP_TOOLS`, `SYSP_REQ_SETUP_JARVIS`, `SYSP_REQ_SETUP_ADMIN_DELIVERY`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_SETUP_GATES`, `SYSP_REQ_SETUP_HANDOFF`, `SYSP_REQ_PROFILE_GENERIC_SETUP` | complete |
| `docs/branching.md` | `SYSP_DOC_BRANCHING` | `SYSP_REQ_SETUP`, `SYSP_REQ_SETUP_SOURCE`, `SYSP_REQ_SETUP_BRANCHES`, `SYSP_REQ_SETUP_HANDOFF` | complete |
| `docs/customization.md` | `SYSP_DOC_CUSTOMIZATION` | `SYSP_REQ_SETUP`, `SYSP_REQ_FLIGHT_PROFILE_PACKAGE`, `SYSP_REQ_PROFILE_GENERIC_PACKAGE`, `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE` | complete |
| `docs/model-considerations.md` | `SYSP_DOC_MODEL_RECOMMENDATION` | `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_SETUP_ADMIN_DELIVERY` | complete |
| `profiles/tool-dev/profile.md` | `SYSP_DOC_PROFILE_TOOL_DEV` | `SYSP_REQ_FLIGHT_PROFILE_PACKAGE`, `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE` | complete |
| `profiles/generic/profile.md` | `SYSP_DOC_PROFILE_GENERIC` | `SYSP_REQ_FLIGHT_PROFILE_PACKAGE`, `SYSP_REQ_PROFILE_GENERIC_PACKAGE`, `SYSP_REQ_PROFILE_GENERIC_SETUP` | complete |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| `README.md`, `docs/{getting-started,operations,branching,customization,model-considerations}.md`, `profiles/{tool-dev,generic}/profile.md` | `Architect@Crew1` | Is this accurate and understandable for the intended user? | Approved (`CONSULTRESPOND` 2026-12-12, re-reviewed after `f1f64d9` synchronization): verified alignment with `SYSP_US_SETUP`, `SYSP_REQ_SETUP*`, `SYSP_REQ_PROFILE_GENERIC_SETUP`, and `DP-00`–`DP-20`, including pre-existing Admin disposition, commit-before-`initialMessage`/inbox dispatch, `verified` seal + cross-read, and separate `PM handoff` `Delivery` receipt via PM `ACK` (0 findings). |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `README.md`, `docs/getting-started.md` | Updated Bootstrap prompt to auto-select latest published SemVer tag when omitted (`SYSP_REQ_SETUP_BOOTSTRAP`), documented automatic `setup/syspilot-<tag>`, one Bootstrap confirmation, existing-Admin disposition + commit-before-`initialMessage`/inbox publish (`created: false` treated as pre-existing), `jarvis_listModels` + `jarvis_createActor(..., model=...)`, Stage 2 `--dry-run` + one consolidated plan confirmation, `verified` seal + cross-read, separate `PM handoff` `Delivery` receipt via PM `ACK`, and removed `Model Considerations` from Setup | Identical Bootstrap prompt parity check passed; `uv run python docs/docs-build.py clean`: 0 warnings; `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`: 29/29 OK in 9.332 s |
| `docs/operations.md`, `docs/branching.md`, `docs/customization.md`, `docs/model-considerations.md` | Aligned `Pristine Installation`, `Setup Uses Its Own Branch`, `profiles/generic/` summary, and `## Adoption During Setup` with `DP-00`–`DP-20`, Jarvis Core `0.42.0` (`inbox/`, `delivery-paused.json`, `#jarvis_core_createActor`, commit-before-dispatch, `verified` seal + cross-read, separate `PM handoff` `Delivery` receipt, no Setup prompt/install of `model-considerations.md`) | `uv run python docs/docs-build.py clean`: 0 warnings; `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`: 29/29 OK in 9.332 s; `git diff --check`: exit 0; `Architect@Crew1` factual review approved |

## Example Sync

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| `profiles/tool-dev/profile.md`, `profiles/generic/profile.md` | Noted all-Contracts default (`tool-dev`: 4; `generic`: 5 including `migration.md`) and removed `optional model recommendations` Setup claim from `profiles/generic/profile.md`; confirmed `profiles/*/scaffold/model-considerations.md` remains untouched for `k26` | `uv run python docs/docs-build.py clean`: 0 warnings; `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`: 29/29 OK in 9.332 s; `Architect@Crew1` factual review approved |
| `profiles/tool-dev/setup-admin.md`, `profiles/generic/setup-admin.md` | Aligned and repaired by `Developer@Crew1` through `f1f64d9` (`--dry-run` before Stage 2 confirmation, `.github/agents/` `.gitignore` + `generic` clean-tree side effects, root-only manual `+` fallback, `generic` 5-Contract TOML / `migration.md` branch placeholders, branch tracking/conflict stops, and `verified` seal + separate `PM handoff` receipt) | `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`: 29/29 OK in 9.332 s; `uv run python docs/docs-build.py clean`: 0 warnings |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Keep interaction minimization machine-checkable without adding a test domain | Extend `tests/test_contracts_and_actors.py` for Bootstrap/Stage 2 flow and `tests/test_flight_profiles.py` for Generic parity | Add an eighth Setup test module or duplicate all Setup wording in tests | Preserves the 7-domain `SuiteBoundaryTests` boundary and verifies the required structural invariants rather than explanatory prose (`docs/coding-guidelines.md` Rule 3). |
| Preserve verification while collapsing normal-path questions | Place preflight inventory and `--dry-run` before one consolidated plan/confirmation, retaining exception-only questions after collisions or material differences | Prompt at every setup operation or perform implicit execution without a plan | Realizes DP-00–DP-20: the normal path has one confirmation while consent, dry-run reporting, collision approval, integration authority, and required verification gates remain explicit. |
| Reconcile the Architect factual review with the approved Setup specifications | Move Stage 2 `--dry-run` before confirmation; admit/add Bootstrap side effects and `.github/agents/`; make Bootstrap's Card, readback, and reload/fallback behavior exact; align Generic fallback and 5-Contract branch bindings | Keep the first implementation and rely on the prose review as non-executable | The cited specification sections define observable and machine-checkable behavior; the runbooks and existing domain tests now carry the same invariants without creating an eighth test module. |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `bootstrap/setup.md` | Replaced repeated Bootstrap interaction with automatic tag/branch defaults, one confirmation, direct model/model-tool use, ordinary-chat creation readback, and atomic inbox continuation | `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`: 31/31 passed; `git diff --check`: clean |
| `profiles/tool-dev/setup-admin.md` | Consolidated preflight, `--dry-run`, plan confirmation, execution authority, profile assets, Actor/resource setup, and verification/integration gates | `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`: 31/31 passed; `uv run python docs/docs-build.py clean`: 0 warnings |
| `profiles/generic/setup-admin.md` | Added the equivalent one-plan flow and all-five-Contracts default while preserving the ontology-free profile boundary and exception-only deviations | Generic runtime/Sphinx-term guard and Setup structure tests passed within the 31/31 run; `uv run python docs/docs-build.py clean`: 0 warnings |
| `tests/test_contracts_and_actors.py`, `tests/test_flight_profiles.py` | Added structural checks for direct Actor creation, one Bootstrap confirmation, atomic inbox behavior, `--dry-run` plus one Stage 2 plan, Generic all-Contracts selection, and the 7-domain test boundary | Targeted suite passed 31/31 in 3.649 s; no eighth test module was introduced |
| `bootstrap/setup.md`, `profiles/{tool-dev,generic}/setup-admin.md`, `tests/test_contracts_and_actors.py`, `tests/test_flight_profiles.py` | Repaired dry-run ordering, clean-tree/ignore and root-only fallback rules, Bootstrap Card/readback/reload checks, and Generic 5-Contract TOML/branch substitutions from the Architect factual review | `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`: 31/31 passed in 8.125 s; `uv run python docs/docs-build.py clean`: 0 warnings; `git diff --check`: clean |
| `bootstrap/setup.md`, `profiles/{tool-dev,generic}/setup-admin.md`, `tests/test_contracts_and_actors.py`, `tests/test_flight_profiles.py` | Repaired the four Quality blockers: commit-before-dispatch with existing-Admin refusal/manual routes; local, unique remote-only, and truly absent branch paths; explicit pending/passed/failed gates, verified seal/readback, and PM delivery receipt; removed explanatory-prose assertions while retaining structural TOML checks | `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`: 29/29 passed in 3.985 s; `uv run python docs/docs-build.py clean`: 0 warnings; `git diff --check`: clean |
| `profiles/generic/setup-admin.md` | Added the missing post-integration readback of the integrated Contract and baseline, mandatory gate statuses, verified state, metadata agreement, and integrated commit before any PM handoff commit or send | `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`: 29/29 passed in 3.971 s; `uv run python docs/docs-build.py clean`: 0 warnings; `git diff --check`: clean |

## Acceptance Testing

**Status:** passed

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Tool Development normal path collapses repeated Setup questions into the Bootstrap confirmation and one Stage 2 plan after preflight + `--dry-run` | DP-00–DP-20, `SYSP_AC_SETUP_1..3` | pass | Walkthrough: latest tag, setup branch, Core/Flow/Profile source, profile Card, Admin creation, and continuation are settled in Bootstrap; Stage 2 preflights Python/uv/Sphinx/tooling, project/branches, 4 Contracts, coding guidelines, collisions, Actors/resources, and commit/merge once, then executes without another normal-path prompt. `test_bootstrap_uses_one_confirmed_plan_and_core_only_automatic_steps` and `test_stage_two_setup_uses_dry_run_then_one_plan_confirmation` pass |
| Generic normal path reaches the same one-plan behavior without Tool Development runtime gates | DP-09, DP-11–DP-18, `SYSP_REQ_PROFILE_GENERIC_SETUP`, `SYSP_VC_PROFILE_GENERIC_SETUP_2` | pass | Walkthrough: Generic preflight has no Python/uv/Sphinx/ontology/build step, proposes project/branches/all 5 Contracts/coding guidelines/Actors/resources once, records the matching 5-Contract TOML, substitutes `{integration branch}` in Change/Release/Migration and `{release branch}` only in Release, and hands off with no ontology-fit prompt |
| Missing Core, Flow, model ambiguity, Admin-tool absence, pre-existing Admin, or pre-existing target Actors preserve required consent without re-asking settled decisions | DP-03–DP-09, DP-19, `SYSP_AC_SETUP_2`, `SYSP_AC_SETUP_5` | pass | Walkthrough: Core consent is conditional in the one Bootstrap confirmation; Flow defaults to `install` and refusal never blocks; reload only follows a fresh-Core tool absence; a pre-existing Admin asks once for inbox publish consent; created Admin uses selected model + `{ created: true, path }`/disk readback; missing crew creation blocks in the open Admin window; only missing starter references get one plan-approved onboarding send |
| Fresh branches, collisions, ignored outputs, occupied destinations, and dry-run drift never silently execute or trigger duplicate normal-path prompts | DP-01–DP-02, DP-13–DP-18, `SYSP_AC_SETUP_1`, `SYSP_AC_SETUP_4` | pass | Walkthrough: a fresh `master` becomes `main` + `development`; bootstrap branch collision blocks; Bootstrap Jarvis side effects and `.github/agents/` are explicitly admitted/additive; unrelated dirty state, ignored required outputs, differing occupied files, or target drift appear once as blockers/material-difference approvals. The recorded plan authorizes commit, merge, Crew1 sync, and PM handoff only after the dry-run |
| Admin authority and request dispatch preserve transfer order, explicit refusal, and exactly-once continuation behavior | `SYSP_VC_SETUP_CONTINUATION_2`, `_6`, `_8`, `_9`; DP-07 | pass | Walkthrough: new Admin or accepted existing Admin is dispositioned before transfer, the `Admin` responsibility commit precedes `jarvis_createActor(..., initialMessage)` or inbox publication, and each request dispatches exactly once; refusal keeps responsibility with the initiating session and writes no request, while refused inbox consent preserves the committed transfer and supplies a manual prompt/refresh route. `f1f64d9` and the synchronized guides expose the same ordering |
| Integration branch selection preserves local, remote-only, absent, and conflict semantics | `SYSP_VC_SETUP_BRANCHES_1`, DP-14 | pass | Walkthrough: an existing local integration branch is reused; one agreeing remote-only reference is tracked locally; an absent branch is created from `{release branch}` only after all configured remotes are checked; disagreeing remotes, a missing release branch, or merge conflict produce named blockers. Both profiles carry these paths in the dry-run-backed plan |
| Both profiles seal verification only after installation evidence and distinguish PM send from PM receipt | `SYSP_REQ_SETUP_GATES`, `SYSP_VC_SETUP_GATES_1..4`, `SYSP_REQ_PROFILE_GENERIC_SETUP` | pass | Walkthrough: all mandatory gates move from `pending` to one terminal result; any pending/failed gate keeps `baseline_status = "preparing"` and blocks; after all pass, Contract and baseline become `verified`, are re-read and compared before integration, and the separate `PM handoff` delivery stays `pending` until PM's refreshed ACK. Send failure leaves the handoff commit intact and supplies a manual route |
| Generic rejects a post-integration Contract/baseline disagreement before changing responsibility or sending | `SYSP_REQ_PROFILE_GENERIC_SETUP`, `SYSP_VC_SETUP_GATES_1..4` | pass | Walkthrough on a clean merge: Generic re-reads the integrated `.syspilot/setup-admin-contract.md` and `.syspilot/project.toml`, requires every mandatory gate `passed`, both records `verified`, and equal source/profile/branch/project/Contract/baseline/integrated-commit metadata. Mutate any integrated status or metadata value and the procedure stops before the PM responsibility commit or send; the unchanged path transfers only after all comparisons agree |
| The retained automated checks use structure and data rather than explanatory prose wording | Coding Guidelines 1 and 3; `SYSP_REQ_CHANGE_VERIFICATION` | pass | `uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles -v`: 29/29 OK. The removed Setup checks no longer pin phrases such as `latest published SemVer tag`, `Never offer it for Role@Crew1`, or `All five profile Contracts are selected by default`; Generic TOML, actual profile inventory, paths, forbidden artifacts, and the 7-domain boundary remain structurally checked |
| The final specification and executable state are consistent on the repaired commit | Observable Outcome | pass | `uv run python docs/docs-build.py clean`: 0 warnings; prior MECE `same-document` + `all-type` and Trace `both`/depth 2 remain applicable because requirements did not change; `uv run python -m unittest discover -s tests` on `d4332f8`: 63 tests OK in 14.258 s (14.486 s process wall) |

## Quality Review

**Status:** complete

**Current judgment:** `proceed` to User validation. All four prior findings are resolved. Generic now re-reads the integrated records after merge and Crew1 sync, and rejects a gate, verified-state, or metadata mismatch before committing or sending the Project Manager transfer. Tester's gate on `d4332f8` passed 29 focused tests, 63 full-suite tests (14.258 s; 14.486 s wall), and a zero-warning strict build; `df29544` changes only this Contract. This is readiness for validation, not User acceptance or evidence of live installation.

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| MECE | Same-document peers of `SYSP_REQ_SETUP`, `SYSP_REQ_PROFILE_GENERIC_SETUP`, and the Setup Script, Admin Transfer/Delivery, Branches, Gates, and Handoff requirements | `analyze_mece.py <id> --scope same-document`: no structural findings; 23 peers per Core requirement and 3 Generic peers. Reviewed the distinction between committed authority, request delivery, branch selection, verification, and receipt. | These are separate obligations; consolidating approval does not collapse execution or evidence boundaries. | Structural checks do not prove that runbook steps preserve the boundaries. |
| Trace | Same eight seeds, both directions, depth 1; reviewed recorded depth-2 results for the two overview seeds | `analyze_trace.py <id> --direction both --depth 1`: no unresolved targets. Requirements and graph are unchanged by the final repair; cross-read `SYSP_REQ_PROFILE_GENERIC_SETUP` against the shipped Generic runbook and getting-started guide. | Both profiles now check verified state on the integrated branch before PM handoff, consistent with the guide. | A resolved link does not establish semantic fulfillment. |
| Recorded evidence and independent walkthrough | Repaired runbooks and guides through `d4332f8`; final Tester evidence at `df29544` | Confirmed the earlier commit-before-dispatch, refusal/manual routes, branch paths, seal/receipt rules, and removal of wording checks. Compared the final Generic clean-merge mismatch walkthrough with the actual step order: read integrated records, require passed gates and matching verified state, stop on disagreement, then and only then transfer. | The final blocker is resolved. For the one-plan behavior, the recorded walkthrough is the evidence; the older normal-path row's two named wording tests were removed and do not support this judgment. | No Quality rerun or live Setup; the judgment rests on the shipped instructions, reviewed adverse paths, and Tester's final gate. |

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | — | — |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

**Decision and evidence:** The User approved the verified outcome on 2026-12-12 in the Project Manager chat ("approved") after the presentation of the consolidated Setup plan, the reduced decision points, and Quality's `proceed` judgment.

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

**Final outcome:** Accepted by the User on 2026-12-12 and squash-integrated into `development` at `3f0f98f` (`feat: setup-interaction-minimization`). Reworks `bootstrap/setup.md` and both profile Setup procedures so that a normal Setup reaches the end with one consolidated plan confirmation after a short preflight, with opinionated defaults and no repeated questions; deviations still stop Setup with a specific question. 63/63 suite and strict docs at 0 warnings. Statistics generated in `.syspilot/stats/setup-interaction-minimization-stat.md` (2529.7 AIU, 7 actors, 139 minutes); `development` pushed to `origin` and `Crew1`/`development` locks released immediately after this closure commit.
