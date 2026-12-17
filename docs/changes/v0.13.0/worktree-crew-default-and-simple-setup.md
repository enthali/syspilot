# Change Contract: worktree-crew-default-and-simple-setup

**Status:** closed<br>
**Process:** docs/Syspilot Contracts/change.md. Read it first; its rules apply to this Contract.<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-11<br>
- **Operation Mode**: autonomous

- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.

## Handover log

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-11 | 17:34 | Project Manager | Architect | User approved Contract release; handing over for specification and architecture impact analysis. |
| 2026-12-11 | 17:40 | Architect | Admin | Specified always-worktree crew topology (`SYSP_REQ_ACTOR_WORKTREES`, `SYSP_VC_ACTOR_WORKTREES_1..2`), `Crew1` default + Resource Mutex + `.jarvis/actors/` ignore default (`req_setup.rst`, `us_setup.rst`, `SYSP_VC_SETUP_ACTORS_12`, Jarvis Core `>= 0.40.0`), `**Assigned crew:**` / `## Resources` in execution Contracts (`req_contract_documents.rst`, `req_change_contract.rst`, `req_release_contract.rst`), and root vs crew Admin / PM lock duties (`req_admin.rst`, `req_project_manager.rst`); dispositioned all 104 impact IDs individually; strict build 0 warnings. Handing to Admin for Infrastructure Impact assessment. |
| 2026-12-11 | 17:43 | Admin | Architect | Recorded infrastructure evidence and consulted Architect and Project Manager on mutex naming and ownership, worktree readiness, release branches, environment and disabled resources. Architect accepted the findings for specification clarification; infrastructure verification remains pending against the revised design. |
| 2026-12-11 | 17:45 | Architect | Admin | Specified all five infrastructure clarifications across `req_setup.rst`, `req_actor_model.rst`, and `req_release_contract.rst`: Resource Mutex deduplication/reuse/collision-blocking & Actor-owned holds, `Crew1` detached at the integrated `{integration branch}` commit with `<repo>.worktrees/Crew1/.venv` provisioned, `release/v{version}` crew prep branch + two-branch vs single-branch Publication (root `Admin` on clean main checkout per PM decision, blocking if dirty), and disabled `jarvis.resources.enabled` blocker; updated Affected Artifacts dispositions; strict build 0 warnings. Returning for Infrastructure row closure. |
| 2026-12-11 | 17:48 | Admin | Project Manager | Assessed revised infrastructure requirements and recorded 34 passing baseline release-record tests; Project Manager will align the approved Goal's environment path with the revised crew-root `.venv` specification. Infrastructure verification remains pending. |
| 2026-12-11 | 17:49 | Project Manager | Architect | Aligned Goal's crew environment path from `docs/.venv` to `<repo>.worktrees/Crew1/.venv` (matching `uv run` and `SYSP_REQ_SETUP_ONTOLOGY`; no scope widening). Handing to Architect for Phase 4 crew creation/detached-HEAD clarification and Decisions table cleanup before returning to Admin. |
| 2026-12-11 | 17:50 | Architect | Admin | Clarified non-cyclic Phase 4/5/6 ordering in `SYSP_REQ_SETUP_ACTORS` (`Crew1` creation, Resource Mutex declarations, and `<repo>.worktrees/Crew1/.venv` run in Phase 4 before Phase 5 gates; Phase 6 advances `Crew1`'s detached HEAD after merge as a post-integration sync step, not a Phase 5 gate) and replaced the stale `docs/.venv` mention in `Decisions And Evidence`; strict build 0 warnings. Returning for Infrastructure row closure. |
| 2026-12-11 | 17:51 | Admin | Developer | Completed the infrastructure impact assessment and recorded source evidence, 34 passing baseline release-record tests, and limits; implementation and target-host verification remain open. |
| 2026-12-11 | 18:01 | Developer | Technical Writer | Implemented spec in canonical Contracts, role cards and tests; strict build passes; Example sync and guide Jarvis floor remain; unit failures left depend on it. |
| 2026-12-11 | 18:11 | Technical Writer | Tester | Completed guides and Example sync after factual review; publication holds the branch lock through the evidence commit. Three acceptance assertions await fixture updates. |
| 2026-12-11 | 18:16 | Tester | Quality | Fixed the three assertions, added 11 requirement tests for crew topology, templates and Setup; 24 mutants killed; 563 tests and strict build pass. |
| 2026-12-11 | 18:17 | Quality | Architect | Blocked: Phase 4 requires a crew documentation build before the installed documentation reaches the crew worktree; reconcile the sequencing and verification. |
| 2026-12-11 | 18:18 | Architect | Developer | Resolved the Phase 4/6 sequencing issue in `SYSP_REQ_SETUP_ONTOLOGY`, `SYSP_REQ_SETUP_ACTORS`, and `SYSP_VC_SETUP_ACTORS_12`: Phase 4 provisions `<repo>.worktrees/Crew1/.venv` from the pinned release's `docs/requirements.txt` and verifies its Python and Sphinx-Needs versions directly (no uncommitted target docs required in `Crew1`); Phase 5 `Documentation` gate verifies the strict build in the main checkout; Phase 6 advances `Crew1`'s detached HEAD after merge and then runs the strict zero-warning documentation build inside `Crew1` before Phase 7 handoff; strict build 0 warnings. Handing to Developer to align `setup-admin.md` and unit tests before Tester adds pristine-project evidence and returns to Quality. |
| 2026-12-11 | 18:21 | Developer | Tester | Aligned setup-admin.md Phase 4/5/6 to the Architect's resolution; full suite 563 OK, strict build 0 warnings; pristine-project evidence remains. |
| 2026-12-11 | 18:27 | Tester | Quality | Added pristine-project rehearsal of Phases 4 to 6 (manual, no Jarvis) and a sequencing test; 29 of 31 mutants killed; 564 tests and strict build pass. |
| 2026-12-11 | 18:27 | Quality | Tester | The sequencing is corrected, but its pristine-project rehearsal is manual; automated evidence for that scenario remains open. |
| 2026-12-11 | 18:32 | Tester | Quality | Automated the Phase 4 to 6 scenario as a committed test with a strict build; 3 mutants killed; 565 tests and strict build pass. |
| 2026-12-11 | 18:33 | Quality | Architect | The pristine sequencing scenario is automated, but the specified crew environment can omit dependencies of a preserved target build. |
| 2026-12-11 | 18:35 | Architect | Developer | Specified preserved target-environment handling for `Crew1` in `SYSP_REQ_SETUP_ONTOLOGY`, `SYSP_REQ_SETUP_ACTORS`, and `SYSP_VC_SETUP_ACTORS_12`: pristine targets install from pinned `docs/requirements.txt`; preserved shared/external environments are reused unchanged; preserved checkout-local environments provision `<repo>.worktrees/Crew1/.venv` from the target's own declared dependency source (plus User-approved additive Syspilot requirements, blocking if no reproducible source exists); Phase 6 verifies the actual recorded target build command inside `Crew1`; strict build 0 warnings. Handing to Developer to align `setup-admin.md` before Tester adds existing-project + actual-command evidence and returns to Quality. |
| 2026-12-11 | 18:41 | Developer | Tester | Aligned setup-admin.md Phase 4 and 6 to the preserved-environment spec; full suite 565 OK, strict build 0 warnings; existing-project and actual-command evidence remains. |
| 2026-12-11 | 18:47 | Tester | Quality | Added an automated existing-project scenario with a preserved checkout-local environment and the recorded build, plus wording tests; 6 mutants killed; 567 tests and strict build pass. |
| 2026-12-11 | 18:47 | Quality | Project Manager | Existing-project dependency handling is specified and tested, but shared-environment reuse conflicts with the approved `Crew1/.venv` outcome and Setup's own inventory. |
| 2026-12-11 | 18:48 | Project Manager | Developer | Confirmed intended outcome (consistent with Setup's existing reuse/preservation rule; no scope widening): `Crew1` reuses a preserved shared/external environment unchanged, and provisions `<repo>.worktrees/Crew1/.venv` for pristine targets and preserved checkout-local environments. Aligned Goal wording; handing to Developer to align `setup-admin.md` inventory row and Phase 6 (and any affected guide/test) before Tester and Quality verify. |
| 2026-12-11 | 18:51 | Developer | Technical Writer | Aligned setup-admin.md inventory row; suite 567 OK. Guide lines saying Setup provisions Crew1's own .venv (getting-started.md, operations.md) need the reuse-shared-environment case; then Tester and Quality. |
| 2026-12-11 | 18:55 | Technical Writer | Tester | Aligned and fact-checked both Setup guides. Phase 6 uses the prepared environment, including shared reuse; acceptance verification follows. |
| 2026-12-11 | 18:59 | Tester | Quality | Pinned the aligned guides with a wording test; 3 mutants killed, 1 not applicable (wrapped line); 568 tests and strict build pass. |
| 2026-12-11 | 19:01 | Quality | Architect | Blocked: remaining Setup specification and process inconsistencies, including an unsupported manual Actor-creation fallback. |
| 2026-12-11 | 19:03 | Architect | Developer | Resolved all three specification issues in `req_setup.rst`: (1) aligned `SYSP_REQ_SETUP` with `SYSP_REQ_SETUP_ONTOLOGY` (shared/external reuse or `Crew1/.venv` provisioning); (2) updated `SYSP_REQ_SETUP_ACTORS` / `_VC_6` to ignore every in-repo Actor directory under configured `jarvis.actors.folder`, verify outside-repo folders without writing ineffective `.gitignore` rules, and block on unignorable in-repo paths; (3) updated `SYSP_REQ_SETUP_ACTORS` / `_VC_4` so ACTORS `+` fallback applies only to root Actors while missing `jarvis_createActor` for `Crew1` Actors blocks with `jarvis_core_createActor` enablement guidance and verifies root vs `Crew1` placement; strict build 0 warnings. Handing to Developer to align `setup-admin.md` (including Issue 4 branch-lifecycle wording) and unit tests before Technical Writer (`docs/upgrade.md`), Tester, and Quality. |
| 2026-12-11 | 19:07 | Developer | Technical Writer | Aligned setup-admin.md (ignore rule, root-only manual creation, branch lifecycle) and tests; docs/upgrade.md and guide wording for these remain, then Tester and Quality. |
| 2026-12-11 | 19:10 | Technical Writer | Tester | Aligned and fact-checked the Setup and Upgrade guides; canonical ignore evidence now distinguishes in-repository and external folders. |
| 2026-12-11 | 19:14 | Tester | Quality | Pinned ignore scope, root-only manual creation and branch lifecycle in Contracts, guides and spec; 8 mutants killed; 570 tests and strict build pass. |
| 2026-12-11 | 19:15 | Quality | Project Manager | The intended configured-folder policy conflicts with the approved Goal and acceptance criterion; Actor path and external Git-ownership issues also remain. |
| 2026-12-11 | 19:16 | Project Manager | Architect | Aligned Goal, Scope, and Observable Outcome to the configured in-repo Actors folder (default `.jarvis/actors/`, verifying external folders without adding unused `.gitignore` lines). Handing to Architect to align `SYSP_AC_SETUP_3` and resolve Quality's remaining open issues (`Crew1` metadata vs execution paths, external folders inside another Git worktree, and stale environment decision rows). |
| 2026-12-11 | 19:18 | Architect | Developer | Aligned `SYSP_AC_SETUP_3` (`us_setup.rst`) and `SYSP_REQ_SETUP_ACTORS` / `_VC_6` (`req_setup.rst`): separated Actor metadata location (under configured `jarvis.actors.folder`) from `Crew1` worktree execution binding, specified enclosing-Git-worktree probing for external Actor folders (no `.gitignore` write if outside Git; check actual ignore state and block if unignored inside another worktree/repo without silently altering its policy), and cleaned up all stale `docs/.venv` / unconditional `Crew1/.venv` disposition and decision rows in `Architecture And Specification`; strict build 0 warnings. Handing to Developer to align `setup-admin.md`, implementation decision rows, and tests before Technical Writer, Tester, and Quality. |
| 2026-12-11 | 19:22 | Developer | Technical Writer | Aligned setup-admin.md and its tests to the 316f47f specification (enclosing-Git-worktree probe for outside-checkout Actor folders, metadata versus execution binding); strict build 0 warnings, full suite 570 OK. Guides and docs/upgrade.md wording for external Actor folders is yours, then Tester and Quality. |
| 2026-12-11 | 19:24 | Technical Writer | Tester | Aligned and fact-checked the guidance on external Actor directories and execution bindings. One guide assertion still expects the superseded wording. |
| 2026-12-11 | 19:29 | Tester | Quality | Updated the superseded guide assertion and ran the enclosing-worktree probe in a temporary Git test; 5 mutants killed; 571 tests and strict build pass. |
| 2026-12-11 | 19:36 | Quality | Architect | Blocked: the corrected Setup still cannot establish runtime binding or the Technical Writer model as specified, and misses nested Git repositories. |
| 2026-12-11 | 19:38 | Architect | Developer | Resolved all three specification issues in `req_setup.rst` and `us_setup.rst`: (1) verify registered worktree existence via `git worktree list --porcelain` and record `jarvis_listActors` metadata/address as registration evidence only, explicitly marking live session binding unverified until a session runs; (2) write and read back `<repo>.worktrees/Crew1/.github/agents/Technical Writer.agent.md` after `Crew1` exists on disk (blocking on write/conflict, recording disk readback without claiming live first-session proof, updated `SYSP_VC_SETUP_ACTORS_9`); (3) probe `git -C <dir> rev-parse --show-toplevel` for **every** recorded Actor directory so nested Git repositories inside the main checkout are caught and checked in their own enclosing worktree without silently altering external policies; strict build 0 warnings. Handing to Developer to align `setup-admin.md`, the `Crew environment` implementation decision row, and tests before Technical Writer, Tester, and Quality. |
| 2026-12-11 | 19:46 | Developer | Technical Writer | Aligned setup-admin.md, the Crew environment decision row and tests to 0fb031c (every-directory enclosing-worktree probe, Technical Writer agent file written inside Crew1, worktree registration evidence with its limit); strict build 0 warnings, full suite 571 OK. Guides and docs/upgrade.md for the crew agent-file path and probe scope are yours, then Tester and Quality. |
| 2026-12-11 | 19:49 | Technical Writer | Tester | Aligned and fact-checked the guides on nested repositories, Crew1 agent-file setup, and evidence limits. One assertion still assumes only paths outside the main checkout are probed. |
| 2026-12-11 | 19:57 | Tester | Technical Writer | Updated the probe-scope assertion, added nested-repository and crew agent-file tests; 5 mutants killed. Defect: getting-started.md line 151 says 'all nine Actor instances', which fails the retirement test for a nine-Actor roster; reword it (the roster is eight roles). Suite 573 with that one failure; strict build passes. |
| 2026-12-11 | 20:00 | Technical Writer | Tester | Clarified that the registration gate covers every expected instance without redefining the role roster. Full suite and strict build pass. |
| 2026-12-11 | 20:04 | Tester | Quality | Defect fixed; full suite 573 OK and strict build pass; acceptance evidence complete for the revised specification. |
| 2026-12-11 | 20:06 | Quality | Architect | Blocked: the proposed crew agent file has a bare name that Jarvis does not select for `Technical Writer@Crew1`. |
| 2026-12-11 | 20:07 | Architect | Developer | Updated `SYSP_REQ_SETUP_ACTORS` and `SYSP_VC_SETUP_ACTORS_9` (`req_setup.rst`) to match Jarvis Core 0.40.0's exact canonical identity: prepare `<repo>.worktrees/Crew1/.github/agents/Technical Writer@Crew1.agent.md` with frontmatter `name: "Technical Writer@Crew1"` and `model: Claude Sonnet 5.5` after inspecting `<repo>.worktrees/Crew1/.github/agents/` for duplicate/conflicting candidates or differing `model:` lines (blocking without overwriting, never falling back to main checkout, retaining disk-readback limit); strict build 0 warnings. Handing to Developer to align `setup-admin.md` before Technical Writer (`model-considerations.md`, `upgrade.md`), Tester, and Quality. |
| 2026-12-11 | 20:14 | Developer | Technical Writer | Aligned setup-admin.md and tests to 0658a4f (exact Technical Writer@Crew1 agent file identity, candidate inspection, no overwrite). Yours: model-considerations.md, docs/upgrade.md (its pin in 	est_acceptance_worktree_crew.py still names the old file name), then Tester and Quality. |
| 2026-12-11 | 20:17 | Technical Writer | Tester | Aligned and fact-checked both guides on the exact crew agent identity and no-overwrite behavior; updated the matching Upgrade assertion. |
| 2026-12-11 | 20:21 | Tester | Quality | Pass 8: pinned the Technical Writer@Crew1 agent identity in req_setup.rst, setup-admin.md and the guides (7 mutants killed; 573 OK, strict build 0 warnings). |
| 2026-12-11 | 20:23 | Quality | Architect | Blocked: a single matching agent under another filename can become a duplicate when Setup creates the prescribed file. |
| 2026-12-11 | 20:24 | Architect | Developer | Specified all four `Technical Writer@Crew1` candidate cases in `SYSP_REQ_SETUP_ACTORS` and `SYSP_VC_SETUP_ACTORS_9` (`req_setup.rst`): (a) zero matching & canonical path absent -> create canonical file; (b) zero matching & canonical path occupied by another identity/unreadable -> block without overwrite; (c) single matching candidate under any filename -> update that file in place without creating a second file (or block on differing `model:`); (d) multiple matching candidates -> block without overwrite; never fall back to main checkout; strict build 0 warnings. Handing to Developer to align `setup-admin.md` before Technical Writer, Tester, and Quality. |
| 2026-12-11 | 20:34 | Developer | Technical Writer | Aligned setup-admin.md and tests to a422278 (four agent-candidate cases, no duplicate file). Yours: model-considerations.md, docs/upgrade.md and guides for the candidate cases, then Tester and Quality. |
| 2026-12-11 | 20:36 | Technical Writer | Tester | Aligned and fact-checked the four agent-file cases in the guides. The canonical inventory now follows the selected candidate; one Upgrade assertion needs alignment. |
| 2026-12-11 | 20:48 | Tester | Quality | Pass 9: reconciled the Upgrade agent-file pins to the four-case candidate wording (6 mutants killed; 573 OK, strict build 0 warnings). |
| 2026-12-11 | 20:53 | Quality | Architect | Blocked: candidate discovery misses filename fallback and counts non-invocable files that Jarvis excludes. |
| 2026-12-11 | 20:54 | Architect | Developer | Aligned `SYSP_REQ_SETUP_ACTORS` and `SYSP_VC_SETUP_ACTORS_9` (`req_setup.rst`) with Jarvis Core 0.40.0's exact candidate-discovery predicate: scan immediate regular `.agent.md` files in `<repo>.worktrees/Crew1/.github/agents/`, derive identity from recognized non-empty frontmatter `name` or `.agent.md` filename-stem fallback, exclude recognized `user-invocable: false` from selectable candidates (while still blocking an occupied canonical path), apply the four mutually exclusive candidate cases, and require post-creation readback regardless of `created: true`; strict build 0 warnings. Handing to Developer to align `setup-admin.md` before Technical Writer, Tester, and Quality. |
| 2026-12-11 | 20:55 | Developer | Architect | Paused at the Architect's request before aligning setup-admin.md to 49eef8d; no Developer artifact changed, the User-approved KISS simplification of SYSP_REQ_SETUP_ACTORS / SYSP_VC_SETUP_ACTORS_9 comes first. |
| 2026-12-11 | 20:57 | Architect | Developer | Applied the User-approved KISS decision (2026-12-11) to `SYSP_REQ_SETUP_ACTORS` and `SYSP_VC_SETUP_ACTORS_9` (`req_setup.rst`): check only the canonical path `<repo>.worktrees/Crew1/.github/agents/Technical Writer@Crew1.agent.md` (if absent write `name: "Technical Writer@Crew1"` and `model: Claude Sonnet 5.5`; if present without `model:` add only the missing line; if present with `model:` leave unchanged; never fall back to main checkout; non-canonical/disabled agent-file nuances recorded as a known limit, not a blocker); strict build 0 warnings. Handing to Developer to simplify `setup-admin.md` before Technical Writer, Tester, and Quality. |
| 2026-12-11 | 21:02 | Developer | Technical Writer | Aligned `setup-admin.md` and its pins to the canonical-path-only agent file rule of 0795f7d; suite 573 OK. `upgrade.md` and `model-considerations.md` still describe the four candidate cases and need the same simplification (the Upgrade pins in `test_acceptance_worktree_crew.py` follow it). |
| 2026-12-11 | 21:09 | Technical Writer | Tester | Aligned and fact-checked the four guides for the canonical-path-only rule and updated the Upgrade assertions. |
| 2026-12-11 | 21:13 | Tester | Quality | Pass 10: pinned the canonical-path-only agent file handling in Setup and Upgrade (7 mutants killed, 1 not applicable because the line wraps; 573 OK, strict build 0 warnings). |
| 2026-12-11 | 21:15 | Quality | User | Recorded `proceed` and informed Project Manager; User validation remains pending. |
| 2026-12-12 | 05:53 | User | Project Manager | User approved and accepted the verified outcome for Closure, squash integration, and push to origin/development. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User directed on 2026-12-11 retiring Single Flight Crew in favor of always-worktree crews (`Crew1` installed by default), simplifying Setup with opinionated defaults, and raising the Jarvis Core floor (incorporating verified Jarvis 0.40/0.41 facts from `Project Manager:jarvis`).

### Goal

1. **Always-worktree crew topology with `Crew1` as default (retire Single Flight Crew):**
   - The main repository checkout (`@`) stays on the integration branch (`development` / `{integration branch}`) and hosts root Actors: `Project Manager`, `Research`, and root `Admin` (repo-wide infrastructure, crew creation/decommissioning, resource pool).
   - Execution work runs in a Git worktree crew at `<repo>.worktrees/Crew1` (`Crew1` installed by default; adding `Crew2`+ later uses identical mechanics) hosting six execution Actors addressed `Role@Crew1`: `Architect@Crew1`, `Admin@Crew1`, `Developer@Crew1`, `Technical Writer@Crew1`, `Tester@Crew1`, and `Quality@Crew1` (created via `jarvis_createActor` with `worktree: "Crew1"` and `createWorktree: true`).
   - Declare and use the Jarvis Resource Mutex (`jarvis_createResource`, `jarvis_acquireResource`, `jarvis_releaseResource`) for `Crew1`, `{integration branch}`, `{release branch}`, and `release-slot`. The Project Manager holds the crew lock for the full Contract and integrates into `{integration branch}`; crew Actors never acquire their own crew.
   - Update `change.md`, `release.md` (Syspilot and Example), and `contract-documents.md` so Contract headers carry `Assigned crew` and a `Resources` table, feature/release branches are checked out inside the assigned crew worktree, and main-checkout branch switching is eliminated.
2. **Simplify Setup with opinionated defaults and raise Jarvis Core floor:**
   - Raise Setup's minimum Jarvis Core version from `0.32.0` to **`0.40.0`** (first stable release carrying worktree Actors and native Resource Mutex; Jarvis `0.41.0` actor-scoped skills are tracked separately under #15 Formations).
   - Streamline `setup.md` (Bootstrap) and `setup-admin.md` (Formation Setup) with sensible pre-configured defaults instead of repetitive interactive prompts — in particular, always keep the configured in-repo Actors folder (default `.jarvis/actors/`) ignored in `.gitignore` and leave external Actors folders outside the repository untouched without adding unused `.gitignore` entries (removing the versioned-vs-private Actor-directory prompt), default `{integration branch}` to `development` and `Crew1` as the initial execution crew, and prepare the `Crew1` documentation environment (provisioning `<repo>.worktrees/Crew1/.venv` for pristine targets and preserved checkout-local environments, or reusing a preserved shared/external environment unchanged).
   - Document the single-main-VS-Code-window rule (never open a worktree directly as a separate VS Code window for shared messaging/locking) and stale-editor-buffer caution.

### Value

Eliminating the Single Flight Crew vs. Formation axis halves Setup and Contract complexity: every Syspilot project uses the same worktree-isolated crew model from day one, the main checkout stays cleanly on `development`, scaling from one crew to parallel crews requires zero process migration, and opinionated defaults make initial Setup significantly faster and simpler for adopters.

### Scope

- Product specifications and verification criteria for Setup, Actor model/addressing, Contract Documents, Change Process, and Release Process (`docs/syspilot/requirements/` and related user stories).
- Canonical Setup Contracts (`docs/Syspilot Contracts/setup.md`, `docs/Syspilot Contracts/setup-admin.md`) and canonical Process Contracts (`docs/Syspilot Contracts/contract-documents.md`, `docs/Syspilot Contracts/change.md`, `docs/Syspilot Contracts/release.md`).
- Example Contracts (`docs/Example Contracts/contract-documents.md`, `change.md`, `release.md`, `process-change.md`), role cards (`docs/Syspilot Actors/`, `docs/Example Actors/`), and `docs/Example Actor Memory Seeds/` where worktree addressing, root vs. crew Admin duties, or Resource Mutex usage apply.
- User-facing documentation (`README.md`, `docs/getting-started.md`, `docs/operations.md`, `docs/branching.md`, `docs/change-contract.md`, `docs/methodology.md`, `docs/customization.md`, `docs/upgrade.md`, `docs/product-model.md`, and `docs/syspilot/documentation/index.rst`).
- Infrastructure impact assessment (Admin) covering Jarvis Core `>= 0.40.0` floor, `.gitignore` rules, `scripts/check_release_record.py` compatibility with updated Release template headers/tables, and CI/packaging.
- Automated unit and acceptance tests updated and extended for `Crew1` worktree creation, Resource Mutex declarations, `Assigned crew` / `Resources` Contract structure, opinionated configured in-repo Actors folder ignore default (default `.jarvis/actors/`), and `>= 0.40.0` Jarvis floor.

### Observable Outcome

- Setup (`setup.md` + `setup-admin.md`) requires Jarvis Core `>= 0.40.0`, uses opinionated defaults (including ignoring the configured in-repo Actors folder, default `.jarvis/actors/`, in `.gitignore` without adding unused entries for external folders), installs root `Project Manager`, `Research`, and `Admin` plus the `Crew1` worktree (`<repo>.worktrees/Crew1`) with its six `Role@Crew1` Actors and Resource Mutex declarations (`Crew1`, `{integration branch}`, `{release branch}`, `release-slot`).
- Canonical and Example Change/Release/Contract-Documents processes specify `Assigned crew`, `Resources` tables, crew-worktree branching, PM lock ownership and integration, and the single-main-window rule; `scripts/check_release_record.py` validates the updated Release template cleanly.
- Strict documentation build (`python docs/docs-build.py clean`) passes with 0 warnings, MECE/Trace checks pass, and the full test suite passes.

## Artifacts, Ownership And Process Gates

**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User approved Contract release on 2026-12-11 | approved |
| Version control | yes | Project Manager | Branch `feature/worktree-crew-default-and-simple-setup` created from `development` at `1e950a0`; squash-integrated into `development` at `020e2f5` and `development` pushed to `origin` after the closure commit | merged |
| Infrastructure impact | yes | Admin | Source assessment and baseline release-record tests recorded under Infrastructure Impact; no workflow edit identified. Updated-template and target-host behavior remain for implementation and acceptance verification. | complete |
| Product specification and architecture decisions | yes | Architect | Added `SYSP_REQ_ACTOR_WORKTREES` (`_VC_1..2`) and `SYSP_VC_SETUP_ACTORS_12`, and updated `us_setup.rst`, `req_setup.rst`, `req_contract_documents.rst`, `req_change_contract.rst`, `req_release_contract.rst`, `req_admin.rst`, and `req_project_manager.rst`; dispositioned all 104 impact IDs individually; strict build 0 warnings | approved |
| User-facing documentation | yes | Technical Writer | Agreed documentation surface is coherent and user-oriented; factual-owner review is recorded; `doc` Needs and `includes` links are current; documentation builds cleanly | complete |
| Example sync | yes | Technical Writer | Changes of this Change that also hold for a general project are carried into `docs/Example Actors/`, `docs/Example Actor Memory Seeds/`, and `docs/Example Contracts/`; each deliberate deviation of an example role card is declared in the `Deviations` table of `docs/Example Actors/index.md`; documentation builds cleanly | complete |
| Implementation and unit verification | yes | Developer | Changed artifacts and durable technical decisions are linked; the Developer wrote and ran the unit tests, and their commands and results are recorded | complete |
| Acceptance test design and results | yes | Tester | Requirement tests written and run by the Tester, with their commands and results, and the means for User validation trace to the intended outcome | complete |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; current verification judgment is `proceed` and no open quality issue remains | complete |
| User validation and approval | yes | User | User approved and accepted the verified outcome on 2026-12-12 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, checkout statistics run, and squash integration at `020e2f5` recorded; pushing `development` to `origin` follows this closure commit | complete |

## Architecture And Specification

**Status:** approved

### Affected Artifacts

Built with the project's impact skill after a clean build on `cd8be63`.

Impact query: `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat --no-build` for start IDs `SYSP_REQ_SETUP_JARVIS`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_SETUP_BRANCHES`, `SYSP_REQ_ACTOR_MODEL`, `SYSP_REQ_CONTRACT_DOCUMENTS`, `SYSP_REQ_CHANGE_CONTRACT`, `SYSP_REQ_CHANGE_VERSION_CONTROL`, `SYSP_REQ_RELEASE_CONTRACT`, `SYSP_REQ_ADMIN`, and `SYSP_REQ_PROJECT_MANAGER`. Every reported ID (104 Need IDs) has its own row below, followed by the 4 newly added Need IDs and hand-added non-Need artifacts.

| Artifact | Change | Rationale |
|---|---|---|
| `SYSP_DOC_BRANCHING` | modified (Technical Writer) | Update `docs/branching.md` for main checkout staying on `{integration branch}` and crew-worktree branching |
| `SYSP_DOC_CHANGE_CONTRACT` | modified (Technical Writer) | Update `docs/change-contract.md` for `Assigned crew`, `Resources` table, crew worktree, and PM lock ownership |
| `SYSP_DOC_CUSTOMIZATION` | modified (Technical Writer) | Update `docs/customization.md` for always-worktree crews (`Crew1`, scaling `Crew2`+) |
| `SYSP_DOC_EXAMPLE_ACTORS` | modified (Technical Writer) | Sync `docs/Example Actors/` role cards for root vs crew Admin and PM crew-lock duties |
| `SYSP_DOC_EXAMPLE_CONTRACTS` | modified (Technical Writer) | Sync `docs/Example Contracts/{contract-documents,change,release,process-change}.md` |
| `SYSP_DOC_GETTING_STARTED` | modified (Technical Writer) | Update `docs/getting-started.md` for Jarvis Core `>= 0.40.0`, `Crew1` default, `.jarvis/actors/` ignore default, and single-main-window rule |
| `SYSP_DOC_METHODOLOGY` | modified (Technical Writer) | Update `docs/methodology.md` for always-worktree crew topology and Resource Mutex |
| `SYSP_DOC_MODEL_RECOMMENDATION` | modified (Technical Writer) | Align the Setup adoption section with the Technical Writer agent file in `Crew1`; model recommendations are unchanged |
| `SYSP_DOC_OPERATIONS` | modified (Technical Writer) | Update `docs/operations.md` for Jarvis `>= 0.40.0`, `Crew1` Setup, Resource Mutex, single-main-window rule, and stale-buffer caution |
| `SYSP_DOC_PORTAL` | modified (Technical Writer) | Portal summary describes the root Actors and default worktree crew; navigation is unchanged |
| `SYSP_DOC_PRODUCT_MODEL` | modified (Technical Writer) | Update `docs/product-model.md` for root vs `Crew1` worktree topology and `SYSP_REQ_ACTOR_WORKTREES` |
| `SYSP_DOC_README` | modified (Technical Writer) | Update `README.md` if Jarvis version floor or crew model is stated |
| `SYSP_DOC_RELEASE_NOTES` | no change | Release-notes ownership by Technical Writer is unchanged |
| `SYSP_DOC_UPGRADE` | modified (Technical Writer) | Update `docs/upgrade.md` for Jarvis `>= 0.40.0`, `Crew1` worktree, and `.jarvis/actors/` ignore default |
| `SYSP_REQ_ACTOR_MODEL` | no change | Core role-card and Kernel-boundary invariants hold unchanged; topology added in specializing `SYSP_REQ_ACTOR_WORKTREES` |
| `SYSP_REQ_ADMIN` | modified | Distinguished root `Admin` (repo-wide infrastructure, crew creation/decommissioning, Resource Mutex pool) from crew `Admin@<crew>` (`req_admin.rst`) |
| `SYSP_REQ_ARCHITECT` | no change | Architect duties are unchanged (executes as `Architect@<crew>`) |
| `SYSP_REQ_CHANGE_ARTIFACTS` | no change | Change artifact applicability rules are unchanged |
| `SYSP_REQ_CHANGE_CLOSURE` | no change | Change closure checklist and integration-branch push rules remain valid |
| `SYSP_REQ_CHANGE_CONTRACT` | modified | Project Manager acquires crew lock, checks out feature branch in `<repo>.worktrees/<crew>`, records `**Assigned crew:**` and `## Resources`, hands to `Architect@<crew>`, holds lock for full Contract (`req_change_contract.rst`) |
| `SYSP_REQ_CHANGE_DOCUMENTATION` | no change | Documentation and Example sync applicability rules are unchanged |
| `SYSP_REQ_CHANGE_MODE` | no change | Operation Mode rules are unchanged |
| `SYSP_REQ_CHANGE_START` | no change | User-owned `Contract release` gate rules are unchanged |
| `SYSP_REQ_CHANGE_VERIFICATION` | no change | Verification evidence rules are unchanged |
| `SYSP_REQ_CHANGE_VERSION_CONTROL` | modified | Feature branch lives in assigned crew worktree; main checkout stays on `development` / `{integration branch}`; squash-integration uses `{integration branch}` Resource Mutex (`req_change_contract.rst`) |
| `SYSP_REQ_CONTRACT_COMPOSITION` | no change | Composition boundary invariant is unchanged |
| `SYSP_REQ_CONTRACT_DOCUMENTS` | no change | Base Contract Document method is unchanged |
| `SYSP_REQ_CONTRACT_GATES` | no change | Single gate-owner rule is unchanged |
| `SYSP_REQ_CONTRACT_HANDLING` | no change | Handoff/ACK/CONSULT rules are unchanged |
| `SYSP_REQ_CONTRACT_INHERITANCE` | no change | Five shared rules are unchanged |
| `SYSP_REQ_CONTRACT_MODES` | no change | Mode definition boundary is unchanged |
| `SYSP_REQ_CONTRACT_OWNERSHIP` | no change | Single ownership statement is unchanged |
| `SYSP_REQ_CONTRACT_PRESENTATION` | no change | Presenting Contract at User gates is unchanged |
| `SYSP_REQ_CONTRACT_REFRESH` | no change | Receiver refresh before ACK is unchanged |
| `SYSP_REQ_CONTRACT_RESPONSIBILITY` | no change | Responsibility transfer rules are unchanged |
| `SYSP_REQ_CONTRACT_SCOPE` | no change | Scope-widening rules are unchanged |
| `SYSP_REQ_CONTRACT_STATE` | no change | Current-state/evidence rules are unchanged |
| `SYSP_REQ_CONTRACT_TAILORING` | no change | Point-of-use tailoring rules are unchanged |
| `SYSP_REQ_CONTRACT_TWO_PART` | modified | Part 2 runtime templates of execution Contracts (`change.md`, `release.md`) carry `**Assigned crew:**` and `## Resources` (`req_contract_documents.rst`) |
| `SYSP_REQ_DEVELOPER` | no change | Developer duties are unchanged (executes as `Developer@<crew>`) |
| `SYSP_REQ_PROCESS_MAINTENANCE` | no change | Optional Process Change example rules remain valid |
| `SYSP_REQ_PROJECT_MANAGER` | modified | Acquires/holds crew lock (and `release-slot` for Release) for full Contract, records `**Assigned crew:**` and `## Resources`, creates branches in crew worktree without switching main checkout, releases locks after closure (`req_project_manager.rst`) |
| `SYSP_REQ_QUALITY` | no change | Quality duties are unchanged (executes as `Quality@<crew>`) |
| `SYSP_REQ_RELEASE_AUTHORIZATION` | modified | Push-authorization record commit goes on `release/v{version}` after P and before merge to R (`req_release_contract.rst`) |
| `SYSP_REQ_RELEASE_CLOSURE` | no change | Release closure back-merge, push, and statistics rules are unchanged |
| `SYSP_REQ_RELEASE_CONTRACT` | modified | Acquires `release-slot` and assigned crew lock, creates `release/v{version}` inside `<repo>.worktrees/<crew>`, records `**Assigned crew:**` and `## Resources` (deduplicated in single-branch mode), executes prep in crew worktree without switching main checkout off `development`, hands first to `Admin@<crew>` (`req_release_contract.rst`) |
| `SYSP_REQ_RELEASE_INVENTORY` | modified | `Admin@<crew>` archives included Change Contracts on `release/v{version}` inside the assigned crew worktree before preflight (`req_release_contract.rst`) |
| `SYSP_REQ_RELEASE_PREFLIGHT` | modified | Preflight runs on commit P on `release/v{version}` inside the assigned crew worktree (`req_release_contract.rst`) |
| `SYSP_REQ_RELEASE_PUBLICATION` | modified | Two-branch mode: `Admin@<crew>` checks out `{release branch}` in crew worktree under `{release branch}` lock; single-branch mode (`{release branch} == {integration branch}`): hands off to root `Admin` on clean main checkout under shared branch lock (blocking if dirty, no stash/discard) (`req_release_contract.rst`) |
| `SYSP_REQ_RELEASE_RECORD` | no change | `scripts/check_release_record.py` commit boundary is unchanged |
| `SYSP_REQ_RELEASE_RECORD_REVIEW` | no change | Full P-to-R diff review is unchanged |
| `SYSP_REQ_RELEASE_REVALIDATION` | no change | Revalidation trigger rules are unchanged |
| `SYSP_REQ_RELEASE_VERSION` | no change | Version consistency checker and gate authority are unchanged |
| `SYSP_REQ_RESEARCH` | no change | Research duties are unchanged (runs as root Actor) |
| `SYSP_REQ_SETUP` | modified | Admin Setup provisions default `Crew1` worktree crew (detached at integrated `{integration branch}` commit), Resource Mutex declarations, `Crew1` environment per `SYSP_REQ_SETUP_ONTOLOGY` (shared/external reuse or `Crew1/.venv` provisioning), and opinionated defaults (`req_setup.rst`) |
| `SYSP_REQ_SETUP_ACTORS` | modified | Establishes 3 root Actors (`Admin`, `Project Manager`, `Research`) + 6 `Role@Crew1` Actors via `jarvis_createActor` (`worktree: "Crew1"`, `createWorktree: true`), verifies metadata paths separately from worktree execution bindings, declares Resource Mutex (`Crew1`, `{integration branch}`, `{release branch}`, `release-slot`), ignores configured in-checkout Actor directories additively and checks enclosing Git worktrees for external locations (`req_setup.rst`) |
| `SYSP_REQ_SETUP_BRANCHES` | modified | Opinionated defaults (`development` integration branch, `Crew1` default crew) and main checkout staying on `{integration branch}` (`req_setup.rst`) |
| `SYSP_REQ_SETUP_JARVIS` | modified | Raised minimum `enthali.jarvis-core` version from `0.32.0` to `0.40.0` (`req_setup.rst`) |
| `SYSP_REQ_TECHNICAL_WRITER` | no change | Technical Writer duties are unchanged (executes as `Technical Writer@<crew>`) |
| `SYSP_REQ_TESTER` | no change | Tester duties are unchanged (executes as `Tester@<crew>`) |
| `SYSP_US_ACTOR_MODEL` | no change | Actor Model story remains valid |
| `SYSP_US_ADMIN` | no change | Admin story remains valid |
| `SYSP_US_CHANGE_CONTRACT` | no change | Change Contract story remains valid |
| `SYSP_US_CONTRACT_DOCUMENTS` | no change | Contract Documents story remains valid |
| `SYSP_US_PROJECT_MANAGER` | no change | Project Manager story remains valid |
| `SYSP_US_RELEASE_CONTRACT` | no change | Release Contract story remains valid |
| `SYSP_US_SETUP` | modified | Updated `SYSP_AC_SETUP_1` and `SYSP_AC_SETUP_3` in `us_setup.rst` for `Crew1` worktree crew, Resource Mutex, and `.jarvis/actors/` ignore default |
| `SYSP_VC_ACTOR_MODEL_1` | no change | Role-card structure VC unchanged |
| `SYSP_VC_ACTOR_MODEL_2` | no change | Context path resolution VC unchanged |
| `SYSP_VC_ACTOR_MODEL_3` | no change | Kernel boundary VC unchanged |
| `SYSP_VC_ADMIN_1` | no change | Infrastructure evidence VC unchanged |
| `SYSP_VC_ADMIN_2` | no change | Remote workflow evidence VC unchanged |
| `SYSP_VC_ADMIN_3` | no change | Setup acknowledgement VC unchanged |
| `SYSP_VC_ADMIN_4` | no change | Release preflight/publication/gate authority VC unchanged |
| `SYSP_VC_CHANGE_CONTRACT_1` | modified | Updated to verify crew-lock acquisition, worktree feature branch, `**Assigned crew:**`, `## Resources`, and `Architect@<crew>` first receiver (`req_change_contract.rst`) |
| `SYSP_VC_CHANGE_CONTRACT_2` | no change | Shared handling reuse VC unchanged |
| `SYSP_VC_CHANGE_VERSION_CONTROL_1` | no change | Branch authority ending at `development` integration remains valid |
| `SYSP_VC_CONTRACT_DOCUMENTS_1` | no change | Checkable process declaration VC unchanged |
| `SYSP_VC_PROJECT_MANAGER_1` | no change | Intent/inventory/gate/closure VC remains valid |
| `SYSP_VC_PROJECT_MANAGER_2` | no change | Direct provenance VC unchanged |
| `SYSP_VC_RELEASE_CONTRACT_1` | modified | Updated to verify `**Assigned crew:**`, `## Resources`, and `Admin@<crew>` first receiver (`req_release_contract.rst`) |
| `SYSP_VC_RELEASE_CONTRACT_2` | no change | Reachable-User mode VC unchanged |
| `SYSP_VC_RELEASE_CONTRACT_3` | no change | Single ownership statement VC unchanged |
| `SYSP_VC_RELEASE_CONTRACT_4` | no change | Editor presentation VC unchanged |
| `SYSP_VC_RELEASE_CONTRACT_5` | no change | Sole User-owned `Release start` gate VC unchanged |
| `SYSP_VC_SETUP_ACTORS_1` | no change | Pre-existing Actor preservation VC unchanged |
| `SYSP_VC_SETUP_ACTORS_2` | no change | Rendered-seed context resolution VC unchanged |
| `SYSP_VC_SETUP_ACTORS_3` | no change | Scan-vs-discovery VC unchanged |
| `SYSP_VC_SETUP_ACTORS_4` | modified | Updated so manual ACTORS `+` applies only to root Actors and missing `jarvis_createActor` for `Crew1` worktree Actors blocks with `jarvis_core_createActor` guidance (`req_setup.rst`) |
| `SYSP_VC_SETUP_ACTORS_5` | no change | Creation-stage message boundary VC unchanged |
| `SYSP_VC_SETUP_ACTORS_6` | modified | Updated to verify additive `.gitignore` handling for configured in-checkout Actor directories and enclosing-Git-worktree verification for external Actor locations (`req_setup.rst`) |
| `SYSP_VC_SETUP_ACTORS_7` | modified | Updated to verify Jarvis discovery lists all 9 installed Actors: 3 root + 6 `Role@Crew1` (`req_setup.rst`) |
| `SYSP_VC_SETUP_ACTORS_8` | no change | Auto-open disclosure VC unchanged |
| `SYSP_VC_SETUP_ACTORS_9` | modified | Updated per 2026-12-11 User KISS decision: check only canonical `<repo>.worktrees/Crew1/.github/agents/Technical Writer@Crew1.agent.md` (write if absent, add missing `model:`, leave existing `model:` unchanged; no main-checkout fallback; non-canonical/disabled nuances recorded as a known limit; disk-readback limit retained) (`req_setup.rst`) |
| `SYSP_VC_SETUP_ACTORS_10` | no change | Rendered-seed summary equality VC unchanged |
| `SYSP_VC_SETUP_ACTORS_11` | no change | Pre-existing Actor read-only onboarding VC unchanged |
| `SYSP_VC_SETUP_BRANCHES_1` | no change | Three-state branch topology VC remains valid |
| `SYSP_VC_SETUP_BRANCHES_2` | no change | Seeded `change.md`/`release.md` placeholder binding VC unchanged |
| `SYSP_VC_SETUP_JARVIS_1` | no change | Actual-host detection VC unchanged |
| `SYSP_VC_SETUP_JARVIS_2` | no change | Informed consent VC unchanged |
| `SYSP_VC_SETUP_JARVIS_3` | no change | Observed-state activation VC unchanged |
| `SYSP_VC_SETUP_JARVIS_4` | no change | Uninstructed flow VC unchanged |
| `SYSP_VC_SETUP_JARVIS_5` | no change | Explicit installation failure VC unchanged |
| `SYSP_VC_SETUP_JARVIS_6` | no change | Optional Jarvis Flow VC unchanged |
| `SYSP_REQ_ACTOR_WORKTREES` (new, added by hand) | added | Specifies always-worktree crew topology, root vs `Role@<crew>` addressing, Resource Mutex coordination, single-main-VS-Code-window rule, and stale-editor-buffer caution (`req_actor_model.rst`) |
| `SYSP_VC_ACTOR_WORKTREES_1` (new, added by hand) | added | Verifies root + `<repo>.worktrees/<crew>` topology, 8 shared role cards, and PM-held crew lock (`req_actor_model.rst`) |
| `SYSP_VC_ACTOR_WORKTREES_2` (new, added by hand) | added | Verifies single-main-window rule and stale-editor-buffer caution are documented (`req_actor_model.rst`) |
| `SYSP_VC_SETUP_ACTORS_12` (new, added by hand) | added | Verifies `Crew1` creation (`worktree: "Crew1"`, `createWorktree: true`) and Resource Mutex declarations (`Crew1`, `{integration branch}`, `{release branch}`, `release-slot`) (`req_setup.rst`) |
| `SYSP_REQ_SETUP_ONTOLOGY`, `SYSP_REQ_SETUP_CONTINUATION`, `SYSP_VC_CONTRACT_TWO_PART_1` (depth-2, added by hand) | modified | Updated for `Crew1` environment handling (pristine `Crew1/.venv`, preserved shared/external reuse, or preserved checkout-local provisioning from target manifest + Phase 6 actual-command check), remaining root + `Crew1` crew wording, and `**Assigned crew:**`/`## Resources` in execution Contracts |
| `docs/Syspilot Contracts/{setup.md, setup-admin.md, contract-documents.md, change.md, release.md}` (non-Need, added by hand) | modified (Developer) | Realize Jarvis `>= 0.40.0`, opinionated Setup defaults, `Crew1` + Resource Mutex, `Assigned crew` / `Resources`, and crew-worktree branching |
| `docs/Syspilot Actors/{index.md, Admin.md, Project Manager.md}` and `docs/Example Actors/` + `docs/Example Contracts/` + `docs/Example Actor Memory Seeds/` (non-Need, added by hand) | modified (Developer / Technical Writer) | Align role cards, registries, and Example Contracts with always-worktree crew topology and Resource Mutex |
| `scripts/check_release_record.py`, `.github/workflows/release.yml`, `.gitignore` (non-Need, added by hand) | verify (Admin) | Confirm `check_release_record.py` compatibility with `**Assigned crew:**` / `## Resources`, Jarvis `>= 0.40.0` floor, `.gitignore` rules, and CI/packaging |
| `tests/` (non-Need, added by hand) | modified / added (Developer / Tester) | Update Setup, Change, Release, and Actor tests for `>= 0.40.0`, `Crew1` worktree creation, Resource Mutex, `.jarvis/actors/` ignore default, and `Assigned crew` / `Resources` |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Retire Single Flight Crew completely in favor of always-worktree crews (`Crew1` default, 3 root + 6 `Role@Crew1` = 9 Actor instances across 8 role cards) | Eliminates the Single Flight Crew vs. Formation axis; main checkout stays on `{integration branch}` after Setup, `Crew1` runs at `<repo>.worktrees/Crew1` via `jarvis_createActor` (`worktree: "Crew1"`, `createWorktree: true`), and adding `Crew2`+ uses identical mechanics (`SYSP_REQ_ACTOR_WORKTREES`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_12`) |
| Raise Jarvis Core floor to `0.40.0` and simplify Setup with opinionated defaults | Jarvis Core `0.40.0` is the first stable release with worktree Actors and native Resource Mutex (`jarvis_createResource`/`acquireResource`/`releaseResource`); Setup ignores configured in-checkout Actor directories additively (default `.jarvis/actors/`, verifying enclosing Git worktrees for external locations without prompting for versioned-vs-private directories), defaults `{integration branch}` to `development` and `Crew1` as execution crew, and prepares the `Crew1` environment per `SYSP_REQ_SETUP_ONTOLOGY` (`SYSP_REQ_SETUP_JARVIS`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_SETUP_BRANCHES`, `SYSP_REQ_SETUP_ONTOLOGY`) |
| Standardize `**Assigned crew:**` header field and `## Resources` table in execution Contracts (`change.md`, `release.md`) | Gives every Contract explicit crew assignment and lock tracking (`Crew1`, `{integration branch}`, `{release branch}`, `release-slot`), with Project Manager holding the crew lock for the full Contract and crew Actors never acquiring their own crew (`SYSP_REQ_CONTRACT_TWO_PART`, `SYSP_REQ_CHANGE_CONTRACT`, `SYSP_REQ_RELEASE_CONTRACT`) |
| Crew environment preparation and Phase 4/5/6 build sequencing | Pristine targets provision `<repo>.worktrees/Crew1/.venv` from pinned `docs/requirements.txt`; preserved shared/external target environments are reused unchanged; preserved checkout-local environments leave main untouched and provision `<repo>.worktrees/Crew1/.venv` from the target's declared dependency source (blocking if no reproducible source exists). Phase 4 verifies the crew environment's Python/Sphinx-Needs versions directly (no uncommitted target docs required in `Crew1`); Phase 5 `Documentation` gate verifies the strict build in the main checkout; Phase 6 advances `Crew1`'s detached HEAD after merge and runs the actual recorded target build command inside `Crew1` before Phase 7 handoff (`SYSP_REQ_SETUP`, `SYSP_REQ_SETUP_ONTOLOGY`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_12`) |
| Resource Mutex, release worktree sequencing, metadata/worktree evidence, crew TW model, and nested Git worktrees | (1) Inspect `jarvis_listResources` first, deduplicate shared branch name in single-branch mode, reuse compatible existing resources, block on collisions or disabled `jarvis.resources.enabled`, enforce Actor-owned holds; (2) run crew release prep on `release/v{version}` in crew worktree (`Admin@<crew>` publishes in two-branch mode; root `Admin` publishes on clean main checkout in single-branch mode per PM decision, blocking if dirty); (3) scope ACTORS `+` manual fallback to root Actors only, blocking missing `jarvis_createActor` for `Crew1` with `jarvis_core_createActor` guidance; (4) verify `<repo>.worktrees/Crew1` registration via `git worktree list --porcelain` and record `jarvis_listActors` metadata/address separately while stating live session binding is unverified until a session runs; (5) per User-approved KISS decision (2026-12-11), configure `Technical Writer@Crew1`'s model by checking only the canonical path `<repo>.worktrees/Crew1/.github/agents/Technical Writer@Crew1.agent.md` after `Crew1` exists on disk (if absent write `name: "Technical Writer@Crew1"` and `model: Claude Sonnet 5.5`; if present without `model:` add only the missing line; if present with `model:` leave unchanged; never fall back to main checkout; record non-canonical/disabled agent-file discovery nuances as a known limit rather than a blocker; retain disk-readback evidence limit); (6) probe `git -C <dir> rev-parse --show-toplevel` for every recorded Actor directory (including nested repositories inside the main checkout) and check ignore state in the actual enclosing worktree without silently modifying another repository's or worktree's policy (`req_setup.rst`, `req_actor_model.rst`, `req_release_contract.rst`, `us_setup.rst`) |
| Strict documentation build after specification edits | `python docs/docs-build.py clean`: `Schema validation completed with 0 warning(s)`, `build succeeded.` |

## Infrastructure Impact

**Status:** complete

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| Jarvis Core 0.40.0 | Worktree and mutex behavior verified in source | Installed Core 0.40.0 `actorRuntime.js` accepts `worktree` and `createWorktree`; `actorWorktree.js` creates a missing worktree with `git worktree add --detach` at the main workspace's sibling `<repo>.worktrees/<crew>`. The tagged `v0.40.0` source confirms the path and detached creation. `jarvis.resources.enabled` defaults to true but disables all resource tools when false. No target-host live Setup was run. |
| Resource names and ownership | Revised specification addresses collisions and ownership | Core 0.40.0 `resourceStore.js` rejects duplicate names and binds holds to the calling Actor. `SYSP_REQ_SETUP_ACTORS` now inspects and reuses compatible resources, deduplicates branch names and blocks on unrelated or reserved collisions; `SYSP_REQ_ACTOR_WORKTREES` specifies Actor-owned holds. Live target behavior remains unverified. |
| Git worktree and environment | Revised requirements address the reported sequencing | Jarvis creates a new worktree detached at the main checkout's current HEAD without later commits or ignored environments. `SYSP_REQ_SETUP_ACTORS` now requires Phase 4 creation and environment provisioning, followed by detached sync after Phase 6 integration; `SYSP_REQ_RELEASE_CONTRACT` and `SYSP_REQ_RELEASE_PUBLICATION` specify preparation on a separate branch and single-branch publication in a clean main checkout by root Admin. With uv 0.11.28 and no active environment or project, a temporary local `.venv` was selected by `uv run`; project-specific configuration and the target crew interpreter still require verification. Project Manager aligned the Goal to the crew-root `.venv`, and Architect updated its evidence. |
| Release checker | Baseline passes; updated template needs targeted verification | `python -m unittest discover -s tests -p '*release_record.py' -v`: 34 tests passed. `scripts/check_release_record.py` derives required second-level headings from the template at R and compares protected sections, artifact columns, and the preflight list between P and R. It does not protect the `Assigned crew` header or `Resources` contents; a new `## Resources` heading is checked for presence at R only. Developer and Tester must test the intended P-to-R boundary with the revised template. |
| CI and packaging | No workflow edit identified | `.github/workflows/release.yml` checks out a revision and runs strict build and full tests; it does not depend on Actor names or live Jarvis. Setup sources and skills are tracked, while `.jarvis/` and virtual environments are ignored here. Hosted archive, multi-worktree installation and hosted execution are unverified. |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| README, portal, Product Model, Methodology, and Customization | `SYSP_DOC_README`, `SYSP_DOC_PORTAL`, `SYSP_DOC_PRODUCT_MODEL`, `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_CUSTOMIZATION` | `SYSP_REQ_ACTOR_WORKTREES` | Updated and reviewed |
| Getting Started, Operations, and Upgrade | `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_UPGRADE` | `SYSP_REQ_ACTOR_WORKTREES`, `SYSP_REQ_SETUP_JARVIS`, `SYSP_REQ_SETUP_ONTOLOGY`, `SYSP_REQ_SETUP_ACTORS` | Updated and reviewed |
| Model Considerations | `SYSP_DOC_MODEL_RECOMMENDATION` | `SYSP_REQ_SETUP_ACTORS` | Setup section updated and reviewed; model recommendations unchanged |
| Change Contract and Branching | `SYSP_DOC_CHANGE_CONTRACT`, `SYSP_DOC_BRANCHING` | `SYSP_REQ_ACTOR_WORKTREES` | Updated and reviewed |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| Model Considerations, Upgrade, Getting Started, and Operations | Architect | Do the guides reflect the canonical-path-only rule, preservation of existing model lines, and the limits of disk readback and agent discovery? | Reviewed `d786d1c` against `0795f7d` with no findings. |
| Guides and Examples | Architect | Do Setup, crew and Release flows, and optional Process Change guidance match the approved scope? | Reviewed `fc11e97`: confirmed crew routing and ownership; found that unlocking after the push left the evidence commit outside the lock. Developer corrected the canonical order in `357caea` and branch rows in `2e575ed`; the Example and Branching guide now match. |
| Getting Started and Operations | Architect | Do the three environment cases and post-integration build match the agreed Setup behavior? | Reviewed `cde7d4c` with no guide findings. Architect confirmed the canonical Phase 6 wording mismatch; Developer corrected it in `a933c1c`. |
| Getting Started, Operations, Upgrade, and Product Model | Architect | Do the configured Actors-folder rules, creation fallback, branch lifecycle, and upgrade environment match the revised requirements? | Reviewed `dd583a3` with no findings; the post-Setup Examples remain unchanged. Developer aligned the canonical outside-repository inventory evidence in `0194baa`. |
| Getting Started, Operations, and Upgrade | Architect | Do the guides distinguish an external directory inside another Git worktree from one outside Git, and metadata location from execution checkout? | Reviewed `adcf5f2` against `316f47f` with no findings. |
| Getting Started, Operations, Upgrade, and Model Considerations | Architect | Do the enclosing-worktree checks, crew agent-file setup, and evidence limits match the revised requirements? | Reviewed `0478813` against `0fb031c` with no findings. |
| Model Considerations and Upgrade | Architect | Do the guides match the exact crew Actor identity, conflict handling, and disk-readback limit? | Reviewed `5b18513` against `0658a4f` with no findings. |
| Model Considerations, Upgrade, Getting Started, and Operations | Architect | Do the guides distinguish all four agent-file candidate cases and preserve the no-fallback and readback limits? | Reviewed `a535e7f` against `a422278` with no findings. The canonical inventory now uses the selected candidate's path in `342b595`. |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| Model Considerations, Upgrade, Getting Started, and Operations | Replace candidate-selection guidance with the canonical-path-only check, preserve existing model lines, and describe the limits of agent discovery and disk readback. | Strict documentation build passed with zero warnings; 133 focused tests passed, including the updated Upgrade assertions. |
| README, portal, Product Model, Methodology, and Customization | Distinguish eight roles and nine initial instances; explain worktree crews and scaling. | Strict documentation build passed with zero warnings. |
| Getting Started, Operations, Upgrade, Change Contract, and Branching | Describe the Jarvis Core 0.40.0 floor, the main window and stale-buffer rules, Setup defaults, and Change and Release routing. | Strict documentation build passed; no live Setup or publication run claimed. |
| Documentation ownership map | Link worktree coverage and the Setup Jarvis requirement to the relevant guides and Examples. | Strict schema validation passed. |
| Getting Started and Operations | Explain when Setup creates `Crew1/.venv`, when it reuses a shared environment, and when it runs the recorded target build in `Crew1`. | Strict documentation build passed with zero warnings for `cde7d4c`; Developer reports 13 passing focused tests and a zero-warning build after the canonical correction. |
| Getting Started, Operations, Upgrade, Product Model, and documentation ownership map | Align Actor storage and creation, Setup branch lifecycle, and upgrade environment guidance; link Upgrade to `SYSP_REQ_SETUP_ACTORS`. | Strict build passed with zero warnings; all 15 `tests.test_acceptance_worktree_crew` tests passed for the guide update. |
| Getting Started, Operations, and Upgrade | Distinguish Actor metadata from execution checkout and verify external Actor directories in the enclosing Git worktree, if any. | Strict build passed with zero warnings; Tester updated the outside-repository assertion in `0f6b5a3`. |
| Getting Started, Operations, Upgrade, and Model Considerations | Explain that Setup probes every enclosing worktree, writes the Technical Writer agent file in `Crew1`, and records worktree registration and file readback without claiming live-session verification. | Strict build passed with zero warnings; Tester updated the Upgrade assertion for probe scope in `ada8623`. |
| Getting Started registration gate | Require registration evidence for every expected Actor instance and `Crew1` without conflating instance count with the eight-role roster. | `python -m unittest discover -s tests`: 573 run, 571 passed, 2 skipped. Strict documentation build passed with zero warnings. |
| Model Considerations and Upgrade | Document the exact `Technical Writer@Crew1.agent.md` file and `name: "Technical Writer@Crew1"`, candidate inspection, no overwrite or main-checkout fallback, and the disk-readback limit. | Strict documentation build passed with zero warnings; 133 focused tests passed, including the updated Upgrade assertion. |
| Model Considerations, Upgrade, Getting Started, and Operations | Explain when Setup creates the canonical file, when it reuses a single match in place, and when it blocks without overwriting. | Strict documentation build passed with zero warnings. On the guide update, 132 of 133 focused checks passed; the Upgrade assertion still expected unconditional canonical-path wording and is with Tester. |

## Example Sync

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| Example Actors | Synchronize Admin, Project Manager, and registry; record project-specific branch wording. Reuse the same eight memory seeds because the additional instance shares the Admin role. | Strict build passed. Tester will update the Admin equality assertion: substitution currently produces `the the release branch lock`. |
| Example Contracts | Mirror crew and resource handling, use generic branch names, keep the publishing lock through the evidence commit, and describe conditional crew routing for Process Change. | Final Release and template regression run: 62 tests, 61 passed, one skipped. Tester will update the two exact-set Example `doc` Need assertions that omit `SYSP_REQ_ACTOR_WORKTREES`. |
| Unchanged surfaces | Keep the memory seeds and Model Considerations recommendation table unchanged: starter texts and model recommendations are role-based. | Reviewed with the eight-role roster. |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Crew sync | Phase 6 step 6 syncs `Crew1` with `git checkout --detach <sha>`; never stash or reset, so pre-existing worktree changes are preserved; `{integration branch}` is never checked out in `Crew1` | Reset or stash then checkout | Jarvis 0.40.0 creates the worktree detached at the then-current HEAD, later commits are not carried; Admin required preservation of worktree changes |
| Crew environment | Phase 4 prepares the `Crew1` environment by target kind: pristine targets get `Crew1/.venv` from the pinned requirements with target-specific uv and interpreter resolution; a preserved shared or external environment is reused unchanged; a preserved checkout-local environment is left untouched and `Crew1/.venv` is provisioned from the target's own dependency source | Reuse the main-checkout `.venv` for every target | Ignored environments are not carried into a worktree, but a shared or external environment needs no copy |
| Resources | Contracts declare `Crew1`, branch locks and `release-slot`; the Project Manager holds the crew lock for the whole Contract; Setup blocks on `jarvis.resources.enabled` and never edits User settings | Silent edit of settings | Holds are owned by the calling Actor |
| Release publication | Two-branch (`Admin@<crew>` under `main` lock) or single-branch (root `Admin` on clean main checkout); authorization commit on `release/v{version}` | Publish from main window only | Checker protected strings unchanged; `Resources` heading is checked for presence at R only |
| Test ceilings | Word ceilings raised for the new Assigned crew and Resources content | Trim content | Content is spec-required |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Syspilot Contracts/{setup,setup-admin,change,release,contract-documents}.md`, `docs/Syspilot Actors/{Admin,Project Manager,index}.md` | Jarvis floor 0.40.0; Setup hands project, root Actors and `Crew1` to Admin; worktree crew, resources, sync, crew-aware initialization and release publication; `Assigned crew` and `Resources` in templates | `python docs/docs-build.py clean`: 0 warnings, build succeeded |
| `tests/test_release_record.py` | Template carries `Assigned crew` and `Resources`; Resources is runtime state; missing Resources heading fails at R; heading count 13 | `python -m unittest tests.test_release_record` all pass except `test_the_canonical_template_headings_are_all_found`, which reads committed HEAD and passes once this commit lands |
| other `tests/test_*` (modular setup, retire release actor, two-part contracts, setup contract feedback, adoption feedback) | Assertions follow the new wording and ceilings | `python -m unittest discover -s tests`: 552 run; remaining failures all depend on the Technical Writer's Example sync (identical Admin cards, example role cards, example change and release `Resources` headings) plus the HEAD-template count above |
| `docs/Syspilot Contracts/setup-admin.md` (e832117 alignment) | Phase 4 provisions `Crew1/.venv` from the pinned `docs/requirements.txt` and verifies Python path and Sphinx-Needs version directly; Phase 5 `Documentation` gate stays in the main checkout; Phase 6 step 6 runs the strict zero-warning build inside `Crew1` after the detached-HEAD sync and blocks Phase 7 on failure | `python docs/docs-build.py clean`: 0 warnings; `python -m unittest discover -s tests`: 563 run, OK (1 skipped) |
| `docs/Syspilot Contracts/setup-admin.md` (249da6c alignment) | Phase 4 prepares the crew environment by target kind (pristine from pinned `docs/requirements.txt`; shared preserved environment reused; checkout-local preserved environment left untouched and `Crew1/.venv` provisioned from the target's own dependency source plus approved additions, blocker when none); Phase 6 runs the actual recorded build command in `Crew1` | `python docs/docs-build.py clean`: 0 warnings; `python -m unittest discover -s tests`: 565 run, OK (1 skipped) |
| `docs/Syspilot Contracts/setup-admin.md` (53d1b6d alignment) | Sphinx-Needs environment inventory row follows the target kind (pristine, reused shared, preserved checkout-local); Phase 6 already runs the recorded build command in `Crew1` | `python docs/docs-build.py clean`: 0 warnings; `python -m unittest discover -s tests`: 567 run, OK (1 skipped) |
| `docs/Syspilot Contracts/setup-admin.md` (c693b6c alignment) | Ignore rule covers the configured in-repository Actors folder, records outside-repository folders without an entry and blocks an unignorable path; manual ACTORS `+` path covers root Actors only, missing `jarvis_createActor` for crew Actors blocks with `jarvis_core_createActor` guidance, placement verified; branch-lifecycle sentence names the Setup branch before and `{integration branch}` after Phase 6 | `python docs/docs-build.py clean`: 0 warnings; `python -m unittest discover -s tests`: 568 run with 1 failure in the superseded ignore-rule assertion, which I then updated; `python -m unittest tests.test_acceptance_worktree_crew`: 15 OK |
| `docs/Syspilot Contracts/setup-admin.md` (316f47f alignment) | Ignore rule and inventory row cover in-checkout Actor directories; for outside-checkout directories Setup probes the enclosing Git worktree (`git -C <dir> rev-parse --show-toplevel`), writes no entry outside Git, checks `git check-ignore` inside another worktree and blocks if unignored without altering its policy; manual-path verification separates metadata location from execution binding | `python docs/docs-build.py clean` 0 warnings; `tests/test_acceptance_worktree_crew.py` updated; full suite 570 run, OK, 1 skipped | Verified |
| `docs/Syspilot Contracts/setup-admin.md` (0fb031c alignment) | Phase 3 step 4 and the ignore inventory probe the enclosing Git worktree of every Actor directory, nested repositories included; Phase 3 creates the other five crew Actors first, then writes and reads back the Technical Writer agent file inside `Crew1`, blocking rather than writing only to the main checkout; discovery adds `git worktree list --porcelain` and states that registration is not live session binding; Phase 4 text and the `Crew environment` decision row follow the three environment cases | `python docs/docs-build.py clean` 0 warnings; `tests/test_acceptance_worktree_crew.py` phrases updated; full suite run before handoff | Verified |
| `docs/Syspilot Contracts/setup-admin.md` (0658a4f alignment) | Crew agent file is `<repo>.worktrees/Crew1/.github/agents/Technical Writer@Crew1.agent.md` with `name: "Technical Writer@Crew1"`; Setup inspects the agents folder for duplicate or conflicting candidates first and blocks without overwriting or falling back to the main checkout | `python docs/docs-build.py clean` 0 warnings; pinned phrases in three test files updated; full suite 573 OK, 1 skipped | Verified |
| `docs/Syspilot Contracts/setup-admin.md` (a422278 alignment) | Technical Writer@Crew1 agent file follows the four candidate cases: create the canonical file when no candidate matches and the path is free; block when the canonical path holds another identity; update a single matching candidate in place under any filename or block on a differing `model:`; block on duplicates; never fall back to the main checkout | `python docs/docs-build.py clean` 0 warnings; pinned phrases updated in two test files; full suite 573 OK, 1 skipped | Verified |
| Crew agent file simplified to the canonical path | `docs/Syspilot Contracts/setup-admin.md` (Phase 3 step 2, Model Considerations inventory row) checks only `<repo>.worktrees/Crew1/.github/agents/Technical Writer@Crew1.agent.md` (create, add a missing `model:` line, or leave unchanged), records Jarvis discovery heuristics as an accepted limit and reads the file back after creation; pins updated in `tests/test_acceptance_worktree_crew.py` and `tests/test_setup_contract_feedback.py`; full suite 573 OK, 1 skipped |
| Limits | No live-target Setup, no hosted run, no post-change `git archive`; guides `getting-started.md` and `operations.md` still state Jarvis 0.32.0 (Technical Writer) | Unverified |

## Acceptance Testing

**Status:** complete

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| The requirement names root Actors, `Role@<crew>` Actors, `Crew1` default, Resource Mutex with Actor-owned holds, single main window and stale buffers; both verification criteria verify it | `SYSP_REQ_ACTOR_WORKTREES`, `SYSP_VC_ACTOR_WORKTREES_1..2` | pass | `SpecificationTests` in `tests/test_acceptance_worktree_crew.py` |
| Change and Release templates carry one `Assigned crew` field and one `Resources` table in canonical and Example; Release rows hold slot, crew and both branches; Change closure takes the integration lock, releases it, then the crew lock; Contract Documents call both runtime state | `SYSP_REQ_CONTRACT_TWO_PART`, `SYSP_REQ_CHANGE_CONTRACT`, `SYSP_REQ_RELEASE_CONTRACT` | pass | `TemplateTests` |
| Setup floor is Jarvis Core 0.40.0; Setup always forms `Crew1` with no Single Flight mode; resources are inspected, declared, reused, and a disabled mutex blocks; crew `.venv` is provisioned and the worktree synced without stash or reset; `.jarvis/actors/` is always ignored without a question | `SYSP_REQ_SETUP_JARVIS`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_12` | pass | `SetupTests` |
| Admin cards: the Example differs from the Syspilot card only in the release-branch wording of the publication merge and its lock; both exact-set Example `doc` Need assertions now include `SYSP_REQ_ACTOR_WORKTREES` | `SYSP_REQ_ADMIN`, `SYSP_REQ_EXAMPLES` | pass | Fixtures updated in `test_acceptance_modular_setup.py` and `test_acceptance_setup_examples.py` (the three assertion failures reported by the Technical Writer) |
| Automated pristine-project scenario of Setup Phases 4 to 6 in a temporary Git project: a worktree created detached before the documentation is committed has no `docs/`; `uv venv` and `uv pip install -r docs/requirements.txt` in the crew worktree give an interpreter inside the crew with Sphinx-Needs 4.1 or newer; after the commit `git checkout --detach <sha>` brings the documentation in and the crew `.venv` builds it with `sphinx -W` (every warning fails) | `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_12`, `SYSP_REQ_SETUP_ONTOLOGY` | pass with limits | `tests/test_acceptance_worktree_crew_scenario.py` (1 test, about 17 s, needs git, uv and network, skipped when git or uv is missing); copies this repository's `docs/`, `scripts/` and `assets/` as the target. Not a live Setup run: no Jarvis, no `jarvis_createActor`. Wording of the same rules is pinned by `test_the_crew_documentation_build_runs_after_the_sync_and_phase_five_checks_the_main_checkout_only` |
| Automated existing-project scenario in a temporary Git project with a checkout-local .venv and its own requirements.txt: the main build passes; a detached crew worktree has no .venv; the pinned Syspilot requirements alone fail the recorded sphinx -W build; the target's own dependency source plus the Syspilot requirements give a crew interpreter inside the crew that builds with zero warnings; the preserved main .venv is byte-identical and gains no Syspilot requirement | `SYSP_REQ_SETUP_ONTOLOGY`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_VC_SETUP_ACTORS_12` | pass with limits | `tests/test_acceptance_worktree_crew_scenario.py` (2 tests, about 26 s); wording pinned by `test_the_crew_environment_depends_on_the_target_kind` and the updated build test. Shared or external reuse and the no-reproducible-source block are pinned by wording only, also in both Setup guides (`test_the_guides_describe_the_three_environment_cases_and_the_recorded_build`); also the ignore scope, root-only manual creation and the branch lifecycle in setup-admin.md, upgrade.md, product-model.md and the requirement (`test_manual_actor_creation_covers_root_actors_only_and_the_branch_lifecycle_is_stated`, `test_the_guides_and_spec_state_the_ignore_scope_and_root_only_manual_creation`); the enclosing-worktree probe (`git -C <dir> rev-parse --show-toplevel` and `git check-ignore`) is run for real by `test_the_enclosing_worktree_probe_separates_outside_git_from_another_worktree`; no live Setup |

Commands: `python -m unittest tests.test_acceptance_worktree_crew` (17 OK); `python -m unittest tests.test_acceptance_worktree_crew_scenario` (4 OK); `python -m unittest tests.test_acceptance_modular_setup tests.test_acceptance_setup_examples` (112 OK); `python docs/docs-build.py clean` (0 warnings); `python -m unittest discover -s tests` (573 run, OK, 1 skipped). Mutation check: 83 mutants of the contracts, cards, Example Need, guides and requirement text; 79 killed, 3 not applicable because the line is wrapped in the source (the same rules were killed through a neighbouring phrase).

Untested: no live Setup, no Jarvis `jarvis_createActor` worktree creation or Resource Mutex run, no hosted run; the release checker's P-to-R boundary for `Assigned crew` and `Resources` is covered by the Developer's `test_release_record` only. Observation (low): `setup.md` keeps the historical sentence naming Jarvis Core 0.32.0 as an earlier mistaken test record; it is not a floor.

For User validation: read `docs/Syspilot Contracts/setup-admin.md` (Crew topology bullets) and the `Resources` tables of `change.md` and `release.md`.

## Quality Review

**Status:** proceed

**Current judgment:** Proceed to User validation. The canonical-path-only rule follows the User-approved KISS decision communicated by Project Manager; non-canonical and disabled agent-file discovery are accepted limits rather than blockers. Disk readback does not establish a live session's model or working directory.

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Process and specification review | Setup requirements, inventory and Phases 4-6, related guides and acceptance scenarios | Compared the approved Goal, revised requirements, process, guides and recorded tests at `72fd2f6`. Tester reports 573 tests, one skipped, a zero-warning strict build, and seven killed mutants for the latest acceptance pass. Project Manager communicated the User-approved canonical-path-only decision on 2026-12-11. | No open issue. The specification, process and guides agree on creating the canonical file, adding only a missing model line, preserving an existing line, and the discovery and readback limits. | No live Setup, Jarvis session or model-selection run. Canonical-path checks do not reproduce Core discovery; non-canonical, filename-fallback and disabled-file cases are accepted limits. Shared-environment reuse, missing dependency-source blocking and agent-file guidance have wording-only checks; Markdown process content was also reviewed directly. |
| MECE and Trace semantic review | All 111 recorded impacted Need IDs; same-document peers and both directions, depth 2 | Both analyzers ran for each ID against the built Needs at `72fd2f6` without command errors. MECE reported 229 distinct peers and Trace 366 distinct neighborhood IDs; their union with the inputs comprises 368 resolved Needs. Their content, including revised Needs, was read. The exact per-input sets are reproducible with `python .github/skills/syspilot.mece/scripts/analyze_mece.py NEED_ID --scope same-document` and `python .github/skills/syspilot.trace/scripts/analyze_trace.py NEED_ID --direction both --depth 2` for every recorded impacted ID. | Zero structural findings and no open semantic finding. The Actor-context Contract-registry inconsistency previously reported to Project Manager predates this Change. | Structured coverage data is unavailable; 17 inputs have no comparable peers. Structural results alone do not establish completeness. |

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | — | — |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

**Decision and evidence:** Accepted by the User on 2026-12-12 (`approved`) after reviewing Quality's `proceed` judgment at `eb98311` (573 tests OK, 1 skipped, strict build 0 warnings), including the User-approved KISS canonical-path limit, no-live-Setup limit, and Quality/Tester's post-handoff clarification of the cumulative mutation tally (83 attempts: 79 killed, 3 not applicable, 1 pass-7 outcome unrecorded and not reconstructed). Live dogfooding follows immediately by switching the Syspilot repository itself to `Crew1`.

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

**Final outcome:** Accepted by the User on 2026-12-12 and squash-integrated into `development` at `020e2f5` (`feat: worktree-crew-default-and-simple-setup`). Syspilot Setup and Contracts now use the always-worktree crew model (`Crew1` default, root `Project Manager`/`Research`/`Admin` on `{integration branch}`, Jarvis Core `>= 0.40.0`, Resource Mutex declarations, `Assigned crew` / `Resources` tables, opinionated in-repo Actors ignore default, and canonical-path-only `Technical Writer@Crew1` agent check). Checkout statistics record generated in `.syspilot/stats/worktree-crew-default-and-simple-setup-stat.md`; `development` pushed to `origin` immediately after this closure commit.
