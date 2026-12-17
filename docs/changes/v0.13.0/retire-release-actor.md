# Change Contract: retire-release-actor

**Status:** closed<br>
**Process:** docs/Syspilot Contracts/change.md. Read it first; its rules apply to this Contract.<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-10<br>
- **Operation Mode**: autonomous

- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.

## Handover log

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-10 | 13:40 | Project Manager | Architect | User approved Contract release; handing over for specification and architecture impact analysis. |
| 2026-12-10 | 13:44 | Architect | Admin | Retired `SYSP_US_RELEASE` and `SYSP_REQ_RELEASE` (removed `us_release.rst`/`req_release.rst` and dangling `:includes:` in `documentation/index.rst`), reassigned Release Contract ownership across `Project Manager`, `Admin`, `Technical Writer`, `Quality`, and `User` in `req_release_contract.rst`, `req_project_manager.rst`, `req_admin.rst`, `req_technical_writer.rst`, and `req_change_contract.rst`, and updated the 8-Actor roster in `req_setup.rst`, `us_setup.rst`, and `req_examples.rst`; strict build 0 warnings. Handing to Admin for Infrastructure Impact assessment (`check_release_record.py`, release workflow, CI, packaging). |
| 2026-12-10 | 13:48 | Admin | Developer | Assessed release workflow, checker and source packaging; baseline checker tests pass. Release templates and role-dependent fixtures still need the specified reassignment. |
| 2026-12-10 | 13:56 | Developer | Technical Writer | Release Contract, Actor cards, Setup and tests moved to the eight-Actor roster. Example sync open: remove the Example Release card and seed, update the Example Admin card and index, and align Example Contracts `release.md`; four tests fail until then (`FolderContentTests`, `DeviationTests`, `AdminRoleCardTests`, seed shape). |
| 2026-12-10 | 14:07 | Technical Writer | Tester | Aligned guides and examples with the eight-Actor roster and Release ownership. Addressed Architect review findings; strict build and 92 focused tests passed. Three acceptance expectation groups need updating. |
| 2026-12-10 | 14:19 | Tester | Quality | Updated three expectation groups, added 10 acceptance tests for the roster, Setup, release ownership and cards; 36 mutants killed; 550 tests and strict build pass. Handing to Quality for review. |
| 2026-12-10 | 14:21 | Quality | Developer | Revise: Setup's Contract-selection explanation contradicts the installed role cards; remaining review is open. |
| 2026-12-10 | 14:23 | Developer | Quality | Revised `setup-admin.md` Contract-selection sentence: role cards are the same for every project and may name an optional Contract whose assignment has no effect until adopted; no card text changed. 550 tests and strict build pass. Open issue row left for Quality to close. |
| 2026-12-10 | 14:26 | Quality | Architect | Setup selection contradiction resolved. Revise: release-gate ownership and decision authority remain unassigned; remaining review is open. |
| 2026-12-10 | 14:27 | Architect | Developer | Specified release-gate content ownership and mandatory-consultee workflow-gate acceptance authority with Project Manager (as Release process owner) in `req_project_manager.rst`, `req_admin.rst` (`_VC_4`), and `req_release_contract.rst`, keeping workflow wiring with Admin and independent review with Quality; strict build 0 warnings. Handing to Developer to align Syspilot `Admin.md`, `Project Manager.md`, `release.md` (if needed), and unit tests before Example sync / docs / Tester / Quality. |
| 2026-12-10 | 14:30 | Developer | Technical Writer | Syspilot `Admin.md`, `Project Manager.md` and `release.md` carry the Project Manager's gate-content ownership and mandatory-consultee decision; strict build 0 warnings. Two tests fail until downstream sync: Example Admin and Project Manager cards must match (`AdminRoleCardTests`), and Tester's `test_the_cards_carry_the_moved_release_duties_in_both_folders` still asserts the old Admin sentence. |
| 2026-12-10 | 14:33 | Technical Writer | Tester | Aligned guides and examples with the release-gate authority amendment; Architect found no issues and strict build passed. Card parity passes; one acceptance assertion still expects the old wording. |
| 2026-12-10 | 14:37 | Tester | Quality | Updated the card test and added a template test for the gate-authority split; 6 new mutants killed; 551 tests and strict build pass. Handing back to Quality. |
| 2026-12-10 | 14:38 | Quality | Architect | Gate ownership issue resolved. Revise: impact candidates are grouped or unnamed, preventing complete disposition and semantic review. |
| 2026-12-10 | 14:40 | Architect | Quality | Expanded `Affected Artifacts` to one individual disposition row per reported Impact ID across both the baseline (`093c1b4`, incl. retired `SYSP_US_RELEASE`/`SYSP_AC_RELEASE_1`/`SYSP_REQ_RELEASE`/`SYSP_VC_RELEASE_1..3`) and post-amendment (`5b32629`) graphs (111 individual Need IDs + non-Need artifacts); strict build 0 warnings. Returning for Quality review. |
| 2026-12-10 | 14:42 | Quality | Architect | Impact candidates individually dispositioned. Revise: active release-version specification still assigns gate consultation to the retired Release Actor; semantic review remains open. |
| 2026-12-10 | 14:44 | Architect | Quality | Aligned `SYSP_REQ_RELEASE_VERSION` and `SYSP_VC_RELEASE_VERSION_5` (`req_release_version.rst`) with Project Manager release-gate consultation and independent Quality review, updated their dispositions in `Affected Artifacts`, confirmed no other retired Release Actor references remain across `docs/syspilot/`, `scripts/check_release_version.py`, or `tests/test_release_version.py`; strict build 0 warnings and 22 targeted tests OK. Returning for Quality review. |
| 2026-12-10 | 14:50 | Quality | User | Proceed communicated to Project Manager; full suite passed. Live Setup and Release remain untested; a pre-existing registry-path conflict is recorded for separate disposition. |
| 2026-12-11 | 16:47 | User | Project Manager | User accepted the verified outcome for Closure, squash integration, and push to origin/development. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User decided on 2026-12-08 (and confirmed Option A sequence on 2026-12-10) to retire the dedicated `Release` Actor across Syspilot so the core roster has 8 Actors and the Release Contract is executed by existing roles (`Project Manager`, `Admin`, `Technical Writer`, `Quality`, and `User`), matching the proven Jarvis setup.

