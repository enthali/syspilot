# Change Contract: retro-skill

**Status:** closed<br>
**Process:** docs/Syspilot Contracts/change.md. Read it first; its rules apply to this Contract.<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-12<br>
**Assigned crew:** Crew2<br>
- **Operation Mode**: autonomous

- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.

## Handover log

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-12 | 20:38 | Project Manager | Architect@Crew2 | User approved Contract release (`autonomous`); handing over for the specification of the Retro skill in both profile specifications (reference prompt in Scope), impact query, and `tool-dev` skill-scoping update. |
| 2026-12-12 | 20:51 | Architect@Crew2 | Technical Writer@Crew2 | Specified `SYSP_REQ_PROFILE_TOOL_DEV_RETRO` / `SYSP_VC_PROFILE_TOOL_DEV_RETRO_1` and `SYSP_REQ_PROFILE_GENERIC_RETRO` / `SYSP_VC_PROFILE_GENERIC_RETRO_1`, updated `tool-dev` 5->6 skill scoping and `generic` package criteria, dispositioned all 33 Impact IDs plus realizing paths, and named `doc` Needs for `User-facing documentation` + `Example sync` (canonical-source-first before `Developer@Crew2`). |
| 2026-12-12 | 20:56 | Technical Writer@Crew2 | Developer@Crew2 | Created byte-identical `profiles/{tool-dev,generic}/skills/syspilot.retro/SKILL.md` and updated `seeds/Project Manager.md`, `profile.md`, `documentation/index.rst`, `customization.md`, and `upgrade.md`; Architect factual review (`CONSULTRESPOND` + precision alignment applied) and clean Sphinx build (0 warnings) pass. |
| 2026-12-12 | 20:57 | Developer@Crew2 | Tester@Crew2 | Wired `syspilot.retro` into both Setup procedures and updated shared profile inventory, seed-link, Markdown-only, and cross-profile parity checks; 22/22 flight-profile tests and strict docs (0 warnings) pass. |
| 2026-12-12 | 20:58 | Tester@Crew2 | Quality@Crew2 | Cold-read single-crew and two-crew Retro walkthroughs from `SKILL.md` pass, including peer ownership and memory-persistence branches; 22/22 focused and 64/64 full-suite tests pass. |
| 2026-12-12 | 21:00 | Quality@Crew2 | Architect@Crew2 | Found gaps in peer reconciliation under uneven completion and in committing new memory files; returning for resolution before User validation. |
| 2026-12-12 | 21:06 | Architect@Crew2 | Technical Writer@Crew2 | Settled both Open Quality Issues in `SYSP_REQ_PROFILE_{TOOL_DEV,GENERIC}_RETRO` and `SYSP_VC_PROFILE_{TOOL_DEV,GENERIC}_RETRO_1`: post-step-`(1)` `K - 1` counterpart `jarvis_sendMessage` exchange + non-polling completion gate before step `(3)` across `K >= 2` participating crews (no second PM broadcast), and `git add -- "<own Actor directory>"` + `git commit --only -m "..." -- "<own Actor directory>"` shared-Git persistence (empirically verified on new/modified/deleted own files with dirty/pre-staged sibling files); `docs-build.py clean` (0 warnings), MECE, and Trace passed. |
| 2026-12-12 | 21:10 | Technical Writer@Crew2 | Tester@Crew2 | Aligned both byte-identical `profiles/{tool-dev,generic}/skills/syspilot.retro/SKILL.md` copies with the `K - 1` counterpart handshake, non-polling completion gate, and `git add --` + `git commit --only --` shared-Git persistence rules; `Architect@Crew2` factual review (`CONSULTRESPOND` + precision polishes), 22/22 `test_flight_profiles`, and clean Sphinx build (0 warnings) pass. |
| 2026-12-12 | 21:12 | Tester@Crew2 | Quality@Crew2 | Renewed acceptance on the revised skill: a three-crew unequal-completion walkthrough satisfies the `K - 1` handshake; an isolated Git fixture committed owned modified/new/deleted/untracked memory while preserving sibling staged/untracked state; 22 focused, 64 full-suite, and strict docs pass. |
| 2026-12-12 | 21:13 | Quality@Crew2 | User | Quality recorded `proceed` with no open issues and communicated the evidence directly to Project Manager; User validation is pending. |
| 2026-12-12 | 21:31 | User | Project Manager | User approved the outcome; Project Manager records acceptance and runs the closure. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew2 | Project Manager | released |
| development | Project Manager | released |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User agreed on 2026-12-12, in the Project Manager chat, to anchor the Retro prompt of the Jarvis project as a Project Manager skill in both Flight Profiles, and to frame the prompt as a reference that has already worked well in practice; Operation Mode `autonomous` and per-profile placement are proposed by the Project Manager for the Contract release.

