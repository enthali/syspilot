# Change Contract: refine-spec-core-and-generic

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Current responsibility:** —<br>
**Current blocker:** none<br>
**Created:** 2026-12-30<br>
**Assigned crew:** Crew1<br>
**Branch:** feature/refine-spec-core-and-generic<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-30 12:19 | Project Manager | User | Drafted on `feature/refine-spec-core-and-generic` from `development` (`724876c`) in `unattended` mode. Runs in parallel with `Crew2` (`feature/refine-spec-tool-dev`); directories are completely disjoint. Ready for `Intent & Release`. |
| 2026-12-30 12:23 | Project Manager | Architect@Crew1 | User released the Contract (`checked @ a3f5695`, `unattended`). Read the full `syspilot.need-authoring/SKILL.md` first, refactor `docs/syspilot/core/` and `docs/syspilot/generic/`, leave `User Validation` `open` with `USER REVIEW REQUIRED`, and hand off. |
| 2026-12-30 12:34 | Architect@Crew1 | Quality@Crew1 | `Architecture & Specification` `done @ 7f399c3`: refactored 30 `.rst` files (`327` existing IDs kept, `113` atomic splits added, `0` audit issues, `0` warnings). |
| 2026-12-30 12:44 | Quality@Crew1 | Architect@Crew1 | Reopened `Architecture & Specification`: semantic preservation and atomicity findings in Core and Generic. |
| 2026-12-30 12:48 | Architect@Crew1 | Quality@Crew1 | `Architecture & Specification` `done @ a3ca6d4`: resolved all 3 Round-1 findings (`16` new atomic Needs, `0` audit issues, `0` warnings). |
| 2026-12-30 12:48 | Quality@Crew1 | Architect@Crew1 | Reopened `Architecture & Specification`: Round-1 fixes verified; administrative closure and duplicate checker-routing obligations remain. |
| 2026-12-30 12:51 | Architect@Crew1 | Quality@Crew1 | `Architecture & Specification` `done @ 57999d6`: resolved both Round-2 findings (`4` new atomic Needs, removed duplicate checker-routing from `HANDLING`). |
| 2026-12-30 12:51 | Quality@Crew1 | Developer@Crew1 | `Architecture & Specification` checked; both Round-2 corrections verified in Core and Generic. Next: `Design Review`. |
| 2026-12-30 12:52 | Developer@Crew1 | Architect@Crew1 | `Design Review` `done @ 48b422b`: recorded `"none"` (spec-only refactor with cohesive schemas and no code changes); ready for Architect check. |
| 2026-12-30 12:53 | Architect@Crew1 | Admin@Crew1 | `Design Review` `checked @ 48b422b`: accepted `"none"` (spec-only refactor with cohesive schemas and no code changes). Next: `Infrastructure Impact`. |
| 2026-12-30 12:54 | Admin@Crew1 | Quality@Crew1 | `Infrastructure Impact` `done @ 6d7d906`: no-change assessment recorded across diff boundary, docs build/ontology, workflows, tests/scripts/skills (both pinned generic IDs intact), parsers/topologies, and Crew2 isolation. Next: check `Infrastructure Impact`. |
| 2026-12-30 12:54 | Quality@Crew1 | Developer@Crew1 | `Infrastructure Impact` checked; existing workflows consume the changed docs without infrastructure changes. Next: `Implementation`. |
| 2026-12-30 12:55 | Developer@Crew1 | Quality@Crew1 | `Implementation` `n/a`: spec-only refactor (no files outside `docs/syspilot/core/`, `docs/syspilot/generic/`, and this Contract changed; no code/template artifact requires updating). Next: check `Implementation` `n/a`. |
| 2026-12-30 12:55 | Quality@Crew1 | Technical Writer@Crew1 | Confirmed `Implementation` `n/a`: the approved specification is unchanged and no code or template change is required. Next: `User Documentation`. |
| 2026-12-30 12:56 | Technical Writer@Crew1 | Quality@Crew1 | `User Documentation` and `Example Sync` `n/a`: spec-only refactor (Oracle forbids changes outside `docs/syspilot/core/`, `docs/syspilot/generic/`, and this Contract; all 16 `DOC_*` Needs unchanged and all Need IDs referenced in guides and `profiles/` skills intact). Next: check `User Documentation` and `Example Sync` `n/a`. |
| 2026-12-30 12:56 | Quality@Crew1 | Tester@Crew1 | Confirmed `User Documentation` and `Example Sync` `n/a`: guides, DOC mappings, examples, and their referenced IDs remain intact. Next: `Acceptance Testing`. |
| 2026-12-30 13:01 | Tester@Crew1 | Quality@Crew1 | `Acceptance Testing` `done @ 3a2b667`: strict docs build (`122` sources, `0` warnings), `test_docs_build.py` (`4/4`), full suite (`96/96`, `0` skips), diff boundary (`31` files, `0` out-of-scope), and independent `needs.json` vs `724876c` audit passed (`327` baseline IDs intact, `133` added, `0` unresolved tokens). Next: check `Acceptance Testing`. |
| 2026-12-30 13:57 | Project Manager | Quality@Crew1 | User returned. Switched from `unattended` to `autonomous` and cleared the unattended blocker. Quality retains responsibility and presents the verified outcome for direct `User Validation`, which remains `open`. |
| 2026-12-30 14:05 | Quality@Crew1 | Architect@Crew1 | User withheld acceptance and requested a semantic atomicity pass over all affected Core and Generic requirements. Reopened `Architecture & Specification`; `User Validation` remains `open`. |
| 2026-12-30 14:17 | Architect@Crew1 | Quality@Crew1 | `Architecture & Specification` `done @ e92990f`: semantic atomicity pass across 20 files (`0` bullet-list `req`s, `144` new atomic Needs, `0` audit issues, `0` warnings). |
| 2026-12-30 14:21 | Quality@Crew1 | Architect@Crew1 | User authorized one targeted Round-6 exception after `9a57d93`, as relayed by Project Manager. Blocker cleared; rework is limited to the two open Update findings. |
| 2026-12-30 14:23 | Architect@Crew1 | Tester@Crew1 | `Architecture & Specification` `done @ 9afcbef`: resolved both Round-5 findings in `docs/syspilot/core/lifecycle/update.rst` (`6` new atomic Needs, `0` audit issues, `0` warnings). Next per User Round-6 authorization: fresh strict docs build and full 96-test suite, then bounded Round-6 check by `Quality@Crew1`. |
| 2026-12-30 14:30 | Tester@Crew1 | Quality@Crew1 | `Acceptance Testing` `done @ a82f0b1`: fresh strict docs build (`122` sources, `0` warnings, `904` Needs), `test_docs_build.py` (`4/4`), full suite (`96/96`, `0` skips), diff boundary (`31` files, `0` out-of-scope), and Round-6 `needs.json`/Update audit passed (`0` bullet-list `req`s, all 8 reworked `update.rst` REQs/VCs verified). Next: bounded Round-6 check by `Quality@Crew1`. |
| 2026-12-30 14:41 | Quality@Crew1 | Project Manager | User directly accepted the verified outcome at `e448797`. `User Validation` is `checked @ e448797`; next: `Integration & Closure`. |
| 2026-12-30 14:43 | Project Manager | — | Squash-integrated `feature/refine-spec-core-and-generic` (`632a7bf`) into `development` as `1562fbd` (exact tree verified, 31 files). Recorded statistics (`.syspilot/stats/refine-spec-core-and-generic-stat.md`: 379 calls, 2007.8 AIU, 138m 14s wall clock, 18% before / 82% from first handover to Quality). User authorized push to `origin/development` and live `Crew1` resource-description update (K66). Released `Crew1` and `development` locks. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | released |
| development | Project Manager | released |

## Intent

**Intent:** Bring every specification file under `docs/syspilot/core/` and `docs/syspilot/generic/` into full compliance with `syspilot.need-authoring` so Syspilot's Core and Generic specifications serve as a crisp, readable reference showcase of MECE, INVEST, and atomic EARS authoring.<br>
**Oracle:** All active Needs in `docs/syspilot/core/` and `docs/syspilot/generic/` follow `syspilot.need-authoring` (MECE, INVEST `story`, atomic single-obligation EARS `req` with rationale separated, concise `ac`/`vc`, no duplicated prose), existing Need IDs and normative semantics are preserved (split `req`s keep the original ID for the primary obligation and keep sibling `req`s unlinked under the same `story`), no file outside `docs/syspilot/core/`, `docs/syspilot/generic/`, and this Contract changes, and the strict docs build, schema checks, and full test suite pass; `User Validation` stays `open` pending direct User acceptance, with `USER REVIEW REQUIRED` only while unattended.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, Oracle, mode, and feature branch are recorded; User releases the Contract. | User | checked @ a3f5695 |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; available strict build and graph checks pass. | Quality | checked @ 9afcbef |
| **Design Review** | Developer | One round before `Implementation` (independent of `Infrastructure Impact`, sequential under single-writer `Current responsibility`): `### Design Review` records up to 3 simpler alternatives (or one row reading `"none"` when none are proposed) with what each drops, and Architect records accept/reject decisions with reasons. `n/a (reason)` is reserved for skipping the Goal itself. Exception: checked by Architect rather than Quality. | Architect | checked @ 48b422b |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure and tooling. | Quality | checked @ 6d7d906 |
| **Implementation** | Developer | Code/templates realize the specification. | Quality | n/a (spec-only refactor; Contract Oracle forbids changes outside `docs/syspilot/core/`, `docs/syspilot/generic/`, and this Contract) |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | n/a (spec-only refactor; Contract Oracle forbids changes outside `docs/syspilot/core/`, `docs/syspilot/generic/`, and this Contract; all 16 `DOC_*` Needs unchanged and normative semantics/existing IDs preserved) |
| **Example Sync** | Technical Writer | Applicable `profiles/tool-dev/` and `profiles/generic/` artifacts are synchronized within clone-and-own boundaries. | Quality | n/a (spec-only refactor; Contract Oracle forbids changes outside `docs/syspilot/core/`, `docs/syspilot/generic/`, and this Contract; `profiles/` skill-referenced Need IDs preserved) |
| **Acceptance Testing** | Tester | Domain checks, adversarial Markdown walkthroughs, and one full-suite gate prove the outcome. | Quality | checked @ a82f0b1 |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ e448797 |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | done @ 1562fbd |