### Goal

Retire the dedicated `Release` Actor across Syspilot, reducing the core Actor roster from 9 to 8 persistent Actors (`Project Manager`, `Architect`, `Developer`, `Tester`, `Quality`, `Technical Writer`, `Admin`, `Research`), and reassign all Release Contract responsibilities cleanly to existing Actors:
- **Project Manager:** Release process owner, initialization (`Objective and scope`, `Change inventory`, `Version`), and `Closure` (back-merge from `main` to `development`, push both branches, and checkout `contract-statistics`).
- **Admin:** First handoff after User approves `Release start`; owns Change archiving (`git mv` to `docs/changes/v{version}/`), `Infrastructure impact` / revalidation trigger assessment, `Preflight`, and `Publication` (merge to `main`, `check_release_record.py`, tag & push, workflow monitoring, post-tag evidence & environment baseline).
- **Technical Writer:** Owns user-facing `Release notes` in `docs/releasenotes.md` (covering `user-facing` Changes only).
- **Quality:** Owns `Release verification` (closed Changes, release-notes coverage for `user-facing` entries, preflight evidence, `P..R` diff review, and `proceed` judgment).
- **User:** Owns `Release start` and `Publication authorization` gates.

### Value

`Release` is a Contract process, not a distinct engineering discipline with ongoing persistent memory. Retiring the dedicated `Release` Actor removes an idle 9th Actor from every Syspilot installation (Setup, agent files, model guide, role cards, memory seeds) and eliminates a single-purpose bottleneck before introducing Multi-Crew / Formation support (#22).

### Scope

- Product specifications and verification criteria for the Actor model, Release process, Setup Actor creation, Example roster, and Technical Writer / Admin responsibilities (`docs/syspilot/`).
- Remove `docs/Syspilot Actors/Release.md`, `docs/Example Actors/Release.md`, and `docs/Example Actor Memory Seeds/Release.md`, and update actor indexes (`docs/Syspilot Actors/index.md`, `docs/Example Actors/index.md`), `docs/Syspilot Actors/Admin.md`, `docs/Example Actors/Admin.md`, `docs/Syspilot Actors/Technical Writer.md`, `docs/Example Actors/Technical Writer.md` (and `Project Manager.md` if needed).
- Update `docs/Syspilot Contracts/release.md` and `docs/Example Contracts/release.md` (both Part 1 and Part 2) to reassign ownership from `Release` to `Project Manager`, `Admin`, `Technical Writer`, and `Quality`, keeping `scripts/check_release_record.py` aligned if any owner/heading assertion is affected.
- Update `docs/Syspilot Contracts/setup-admin.md` (and `setup.md` if affected) to create 8 Actors (Admin in Bootstrap + 7 crew Actors in Admin Setup) instead of 9, and update `docs/model-considerations.md` and user-facing guides (`README.md`, `docs/getting-started.md`, `docs/operations.md`, `docs/methodology.md`, `docs/customization.md`, `docs/upgrade.md`, `docs/product-model.md`, etc.) where the 9-actor count or `Release` Actor is named.
- Update automated unit and acceptance tests for the 8-actor roster, Release Contract ownership, Setup Actor setup, and release-record verification.

### Observable Outcome

- Active specifications, Setup Contracts, role cards, memory seeds, Example Actors, guides, and tests consistently define an **8-Actor** core roster with no `Release` Actor card or memory seed.
- `docs/Syspilot Contracts/release.md` and `docs/Example Contracts/release.md` assign all Release Contract rows cleanly to `Project Manager`, `Admin`, `Technical Writer`, `Quality`, and `User`, and `scripts/check_release_record.py` validates Release records against the updated template.
- Strict documentation build (`python docs/docs-build.py clean`) passes with 0 warnings, MECE/Trace checks pass, and the full test suite passes.

## Artifacts, Ownership And Process Gates

**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User approved Contract release on 2026-12-10 | approved |
| Version control | yes | Project Manager | Branch `feature/retire-release-actor` created from `development` at `53ff2ee`; squash-integrated into `development` at `02b7b03` and `development` pushed to `origin` after the closure commit | merged |
| Infrastructure impact | yes | Admin | Workflow, checker and baseline archive assessed; no workflow or checker change identified, and role-dependent fixtures and source removals remain implementation work | complete |
| Product specification and architecture decisions | yes | Architect | Removed `us_release.rst`/`req_release.rst`, reassigned Release Contract duties across `req_release_contract.rst`, `req_project_manager.rst`, `req_admin.rst`, `req_technical_writer.rst`, and `req_change_contract.rst`, and updated 8-Actor roster in `req_setup.rst`, `us_setup.rst`, and `req_examples.rst`; strict build 0 warnings | approved |
| User-facing documentation | yes | Technical Writer | Updated Operations and the Change Contract guide for the release-gate authority amendment; Architect confirmed factual alignment; strict build passed without warnings | complete |
| Example sync | yes | Technical Writer | Synced both role cards and the Example Release process while retaining project-tailored branches; Architect confirmed alignment and card-parity checks passed | complete |
| Implementation and unit verification | yes | Developer | Changed artifacts and durable technical decisions are linked; the Developer wrote and ran the unit tests, and their commands and results are recorded | complete |
| Acceptance test design and results | yes | Tester | Requirement tests written and run by the Tester, with their commands and results, and the means for User validation trace to the intended outcome | complete |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; current verification judgment is `proceed` and no open quality issue remains | complete |
| User validation and approval | yes | User | User accepted the verified outcome on 2026-12-11 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, checkout statistics run, and squash integration at `02b7b03` recorded; pushing `development` to `origin` follows this closure commit | complete |

## Architecture And Specification

**Status:** approved

### Affected Artifacts

Built with the project's impact skill after clean builds on both the pre-retirement baseline (`093c1b4`) and the post-amendment graph (`5b32629`).

Impact query: `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat --no-build` for start IDs `SYSP_REQ_RELEASE` (baseline `093c1b4` only; retired in `6cbd7da`), `SYSP_REQ_RELEASE_CONTRACT`, `SYSP_REQ_ACTOR_MODEL`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_EXAMPLES`, `SYSP_REQ_ACTOR_SEEDS`, `SYSP_REQ_ADMIN`, `SYSP_REQ_TECHNICAL_WRITER`, `SYSP_REQ_PROJECT_MANAGER`, `SYSP_REQ_CHANGE_VERSION_CONTROL`, `SYSP_REQ_SETUP_INSTALLATION`, and `SYSP_REQ_SETUP_CONTINUATION`. Every reported ID from both queries has its own row below (111 Need IDs: 6 retired from baseline + 105 in the current graph), followed by hand-added non-Need artifacts.

| Artifact | Change | Rationale |
|---|---|---|
| `SYSP_US_RELEASE` | removed | Dedicated Release Actor story retired (`docs/syspilot/userstories/us_release.rst` deleted in `6cbd7da`) |
| `SYSP_AC_RELEASE_1` | removed | Acceptance criterion of retired `SYSP_US_RELEASE` (`us_release.rst` deleted in `6cbd7da`) |
| `SYSP_REQ_RELEASE` | removed | Dedicated Release Actor requirement retired (`docs/syspilot/requirements/req_release.rst` deleted in `6cbd7da`; keeping it would leave a dead `:realized_by: docs/Syspilot Actors/Release.md`) |
| `SYSP_VC_RELEASE_1` | removed | VC of retired `SYSP_REQ_RELEASE` (deleted in `6cbd7da`) |
| `SYSP_VC_RELEASE_2` | removed | VC of retired `SYSP_REQ_RELEASE` (deleted in `6cbd7da`) |
| `SYSP_VC_RELEASE_3` | removed | VC of retired `SYSP_REQ_RELEASE` (deleted in `6cbd7da`; gate-authority verification moved to `SYSP_VC_PROJECT_MANAGER_1` and `SYSP_VC_ADMIN_4`) |
| `SYSP_DOC_ACTOR_SEEDS` | no change | Description and `:includes:` (`SYSP_REQ_ACTOR_SEEDS`) remain valid for the 8-seed folder |
| `SYSP_DOC_BRANCHING` | modified | Removed dangling `SYSP_REQ_RELEASE` from `:includes:` and updated `docs/branching.md` to reassigned Release ownership |
| `SYSP_DOC_CHANGE_CONTRACT` | modified | Updated `docs/change-contract.md` for Admin/Project Manager/Quality workflow-gate authority |
| `SYSP_DOC_CUSTOMIZATION` | modified | Updated `docs/customization.md` from nine to eight persistent Syspilot actors |
| `SYSP_DOC_EXAMPLE_ACTORS` | modified | Removed `SYSP_REQ_RELEASE` from `:includes:`, updated description to eight persistent actors, synced `docs/Example Actors/` |
| `SYSP_DOC_EXAMPLE_CONTRACTS` | modified | Synced `docs/Example Contracts/release.md` with reassigned ownership and gate authority |
| `SYSP_DOC_GETTING_STARTED` | modified | Updated `docs/getting-started.md` from nine to eight base roles / Actors |
| `SYSP_DOC_METHODOLOGY` | modified | Removed `SYSP_REQ_RELEASE` from `:includes:` and updated `docs/methodology.md` roster and Release Contract description |
| `SYSP_DOC_MODEL_RECOMMENDATION` | modified | Updated `docs/model-considerations.md` to eight Syspilot actors and removed Release row |
| `SYSP_DOC_OPERATIONS` | modified | Removed `SYSP_REQ_RELEASE` from `:includes:` and updated `docs/operations.md` Release responsibility and workflow-gate authority |
| `SYSP_DOC_PORTAL` | modified | Updated `docs/index.rst` for 8-Actor alignment |
| `SYSP_DOC_PRODUCT_MODEL` | modified | Removed `SYSP_REQ_RELEASE` from `:includes:` and updated `docs/product-model.md` roster table |
| `SYSP_DOC_README` | modified | Updated `README.md` from nine to eight persistent actors |
| `SYSP_DOC_RELEASE_NOTES` | added | Added `doc` Need in `docs/syspilot/documentation/index.rst` realizing `docs/releasenotes.md` under Technical Writer ownership |
| `SYSP_DOC_UPGRADE` | modified | Updated `docs/upgrade.md` from nine to eight Syspilot roles and Release process wording |
| `SYSP_REQ_ACTOR_MODEL` | no change | Shared Actor Model invariants hold unchanged for the 8-Actor roster |
| `SYSP_REQ_ACTOR_SEEDS` | modified | Removed `Release` from the no-further-placeholder seed list (`req_examples.rst`) |
| `SYSP_REQ_ADMIN` | modified | Added Release first-receiver execution (archiving, infrastructure/revalidation, preflight, publication), Project Manager mandatory-consultee rule on workflow/gate changes, and independent Quality review (`req_admin.rst`) |
| `SYSP_REQ_ARCHITECT` | no change | Architect role duties are unaffected by retiring Release |
| `SYSP_REQ_CHANGE_CONTRACT` | no change | Core Change Contract process is unaffected |
| `SYSP_REQ_CHANGE_VERSION_CONTROL` | modified | Replaced "to Release under a Release Contract" with "to a Release Contract" (`req_change_contract.rst`) |
| `SYSP_REQ_CONTRACT_HANDLING` | no change | Shared handoff/ACK/consultation rules are unaffected |
| `SYSP_REQ_DEVELOPER` | no change | Developer role duties are unaffected |
| `SYSP_REQ_EXAMPLES` | modified | Updated `docs/Example Actors/` count from nine to eight persistent role cards (`req_examples.rst`) |
| `SYSP_REQ_PROJECT_MANAGER` | modified | Added Release process ownership, initialization, inventory/version/closure, release-gate content ownership, and mandatory-consultee workflow-gate acceptance authority (`req_project_manager.rst`) |
| `SYSP_REQ_QUALITY` | no change | Independent Quality review role already covers Release verification and workflow/gate review without owning decisions |
| `SYSP_REQ_RELEASE_AUTHORIZATION` | no change | User push-authorization gate and acknowledgements are unchanged |
| `SYSP_REQ_RELEASE_CLOSURE` | modified | Reassigned Release closure (back-merge, push both branches, `contract-statistics`) to Project Manager (`req_release_contract.rst`) |
| `SYSP_REQ_RELEASE_CONTRACT` | modified | Reassigned process/inventory/version/closure and release-gate content/acceptance authority to Project Manager, first receiver/preflight/publication to Admin, and release notes to Technical Writer (`req_release_contract.rst`) |
| `SYSP_REQ_RELEASE_INVENTORY` | modified | Reassigned inventory check/classification to Project Manager and pre-preflight `git mv` archiving to Admin (`req_release_contract.rst`) |
| `SYSP_REQ_RELEASE_PREFLIGHT` | no change | Four local preflight checks and platform/publication limits are unchanged |
| `SYSP_REQ_RELEASE_PUBLICATION` | modified | Reassigned `main`/tag push execution to Admin (`req_release_contract.rst`) |
| `SYSP_REQ_RELEASE_RECORD` | modified | Reassigned `scripts/check_release_record.py` execution at publication to Admin (`req_release_contract.rst`) |
| `SYSP_REQ_RELEASE_RECORD_REVIEW` | modified | Reassigned complete P-to-R record diff review to Quality and Admin (`req_release_contract.rst`) |
| `SYSP_REQ_RELEASE_REVALIDATION` | modified | Admin records workflow facts, path list, environment statement and fired triggers; Quality reviews sufficiency (`req_release_contract.rst`) |
| `SYSP_REQ_RELEASE_VERSION` | modified | Updated workflow-wiring consultation from retired Release Actor to Project Manager as release-gate owner with independent Quality review (`req_release_version.rst`) |
| `SYSP_REQ_RESEARCH` | no change | Research role duties are unaffected |
| `SYSP_REQ_SETUP` | no change | Two-Contract Setup architecture is unchanged |
| `SYSP_REQ_SETUP_ACTORS` | modified | Updated persistent Actor roster from 9 to 8 (Admin + 7 crew Actors; removed Release; `req_setup.rst`) |
| `SYSP_REQ_SETUP_ADMIN_DELIVERY` | no change | Bootstrap Admin creation and bootstrap-model rules are unchanged |
| `SYSP_REQ_SETUP_ADMIN_QUEUE` | no change | Existing-Admin queue-append rules are unchanged |
| `SYSP_REQ_SETUP_ADMIN_TRANSFER` | no change | Bootstrap-to-Admin authority transfer is unchanged |
| `SYSP_REQ_SETUP_AUTODELIVERY` | no change | User-controlled autodelivery rule is unchanged |
| `SYSP_REQ_SETUP_CONTINUATION` | modified | Updated "remaining eight Actors" to "remaining seven Actors" (`req_setup.rst`) |
| `SYSP_REQ_SETUP_CONTINUATION_FAILURE` | no change | Continuation failure recovery is unchanged |
| `SYSP_REQ_SETUP_CONTINUATION_LANGUAGE` | no change | Continuation language rule is unchanged |
| `SYSP_REQ_SETUP_CONTINUATION_RECEIPT` | no change | Continuation receipt and queue diagnostics are unchanged |
| `SYSP_REQ_SETUP_CONTINUATION_REQUEST` | no change | Continuation request content is unchanged |
| `SYSP_REQ_SETUP_INSTALLATION` | modified | Updated "All nine role cards" to "All eight role cards" (`req_setup.rst`) |
| `SYSP_REQ_TECHNICAL_WRITER` | modified | Added sole ownership of user-facing `Release notes` (`docs/releasenotes.md`, `user-facing` Changes only) under Release Contract (`req_technical_writer.rst`) |
| `SYSP_REQ_TESTER` | no change | Tester role duties are unaffected |
| `SYSP_US_ACTOR_MODEL` | no change | Actor model user story is unchanged |
| `SYSP_US_ADMIN` | no change | Admin user story already covers repository/release infrastructure tooling |
| `SYSP_US_CHANGE_CONTRACT` | no change | Change Contract user story is unchanged |
| `SYSP_US_EXAMPLES` | no change | Generic examples user story is unchanged |
| `SYSP_US_PROJECT_MANAGER` | no change | Project Manager user story is unchanged |
| `SYSP_US_RELEASE_CONTRACT` | modified | Updated `SYSP_AC_RELEASE_CONTRACT_2` in `us_release_contract.rst` from "When Release runs its preflight" to "When Admin runs the release preflight" |
| `SYSP_US_SETUP` | modified | Updated `SYSP_AC_SETUP_3` in `us_setup.rst` from "nine Actors" to "eight Actors" |
| `SYSP_US_TECHNICAL_WRITER` | no change | Technical Writer user story already covers user-facing documentation |
| `SYSP_VC_ACTOR_MODEL_1` | no change | Role-card structure VC applies unchanged to all 8 cards |
| `SYSP_VC_ACTOR_MODEL_2` | no change | Actor context-path VC applies unchanged |
| `SYSP_VC_ACTOR_MODEL_3` | no change | Kernel-boundary VC applies unchanged |
| `SYSP_VC_ACTOR_SEEDS_1` | modified | Updated seed count from nine to eight (`req_examples.rst`) |
| `SYSP_VC_ACTOR_SEEDS_2` | no change | Pointer-only seed VC applies unchanged |
| `SYSP_VC_ADMIN_1` | no change | Tool/infrastructure evidence VC applies unchanged |
| `SYSP_VC_ADMIN_2` | no change | Remote workflow evidence VC applies unchanged |
| `SYSP_VC_ADMIN_3` | no change | Setup acknowledgement VC applies unchanged |
| `SYSP_VC_ADMIN_4` | modified | Updated to verify Admin archiving/infrastructure/preflight/publication/wiring while Project Manager owns release-gate content and workflow-gate acceptance decisions and Quality reviews independently (`req_admin.rst`) |
| `SYSP_VC_CHANGE_VERSION_CONTROL_1` | no change | Change branch authority ending at `development` integration is unchanged |
| `SYSP_VC_EXAMPLES_1` | no change | Flat-folder/link example VC applies unchanged |
| `SYSP_VC_EXAMPLES_2` | no change | Fill-in value example VC applies unchanged |
| `SYSP_VC_EXAMPLES_3` | no change | Card parity / `Deviations` table VC applies unchanged |
| `SYSP_VC_EXAMPLES_4` | no change | Example `doc` Need traceability VC applies unchanged |
| `SYSP_VC_EXAMPLES_5` | no change | Zero-warning markup-free example VC applies unchanged |
| `SYSP_VC_EXAMPLES_6` | no change | Example sync maintenance VC applies unchanged |
| `SYSP_VC_PROJECT_MANAGER_1` | modified | Updated to cover Release process, inventory/version/closure, release-gate content ownership, and mandatory-consultee workflow-gate acceptance decisions (`req_project_manager.rst`) |
| `SYSP_VC_PROJECT_MANAGER_2` | no change | Direct Quality/User decision provenance VC applies unchanged |
| `SYSP_VC_RELEASE_CONTRACT_1` | modified | Updated first receiver to Admin and process/closure owner to Project Manager (`req_release_contract.rst`) |
| `SYSP_VC_RELEASE_CONTRACT_2` | no change | Reachable-User operation mode VC is unchanged |
| `SYSP_VC_RELEASE_CONTRACT_3` | modified | Updated single-ownership VC to reflect reassigned owners across Project Manager, Admin, Technical Writer, Quality, and User (`req_release_contract.rst`) |
| `SYSP_VC_RELEASE_CONTRACT_4` | no change | Editor presentation at `Release start` VC is unchanged |
| `SYSP_VC_RELEASE_CONTRACT_5` | no change | Sole User-owned `Release start` gate VC is unchanged |
| `SYSP_VC_SETUP_ACTORS_1` | no change | Pre-existing Actor preservation VC applies unchanged |
| `SYSP_VC_SETUP_ACTORS_2` | no change | Rendered-seed context resolution VC applies unchanged |
| `SYSP_VC_SETUP_ACTORS_3` | no change | Scan-vs-discovery VC applies unchanged |
| `SYSP_VC_SETUP_ACTORS_4` | no change | Manual Actor provenance VC applies unchanged |
| `SYSP_VC_SETUP_ACTORS_5` | no change | Creation-stage message boundary VC applies unchanged |
| `SYSP_VC_SETUP_ACTORS_6` | no change | Observed-location persistence VC applies unchanged |
| `SYSP_VC_SETUP_ACTORS_7` | modified | Updated Jarvis discovery count from nine to eight Actors (`req_setup.rst`) |
| `SYSP_VC_SETUP_ACTORS_8` | no change | Auto-open setting disclosure VC applies unchanged |
| `SYSP_VC_SETUP_ACTORS_9` | no change | Technical Writer / Admin model VC applies unchanged |
| `SYSP_VC_SETUP_ACTORS_10` | no change | Rendered-seed summary equality VC applies unchanged |
| `SYSP_VC_SETUP_ACTORS_11` | no change | Pre-existing Actor read-only onboarding VC applies unchanged |
| `SYSP_VC_SETUP_CONTINUATION_1` | no change | Tool-routing VC applies unchanged |
| `SYSP_VC_SETUP_INSTALLATION_1` | no change | Source inventory ownership-class VC applies unchanged |
| `SYSP_VC_SETUP_INSTALLATION_2` | modified | Updated "All nine role cards" to "All eight role cards" (`req_setup.rst`) |
| `SYSP_VC_SETUP_INSTALLATION_3` | no change | Occupied-destination preservation VC applies unchanged |
| `SYSP_VC_SETUP_INSTALLATION_4` | no change | Ignored-output blocker VC applies unchanged |
| `SYSP_VC_SETUP_INSTALLATION_5` | no change | Baseline readback VC applies unchanged |
| `SYSP_VC_SETUP_INSTALLATION_6` | no change | Coding-guidelines resolution VC applies unchanged |
| `SYSP_VC_SETUP_INSTALLATION_7` | no change | `.syspilot/LICENSE` and conditional `.syspilot/NOTICE` VC applies unchanged |
| `SYSP_VC_TECHNICAL_WRITER_1` | no change | Documentation traceability VC applies unchanged (also covers new `SYSP_DOC_RELEASE_NOTES`) |
| `SYSP_VC_TECHNICAL_WRITER_2` | no change | Factual-authority consultation VC applies unchanged |
| `SYSP_VC_TECHNICAL_WRITER_3` | no change | Example-sync maintenance VC applies unchanged |
| `SYSP_VC_TECHNICAL_WRITER_4` | no change | Markup-free documentation VC applies unchanged |
| `SYSP_VC_RELEASE_REVALIDATION_3` (depth-2 child of `SYSP_REQ_RELEASE_CONTRACT`, added by hand) | modified | Updated from "Release assesses..." to "Admin records... and Quality reviews sufficiency" (`req_release_contract.rst`) |
| `SYSP_VC_RELEASE_RECORD_REVIEW_1` (depth-2 child of `SYSP_REQ_RELEASE_CONTRACT`, added by hand) | modified | Updated from "Quality and Release's full-diff dispositions" to "Quality and Admin's full-diff dispositions" (`req_release_contract.rst`) |
| `SYSP_VC_RELEASE_CLOSURE_1` (depth-2 child of `SYSP_REQ_RELEASE_CONTRACT`, added by hand) | modified | Updated closure responsibility to Project Manager and closure items to back-merge, push both branches, and `contract-statistics` (`req_release_contract.rst`) |
| `SYSP_VC_RELEASE_VERSION_5` (depth-2 child of `SYSP_REQ_RELEASE_CONTRACT`, added by hand) | modified | Updated wiring-change consultation from mandatory Release consultation to mandatory Project Manager consultation as release-gate owner and independent Quality review (`req_release_version.rst`) |
| `docs/Syspilot Actors/{Release.md, index.md, Admin.md, Technical Writer.md, Project Manager.md}` (non-Need, added by hand) | removed / modified | Deleted `Release.md`; updated index and three cards for 8-Actor roster and Release/gate duties (Developer) |
| `docs/Syspilot Contracts/{release.md, setup-admin.md}` (non-Need, added by hand) | modified | Reassigned Release ownership & gate authority; updated Setup roster to 8 Actors and Contract-selection explanation (Developer) |
| `docs/Example Actors/{Release.md, index.md, Admin.md, Technical Writer.md, Project Manager.md}`, `docs/Example Actor Memory Seeds/{Release.md, index.md}`, `docs/Example Contracts/release.md` (non-Need, added by hand) | removed / modified | Deleted Example `Release.md` card and seed; synced indexes, cards, deviations, and Example `release.md` (Technical Writer) |
| `scripts/check_release_record.py`, `.github/workflows/release.yml` (non-Need, added by hand) | no change | Verified by Admin: neither hardcodes a Release Actor |
| `tests/` (non-Need, added by hand) | modified / added | Updated 9-actor and Release-actor expectations and added `tests/test_acceptance_retire_release_actor.py` (Developer / Tester) |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Delete `us_release.rst` and `req_release.rst` rather than deprecating them | Deleting `docs/Syspilot Actors/Release.md` would leave a dead `:realized_by:` link and keep a retired Actor in `SYSP_REQ_ACTOR_MODEL` peer sets; removing the two `.rst` files and their dangling `:includes: SYSP_REQ_RELEASE` entries keeps the Needs graph clean and strict build at 0 warnings |
| Clean role split on Release Contract without creating a replacement Actor | Project Manager owns process/inventory/version/closure, Admin is first receiver and owns archiving/infrastructure/preflight/publication, Technical Writer owns `docs/releasenotes.md` and user-facing docs, Quality owns verification and reviews revalidation/workflow-gate sufficiency, and User owns `Release start` and `Publication` authorization (`SYSP_REQ_RELEASE_CONTRACT`, `SYSP_REQ_PROJECT_MANAGER`, `SYSP_REQ_ADMIN`, `SYSP_REQ_TECHNICAL_WRITER`) |
| Strict documentation build after specification edits | `python docs/docs-build.py clean`: `Schema validation completed with 0 warning(s)`, `build succeeded.` |
| Release-gate content ownership and workflow-gate acceptance authority (Quality review finding, 2026-12-10) | Assigned ownership of what the release gate checks and publishes (preflight content, release run, tag-authorization rules) and mandatory-consultee acceptance decisions on release workflow/gate changes to Project Manager (as Release process owner), keeping workflow wiring with Admin and independent review with Quality (`SYSP_REQ_PROJECT_MANAGER`/`_VC_1`, `SYSP_REQ_ADMIN`/`_VC_4`, `SYSP_REQ_RELEASE_CONTRACT`; strict build 0 warnings) |

## Infrastructure Impact

**Status:** complete

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| Release workflow and CI | No change identified | `.github/workflows/release.yml` triggers on version tags or manual dispatch and runs the strict documentation build and full test suite; it does not select or reference an Actor. Hosted execution with the revised process has not been tested. |
| Release record checker | No code change identified for owner reassignment alone | `scripts/check_release_record.py` compares protected artifact names, inclusion and owner cells between P and R without hard-coding the `Release` Actor; template headings are read from R. `python -m unittest tests.test_release_record tests.test_acceptance_release_record`: 34 tests passed on the baseline. This does not verify the revised template, which Developer and Tester must test, including preserving owner-change rejection. |
| Tests and source packaging | Update fixtures and remove retired files | `tests/test_release_record.py` and `tests/test_acceptance_release_record.py` contain Release-Actor fixtures or closure assertions. Local `git archive` of baseline `53ff2ee` contains the Release example card, seed and checker; the card and seed are removal work for their owner. No post-change or hosted archive was tested. |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| Getting Started, Customization, Product Model, Operations, Branching, Change Contract, Methodology, Upgrade, portal, Model Considerations | Existing guide and portal `doc` Needs receive the updated roster and Release guidance | Existing role, Setup and Release Contract links remain applicable | Updated |
| Release Notes and Example Actors | `SYSP_DOC_RELEASE_NOTES`, `SYSP_DOC_EXAMPLE_ACTORS` | Mapped the release-notes artifact to the Technical Writer and relevant Release requirements; corrected the Example roster description | Updated |
| README | `SYSP_DOC_README` | Existing Actor-model link covers the corrected roster count | Updated |
| Published release records | Unchanged | Historical records retain the process in force at the time | No change |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| Current guides, ownership map, role cards and Example Release Contract | Architect | Do the updated surfaces preserve the eight-Actor roster, distinct User authorizations, and the division of Release responsibility? | Reviewed `8c547e3`. Corrected the two stale roster references in README and Methodology; no other factual findings. |
| Release-gate authority amendment | Architect | Do the two guides, two role cards, and Example Release process distinguish the Project Manager's decision from Admin wiring, Quality review, and User authorization? | Reviewed `56476f6` against `SYSP_REQ_PROJECT_MANAGER`, `SYSP_REQ_ADMIN`, and `SYSP_REQ_RELEASE_CONTRACT`; no findings |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| Guides, portal and model recommendations | Removed the dedicated Release Actor from current guidance and the recommendation table; described the new owners and left historical records unchanged | Strict documentation build passed with zero warnings; model table contains eight recommendations |
| Operations and Change Contract guide | Distinguished the Project Manager's acceptance of workflow or gate changes from Admin wiring, independent Quality review, and User authorization of publication | Strict build passed without warnings after the amendment |

## Example Sync

**Status:** complete

| Artifact | Change | Verification evidence |
|---|---|---|
| Example Actors and seeds | Removed the Release card and seed, updated both indexes, and aligned the Admin, Project Manager and Technical Writer cards; declared project-specific branch and release-notes differences | 92 focused tests passed for adoption, seed shape and the record checker |
| Example Release Contract | Reassigned both parts while retaining project-tailored branch and publication settings | Artifact owners and second-level runtime headings match the canonical template |
| Release-gate authority amendment | Mirrored the canonical authority rule in the Example process and both affected role cards, retaining the generic branch names | 26 of 27 focused tests passed, including card-deviation checks and the release-record checker; Tester's role-card assertion still expects the pre-amendment sentence |
| Acceptance-suite follow-up | Full run: 540 tests, 2 failures, 13 errors, 2 skips | The scaffold fixture still copies `Release.md`; the modular Setup check requires byte-identical Admin cards despite the declared branch-name deviation, and the inventory guide assertion expects one actor to list and archive. Acceptance test updates belong to Tester. |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Owner split in the Release Contract | The Project Manager owns the process, inventory, version and closure; Admin owns archiving, preflight and publication; the Technical Writer owns the release notes; Quality reviews revalidation sufficiency and the P..R diff | Keep a Release Actor (retired by the User); give Admin the whole closure | Specified in `req_release_contract.rst`; `scripts/check_release_record.py` needs no change because it reads owners only as protected content |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Syspilot Contracts/release.md` | Owners, first handoff to Admin, publication step 7 returns responsibility to the Project Manager for the closure, template header and checklists | `python -m unittest tests.test_release_record tests.test_acceptance_release_record` pass |
| `docs/Syspilot Actors/Release.md`, `index.md`, `Admin.md`, `Technical Writer.md`, `Project Manager.md` | Release card removed; the three remaining cards carry the moved duties | Covered by the full suite |
| `docs/Syspilot Contracts/setup-admin.md` | Roster now eight Actors (Admin plus seven crew), Release row removed | Setup suites pass |
| `tests/` (nine files) | Release owner replaced by Admin or the Project Manager; nine changed to eight; owner-change rejection mutation kept on the `Release start` row | `python -m unittest discover -s tests`: 540 run, 4 failures, all caused by the Example folders still holding the Release card and the old Admin card (Technical Writer's Example sync) |
| Strict build | none | `python docs/docs-build.py clean`: 0 warnings, build succeeded |

## Acceptance Testing

**Status:** complete

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Both card folders and the seed folder hold exactly the eight Actors; no `Release.md` card or seed; registries link eight; specification no longer carries `SYSP_US_RELEASE`/`SYSP_REQ_RELEASE` | `SYSP_REQ_ACTOR_MODEL`, `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_EXAMPLES`, `SYSP_REQ_ACTOR_SEEDS` | pass | `RosterTests` |
| Setup copies eight cards and creates seven crew Actors; no nine-Actor roster in Setup or guides | `SYSP_REQ_SETUP_ACTORS` | pass | `SetupTests` |
| Canonical and Example release templates give every row its reassigned owner; process owner, first handoff and closure responsibility; no Release-actor wording | `SYSP_REQ_RELEASE_CONTRACT` and its inventory, record, publication and closure requirements | pass | `ReleaseOwnershipTests` |
| Admin, Project Manager and Technical Writer cards carry the moved duties in both folders | `SYSP_REQ_ADMIN`, `SYSP_REQ_PROJECT_MANAGER`, `SYSP_REQ_TECHNICAL_WRITER` | pass | `RoleCardTests` |
| Three existing expectation groups follow the new roster: scaffold role cards, Admin card with the declared release-branch deviation, inventory guide wording | same | pass | `test_acceptance_setup_feedback_2`, `test_acceptance_modular_setup`, `test_acceptance_process_change_release_notes` |

Commands: `python -m unittest tests.test_acceptance_retire_release_actor` (11 OK); `python docs/docs-build.py clean` (0 warnings); `python -m unittest discover -s tests` (551 run, OK, 2 skipped). Gate-authority amendment (124b97c): the card test now pins Project Manager gate ownership and acceptance, Admin wiring and independent Quality review, and a new test pins the same rule in both release templates. Mutation check: 42 mutants over both release templates, role cards, registries, seed folder, Setup, specification and guides; all killed after one test extension (Example closure and P-to-R wording).

Untested: no live Release run with the reassigned owners; the actual Jarvis actor roster of an installed project is not exercised.

For User validation: open `docs/Syspilot Actors/` and `docs/Syspilot Contracts/release.md` and confirm there is no Release Actor and each release row has the stated owner.

## Quality Review

**Status:** proceed

**Current judgment:** proceed

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Cross-artifact and test review | Baseline `53ff2ee` through `f7d21ad`: specifications, Setup, canonical and Example Release processes and role cards, guides, changed tests and coding guidelines | Reviewed recorded strict build (zero warnings), Tester's acceptance and mutation results, and corrections to the Setup selection, gate authority and release-version wording. `python -m unittest discover -s tests` at `f7d21ad`: 551 OK, 1 skipped | Previous issues resolved; no finding on the requested change | Full suite rerun because Tester's recorded full run predates the last specification correction. No live Setup, installed Jarvis roster, Release or workflow-gate change; hosted packaging untested |
| MECE horizontal coverage | Each active Need individually listed in Affected Artifacts plus `SYSP_AC_SETUP_3` and `SYSP_AC_RELEASE_CONTRACT_2`; same-document same-type peers | For each of 111 IDs at `f7d21ad`, `python .github/skills/syspilot.mece/scripts/analyze_mece.py <ID> --scope same-document`: exact peer set is the output's `peers` for that ID; 222 distinct peers across the queries, whose content was read. No structural findings | No new in-scope finding; see baseline limitation below | 18 objects have no same-document peers; structured coverage data is unavailable. These are limitations, not clean peer comparisons; six retired Needs are absent from the current graph |
| Trace relationship analysis | The same 111 active IDs; both directions, depth 2 | For each ID at `f7d21ad`, `python .github/skills/syspilot.trace/scripts/analyze_trace.py <ID> --direction both --depth 2`: exact neighborhood and typed edges are the output's `neighborhood` and `edges` for that ID; 369 distinct neighborhood IDs, whose resolved content was read. No structural findings | Release-version gate consultation was corrected at `f7d21ad`; no further new in-scope finding | Analysis is bounded to configured observed links and depth 2; no absent relationship is inferred. Semantic reading and scope judgment are not automated proof |
| Impact disposition review | Listed start IDs, both directions, depth 1, flat; Affected Artifacts | At `640530a`, all 98 current query candidates have individual rows; baseline candidates, including six retired IDs, are separately listed | Previous missing-disposition issue resolved | Baseline query results were not independently rebuilt |
| Baseline discrepancy | `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, `SYSP_AC_SETUP_3` versus `SYSP_REQ_SETUP_ACTORS` and the actor seeds | The first three require a Contract registry path in every Actor's context; the Setup requirement and seeds supply it only to the Project Manager. The same conflict exists at `53ff2ee` | Pre-existing conflict, outside this roster-and-release reassignment; Project Manager should disposition it separately | No live installation was tested; no User acceptance of this discrepancy is inferred |

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | None | None |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

**Decision and evidence:** Accepted by the User on 2026-12-11 (`ja`) after reviewing Quality's `proceed` judgment at `602991e` (551 tests OK, strict build 0 warnings) and the recorded limits (no live Setup or Release run; pre-existing Actor registry-path specification conflict tracked separately as PM Backlog #24).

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

**Final outcome:** Accepted by the User on 2026-12-11 and squash-integrated into `development` at `02b7b03` (`feat: retire-release-actor`). The dedicated `Release` Actor is retired across specifications, Setup, role cards, memory seeds, Examples, guides, and tests (8 core Actors), and Release Contract responsibilities are cleanly assigned to `Project Manager`, `Admin`, `Technical Writer`, `Quality`, and `User`. Checkout statistics record generated in `.syspilot/stats/retire-release-actor-stat.md`; `development` pushed to `origin` immediately after this closure commit.