### Goal

Anchor the Retro as an Actor-Skill `syspilot.retro` of the Project Manager in both shipped Flight Profiles, so a Retro runs as one message round that leaves every crew with reconciled lessons.

### Value

The two-crew Retro of 2026-12-12 showed that a Retro prompt asking only for own-memory lessons synchronises nothing across crews. The prompt proven in the Jarvis project (own lessons, peer sync with the same role on the other crew, a short reply to the Project Manager) works in one pass. Anchoring it in the profiles lets every Syspilot project run it without re-deriving the prompt.

### Scope

- A Markdown-only Actor-Skill `syspilot.retro` in `profiles/tool-dev/skills/` and `profiles/generic/skills/`, maintained as one copy per profile like `syspilot.contract-statistics` (clone-and-own, no shared layer). It states: when the Project Manager runs a Retro (on User request or after a batch of Changes), the Retro prompt as the reference template (one `jarvis_sendMessage` to all crew Actors at once; lessons into the Actor's own memory; peer sync with the same role on the other crew with only the owner correcting its own memory; reply of at most four sentences), the single-crew variant (no peer sync), the commit discipline for concurrent memory writes, and the consolidation step (the Project Manager merges the replies and presents cross-role rule proposals to the User; they become binding only through a Process Change).
- The Project Manager seed of both profiles links the skill with `{skills relpath}`, and both Setup procedures install and describe it.
- Specification, profile documentation, and the shared structural checks for profile inventories cover the new skill.
- Out of scope: the Retro findings A-E recorded in the Project Manager backlog, Release or Change Contract process rules, Python code.

#### Reference prompt (proven in practice)

This prompt is the reference for the skill: it has worked well in practice, first in the Jarvis project and then on 2026-12-12 over all 12 crew Actors of Syspilot (`Crew1`, `Crew2`), sent as one `jarvis_sendMessage` with all recipients. The skill is derived from it and keeps its three steps; the Architect specifies the behavior and the Technical Writer words the skill. Reference text:

> RETRO (Project Manager) after <Changes>. Please: (1) Record the lessons of these Changes in your `context.md` or `memory/` and commit them (durable items only, one line each; replace outdated entries). (2) Peer sync with your counterpart of the same role on the other crew (for example `Quality@Crew1` <-> `Quality@Crew2`); report outdated or contradictory entries to them directly; the owner corrects only their own memory. (3) Reply to me briefly (at most 4 sentences): lessons, open contradictions if any, and proposals for cross-role rules (name them only; implementing them would be a Process Change). No handoff and no Contract change needed.

Additions the skill makes around the prompt, drawn from the 2026-12-12 run: address all Actors with a single `jarvis_sendMessage`; tell the Actors the commit discipline for the shared memory repository (`git pull --no-rebase`, `git commit --only -- "<own Actor directory>"`, push immediately); with one crew only, omit step (2); the Project Manager consolidates the replies (merging duplicates) and presents cross-role proposals to the User.

### Observable Outcome

- Both profile packages contain `syspilot.retro` with identical Retro rules, and both Project Manager seeds link it.
- A fresh Setup of either profile installs the skill under `<jarvis-actors-folder>/skills/` and the Project Manager seed link resolves.
- The documented prompt, read cold, tells a Project Manager how to run a one-round Retro for a single crew and for two crews, and where each outcome is recorded.
- The single full-suite gate and the strict documentation build pass.

## Artifacts, Ownership And Process Gates

**Status:** pending

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User approved Contract release on 2026-12-12 (`autonomous`) | approved |
| Version control | yes | Project Manager | Branch `retro-skill` created from `development` at `22efc5d` in `Crew2`; squash-integrated into `development` at `daa8771` and `development` pushed to `origin` after the closure commit | merged |
| Infrastructure impact | not applicable: the skill is Markdown only; no workflow, CI, or packaging artifact changes | Admin | — | not applicable |
| Product specification and architecture decisions | yes | Architect | Added and refined `SYSP_REQ_PROFILE_TOOL_DEV_RETRO`, `SYSP_VC_PROFILE_TOOL_DEV_RETRO_1`, `SYSP_REQ_PROFILE_GENERIC_RETRO`, and `SYSP_VC_PROFILE_GENERIC_RETRO_1` (three reference Retro prompt steps, single-call `jarvis_sendMessage` dispatch across participating `<Crews>`, post-step-`(1)` `K - 1` counterpart message exchange + non-polling completion gate before step `(3)` for `K >= 2` crews, single-crew step-`(2)` omission, `git add -- "<own Actor directory>"` + `git commit --only -- "<own Actor directory>"` shared-Git persistence vs. local Actor folders, outcome locations, and PM consolidation + Process Change boundary), updated `SYSP_US_PROFILE_TOOL_DEV`, `SYSP_AC_PROFILE_TOOL_DEV_1`, `SYSP_AC_PROFILE_TOOL_DEV_3` (5 -> 6 skills), `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE`, `SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_1..2`, `SYSP_AC_PROFILE_GENERIC_1`, `SYSP_REQ_PROFILE_GENERIC_PACKAGE`, and `SYSP_VC_PROFILE_GENERIC_PACKAGE_1`; dispositioned all 33 Impact IDs plus realizing paths; `docs-build.py clean` (0 warnings), MECE, and Trace passed | complete |
| User-facing documentation | yes | Technical Writer | Updated `profiles/{tool-dev,generic}/profile.md`, `docs/syspilot/documentation/index.rst` (`SYSP_DOC_PROFILE_{TOOL_DEV,GENERIC}`), `docs/customization.md`, and `docs/upgrade.md` to describe `syspilot.retro`; `Architect@Crew2` factual review recorded (`CONSULTRESPOND`); `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings | complete |
| Example sync | yes | Technical Writer | Created byte-identical Markdown-only `profiles/{tool-dev,generic}/skills/syspilot.retro/SKILL.md` and linked `[syspilot.retro]` in both `Project Manager.md` seeds; `Architect@Crew2` factual review recorded (`CONSULTRESPOND` + precision alignment); `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings | complete |
| Implementation and unit verification | yes | Developer | Both Setup procedures install and describe `syspilot.retro`; `tests/test_flight_profiles.py` verifies both profile inventories, PM seed links, Markdown-only structure, and byte-identical cross-profile rules; 22/22 targeted tests and strict docs pass | complete |
| Acceptance test design and results | yes | Tester | Cold-read single-crew and two-crew adversarial walkthroughs plus 22 focused and 64 full-suite tests recorded | complete |
| Quality review | yes | Quality | Confirmed peer reconciliation and owned-file persistence; reviewed passing verification and found no open quality issues | complete |
| User validation and approval | yes | User | User approved the verified outcome on 2026-12-12 | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, statistics run, and squash integration at `daa8771` recorded; pushing `development` to `origin` and detaching/releasing `Crew2` and `development` follow this closure commit | complete |

## Architecture And Specification

**Status:** complete

### Affected Artifacts

Impact query: `SYSP_US_PROFILE_TOOL_DEV`, `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE`, `SYSP_US_PROFILE_GENERIC`, `SYSP_REQ_PROFILE_GENERIC_PACKAGE`, `SYSP_REQ_PROFILE_GENERIC_SETUP`, and `SYSP_REQ_FLIGHT_PROFILE_PACKAGE`; direction `both`; depth `1` (`--simple --no-build` after `uv run python docs/docs-build.py clean`).

| Artifact | Change | Rationale |
|---|---|---|
| `ROOT_SYSPILOT` | no change | Root graph anchor; `:tracked_by:` links from `SYSP_US_PROFILE_TOOL_DEV` and `SYSP_US_PROFILE_GENERIC` are unchanged. |
| `SYSP_US_PROFILE_TOOL_DEV` | modified | Includes Actor-scoped Retrospective skills alongside analysis and statistics skills (`docs/syspilot/profiles/tool-dev/index.rst`). |
| `SYSP_AC_PROFILE_TOOL_DEV_1` | modified | Updates `profiles/tool-dev/skills/` count from `5` to `6` and attaches `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE` and `SYSP_REQ_PROFILE_TOOL_DEV_RETRO`. |
| `SYSP_AC_PROFILE_TOOL_DEV_2` | no change | 7-type Sphinx-Needs ontology acceptance criterion is unaffected. |
| `SYSP_AC_PROFILE_TOOL_DEV_3` | modified | Updates `tool-dev` skill-to-role scoping from five to six skills; root `Project Manager` links both `syspilot.contract-statistics` and `syspilot.retro` (`SYSP_REQ_PROFILE_TOOL_DEV_RETRO`). |
| `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE` | modified | Canonical `tool-dev` package authority: adds `syspilot.retro` to `profile.md`, `Project Manager` seed links, and `skills/` (as a Markdown-only skill per `SYSP_REQ_PROFILE_TOOL_DEV_RETRO` alongside the 5 Python-script skills). |
| `SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_1` | modified | Verifies 6 skills and single-line seed placeholder/skill-link bindings per `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE`. |
| `SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_2` | modified | Verifies Actor-scoped installation of the 6 skills per `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE` and `context.md`-relative seed links. |
| `SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY` | no change | 7-type `tool-dev` ontology requirement is unaffected. |
| `SYSP_REQ_PROFILE_TOOL_DEV_RETRO` | added | Specifies Markdown-only `profiles/tool-dev/skills/syspilot.retro/SKILL.md` (trigger conditions, single `jarvis_sendMessage` dispatch to all participating crew Actors across `<Crews>`, three-step reference prompt for `K >= 2` crews with unconditional post-step-`(1)` `K - 1` counterpart message exchange and non-polling completion gate before step `(3)`, single-crew step-`(2)` omission, `git add -- "<own Actor directory>"` + `git commit --only -- "<own Actor directory>"` shared-repository persistence vs. unversioned local Actor folders, outcome recording locations, and `Project Manager` consolidation + Process Change boundary, with Retro rules matching `generic`). |
| `SYSP_VC_PROFILE_TOOL_DEV_RETRO_1` | added | Verifies `SYSP_REQ_PROFILE_TOOL_DEV_RETRO` via automated structural/parity checks and recorded adversarial cold-read checks covering single-crew, unequal peer completion order, `>= 3` crews, and first-time `memory/` file Git commits excluding unrelated Actor files (no hardcoded test filename). |
| `SYSP_US_PROFILE_GENERIC` | no change | Already covers Actor-scoped helper skills without Python, `uv`, Sphinx-Needs, or ontology Setup gates. |
| `SYSP_AC_PROFILE_GENERIC_1` | modified | Attaches `syspilot.retro` (`SYSP_REQ_PROFILE_GENERIC_RETRO`) alongside `SYSP_REQ_PROFILE_GENERIC_PACKAGE`, `SYSP_REQ_PROFILE_GENERIC_MIGRATION`, and `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP`. |
| `SYSP_AC_PROFILE_GENERIC_2` | no change | Lean Stage 2 Setup without Python, `uv`, `.venv`, `docs/conf.py`, or ontology gates is unaffected. |
| `SYSP_AC_PROFILE_GENERIC_3` | no change | Zero Sphinx-Needs obligations across installed `generic` Role Cards and Contracts are unaffected. |
| `SYSP_AC_PROFILE_GENERIC_4` | no change | Behavioral-oracle Migration Contract acceptance criterion is unaffected. |
| `SYSP_REQ_PROFILE_GENERIC_PACKAGE` | modified | Canonical `generic` package authority: adds Markdown-only `syspilot.retro` (`SYSP_REQ_PROFILE_GENERIC_RETRO`) to `profile.md`, `Project Manager` seed links, and `skills/`. |
| `SYSP_VC_PROFILE_GENERIC_PACKAGE_1` | modified | Includes `syspilot.retro` in `skills/{syspilot.contract-statistics,syspilot.migration-map,syspilot.retro}/` and seed bindings per `SYSP_REQ_PROFILE_GENERIC_PACKAGE`. |
| `SYSP_VC_PROFILE_GENERIC_PACKAGE_2` | no change | Zero-SDD-obligation check across `profiles/generic/{actors,seeds,contracts}/` automatically covers the updated `Project Manager.md` seed. |
| `SYSP_REQ_PROFILE_GENERIC_SETUP` | no change | Already requires installing all profile skills from `skills/` under `<jarvis-actors-folder>/skills/` and rendering single-line seeds per `SYSP_REQ_PROFILE_GENERIC_PACKAGE`. |
| `SYSP_VC_PROFILE_GENERIC_SETUP_1` | no change | Zero Python/`uv`/Sphinx-Needs/ontology Setup-gate check continues to govern `profiles/generic/setup-admin.md`. |
| `SYSP_VC_PROFILE_GENERIC_SETUP_2` | no change | Already verifies installing all `generic` profile skills under `<jarvis-actors-folder>/skills/` and rendered seeds matching `SYSP_REQ_PROFILE_GENERIC_PACKAGE`. |
| `SYSP_VC_PROFILE_GENERIC_SETUP_3` | no change | Ontology-free Setup integration and handoff message to `Project Manager` are unchanged. |
| `SYSP_REQ_PROFILE_GENERIC_MIGRATION` | no change | Optional Migration Contract requirement is unaffected. |
| `SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP` | no change | `syspilot.migration-map` skill requirement is unaffected. |
| `SYSP_REQ_PROFILE_GENERIC_RETRO` | added | Specifies Markdown-only, ontology-free `profiles/generic/skills/syspilot.retro/SKILL.md` with Retro rules identical to `tool-dev`, carrying the three reference Retro prompt steps across `K >= 2` participating `<Crews>` (post-step-`(1)` `K - 1` counterpart message exchange + non-polling completion gate before step `(3)`), single `jarvis_sendMessage` dispatch, single-crew step-`(2)` omission, `git add -- "<own Actor directory>"` + `git commit --only -- "<own Actor directory>"` shared-repository persistence vs. unversioned local Actor folders, outcome locations, and `Project Manager` consolidation + Process Change boundary. |
| `SYSP_VC_PROFILE_GENERIC_RETRO_1` | added | Verifies `SYSP_REQ_PROFILE_GENERIC_RETRO` via automated structural/parity checks and recorded adversarial cold-read checks covering single-crew, unequal peer completion order, `>= 3` crews, and first-time `memory/` file Git commits excluding unrelated Actor files (no hardcoded test filename). |
| `SYSP_US_FLIGHT_PROFILES`, `SYSP_REQ_FLIGHT_PROFILE_PACKAGE`, `SYSP_VC_FLIGHT_PROFILE_PACKAGE_1..3` | no change | Self-contained Flight Profile package interface is unchanged; cross-profile Retro rule parity is specified and verified directly on `SYSP_REQ_PROFILE_{TOOL_DEV,GENERIC}_RETRO`. |
| `SYSP_DOC_PROFILE_TOOL_DEV`, `SYSP_DOC_PROFILE_GENERIC` | modified | Technical Writer (`User-facing documentation`): describe `syspilot.retro` in `profiles/{tool-dev,generic}/profile.md` and add `SYSP_REQ_PROFILE_TOOL_DEV_RETRO` / `SYSP_REQ_PROFILE_GENERIC_RETRO` to `:includes:` in `docs/syspilot/documentation/index.rst`. |
| `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_UPGRADE` | modified | Technical Writer (`User-facing documentation`): align the Flight Profile skill enumerations in `docs/customization.md` (lines 16–23) and `docs/upgrade.md` step 7 (lines 116–118, which currently states `profiles/generic/skills/` is `for Contract statistics alone`) so their existing `:includes:` links to `SYSP_REQ_PROFILE_{TOOL_DEV,GENERIC}_PACKAGE` stay factually consistent under Trace review. |
| `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_PORTAL`, `SYSP_DOC_PRODUCT_MODEL`, `SYSP_DOC_README` | no change | Describe Flight Profiles and Actor-scoped skills generically without enumerating the complete per-profile skill sets. |
| `profiles/tool-dev/skills/syspilot.retro/SKILL.md`, `profiles/generic/skills/syspilot.retro/SKILL.md` | added | Technical Writer (`Example sync`): Markdown-only Actor-Skill (one copy per profile, kept identical in Retro rules — byte-identical `SKILL.md` with `requirements: [SYSP_REQ_PROFILE_TOOL_DEV_RETRO, SYSP_REQ_PROFILE_GENERIC_RETRO]` and zero Python scripts). |
| `profiles/{tool-dev,generic}/seeds/Project Manager.md` | modified | Technical Writer (`Example sync`): link `[syspilot.retro]({skills relpath}/syspilot.retro/SKILL.md)` alongside `syspilot.contract-statistics` on the single physical line. |
| `profiles/{tool-dev,generic}/setup-admin.md` | modified | Developer (`Implementation and unit verification`): update `tool-dev` `Profile skills` job from five to six skills (`SKILL.md` and any supporting files) and describe `syspilot.retro` alongside `syspilot.contract-statistics`; update `generic` `Profile skills` job and Phase 3 `Project Manager` seed prose to include `syspilot.retro` without introducing forbidden SDD/runtime substrings (`python `, ` uv `, `Sphinx-Needs`, `ontology.toml`, `needs_from_toml`, `syspilot.impact-python`, `syspilot.mece`, `syspilot.trace`, `docs-build.py`, `.venv`, `sphinx-build`) per `SYSP_VC_PROFILE_GENERIC_SETUP_1`. |
| `tests/test_flight_profiles.py` | modified | Developer & Tester: update `expected` skill inventories (`tool-dev`: 6, `generic`: 3) and `Project Manager` seed-link sets in both profiles, and verify Markdown-only structure and cross-profile rule parity of `skills/syspilot.retro/SKILL.md` inside the consolidated Flight Profiles domain test module. |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| **Placement and byte-identical cross-profile parity** | One self-contained Markdown-only `skills/syspilot.retro/SKILL.md` per profile (`profiles/tool-dev/` and `profiles/generic/`), like `syspilot.contract-statistics` (open cross-profile placement question stays with `k26`). Because Retrospective rules are ontology-free and identical across both profiles, listing `requirements: [SYSP_REQ_PROFILE_TOOL_DEV_RETRO, SYSP_REQ_PROFILE_GENERIC_RETRO]` in YAML frontmatter lets both `SKILL.md` files stay byte-identical with zero scripts. |
| **Shared-repo vs. local-folder memory persistence & outcome locations** | Pristine Setup ignores `.jarvis/actors/` inside the target checkout, whereas multi-crew setups such as Syspilot may version Actor memory in a shared external Git repository. Both `SYSP_REQ_PROFILE_{TOOL_DEV,GENERIC}_RETRO` specify `git pull --no-rebase` before reading/editing, owned-path staging (`git add -- "<own Actor directory>"`, never bare `git add -A` or `git add .`), path-scoped commit (`git commit --only -m "..." -- "<own Actor directory>"`), and immediate `git push` (with pull-retry on rejection) for shared memory repositories alongside in-place own-directory updates for unversioned local Actor folders. Empirically verified in an isolated Git fixture that `git add -- "<own Actor directory>"` + `git commit --only -- "<own Actor directory>"` commits modified `context.md`, newly created `memory/*.md`, and deleted obsolete `memory/*.md` while leaving another Actor's modified tracked files, pre-staged index entries, and untracked files untouched. |
| **Message-driven `K - 1` peer handshake across `K >= 2` participating crews (zero second PM broadcast)** | To prevent a fast Actor from reading a slower counterpart's pre-Retro disk memory and replying to `Project Manager` early without adding a second `Project Manager` broadcast, `Project Manager` names the participating `<Crews>` in its single `jarvis_sendMessage` and step `(2)` exchanges current-Retro state over `jarvis_sendMessage`: immediately after step `(1)` (including when step `(1)` needed no own-memory edit), each Actor sends one `jarvis_sendMessage` to all `K - 1` same-role counterparts across the other participating crew(s) with its current-Retro lessons/commit (or `no new lessons`) and any contradictions spotted; yields its turn without polling if fewer than `K - 1` counterpart messages have arrived; upon receiving all `K - 1` counterpart messages, pulls (`git pull --no-rebase` when shared Git) and reads their post-step-`(1)` memories read-only, reconciles only its own `context.md` / `memory/` (sending a direct note if a newly arrived peer lesson contradicts settled state), and executes step `(3)` only after step `(2)` completes across all `K - 1` counterparts. Deadlock-free because every Actor sends its post-step-`(1)` message unconditionally before waiting. |
| **Canonical-source-first handoff order (`Technical Writer@Crew2` -> `Developer@Crew2` -> `Tester@Crew2` -> `Quality@Crew2`)** | `Technical Writer@Crew2` authors `profiles/{tool-dev,generic}/skills/syspilot.retro/SKILL.md`, `seeds/Project Manager.md`, `profile.md`, and `doc` Need / guide alignments first so `Developer@Crew2`'s `setup-admin.md` updates and `tests/test_flight_profiles.py` checks pass immediately against the real profile files on disk. |
| **Strict build, MECE, Trace, and diff verification** | `uv run python docs/docs-build.py clean` passed with `0` warnings and all 4 `sphinx-needs` link-obligation checks green; `analyze_mece.py` (`same-document` and `all-type`) reported `0` findings across all 13 modified/added Needs (`SYSP_US_PROFILE_TOOL_DEV`, `SYSP_AC_PROFILE_TOOL_DEV_1`, `SYSP_AC_PROFILE_TOOL_DEV_3`, `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE`, `SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_1`, `SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_2`, `SYSP_REQ_PROFILE_TOOL_DEV_RETRO`, `SYSP_VC_PROFILE_TOOL_DEV_RETRO_1`, `SYSP_AC_PROFILE_GENERIC_1`, `SYSP_REQ_PROFILE_GENERIC_PACKAGE`, `SYSP_VC_PROFILE_GENERIC_PACKAGE_1`, `SYSP_REQ_PROFILE_GENERIC_RETRO`, `SYSP_VC_PROFILE_GENERIC_RETRO_1`) and semantic peer review confirmed clean separation between package inventory, ontology/migration artifacts, `Project Manager` role duties (`SYSP_REQ_PROJECT_MANAGER`), and `syspilot.retro` procedure; `analyze_trace.py --direction both --depth 2` reported `0` findings and `0` unresolved targets across all 13 Needs; `git diff --check` exited `0`. |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| `profiles/tool-dev/profile.md` | `SYSP_DOC_PROFILE_TOOL_DEV` (`docs/syspilot/documentation/index.rst`) | `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE`, `SYSP_REQ_PROFILE_TOOL_DEV_RETRO` (appended to `:includes:`) | complete |
| `profiles/generic/profile.md` | `SYSP_DOC_PROFILE_GENERIC` (`docs/syspilot/documentation/index.rst`) | `SYSP_REQ_PROFILE_GENERIC_PACKAGE`, `SYSP_REQ_PROFILE_GENERIC_RETRO` (appended to `:includes:`) | complete |
| `docs/customization.md`, `docs/upgrade.md` | `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_UPGRADE` (`docs/syspilot/documentation/index.rst`) | Existing `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE` / `SYSP_REQ_PROFILE_GENERIC_PACKAGE` `:includes:` links (profile skill lists aligned, plus `upgrade.md` step 7 note for Markdown-only skills) | complete |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| All 9 touched files (`SKILL.md`, `Project Manager.md`, `profile.md`, `documentation/index.rst`, `customization.md`, `upgrade.md`) | `Architect@Crew2` | Is this accurate and understandable for the intended user? | Confirmed factually accurate by `Architect@Crew2` via `CONSULTRESPOND` against `SYSP_REQ_PROFILE_{TOOL_DEV,GENERIC}_RETRO` and `SYSP_REQ_PROFILE_{TOOL_DEV,GENERIC}_PACKAGE`, with precision alignment (`and commit them` + unversioned-folder note + `upgrade.md` polish) applied |

## Example Sync

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| `profiles/{tool-dev,generic}/skills/syspilot.retro/SKILL.md` | Created byte-identical Markdown-only Actor-Skill (`requirements: [SYSP_REQ_PROFILE_TOOL_DEV_RETRO, SYSP_REQ_PROFILE_GENERIC_RETRO]`, zero scripts) covering one-round dispatch, multi-crew reference prompt with `K - 1` counterpart handshake and non-polling completion gate, single-crew step-(2) omission, shared-repo (`git add -- "<own Actor directory>"` + `git commit --only -- "<own Actor directory>"`) vs. local-folder memory discipline, outcome locations, and PM consolidation + Process Change boundary | Byte-identical check passed; `Architect@Crew2` factual review (`CONSULTRESPOND` + precision polishes); 22/22 `tests.test_flight_profiles`; `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings; `git diff --check` exit 0 |
| `profiles/{tool-dev,generic}/seeds/Project Manager.md` | Linked `[syspilot.retro]({skills relpath}/syspilot.retro/SKILL.md)` on the single physical line alongside `syspilot.contract-statistics` | `Architect@Crew2` factual review (`CONSULTRESPOND`); `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Verify Retro as profile structure, not prose behavior | Assert package inventory, role-scoped PM links, Markdown-only content, and byte parity; leave cold-read process scenarios to Tester walkthrough | Pin prompt sentences in tests; add a new prose test module | The shipped skill is Markdown-only, so structural invariants establish installation and parity while the behavioral use cases remain a Tester's adversarial walkthrough |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `profiles/tool-dev/setup-admin.md` | Updated the profile-skill inventory to six and documented the PM `syspilot.retro` seed link | `.venv\Scripts\python.exe -m unittest tests.test_flight_profiles -v`: 22/22 passed |
| `profiles/generic/setup-admin.md` | Added `syspilot.retro` to all-skill installation and PM seed rendering without forbidden toolchain terms | Focused flight-profile structural checks and Generic forbidden-term check passed |
| `tests/test_flight_profiles.py` | Added Retro to tool-dev/generic inventories and PM link expectations, plus Markdown-only and byte-parity checks | 22/22 targeted tests passed; `.venv\Scripts\python.exe docs/docs-build.py clean`: 0 warnings; `git diff --check`: exit 0 |

## Acceptance Testing

**Status:** passed

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| A Project Manager can run a single-crew Retro from the skill alone | `SYSP_VC_PROFILE_TOOL_DEV_RETRO_1`, `SYSP_VC_PROFILE_GENERIC_RETRO_1`, Observable Outcome | pass | Cold-read walkthrough: send one `jarvis_sendMessage` whose `session` array contains every participating Actor of the one crew; omit step (2); each Actor records durable own-memory lessons, commits only when memory is versioned, and replies in at most four sentences; no handoff or Contract edit is requested |
| A Project Manager can run a multi-crew Retro under unequal completion order | `SYSP_VC_PROFILE_TOOL_DEV_RETRO_1`, `SYSP_VC_PROFILE_GENERIC_RETRO_1`, Observable Outcome | pass | Cold-read three-crew (`K = 3`) walkthrough: one `Project Manager` broadcast names all crews; each Actor sends its post-step-(1) message unconditionally to both (`K - 1`) counterparts, so the fast Actor ends without polling when messages are missing and later resumes on the final counterpart message; every Actor reads only post-message memories, edits only its own folder, and reaches step (3) only after both replies. The unconditional send closes the deadlock cycle without a second PM broadcast |
| Memory persistence branches preserve ownership under shared and local storage | `SYSP_REQ_PROFILE_TOOL_DEV_RETRO`, `SYSP_REQ_PROFILE_GENERIC_RETRO` | pass | Isolated Git fixture: `git add -- "Crew1/Tester"` plus `git commit --only ... -- "Crew1/Tester"` committed the owned modified `context.md`, new `memory/new.md`, deleted `memory/obsolete.md`, and owned untracked file (4 paths), while sibling `Crew2/Tester` staged and untracked files remained outside the commit; unversioned-local walkthrough omits Git commands and edits only the own directory |
| Retrospective chat cannot create binding cross-role rules | `SYSP_REQ_PROFILE_TOOL_DEV_RETRO`, `SYSP_REQ_PROFILE_GENERIC_RETRO` | pass | Adversarial walkthrough mutation: a proposed cross-role rule is consolidated and presented but remains non-binding until a separate Process Change; no recipient is instructed to implement it during the Retro |
| The final integrated profile and repository gates pass | Observable Outcome | pass | `.venv\Scripts\python.exe -m unittest tests.test_flight_profiles -v`: 22/22 passed in 3.674 s; `.venv\Scripts\python.exe docs/docs-build.py clean`: succeeded with 0 warnings; `.venv\Scripts\python.exe -m unittest discover -s tests -v`: 64/64 passed in 14.670 s; `git diff --check` exit 0 |

## Quality Review

**Status:** proceed

**Current judgment:** `proceed` to User validation. The revised workflow covers delayed peer completion and newly created owned memory files.

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| MECE | Same-document peers of the changed profile and documentation Needs | Compared Tool Development story, package and role-scoping criteria, and package/ontology/Retro requirements and VCs; Generic package criteria and package/Setup/Migration/Retro peers; and same-document user-guide and profile-card `doc` peers. Rechecked the four revised Retro Needs; no structural findings. | Setup installation, skill behavior, role scoping, and user-facing descriptions remain distinct. | No structured coverage proof; did not scan all same-type objects across the project. |
| Trace | Both directions, depth 1, from the 17 changed or added Needs | Checked both profile story/requirement/criterion chains, profile cards and guides, and their Contract, Setup, and Actor-skill neighbors. Rechecked all eight edges from the four revised Retro Needs; no findings or unresolved targets. Cross-read the requirements against both byte-identical skill copies. | The Project Manager still sends one broadcast; peers now exchange their current lessons before waiting for reconciliation. The shared-Git and local-memory paths preserve each Actor's ownership. | Named links and source-layout checks do not prove a live Jarvis Setup or peer exchange. |
| Verification evidence | Final recorded focused and full-suite tests, strict build, and renewed acceptance at `724a073` | Reviewed 22/22 focused tests, 64/64 full-suite tests in 14.670 seconds, strict docs (0 warnings), the three-crew unequal-completion walkthrough, and the isolated shared-Git fixture. | Each peer sends before waiting, including when it has no new lesson; a fast peer does not reply to the Project Manager until every same-role counterpart's message arrives. Owned modified, new, and deleted files reached the path-limited commit; sibling staged and untracked paths stayed out. | Peer timing was assessed by walkthrough; no live Retro was dispatched. The Git fixture tested local persistence, not remote authentication. |

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | — | — |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

**Decision and evidence:** The User approved the verified outcome on 2026-12-12 in the Project Manager chat ("approved") after the presentation of the delivered skill, both profile integrations, and Quality's `proceed` judgment.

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

**Final outcome:** Accepted by the User on 2026-12-12 and squash-integrated into `development` at `daa8771` (`feat: retro-skill`). Adds the Markdown-only `syspilot.retro` Project Manager Actor-Skill (reference Retro prompt, single-call dispatch, peer sync with a K-1 handshake, path-limited Git persistence) as separate copies to the `tool-dev` and `generic` Flight Profiles, linked from both Project Manager seeds and covered by both Setup procedures and specifications; 64/64 suite and strict docs at 0 warnings. Statistics generated in `.syspilot/stats/retro-skill-stat.md` (1088.2 AIU, 7 actors, 53 minutes); `development` pushed to `origin` and `Crew2`/`development` locks released immediately after this closure commit.