## Records

### Impact

Impact query: `python .github/skills/syspilot.impact-python/scripts/get_need_links.py AREA_CORE --direction in --depth 3 --flat` (`375` IDs) and `AREA_GENERIC --direction in --depth 3 --flat` (`296` IDs); union = `647` unique IDs (`325` `modified`, `283` `added`, `39` `no change`).

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `AC_ACTOR_MODEL_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `AC_CHANGE_CONTRACT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `AC_CONTRACT_DOCUMENTS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `AC_CONTRACT_STATISTICS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `AC_FLIGHT_PROFILES_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `AC_FLIGHT_PROFILES_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `AC_FLIGHT_PROFILES_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `AC_GEN_ADMIN_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/admin`. | `e92990f` |
| `AC_GEN_ARCHITECT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/architect`. | `e92990f` |
| `AC_GEN_CHANGE_CONTRACT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `AC_GEN_CONTRACT_DOCUMENTS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `AC_GEN_CONTRACT_STATISTICS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `AC_GEN_DEVELOPER_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/developer`. | `e92990f` |
| `AC_GEN_PROCESS_MAINTENANCE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `AC_GEN_PROFILE_GENERIC_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/profile`. | `e92990f` |
| `AC_GEN_PROFILE_GENERIC_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/profile`. | `e92990f` |
| `AC_GEN_PROFILE_GENERIC_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/profile`. | `e92990f` |
| `AC_GEN_PROFILE_GENERIC_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/profile`. | `e92990f` |
| `AC_GEN_PROJECT_MANAGER_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/project_manager`. | `e92990f` |
| `AC_GEN_QUALITY_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/quality`. | `e92990f` |
| `AC_GEN_RELEASE_CONTRACT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `AC_GEN_RELEASE_CONTRACT_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `AC_GEN_RELEASE_CONTRACT_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `AC_GEN_RELEASE_CONTRACT_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `AC_GEN_RESEARCH_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/research`. | `e92990f` |
| `AC_GEN_TECHNICAL_WRITER_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/technical_writer`. | `e92990f` |
| `AC_GEN_TESTER_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/tester`. | `e92990f` |
| `AC_PROCESS_MAINTENANCE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `AC_RELEASE_CONTRACT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `AC_RELEASE_CONTRACT_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `AC_RELEASE_CONTRACT_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `AC_RELEASE_CONTRACT_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `AC_SETUP_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `AC_SETUP_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `AC_SETUP_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `AC_SETUP_6` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `DOC_ACTOR_SKILLS` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_BRANCHING` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_CHANGE_CONTRACT` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_CONTRACT_STATISTICS` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_CUSTOMIZATION` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_GETTING_STARTED` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_METHODOLOGY` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_OPERATIONS` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_PORTAL` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_PRODUCT_MODEL` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_PROFILES` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_PROFILE_GENERIC` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_PROFILE_TOOL_DEV` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_README` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_RELEASE_NOTES` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `DOC_UPGRADE` | no change | External `syspilot/documentation/index` link target unchanged (out of scope). | `286f786` |
| `REQ_ACTOR_MODEL` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `REQ_ACTOR_MODEL_AUTHORITY` | added | Atomic split `req` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `REQ_ACTOR_MODEL_CONTEXT` | added | Atomic split `req` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `REQ_ACTOR_MODEL_KERNEL` | added | Atomic split `req` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `REQ_ACTOR_MODEL_STYLE` | added | Atomic split `req` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `REQ_ACTOR_SKILLS_LINKS` | added | Atomic split `req` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `REQ_ACTOR_SKILLS_OPTIONAL_REFS` | added | Atomic split `req` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `REQ_ACTOR_SKILLS_PLACEMENT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `REQ_ACTOR_SKILLS_ROOT_RESOLUTION` | added | Atomic split `req` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `REQ_ACTOR_SKILLS_SIBLING_LOOKUP` | added | Atomic split `req` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `REQ_ACTOR_WORKTREES` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `REQ_ACTOR_WORKTREES_CREW` | added | Atomic split `req` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `REQ_ACTOR_WORKTREES_LAB` | added | Atomic split `req` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `REQ_ACTOR_WORKTREES_MUTEX` | added | Atomic split `req` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `REQ_ACTOR_WORKTREES_MUTEX_DESC` | added | Atomic split `req` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `REQ_ACTOR_WORKTREES_STALE_BUFFER` | added | Atomic split `req` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `REQ_ACTOR_WORKTREES_WINDOW` | added | Atomic split `req` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `REQ_CHANGE_CLOSURE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_CLOSURE_INTEGRATION` | added | Atomic split `req` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_CLOSURE_PUSH` | added | Atomic split `req` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_CONTRACT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_CONTRACT_CREW_NO_SELF_LOCK` | added | Atomic split `req` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_CONTRACT_DESIGN_REVIEW` | added | Atomic split `req` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_CONTRACT_LOOKBACK` | added | Atomic split `req` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_CONTRACT_MODE` | added | Atomic split `req` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_CONTRACT_RELEASE_BOUNDARY` | added | Atomic split `req` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_CONTRACT_START` | added | Atomic split `req` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_CONTRACT_TOPOLOGY` | added | Atomic split `req` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_VERIFICATION` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_VERIFICATION_AUTOMATION` | added | Atomic split `req` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_VERIFICATION_IMPACT` | added | Atomic split `req` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CHANGE_VERIFICATION_QUALITY` | added | Atomic split `req` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `REQ_CONTRACT_DOCUMENTS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_DOCUMENTS_INTENT` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_DOCUMENTS_OPENING_LINK` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_DOCUMENTS_SINGLE_SOURCE` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_GOALS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_GOALS_ADMIN_CLOSURE` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_GOALS_CLOSURE` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_GOALS_HANDOFF` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_GOALS_REOPEN` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_GOALS_STATES` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_HANDLING` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_HANDLING_ACK` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_HANDLING_BLOCKER` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_HANDLING_CONSULT` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_HANDLING_STYLE` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_STATE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_STATE_FINDINGS` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_STATE_MAX_ROUNDS` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_STATISTICS_CLOSURE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `REQ_CONTRACT_STATISTICS_RECORD` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `REQ_CONTRACT_STATISTICS_RECORD_LIMITS` | added | Atomic split `req` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `REQ_CONTRACT_STATISTICS_RECORD_PHASE` | added | Atomic split `req` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `REQ_CONTRACT_STATISTICS_SKILL` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `REQ_CONTRACT_STATISTICS_SKILL_CREW` | added | Atomic split `req` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `REQ_CONTRACT_STATISTICS_SKILL_ERRORS` | added | Atomic split `req` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `REQ_CONTRACT_STATISTICS_SKILL_WINDOW` | added | Atomic split `req` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `REQ_CONTRACT_STATISTICS_SKILL_WORKTREES` | added | Atomic split `req` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `REQ_CONTRACT_TWO_PART` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_TWO_PART_COMPACT` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_CONTRACT_TWO_PART_JARVIS_FILES` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_FLIGHT_PROFILE_MANIFEST` | added | Atomic split `req` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `REQ_FLIGHT_PROFILE_PACKAGE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `REQ_FLIGHT_PROFILE_SHARED_CORE` | added | Atomic split `req` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `REQ_FLIGHT_PROFILE_SINGLE_SELECTION` | added | Atomic split `req` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `REQ_GEN_ADMIN` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/admin`. | `9afcbef` |
| `REQ_GEN_ADMIN_RELEASE` | added | Atomic split `req` in `syspilot/generic/actors/admin`. | `e92990f` |
| `REQ_GEN_ADMIN_SETUP_MODELS` | added | Atomic split `req` in `syspilot/generic/actors/admin`. | `e92990f` |
| `REQ_GEN_ARCHITECT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/architect`. | `9afcbef` |
| `REQ_GEN_CHANGE_CLOSURE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_CLOSURE_INTEGRATION` | added | Atomic split `req` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_CLOSURE_PUSH` | added | Atomic split `req` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_CONTRACT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_CONTRACT_CREW_NO_SELF_LOCK` | added | Atomic split `req` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_CONTRACT_DESIGN_REVIEW` | added | Atomic split `req` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_CONTRACT_LOOKBACK` | added | Atomic split `req` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_CONTRACT_MODE` | added | Atomic split `req` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_CONTRACT_RELEASE_BOUNDARY` | added | Atomic split `req` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_CONTRACT_START` | added | Atomic split `req` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_CONTRACT_TOPOLOGY` | added | Atomic split `req` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_VERIFICATION` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_VERIFICATION_AUTOMATION` | added | Atomic split `req` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CHANGE_VERIFICATION_QUALITY` | added | Atomic split `req` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `REQ_GEN_CODING_GUIDELINES` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/scaffold/coding_guidelines`. | `e92990f` |
| `REQ_GEN_CONTRACT_DOCUMENTS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_DOCUMENTS_INTENT` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_DOCUMENTS_OPENING_LINK` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_DOCUMENTS_SINGLE_SOURCE` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_GOALS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_GOALS_ADMIN_CLOSURE` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_GOALS_CLOSURE` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_GOALS_HANDOFF` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_GOALS_REOPEN` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_GOALS_STATES` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_HANDLING` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/instructions/contract_handling`. | `e92990f` |
| `REQ_GEN_CONTRACT_HANDLING_ACK` | added | Atomic split `req` in `syspilot/generic/instructions/contract_handling`. | `e92990f` |
| `REQ_GEN_CONTRACT_HANDLING_BLOCKER` | added | Atomic split `req` in `syspilot/generic/instructions/contract_handling`. | `e92990f` |
| `REQ_GEN_CONTRACT_HANDLING_CONSULT` | added | Atomic split `req` in `syspilot/generic/instructions/contract_handling`. | `e92990f` |
| `REQ_GEN_CONTRACT_HANDLING_STYLE` | added | Atomic split `req` in `syspilot/generic/instructions/contract_handling`. | `e92990f` |
| `REQ_GEN_CONTRACT_STATE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_STATE_FINDINGS` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_STATE_MAX_ROUNDS` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_STATISTICS_CLOSURE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `REQ_GEN_CONTRACT_STATISTICS_RECORD` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `REQ_GEN_CONTRACT_STATISTICS_RECORD_LIMITS` | added | Atomic split `req` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `REQ_GEN_CONTRACT_STATISTICS_RECORD_PHASE` | added | Atomic split `req` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `REQ_GEN_CONTRACT_STATISTICS_SKILL` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `REQ_GEN_CONTRACT_STATISTICS_SKILL_CREW` | added | Atomic split `req` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `REQ_GEN_CONTRACT_STATISTICS_SKILL_ERRORS` | added | Atomic split `req` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `REQ_GEN_CONTRACT_STATISTICS_SKILL_WINDOW` | added | Atomic split `req` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `REQ_GEN_CONTRACT_STATISTICS_SKILL_WORKTREES` | added | Atomic split `req` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `REQ_GEN_CONTRACT_TWO_PART` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_TWO_PART_COMPACT` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_CONTRACT_TWO_PART_JARVIS_FILES` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_DEVELOPER` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/developer`. | `e92990f` |
| `REQ_GEN_MODEL_CONSIDERATIONS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_MODEL_CONSIDERATIONS_APPLY` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_MODEL_CONSIDERATIONS_BOUNDARY` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_MODEL_CONSIDERATIONS_MIN_INDEX` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_MODEL_CONSIDERATIONS_SELECTION` | added | Atomic split `req` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `REQ_GEN_PROCESS_MAINTENANCE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `REQ_GEN_PROCESS_MAINTENANCE_AUTHORITY` | added | Atomic split `req` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `REQ_GEN_PROCESS_MAINTENANCE_CONSULTATION` | added | Atomic split `req` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `REQ_GEN_PROCESS_MAINTENANCE_INTEGRATION` | added | Atomic split `req` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `REQ_GEN_PROCESS_MAINTENANCE_REVIEW` | added | Atomic split `req` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `REQ_GEN_PROCESS_MAINTENANCE_VALIDATION` | added | Atomic split `req` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_MIGRATION` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/migration_contract`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_MIGRATION_ESCALATION` | added | Atomic split `req` in `syspilot/generic/contracts/migration_contract`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_MIGRATION_GATES` | added | Atomic split `req` in `syspilot/generic/contracts/migration_contract`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/migration_map`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP_CONTRACT` | added | Atomic split `req` in `syspilot/generic/skills/migration_map`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP_REQUIRE_DONE` | added | Atomic split `req` in `syspilot/generic/skills/migration_map`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP_TRANSITIONS` | added | Atomic split `req` in `syspilot/generic/skills/migration_map`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP_WAVES` | added | Atomic split `req` in `syspilot/generic/skills/migration_map`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_MIGRATION_RECORDS` | added | Atomic split `req` in `syspilot/generic/contracts/migration_contract`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_NO_SDD` | added | Atomic split `req` in `syspilot/generic/profile`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_PACKAGE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/profile`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_RETRO` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/retro`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_RETRO_BOUNDARY` | added | Atomic split `req` in `syspilot/generic/skills/retro`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_RETRO_COMPACT` | added | Atomic split `req` in `syspilot/generic/skills/retro`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_RETRO_GIT` | added | Atomic split `req` in `syspilot/generic/skills/retro`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_SEEDS` | added | Atomic split `req` in `syspilot/generic/profile`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_SETUP` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/setup`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_SETUP_ACTORS` | added | Atomic split `req` in `syspilot/generic/setup`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_SETUP_HANDOFF` | added | Atomic split `req` in `syspilot/generic/setup`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_SETUP_INSTALL` | added | Atomic split `req` in `syspilot/generic/setup`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_SETUP_PLAN` | added | Atomic split `req` in `syspilot/generic/setup`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_SETUP_RESOURCES` | added | Atomic split `req` in `syspilot/generic/setup`. | `e92990f` |
| `REQ_GEN_PROFILE_GENERIC_UPDATE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/update_contract`. | `e92990f` |
| `REQ_GEN_PROJECT_MANAGER` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/project_manager`. | `9afcbef` |
| `REQ_GEN_PROJECT_MANAGER_RELEASE` | added | Atomic split `req` in `syspilot/generic/actors/project_manager`. | `e92990f` |
| `REQ_GEN_QUALITY` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/quality`. | `e92990f` |
| `REQ_GEN_RELEASE_AUTHORIZATION` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_CLOSURE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `9afcbef` |
| `REQ_GEN_RELEASE_CLOSURE_BACKMERGE` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_CONTRACT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_CONTRACT_DEFECTS` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_CONTRACT_DOCS_OWNER` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_CONTRACT_GATE` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_CONTRACT_GENERIC_BOUNDARY` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_CONTRACT_OWNERSHIP` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_CONTRACT_USER_GATES` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_INVENTORY` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_INVENTORY_ARCHIVE` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_INVENTORY_NOTES_SCOPE` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_PREFLIGHT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_PUBLICATION` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_PUBLICATION_DIRTY_CHECKOUT` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_PUBLICATION_FAILURE` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_PUBLICATION_POST_TAG` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_PUBLICATION_SINGLE_BRANCH` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_PUBLICATION_TOPOLOGY` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_RECORD_REVIEW` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_REVALIDATION` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_REVALIDATION_BASELINE` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_REVALIDATION_EVIDENCE` | added | Atomic split `req` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RELEASE_VERSION` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `REQ_GEN_RESEARCH` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/research`. | `e92990f` |
| `REQ_GEN_SETUP_STATISTICS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `REQ_GEN_TECHNICAL_WRITER` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/technical_writer`. | `e92990f` |
| `REQ_GEN_TESTER` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/tester`. | `e92990f` |
| `REQ_MODEL_CONSIDERATIONS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_MODEL_CONSIDERATIONS_APPLY` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_MODEL_CONSIDERATIONS_MIN_INDEX` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_MODEL_CONSIDERATIONS_SELECTION` | added | Atomic split `req` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `REQ_PROCESS_MAINTENANCE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `REQ_PROCESS_MAINTENANCE_AUTHORITY` | added | Atomic split `req` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `REQ_PROCESS_MAINTENANCE_CONSULTATION` | added | Atomic split `req` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `REQ_PROCESS_MAINTENANCE_INTEGRATION` | added | Atomic split `req` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `REQ_PROCESS_MAINTENANCE_REVIEW` | added | Atomic split `req` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `REQ_PROCESS_MAINTENANCE_VALIDATION` | added | Atomic split `req` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `REQ_RELEASE_AUTHORIZATION` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_CLOSURE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `9afcbef` |
| `REQ_RELEASE_CLOSURE_BACKMERGE` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_CONTRACT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_CONTRACT_DEFECTS` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_CONTRACT_DOCS_OWNER` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_CONTRACT_GATE` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_CONTRACT_GENERIC_BOUNDARY` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_CONTRACT_OWNERSHIP` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_CONTRACT_USER_GATES` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_INVENTORY` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_INVENTORY_ARCHIVE` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_INVENTORY_NOTES_SCOPE` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_PREFLIGHT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_PUBLICATION` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_PUBLICATION_DIRTY_CHECKOUT` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_PUBLICATION_FAILURE` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_PUBLICATION_POST_TAG` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_PUBLICATION_SINGLE_BRANCH` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_PUBLICATION_TOPOLOGY` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_RECORD_REVIEW` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_REVALIDATION` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_REVALIDATION_BASELINE` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_REVALIDATION_EVIDENCE` | added | Atomic split `req` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_RELEASE_VERSION` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `REQ_SETUP` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_ADMIN_DELIVERY` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_ADMIN_TRANSFER` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_ADMIN_TRANSFER_EXECUTOR` | added | Atomic split `req` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_ADMIN_TRANSFER_EXISTING` | added | Atomic split `req` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_BOOTSTRAP` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_CONTINUATION` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_CONTINUATION_FAILURE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_CONTINUATION_LANGUAGE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_CONTINUATION_REQUEST` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_CORE_PIN` | added | Atomic split `req` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_JARVIS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_JARVIS_FLOW` | added | Atomic split `req` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_SOURCE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_SOURCE_BRANCH` | added | Atomic split `req` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_SOURCE_IDENTITY` | added | Atomic split `req` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_SOURCE_PREREQS` | added | Atomic split `req` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_SOURCE_PRE_COMMIT` | added | Atomic split `req` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_STAGE2_CONTRACT` | added | Atomic split `req` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `REQ_SETUP_STATISTICS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `REQ_TD_ADMIN` | no change | External `syspilot/tool-dev/actors/admin` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_ARCHITECT` | no change | External `syspilot/tool-dev/actors/architect` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_DEVELOPER` | no change | External `syspilot/tool-dev/actors/developer` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_MODEL_CONSIDERATIONS` | no change | External `syspilot/tool-dev/contracts/contract_documents` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_PROFILE_TOOL_DEV_UPDATE` | no change | External `syspilot/tool-dev/contracts/update_contract` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_PROJECT_MANAGER` | no change | External `syspilot/tool-dev/actors/project_manager` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_QUALITY` | no change | External `syspilot/tool-dev/actors/quality` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_RESEARCH` | no change | External `syspilot/tool-dev/actors/research` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_SETUP_ACTORS` | no change | External `syspilot/tool-dev/setup` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_SETUP_BRANCHES` | no change | External `syspilot/tool-dev/setup` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_SETUP_CONTINUATION_RECEIPT` | no change | External `syspilot/tool-dev/setup` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_SETUP_DOCS` | no change | External `syspilot/tool-dev/setup` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_SETUP_GATES` | no change | External `syspilot/tool-dev/setup` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_SETUP_HANDOFF` | no change | External `syspilot/tool-dev/setup` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_SETUP_INSTALLATION` | no change | External `syspilot/tool-dev/setup` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_SETUP_NAMING` | no change | External `syspilot/tool-dev/setup` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_SETUP_ONTOLOGY` | no change | External `syspilot/tool-dev/setup` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_SETUP_SCRIPT` | no change | External `syspilot/tool-dev/setup` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_SETUP_TOOLS` | no change | External `syspilot/tool-dev/setup` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_SETUP_UPDATES` | no change | External `syspilot/tool-dev/setup` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_TECHNICAL_WRITER` | no change | External `syspilot/tool-dev/actors/technical_writer` link target unchanged (out of scope). | `286f786` |
| `REQ_TD_TESTER` | no change | External `syspilot/tool-dev/actors/tester` link target unchanged (out of scope). | `286f786` |
| `REQ_UPDATE_CONTRACT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `REQ_UPDATE_CONTRACT_APPLY` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `REQ_UPDATE_CONTRACT_APPLY_HISTORY` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `REQ_UPDATE_CONTRACT_APPLY_MIGRATE` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `REQ_UPDATE_CONTRACT_DELTA` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `REQ_UPDATE_CONTRACT_DELTA_DECISIONS` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `REQ_UPDATE_CONTRACT_DELTA_GATE` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `9afcbef` |
| `REQ_UPDATE_CONTRACT_DELTA_INVENTORY` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `REQ_UPDATE_CONTRACT_DELTA_SOURCES` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `REQ_UPDATE_CONTRACT_DELTA_UNTAGGED` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `REQ_UPDATE_CONTRACT_DELTA_UNTAGGED_RECORD` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `9afcbef` |
| `REQ_UPDATE_CONTRACT_GOVERNING_PAIR` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `REQ_UPDATE_CONTRACT_GOVERNING_PAIR_HOLD` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `REQ_UPDATE_CONTRACT_GOVERNING_PAIR_WRITE_HOLD` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `9afcbef` |
| `REQ_UPDATE_CONTRACT_VERIFY` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `REQ_UPDATE_CONTRACT_VERIFY_INHERITED` | added | Atomic split `req` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `US_ACTOR_MODEL` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `US_CHANGE_CONTRACT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `US_CONTRACT_DOCUMENTS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `US_CONTRACT_STATISTICS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `US_FLIGHT_PROFILES` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `US_GEN_ADMIN` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/admin`. | `e92990f` |
| `US_GEN_ARCHITECT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/architect`. | `e92990f` |
| `US_GEN_CHANGE_CONTRACT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `US_GEN_CONTRACT_DOCUMENTS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `US_GEN_CONTRACT_STATISTICS` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `US_GEN_DEVELOPER` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/developer`. | `e92990f` |
| `US_GEN_PROCESS_MAINTENANCE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `US_GEN_PROFILE_GENERIC` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/profile`. | `e92990f` |
| `US_GEN_PROJECT_MANAGER` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/project_manager`. | `e92990f` |
| `US_GEN_QUALITY` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/quality`. | `e92990f` |
| `US_GEN_RELEASE_CONTRACT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `US_GEN_RESEARCH` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/research`. | `e92990f` |
| `US_GEN_TECHNICAL_WRITER` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/technical_writer`. | `e92990f` |
| `US_GEN_TESTER` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/tester`. | `e92990f` |
| `US_PROCESS_MAINTENANCE` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `US_RELEASE_CONTRACT` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `US_SETUP` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_ACTOR_MODEL_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `VC_ACTOR_MODEL_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `VC_ACTOR_MODEL_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `VC_ACTOR_MODEL_KERNEL_1` | added | Atomic split `vc` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `VC_ACTOR_MODEL_STYLE_1` | added | Atomic split `vc` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `VC_ACTOR_SKILLS_LINKS_1` | added | Atomic split `vc` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `VC_ACTOR_SKILLS_OPTIONAL_REFS_1` | added | Atomic split `vc` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `VC_ACTOR_SKILLS_PLACEMENT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `VC_ACTOR_SKILLS_PLACEMENT_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `VC_ACTOR_SKILLS_SIBLING_LOOKUP_1` | added | Atomic split `vc` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `VC_ACTOR_WORKTREES_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `VC_ACTOR_WORKTREES_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `VC_ACTOR_WORKTREES_CREW_1` | added | Atomic split `vc` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `VC_ACTOR_WORKTREES_LAB_1` | added | Atomic split `vc` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `VC_ACTOR_WORKTREES_MUTEX_1` | added | Atomic split `vc` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `VC_ACTOR_WORKTREES_MUTEX_DESC_1` | added | Atomic split `vc` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `VC_ACTOR_WORKTREES_STALE_BUFFER_1` | added | Atomic split `vc` in `syspilot/core/actors/actor_model`. | `e92990f` |
| `VC_CHANGE_CLOSURE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_CLOSURE_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_CLOSURE_PUSH_1` | added | Atomic split `vc` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_CONTRACT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_CONTRACT_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_CONTRACT_CREW_NO_SELF_LOCK_1` | added | Atomic split `vc` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_CONTRACT_DESIGN_REVIEW_1` | added | Atomic split `vc` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_CONTRACT_LOOKBACK_1` | added | Atomic split `vc` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_CONTRACT_MODE_1` | added | Atomic split `vc` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_CONTRACT_RELEASE_BOUNDARY_1` | added | Atomic split `vc` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_CONTRACT_TOPOLOGY_1` | added | Atomic split `vc` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_VERIFICATION_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_VERIFICATION_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/change_contract`. | `9afcbef` |
| `VC_CHANGE_VERIFICATION_AUTOMATION_1` | added | Atomic split `vc` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CHANGE_VERIFICATION_IMPACT_1` | added | Atomic split `vc` in `syspilot/core/contracts/change_contract`. | `e92990f` |
| `VC_CONTRACT_DOCUMENTS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_DOCUMENTS_INTENT_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_DOCUMENTS_OPENING_LINK_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_DOCUMENTS_SINGLE_SOURCE_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_GOALS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_GOALS_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `9afcbef` |
| `VC_CONTRACT_GOALS_ADMIN_CLOSURE_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_GOALS_HANDOFF_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_GOALS_REOPEN_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_GOALS_STATES_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_HANDLING_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_HANDLING_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_HANDLING_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_HANDLING_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_HANDLING_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_HANDLING_6` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_STATE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_STATE_FINDINGS_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_STATE_MAX_ROUNDS_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_STATISTICS_CLOSURE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `VC_CONTRACT_STATISTICS_RECORD_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `VC_CONTRACT_STATISTICS_RECORD_LIMITS_1` | added | Atomic split `vc` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `VC_CONTRACT_STATISTICS_RECORD_PHASE_1` | added | Atomic split `vc` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `VC_CONTRACT_STATISTICS_SKILL_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `VC_CONTRACT_STATISTICS_SKILL_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `VC_CONTRACT_STATISTICS_SKILL_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `VC_CONTRACT_STATISTICS_SKILL_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `VC_CONTRACT_STATISTICS_SKILL_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `VC_CONTRACT_TWO_PART_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_TWO_PART_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_CONTRACT_TWO_PART_JARVIS_FILES_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_FLIGHT_PROFILE_MANIFEST_1` | added | Atomic split `vc` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `VC_FLIGHT_PROFILE_PACKAGE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `VC_FLIGHT_PROFILE_PACKAGE_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `VC_FLIGHT_PROFILE_PACKAGE_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `VC_FLIGHT_PROFILE_SINGLE_SELECTION_1` | added | Atomic split `vc` in `syspilot/core/flight-profiles/flight_profiles`. | `e92990f` |
| `VC_GEN_ADMIN_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/admin`. | `e92990f` |
| `VC_GEN_ADMIN_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/admin`. | `e92990f` |
| `VC_GEN_ADMIN_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/admin`. | `e92990f` |
| `VC_GEN_ADMIN_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/admin`. | `e92990f` |
| `VC_GEN_ARCHITECT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/architect`. | `e92990f` |
| `VC_GEN_ARCHITECT_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/architect`. | `e92990f` |
| `VC_GEN_CHANGE_CLOSURE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CHANGE_CLOSURE_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CHANGE_CLOSURE_PUSH_1` | added | Atomic split `vc` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CHANGE_CONTRACT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CHANGE_CONTRACT_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CHANGE_CONTRACT_CREW_NO_SELF_LOCK_1` | added | Atomic split `vc` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CHANGE_CONTRACT_DESIGN_REVIEW_1` | added | Atomic split `vc` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CHANGE_CONTRACT_LOOKBACK_1` | added | Atomic split `vc` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CHANGE_CONTRACT_MODE_1` | added | Atomic split `vc` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CHANGE_CONTRACT_RELEASE_BOUNDARY_1` | added | Atomic split `vc` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CHANGE_CONTRACT_TOPOLOGY_1` | added | Atomic split `vc` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CHANGE_VERIFICATION_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CHANGE_VERIFICATION_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/change_contract`. | `9afcbef` |
| `VC_GEN_CHANGE_VERIFICATION_AUTOMATION_1` | added | Atomic split `vc` in `syspilot/generic/contracts/change_contract`. | `e92990f` |
| `VC_GEN_CODING_GUIDELINES_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/scaffold/coding_guidelines`. | `e92990f` |
| `VC_GEN_CODING_GUIDELINES_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/scaffold/coding_guidelines`. | `e92990f` |
| `VC_GEN_CONTRACT_DOCUMENTS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_DOCUMENTS_INTENT_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_DOCUMENTS_OPENING_LINK_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_DOCUMENTS_SINGLE_SOURCE_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_GOALS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_GOALS_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `9afcbef` |
| `VC_GEN_CONTRACT_GOALS_ADMIN_CLOSURE_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_GOALS_HANDOFF_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_GOALS_REOPEN_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_GOALS_STATES_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_HANDLING_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/instructions/contract_handling`. | `e92990f` |
| `VC_GEN_CONTRACT_HANDLING_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/instructions/contract_handling`. | `e92990f` |
| `VC_GEN_CONTRACT_HANDLING_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/instructions/contract_handling`. | `e92990f` |
| `VC_GEN_CONTRACT_HANDLING_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/instructions/contract_handling`. | `e92990f` |
| `VC_GEN_CONTRACT_HANDLING_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/instructions/contract_handling`. | `e92990f` |
| `VC_GEN_CONTRACT_HANDLING_6` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/instructions/contract_handling`. | `e92990f` |
| `VC_GEN_CONTRACT_STATE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_STATE_FINDINGS_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_STATE_MAX_ROUNDS_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_STATISTICS_CLOSURE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `VC_GEN_CONTRACT_STATISTICS_RECORD_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `VC_GEN_CONTRACT_STATISTICS_RECORD_LIMITS_1` | added | Atomic split `vc` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `VC_GEN_CONTRACT_STATISTICS_RECORD_PHASE_1` | added | Atomic split `vc` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `VC_GEN_CONTRACT_STATISTICS_SKILL_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `VC_GEN_CONTRACT_STATISTICS_SKILL_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `VC_GEN_CONTRACT_STATISTICS_SKILL_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `VC_GEN_CONTRACT_STATISTICS_SKILL_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `VC_GEN_CONTRACT_STATISTICS_SKILL_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `VC_GEN_CONTRACT_TWO_PART_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_TWO_PART_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_CONTRACT_TWO_PART_JARVIS_FILES_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_DEVELOPER_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/developer`. | `e92990f` |
| `VC_GEN_DEVELOPER_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/developer`. | `e92990f` |
| `VC_GEN_DEVELOPER_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/developer`. | `e92990f` |
| `VC_GEN_MODEL_CONSIDERATIONS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_MODEL_CONSIDERATIONS_APPLY_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_MODEL_CONSIDERATIONS_BOUNDARY_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_MODEL_CONSIDERATIONS_MIN_INDEX_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_MODEL_CONSIDERATIONS_SELECTION_1` | added | Atomic split `vc` in `syspilot/generic/contracts/contract_documents`. | `e92990f` |
| `VC_GEN_PROCESS_MAINTENANCE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `VC_GEN_PROCESS_MAINTENANCE_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `VC_GEN_PROCESS_MAINTENANCE_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `VC_GEN_PROCESS_MAINTENANCE_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `VC_GEN_PROCESS_MAINTENANCE_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `VC_GEN_PROCESS_MAINTENANCE_AUTHORITY_1` | added | Atomic split `vc` in `syspilot/generic/contracts/process_maintenance`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_MIGRATION_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/migration_contract`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_MIGRATION_ESCALATION_1` | added | Atomic split `vc` in `syspilot/generic/contracts/migration_contract`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_MIGRATION_GATES_1` | added | Atomic split `vc` in `syspilot/generic/contracts/migration_contract`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_MIGRATION_MAP_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/migration_map`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_MIGRATION_MAP_CONTRACT_1` | added | Atomic split `vc` in `syspilot/generic/skills/migration_map`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_MIGRATION_MAP_REQUIRE_DONE_1` | added | Atomic split `vc` in `syspilot/generic/skills/migration_map`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_MIGRATION_MAP_TRANSITIONS_1` | added | Atomic split `vc` in `syspilot/generic/skills/migration_map`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_MIGRATION_MAP_WAVES_1` | added | Atomic split `vc` in `syspilot/generic/skills/migration_map`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_MIGRATION_RECORDS_1` | added | Atomic split `vc` in `syspilot/generic/contracts/migration_contract`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_PACKAGE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/profile`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_PACKAGE_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/profile`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_RETRO_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/retro`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_RETRO_BOUNDARY_1` | added | Atomic split `vc` in `syspilot/generic/skills/retro`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_RETRO_COMPACT_1` | added | Atomic split `vc` in `syspilot/generic/skills/retro`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_RETRO_GIT_1` | added | Atomic split `vc` in `syspilot/generic/skills/retro`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_SEEDS_1` | added | Atomic split `vc` in `syspilot/generic/profile`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_SETUP_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/setup`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_SETUP_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/setup`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_SETUP_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/setup`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_SETUP_ACTORS_1` | added | Atomic split `vc` in `syspilot/generic/setup`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_SETUP_PLAN_1` | added | Atomic split `vc` in `syspilot/generic/setup`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_SETUP_RESOURCES_1` | added | Atomic split `vc` in `syspilot/generic/setup`. | `e92990f` |
| `VC_GEN_PROFILE_GENERIC_UPDATE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/update_contract`. | `e92990f` |
| `VC_GEN_PROJECT_MANAGER_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/project_manager`. | `e92990f` |
| `VC_GEN_PROJECT_MANAGER_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/project_manager`. | `e92990f` |
| `VC_GEN_QUALITY_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/scaffold/coding_guidelines`. | `e92990f` |
| `VC_GEN_QUALITY_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/scaffold/coding_guidelines`. | `e92990f` |
| `VC_GEN_QUALITY_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/scaffold/coding_guidelines`. | `e92990f` |
| `VC_GEN_QUALITY_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/scaffold/coding_guidelines`. | `e92990f` |
| `VC_GEN_RELEASE_AUTHORIZATION_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_CLOSURE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_CLOSURE_BACKMERGE_1` | added | Atomic split `vc` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_CONTRACT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_CONTRACT_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_CONTRACT_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_CONTRACT_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_CONTRACT_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_CONTRACT_DEFECTS_1` | added | Atomic split `vc` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_CONTRACT_DOCS_OWNER_1` | added | Atomic split `vc` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_CONTRACT_GENERIC_BOUNDARY_1` | added | Atomic split `vc` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_CONTRACT_USER_GATES_1` | added | Atomic split `vc` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_INVENTORY_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_INVENTORY_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_INVENTORY_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_PREFLIGHT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_PREFLIGHT_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_PUBLICATION_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_PUBLICATION_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_PUBLICATION_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_PUBLICATION_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_PUBLICATION_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_PUBLICATION_DIRTY_CHECKOUT_1` | added | Atomic split `vc` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_PUBLICATION_SINGLE_BRANCH_1` | added | Atomic split `vc` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_RECORD_REVIEW_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_RECORD_REVIEW_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_REVALIDATION_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_REVALIDATION_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_REVALIDATION_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_REVALIDATION_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_REVALIDATION_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_VERSION_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_VERSION_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_VERSION_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_VERSION_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RELEASE_VERSION_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/contracts/release_contract`. | `e92990f` |
| `VC_GEN_RESEARCH_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/research`. | `e92990f` |
| `VC_GEN_RESEARCH_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/research`. | `e92990f` |
| `VC_GEN_SETUP_STATISTICS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/skills/contract_statistics`. | `e92990f` |
| `VC_GEN_TECHNICAL_WRITER_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/technical_writer`. | `e92990f` |
| `VC_GEN_TECHNICAL_WRITER_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/technical_writer`. | `e92990f` |
| `VC_GEN_TESTER_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/tester`. | `e92990f` |
| `VC_GEN_TESTER_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/tester`. | `e92990f` |
| `VC_GEN_TESTER_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/tester`. | `e92990f` |
| `VC_GEN_TESTER_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/generic/actors/tester`. | `e92990f` |
| `VC_MODEL_CONSIDERATIONS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_MODEL_CONSIDERATIONS_APPLY_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_MODEL_CONSIDERATIONS_MIN_INDEX_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_MODEL_CONSIDERATIONS_SELECTION_1` | added | Atomic split `vc` in `syspilot/core/contracts/contract_documents`. | `e92990f` |
| `VC_PROCESS_MAINTENANCE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `VC_PROCESS_MAINTENANCE_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `VC_PROCESS_MAINTENANCE_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `VC_PROCESS_MAINTENANCE_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `VC_PROCESS_MAINTENANCE_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `VC_PROCESS_MAINTENANCE_AUTHORITY_1` | added | Atomic split `vc` in `syspilot/core/contracts/process_maintenance`. | `e92990f` |
| `VC_RELEASE_AUTHORIZATION_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_CLOSURE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_CLOSURE_BACKMERGE_1` | added | Atomic split `vc` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_CONTRACT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_CONTRACT_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_CONTRACT_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_CONTRACT_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_CONTRACT_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_CONTRACT_DEFECTS_1` | added | Atomic split `vc` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_CONTRACT_DOCS_OWNER_1` | added | Atomic split `vc` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_CONTRACT_GENERIC_BOUNDARY_1` | added | Atomic split `vc` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_CONTRACT_USER_GATES_1` | added | Atomic split `vc` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_INVENTORY_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_INVENTORY_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_INVENTORY_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_PREFLIGHT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_PREFLIGHT_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_PUBLICATION_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_PUBLICATION_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_PUBLICATION_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_PUBLICATION_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_PUBLICATION_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_PUBLICATION_DIRTY_CHECKOUT_1` | added | Atomic split `vc` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_PUBLICATION_SINGLE_BRANCH_1` | added | Atomic split `vc` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_RECORD_REVIEW_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_RECORD_REVIEW_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_REVALIDATION_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_REVALIDATION_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_REVALIDATION_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_REVALIDATION_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_REVALIDATION_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_VERSION_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_VERSION_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_VERSION_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_VERSION_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_RELEASE_VERSION_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/contracts/release_contract`. | `e92990f` |
| `VC_SETUP_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_BOOTSTRAP_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_BOOTSTRAP_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_CONTINUATION_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_CONTINUATION_11` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_CONTINUATION_13` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_CONTINUATION_14` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_CONTINUATION_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_CONTINUATION_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_CONTINUATION_6` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_CONTINUATION_7` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_CONTINUATION_8` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_CONTINUATION_9` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_CORE_PIN_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_JARVIS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_JARVIS_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_JARVIS_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_JARVIS_5` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_JARVIS_6` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_SOURCE_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_SOURCE_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_SOURCE_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_SOURCE_4` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_SOURCE_PREREQS_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_STAGE2_CONTRACT_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/setup`. | `e92990f` |
| `VC_SETUP_STATISTICS_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/skills/contract_statistics`. | `e92990f` |
| `VC_TD_MODEL_CONSIDERATIONS_1` | no change | External `syspilot/tool-dev/contracts/contract_documents` link target unchanged (out of scope). | `286f786` |
| `VC_UPDATE_CONTRACT_1` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/update`. | `9afcbef` |
| `VC_UPDATE_CONTRACT_2` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `VC_UPDATE_CONTRACT_3` | modified | Refactored to `syspilot.need-authoring` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `VC_UPDATE_CONTRACT_APPLY_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `VC_UPDATE_CONTRACT_APPLY_HISTORY_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `VC_UPDATE_CONTRACT_APPLY_MIGRATE_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `VC_UPDATE_CONTRACT_DELTA_DECISIONS_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `VC_UPDATE_CONTRACT_DELTA_GATE_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `9afcbef` |
| `VC_UPDATE_CONTRACT_DELTA_INVENTORY_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `VC_UPDATE_CONTRACT_DELTA_SOURCES_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `VC_UPDATE_CONTRACT_DELTA_UNTAGGED_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `VC_UPDATE_CONTRACT_DELTA_UNTAGGED_RECORD_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `9afcbef` |
| `VC_UPDATE_CONTRACT_GOVERNING_PAIR_HOLD_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `VC_UPDATE_CONTRACT_GOVERNING_PAIR_WRITE_HOLD_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `9afcbef` |
| `VC_UPDATE_CONTRACT_STRUCTURE` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `VC_UPDATE_CONTRACT_VERIFY_INHERITED_1` | added | Atomic split `vc` in `syspilot/core/lifecycle/update`. | `e92990f` |
| `AC_SETUP_3` | modified | Directly identified outside `AREA_CORE`/`AREA_GENERIC` depth-3 union (`validates` `US_TD_PROFILE_TOOL_DEV`); lives in `syspilot/core/lifecycle/setup`, refactored to `Given/when/then`. | `7f399c3` |
| `AC_SETUP_4` | modified | Directly identified outside `AREA_CORE`/`AREA_GENERIC` depth-3 union (`validates` `US_TD_PROFILE_TOOL_DEV`); lives in `syspilot/core/lifecycle/setup`, refactored to `Given/when/then`. | `7f399c3` |
| `docs/syspilot/core/` (`9` content `.rst` files; `6` `index.rst` untouched) | modified | All content specs refactored (`30` total `.rst` files across `core/` and `generic/`). | `9afcbef` |
| `docs/syspilot/generic/` (`21` content `.rst` files; `6` `index.rst` untouched) | modified | All content specs refactored (`30` total `.rst` files across `core/` and `generic/`). | `e92990f` |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Atomic EARS split without sibling `specializes` | Each multi-obligation `req` kept its original ID for the primary obligation and moved independent obligations into suffixed `REQ_*_<QUALIFIER>` siblings implementing the same `story` with zero sibling `specializes` links; specialized existing `vc`s were re-targeted to the split `req` they actually verify (keeping every existing Need ID and all external link targets intact). | `7f399c3` |
| Keep structured field/table schemas cohesive | Manifest keys (`profile.toml`), statistics record columns, and Contract Goal tables remain concise lists inside one single-`shall` `req` instead of over-splitting individual fields into micro-requirements. | `7f399c3` |
| Preserve abstract Core `:realized_by:` boundary and fix dangling inline ID | Left the 26 abstract Core `req`s without local working-copy `:realized_by:` paths; fixed pre-existing dangling inline ref `REQ_GEN_SETUP_ADMIN_TRANSFER` -> `REQ_SETUP_ADMIN_TRANSFER` in `docs/syspilot/generic/actors/admin.rst`; removed hardcoded `tests/test_flight_profiles.py` from `VC_GEN_PROFILE_GENERIC_MIGRATION_MAP_1`. | `7f399c3` |
| Semantic atomicity and authoritative-source delegation (`need_authoring.rst` model) | Replaced all bulleted multi-duty `req`s (`0` remaining) and delegated fixed file/table/template structures to their shipped authoritative files (`profiles/...` via `:realized_by:` on Generic and prose pointers on Core, without adding `design` directives absent from Syspilot's 7-type ontology); every independently fail-able obligation now sits in its own short single-`shall` EARS `req` with matching `vc` and zero sibling `specializes`. | `e92990f` |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| Input (User/PM, 2026-12-30): follow `syspilot.need-authoring` (`C:\workspace\actor-context\syspilot\skills\syspilot.need-authoring\SKILL.md`) strictly — read the full `SKILL.md` before editing or reviewing. | Single authoring/review standard for the showcase refactor. | `724876c` |
| Input (PM, 2026-12-30): preserve all existing Need IDs and link targets; when splitting a bundled multi-obligation `req`, keep the original ID for the primary obligation, add suffixed IDs (`REQ_..._<QUALIFIER>`) implementing the same `story` with matching `vc`s (`:verifies:`), and do **not** link sibling `req`s with `specializes` (`specializes` is strictly concrete → general). | Keeps `profiles/`, `.github/skills/`, `docs/syspilot/documentation/index.rst`, `docs/syspilot/tool-dev/`, and `tests/` untouched and 100% disjoint from parallel `Crew2`. | `724876c` |
| Input (PM, 2026-12-30): `unattended` mode — Quality records `USER REVIEW REQUIRED` and leaves `User Validation` `open` (no integration/push) once all technical Goals pass. | User is away ~3–4 hours and will review the diff on return. | `724876c` |
| User authorization (2026-12-30, relayed by Project Manager): one targeted Round 6 after the escalation at `9a57d93`, strictly for the two open findings in `docs/syspilot/core/lifecycle/update.rst`. Restore the shipped-content default with prescribed substitutions in `REQ_UPDATE_CONTRACT_APPLY` and the comparable-conditions requirement in `REQ_UPDATE_CONTRACT_VERIFY_INHERITED` and its VC. Split `REQ_UPDATE_CONTRACT_DELTA`, `REQ_UPDATE_CONTRACT_DELTA_UNTAGGED`, and `REQ_UPDATE_CONTRACT_GOVERNING_PAIR_HOLD` into atomic obligations with matching VCs and no sibling `specializes` links. | No broader rework or additional review round is authorized. On the corrected baseline, Tester@Crew1 runs a fresh strict docs build and the full 96-test suite; Quality@Crew1 then performs the bounded Round-6 check and presents the outcome for direct User Validation. | `9a57d93` (escalation) |

### Design Review

| Suggestion | Drops | Architect decision | Reason | Commit |
|---|---|---|---|---|
| none | — | accept | Spec-only refactor with cohesive schemas and no code changes; no simpler alternative needed. | `57999d6` |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| Repository diff boundary (`724876c..HEAD`) | no change | `git diff --stat 724876c..HEAD` lists 31 files: 30 `.rst` files under `docs/syspilot/core/` and `docs/syspilot/generic/` plus this Contract; zero files outside those paths changed. | `57999d6` |
| Docs build & ontology (`docs/conf.py`, `docs/docs-build.py`, `docs/requirements.txt`) | no change | Zero references to `core/`/`generic/` Need IDs, counts, or file lists; `docs/conf.py` and `docs/requirements.txt` are untouched, and strict build/schema checks passed at `57999d6` (`0` warnings, `754` Needs). | `57999d6` |
| Workflows (`.github/workflows/release.yml`, `.github/workflows/pages.yml`) | no infrastructure change | Neither workflow directly pins `core/`/`generic/` paths or Need IDs. Both build the changed specification sources through the existing docs command; a future Release Contract owns the protected-input assessment for its candidate. | `57999d6` |
| Tests, scripts & skills (`tests/`, `scripts/`, `.github/`) | no change | Only two Need IDs from `docs/syspilot/generic/` are pinned outside the spec trees (`REQ_GEN_PROFILE_GENERIC_RETRO` in `tests/test_flight_profiles.py` and `.github/skills/syspilot.retro/SKILL.md`; `REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP` in `tests/test_flight_profiles.py`), and both `:id:` definitions remain intact. `tests/test_ontology_and_needs_graph.py` reads `AREA_CORE`/`AREA_GENERIC` dynamically from `docs/_build/html/needs.json`. | `57999d6` |
| Contract-Markdown parsers & runtime topologies | no change | No Contract template, instruction, skill, or profile file changed; `contract_stats.py` and all three runtime topologies (main checkout, `<repo>.worktrees/<Crew>`, external `jarvis.actors.folder`) are unaffected. | `57999d6` |
| Parallel crew isolation (`Crew2`) | no change | Zero shared closed-world test inventories, profile manifests, or workflow files were touched. | `57999d6` |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | `python docs/test_docs_build.py -v` | Passed (`4/4 OK`, `0.008s`). | `7f399c3` |
| Architect | `python docs/docs-build.py clean && git diff --check` | Passed (`0` warnings, `0` schema warnings, all 5 `sphinx-needs` warning checks passed, `734` total Needs, `git diff --check` clean). | `7f399c3` |
| Architect | `python -m unittest tests/test_ontology_and_needs_graph.py -v` | Passed (`10/10 OK`, `20.528s`). | `7f399c3` |
| Architect | Python `syspilot.need-authoring` & integrity audit over `docs/_build/html/needs.json` | Passed (`327` existing IDs preserved, `0` missing, `113` added, `0` strict audit issues across all `440` `core/`+`generic/` Needs, `0` new outgoing `specializes`, `0` broken external links, `0` broken `:realized_by:` paths, `0` unresolved inline Need IDs). | `7f399c3` |
| Quality | Re-ran the two recorded Impact queries and compared dispositions, baseline source IDs, changed paths, and `git diff --check` against `724876c`. | Reproduced 269 and 224 IDs (477 unique), all dispositioned; only `AC_SETUP_3` and `AC_SETUP_4` are direct-only Need rows. All 327 existing IDs remain, 113 added, and all added requirements have a VC backlink. Changed paths are limited to the two specification trees and this Contract; whitespace check passed. | `f4b949d` |
| Quality | MECE `same-document` and Trace `both`, depth 1, on each of the 479 recorded Need IDs using the active ontology and built per-ID data. | MECE: 431 distinct peers, 58 subjects without comparable peers, no structured coverage claims or structural findings. Trace: 578 distinct neighborhood IDs, 861 distinct named edges, no unresolved targets. These structural checks do not prove semantic coverage or link meaning; baseline/source comparison found the defects below. Remaining semantic coverage is not approved. | `f4b949d` |
| Architect | `python docs/docs-build.py clean && git diff --check` and strict `syspilot.need-authoring` audit over `docs/_build/html/needs.json` (Round-1 rework) | Passed (`0` warnings, `0` schema warnings, all 5 `sphinx-needs` warning checks passed, `327` baseline IDs intact, `0` missing, `129` added, `456` `core/`+`generic/` Needs, `750` total, `0` audit issues, `0` new outgoing `specializes`, `git diff --check` clean). | `a3ca6d4` |
| Quality | Re-ran Impact, MECE (`same-document`), and Trace (`both`, depth 1) for the updated baseline; compared both profiles' revisions with the Round-1 findings and governing clauses. | Impact: 277 and 232 IDs, 493 unique and fully dispositioned, plus the same two direct-only Need rows. MECE: 495 subjects, 447 distinct peers, 58 subjects without comparable peers, no structured coverage claims or structural findings. Trace: 594 distinct neighborhood IDs, 877 distinct named edges, no unresolved targets; all added requirements have a VC backlink. Verified the three Round-1 corrections in both profiles; structural checks do not prove semantic completeness or exclusivity. Baseline diff whitespace check passed. | `7c22333` |
| Architect | `python docs/docs-build.py clean && git diff --check` and strict `syspilot.need-authoring` audit over `docs/_build/html/needs.json` (Round-2 rework) | Passed (`0` warnings, `0` schema warnings, all 5 `sphinx-needs` warning checks passed, `327` baseline IDs intact, `0` missing, `133` added, `460` `core/`+`generic/` Needs, `754` total, `0` audit issues, `git diff --check` clean). | `57999d6` |
| Architect | `python docs/docs-build.py clean && git diff --check`, semantic/structural audit, and `python -m unittest tests/test_ontology_and_needs_graph.py -v` (Round-4 semantic atomicity pass) | Passed (`0` warnings, `0` schema warnings, all 5 `sphinx-needs` warning checks passed, `327` baseline IDs intact, `0` missing, `277` added, `604` `core/`+`generic/` Needs, `898` total, `0` bullet-list `req`s, `0` audit issues, `0` new outgoing `specializes`, `0` broken `:realized_by:`, `0` unresolved inline IDs, `10/10` graph tests OK, `git diff --check` clean). | `e92990f` |
| Architect | `python docs/docs-build.py clean && git diff --check` and strict audit (targeted Round-6 `update.rst` fix) | Passed (`0` warnings, `0` schema warnings, all 5 `sphinx-needs` warning checks passed, `327` baseline IDs intact, `0` missing, `283` added, `610` `core/`+`generic/` Needs, `904` total, `0` audit issues, `git diff --check` clean). | `9afcbef` |
| Quality | Re-ran Impact, MECE (`same-document`), and Trace (`both`, depth 1) and reviewed the Round-2 diff against both findings. | Impact: 279 and 234 IDs, 497 unique and fully dispositioned, plus the same two direct-only Need rows. MECE: 499 subjects, 451 distinct peers, 58 subjects without comparable peers, no structured coverage claims or structural findings. Trace: 598 distinct neighborhood IDs, 881 distinct named edges, no unresolved targets; all added requirements have a VC backlink. Semantic re-check confirmed separate administrative completion and final closure checks, and one checker-routing rule per profile. Scope and whitespace checks passed. Full suite remains an Acceptance Testing gate. | `77a33e1` |
| Developer | `git diff --name-only 724876c..HEAD` filtered outside `docs/syspilot/core/`, `docs/syspilot/generic/`, and this Contract | Empty (`0` out-of-scope files); no code or template changes required, so `Implementation` is reasoned `n/a` (per `Developer.md`). | `e9fa2ba` |
| Technical Writer | Verified `git diff --name-only 724876c..HEAD` boundary, `docs/syspilot/documentation/index.rst` (`16` `DOC_*` Needs unchanged in `### Impact`), and `REQ_*` references across `docs/change-contract.md`, `docs/namingconventions.md`, and `profiles/*/skills/` | `0` out-of-scope files; all referenced IDs (`REQ_CONTRACT_GOALS`, `REQ_CONTRACT_HANDLING`, `REQ_GEN_CONTRACT_DOCUMENTS`, `REQ_CONTRACT_STATISTICS_*`, `REQ_GEN_PROFILE_GENERIC_RETRO`, `REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP`) remain intact; `User Documentation` and `Example Sync` are reasoned `n/a`. | `9effb77` |
| Tester | `git diff --name-only/check 724876c..HEAD`, `python docs\docs-build.py clean`, `python docs\test_docs_build.py -v`, `python -m unittest discover -s tests -v`, and independent black-box audit of `docs/_build/html/needs.json` vs `724876c` (plus spot-check of Round-1/Round-2 reworked Needs and VCs) | Passed: `31` changed files (`9` `core/`, `21` `generic/`, this Contract), `0` out-of-scope, `git diff --check` exit `0`; strict docs build `122` sources, `0` warnings, `0` schema warnings, all 5 `sphinx-needs` checks passed (`754` total Needs, `460` in `core/`+`generic/`); `test_docs_build.py` `4/4 OK` (`0.008s`); full suite `96/96 OK` (`60.887s`, `0` skips); `327` baseline IDs preserved (`0` missing), `133` added, `0` added `req`s missing `verifies`/`implements`, `0` new/removed `specializes`, `0` `req`s with `shall` count != `1`, `0` `story` issues, `0` `vc` verbatim duplicates, `0` unresolved whole-token Need IDs, both pinned generic IDs present, and all 6 regex-flagged `ac`s confirmed valid `Given/when/then` (multiline/extra-clause). | `47b7da4` |
| Quality | Compared the tested tree with the handoff and walked through negative cases against the governing and Generic Markdown Contract definitions and the reworked VCs. | Only this Contract changed after the suite baseline. A logged Round-3 look-back without revising findings fails the review rule; a terminal administrative Goal marked done before prior checks or without recorded evidence fails even if the final status table looks complete. These were document walkthroughs, not live Contract or release executions. | `0f7d19f` |
| Tester | Round-6 revalidation on `77a64b8` (`9afcbef` baseline): `git diff --name-only/check 724876c..HEAD`, `python docs\docs-build.py clean`, `python docs\test_docs_build.py -v`, `python -m unittest discover -s tests -v`, independent black-box audit of `docs/_build/html/needs.json` vs `724876c`, and inspection of the 8 Round-5/Round-6 `update.rst` REQs and matching VCs | Passed: `31` changed files (`9` `core/`, `21` `generic/`, this Contract), `0` out-of-scope, `git diff --check` exit `0`; strict docs build `122` sources, `0` warnings, `0` schema warnings, all 5 `sphinx-needs` checks passed (`904` total Needs, `610` in `core/`+`generic/`); `test_docs_build.py` `4/4 OK` (`0.033s`); full suite `96/96 OK` (`150.257s`, `0` skips); `327` baseline IDs preserved (`0` missing), `283` added, `0` added `req`s missing `verifies`/`implements`, `0` added/new `specializes`, `0` bullet-list `req`s, `0` `req`s with `shall` != `1`, `0` `story` issues, `0` unresolved whole-token Need IDs, both pinned generic IDs present; all 3 Round-5 conjunction splits (`DELTA`/`_GATE`, `DELTA_UNTAGGED`/`_RECORD`, `GOVERNING_PAIR_HOLD`/`_WRITE_HOLD`), `APPLY` shipped-content default, and `VERIFY_INHERITED` comparable-conditions safeguard verified with matching VCs. | `77a64b8` |

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 6 | — | User Validation | User | Accepted the verified outcome at `e448797` in the direct validation form on 2026-12-30; Project Manager independently relayed the User's acceptance in their chat. | `e448797` |
| 6 | — | Architecture & Specification | Quality | Approved the authorized bounded recheck. Separate VCs now independently reject missing delta approval despite a complete record, an incomplete untagged pin record despite approval, and edits despite a recorded governing pair. The exact-target VC checks the shipped-content default with prescribed substitutions; a failure reproduced on the exact branch base under different conditions remains unconfirmed. The three new sibling requirements implement the same story, have matching VC backlinks, and have no `specializes` link. No new semantic review outside the authorized Update findings. | `9afcbef` |
| 6 | — | Acceptance Testing | Quality | Approved fresh strict docs and schema checks (zero warnings), build tests (4/4), and full suite (96/96, no skips) on `77a64b8`; only this Contract changed after that baseline. Impact reproduced 375 Core and 296 Generic IDs (647 distinct, all dispositioned), plus two direct-only Needs. MECE `same-document`: 649 subjects, 602 distinct peers, 57 subjects without peers, no structured coverage claims or structural findings. Trace `both`, depth 1: 748 distinct neighborhood IDs and 1,038 named edges without unresolved targets. These are structural checks and source walkthroughs, not live Update runs. | `840ac88` |
| 5 | major | Architecture & Specification | Architect | Round-4 atomicity finding remains open; its claimed resolution at `e92990f` is not accepted. Counterexample: `REQ_UPDATE_CONTRACT_DELTA` can have a complete baseline/pin/delta record but no User approval, or an approval entry with an incomplete record. `REQ_UPDATE_CONTRACT_DELTA_UNTAGGED` likewise joins authorization with pin disclosure, and `REQ_UPDATE_CONTRACT_GOVERNING_PAIR_HOLD` joins recording the binding with preventing edits. Their VCs do not remove the conjunctions. No bullets and one `shall` do not make separately fail-able duties atomic. Evidence is sufficient to block approval, not to clear the rest of the population. (resolved @ 9afcbef) | `e92990f` |
| 5 | major | Architecture & Specification | Architect | `REQ_UPDATE_CONTRACT_APPLY` dropped the baseline default of adopting shipped content with prescribed substitutions; applying recorded decisions against the exact target does not establish that default. `REQ_UPDATE_CONTRACT_VERIFY_INHERITED` and its VC also omit comparable conditions, so a reproduction on the right branch base under different conditions could be called inherited. Preserve and verify both baseline safeguards without expanding scope. (resolved @ 9afcbef) | `e92990f` |
| 5 | — | Architecture & Specification | Quality | Impact reproduced 369 Core IDs and 296 Generic IDs (641 distinct, all dispositioned), plus two direct-only Needs. MECE `same-document`: 643 subjects, 596 distinct peers, 57 subjects without comparable peers, no structured coverage claims or structural findings. Trace `both`, depth 1: 742 distinct neighborhood IDs, 1,032 named edges, no unresolved targets; all added requirements have a VC backlink. Structural results do not prove semantic atomicity or preservation. Round-5 limit reached; escalate without handing back. | `fcfd6d5` |
| 5 | — | Acceptance Testing | Quality | Reopened because the 96/96 suite was run before `e92990f` changed specification inputs. The updated strict build and 10 graph tests do not replace the required full-suite gate on the next Architecture-approved baseline. | `fcfd6d5` |
| 1 | major | Architecture & Specification | Architect | `REQ_CHANGE_CONTRACT_LOOKBACK` and `REQ_GEN_CHANGE_CONTRACT_LOOKBACK` retain commissioning and recording the Round-3 look-back but drop Quality's duty to revise findings in light of it; their matching VCs also omit that duty. The baseline and unchanged profile definitions require it. Preserve the duty and verify the resulting revision, not just the presence of a `Look-back:` row. (resolved @ a3ca6d4) | `7f399c3` |
| 1 | major | Architecture & Specification | Architect | `REQ_CONTRACT_GOALS_CLOSURE` and `REQ_GEN_CONTRACT_GOALS_CLOSURE` replace the baseline gate covering every non-`n/a` Goal **with an assigned checker** with a gate covering every non-`n/a` **checked Goal**; both matching `_GOALS_2` VCs use the same circular condition, which can exclude an open or done-but-unchecked Goal. Each Need also binds scope reopening and terminal closure to the `done` handoff trigger, although they have independent triggers. Restore the exact gate and test that a pending assigned check blocks closure; separate the independently triggered duties and their verification. (resolved @ a3ca6d4) | `7f399c3` |
| 1 | major | Architecture & Specification | Architect | `REQ_RELEASE_PUBLICATION_TOPOLOGY` and `REQ_GEN_RELEASE_PUBLICATION_TOPOLOGY` name root Admin and a clean checkout in single-branch mode but omit the explicit crew-to-root Publication handoff and the prohibition on stashing or discarding a dirty checkout. The baseline enforced both: naming the publisher and blocking if dirty do not require a responsibility transfer or prevent clearing existing changes to proceed. Preserve both safeguards and verify them independently of merge/push order. (resolved @ a3ca6d4) | `7f399c3` |
| 2 | major | Architecture & Specification | Architect | `REQ_CONTRACT_GOALS_CLOSURE` and `REQ_GEN_CONTRACT_GOALS_CLOSURE` now correctly block Contract closure while an assigned check is pending, but their `_GOALS_2` VCs still pass once all final statuses match, even if the `Checked by: —` Goal was marked done prematurely or has no traceable closure evidence. Baseline `REQ_CONTRACT_GOALS` and `REQ_GEN_CONTRACT_GOALS` required administrative completion only after prior active checks and with evidence in `## Records`. Preserve and verify that completion rule separately from final Contract closure. (resolved @ 57999d6) | `a3ca6d4` |
| 2 | major | Architecture & Specification | Architect | MECE overlap: the new `REQ_CONTRACT_GOALS_HANDOFF` and `REQ_GEN_CONTRACT_GOALS_HANDOFF` require direct `done`-to-checker routing and a User request in chat, but the same duties are still stated in `REQ_CONTRACT_HANDLING` and `REQ_GEN_CONTRACT_HANDLING` and repeated in their `_HANDLING_1` VCs. The Need Authoring general check assigns each obligation one home. Keep the routing and User presentation semantics in one authoritative Need and keep the committed-state protocol independently verifiable. (resolved @ 57999d6) | `a3ca6d4` |
| 3 | — | Architecture & Specification | Quality | Approved the Architecture & Specification Goal. Both Round-2 findings are resolved in both profiles; no findings remain open for this Goal. | `57999d6` |
| 1 | — | Infrastructure Impact | Quality | Approved after confirming the diff boundary, both pinned Generic IDs, and the unchanged workflow commands. Documentation sources consumed by those commands changed; workflow configuration did not. No pipeline execution or release revalidation was part of this check. | `8891f45` |
| 1 | — | Implementation | Quality | Confirmed the reasoned `n/a`: only the Contract changed after the approved specification commit, and the baseline diff contains no code or templates. Acceptance Testing remains applicable. | `34032b7` |
| 1 | — | User Documentation | Quality | Confirmed the reasoned `n/a`: guide sources and `DOC_*` mappings are unchanged, the referenced IDs remain defined, and the approved strict docs build passed. | `ef8bd67` |
| 1 | — | Example Sync | Quality | Confirmed the reasoned `n/a`: the baseline diff does not change `profiles/`, and its skills' referenced Needs remain defined after the specification split. | `ef8bd67` |
| 1 | — | Acceptance Testing | Quality | Approved the technical gate: strict build and schema checks passed, the recorded full suite passed 96/96 with no skips on unchanged test inputs, and the negative Markdown cases preserve the intended failure boundaries. `USER REVIEW REQUIRED`; no integration or push is authorized by this approval. | `3a2b667` |
| 4 | major | Architecture & Specification | Architect | User Validation withheld: one `shall` token does not establish one obligation when list items can fail independently. Review all affected `req`s under Core and Generic, including `REQ_CHANGE_CONTRACT`, `REQ_GEN_CHANGE_CONTRACT`, `REQ_FLIGHT_PROFILE_PACKAGE`, `REQ_GEN_PROFILE_GENERIC_PACKAGE`, `REQ_SETUP`, `REQ_MODEL_CONSIDERATIONS`, `REQ_GEN_MODEL_CONSIDERATIONS`, `REQ_RELEASE_CONTRACT`, `REQ_GEN_RELEASE_CONTRACT`, `REQ_CHANGE_VERIFICATION`, `REQ_GEN_CHANGE_VERIFICATION`, `REQ_PROCESS_MAINTENANCE`, `REQ_GEN_PROCESS_MAINTENANCE`, `REQ_CONTRACT_STATISTICS_RECORD`, `REQ_GEN_CONTRACT_STATISTICS_RECORD`, and `REQ_UPDATE_CONTRACT_DELTA`. Follow `docs/syspilot/tool-dev/skills/need_authoring.rst` as the reference: split independently fail-able duties into short EARS requirements, keep the original ID for the primary duty, and give new siblings the same story, matching verification, and no sibling `specializes` link. Preserve normative semantics. Keep fixed file, table, and template structures out of the `shall` sentence; reference the authoritative source with `:realized_by:` or use a compact optional design Need. Verify semantic atomicity by testing whether any part can fail while another passes, not by counting `shall` tokens. (resolved @ 9afcbef) | `ad4171c` |
