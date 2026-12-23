# Change Contract: Ship an Update Contract in the Flight Profiles

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager@<br>
**Current blocker:** none<br>
**Created:** 2026-12-20<br>
**Assigned crew:** Crew1<br>
**Branch:** `feature/syspilot-update-contract`<br>
**Operation Mode:** autonomous; the Architect discusses the structure of the Update Contract with the User directly during `Architecture & Specification`; after the Developer has written the Contract text, the User reviews it together with the Developer before responsibility passes to Quality<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-20 11:47 | Project Manager | Architect@Crew1 | User read the Contract at `dda3f0b` and released it in `autonomous` mode. Start with `Architecture & Specification`; discuss the structure of the Update Contract with the User directly. |
| 2026-12-20 13:17 | Architect@Crew1 | Quality@Crew1 | User agreed that each shipped profile owns its own Update template and custom profiles choose their own policy. Check `Architecture & Specification` at `c2bf5cf`; implementation and the Developer's User text review remain open. |
| 2026-12-20 13:20 | Quality@Crew1 | Admin@Crew1 | Checked `Architecture & Specification` (`checked @ c2bf5cf`, reviewed at `bdc258d`). Proceed with `Infrastructure Impact`. |
| 2026-12-20 13:47 | Admin@Crew1 | Quality@Crew1 | Review `Infrastructure Impact` at `85cff51`; Implementation and User text review remain open. |
| 2026-12-20 13:49 | Quality@Crew1 | Developer@Crew1 | Checked `Infrastructure Impact` (`checked @ 85cff51`, reviewed at `548106b`). Proceed with `Implementation` (including User text review before returning to Quality). |
| 2026-12-20 | Developer@Crew1 | Quality@Crew1 | Review `Implementation` at `b15afa3`; the User approved both template drafts after the Developer presented them. |
| 2026-12-20 17:00 | Quality@Crew1 | Technical Writer@Crew1 | Checked `Implementation` (`checked @ b15afa3`, reviewed at `8e22236`). Proceed with `User Documentation` and `Example Sync`. |
| 2026-12-20 17:01 | Technical Writer@Crew1 | Quality@Crew1 | Review `User Documentation` and `Example Sync` at `d8733cc`. |
| 2026-12-20 17:04 | Quality@Crew1 | Project Manager@ | Paused review on User K41 scope decision; checked `Example Sync` (`checked @ d8733cc`) and verified `User Documentation` (`d8733cc`) against prior scope, then reopened `Architecture & Specification`, `Implementation`, and `User Documentation` for K41. Handing off to Project Manager to update Intent & Release and route to Architect. |
| 2026-12-20 17:04 | Project Manager | Architect@Crew1 | Recorded the User's approval of the pinned first-Update rule in `59b715a`. Revise `Architecture & Specification` for that rule and return it to Quality before the reopened Implementation and User Documentation Goals proceed. |
| 2026-12-20 17:05 | Architect@Crew1 | Quality@Crew1 | Check the pinned first-Update specification and evidence at `bfefdee` before routing the reopened Implementation and User Documentation Goals. |
| 2026-12-20 17:08 | Quality@Crew1 | Developer@Crew1 | Re-checked `Architecture & Specification` (`checked @ bfefdee`, reviewed at `2cbdd0b`). Proceed with reopened `Implementation` for K41. |
| 2026-12-20 | Developer@Crew1 | Quality@Crew1 | Recheck `Implementation` at `56e6a8c`; the User reviewed and approved both revised template texts. `User Documentation` remains reopened. |
| 2026-12-20 21:07 | Quality@Crew1 | Technical Writer@Crew1 | Re-checked `Implementation` (`checked @ 56e6a8c`, reviewed at `be1405f`). Proceed with reopened `User Documentation` for K41. |
| 2026-12-20 21:08 | Technical Writer@Crew1 | Quality@Crew1 | Recheck `User Documentation` for K41 at `c26c1df`. |
| 2026-12-20 21:11 | Quality@Crew1 | Tester@Crew1 | Re-checked `User Documentation` (`checked @ c26c1df`, reviewed at `488fcb6`). Proceed with `Acceptance Testing`. |
| 2026-12-20 21:14 | Tester@Crew1 | Quality@Crew1 | Review `Acceptance Testing` at `229b7d8`; the full suite passed and both-profile Update traces are tabletop, not live updates. |
| 2026-12-20 21:20 | Quality@Crew1 | Project Manager@ | Checked `Acceptance Testing` (`checked @ 229b7d8`) and User accepted `User Validation` (`checked @ 89173ad`). Handing off for `Integration & Closure`. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | release after closure push |
| development | Project Manager | held for integration and push; release after closure push |

## Intent

**User story:** As a project that installed a Syspilot Flight Profile earlier, I want a shipped Update Contract, so that moving to a newer Syspilot version is a reviewed Change with a visible delta, rather than a manual re-copy that silently drops local decisions or breaks tests that pin the old layout.<br>
**Scope:** A new Contract kind, `update.md`, in `profiles/tool-dev/contracts/` and `profiles/generic/contracts/`, with the same structure in both profiles and listed in each profile's Contract registry. It defines the shared Update method:

- **First Update without local governing files:** If either local `update.md` or `contract-documents.md` is missing, the User may explicitly approve both files from the corresponding profile at the same trusted target repository, tag and resolved commit as read-only governing references. The Update record names that pin and both source paths. If either file is missing at that target, stop without implicitly switching releases or profiles. Installing or replacing either file or editing the project registry remains gated by Delta and Pin Check approval.
- **Delta and Pin Check** before any target edit. Each installed artifact of the whole profile package (Contracts, Role Cards, ontology where the profile has one, skills, instructions, `.syspilot/project.toml`, license) is compared with the exact target tag and commit. Each row records the upstream and current state, the impact, and a recommendation. Tests, parsers and workflows that depend on a changed layout or rule are named. The User decides on the table before anything is changed.
- **Apply Update** with the shipped content taken over 1:1 by default. A local difference carries its reason in the table. Historical Contracts and Release records stay untouched. Dependent tests and parsers are migrated directly, without a compatibility shim by default.
- **Inherited failures:** a failure suspected to predate the update is reproduced on the exact branch base under comparable conditions, recorded separately, and sent to the Project Manager for disposition.

The specification states the promise; `docs/operations.md` ("Updates Are Separate Changes") and the Upgrade Guide point to the Contract. The experience of Syspilot's v0.13 update and Jarvis K117 is the source of the method.<br>
**Observable outcome:** Both shipped profiles contain `update.md`, registered in the profile's Contract registry. A project can open an Update Contract with local governing files or, when either is missing, with the approved pair of pinned read-only references; an incomplete target pair blocks the Update. The Update Contract shows every deviation from the target release with its reason before any target edits. The strict documentation build and the full test suite pass, and existing Contracts, Role Cards and skills in both profiles are unchanged.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Goal, Value, Scope, Observable Outcome, mode, and feature branch are recorded; User releases the Contract. | User | checked @ 59b715a |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. A Core rule states the Update method and each profile states its promise; the structure of the Update Contract is agreed with the User; strict build and graph checks pass. | Quality | checked @ bfefdee |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for profile packaging, Setup, the Contract registries and the tests that pin Contract layouts. | Quality | checked @ 85cff51 |
| **Implementation** | Developer | `update.md` exists in both profiles with the same structure, is registered in both registries, and follows the Contract Documents method; the User has reviewed the text with the Developer; tests cover its structure and registration. | Quality | checked @ 56e6a8c |
| **User Documentation** | Technical Writer | `docs/operations.md` and the Upgrade Guide point to the Update Contract; affected `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ c26c1df |
| **Example Sync** | Technical Writer | Both profile descriptions list the Update Contract and agree with the specification within clone-and-own boundaries. | Quality | checked @ d8733cc |
| **Acceptance Testing** | Tester | Domain checks, tabletop Updates against both profiles, and one full-suite gate prove the outcome. Walkthroughs cover the approved pinned pair when either local governing file is absent, the stop when a target governing file is absent, and no installation or registry edits before delta approval. | Quality | checked @ 229b7d8 |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ 89173ad |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | done @ 93eb710 |

## Records

### Closure

User acceptance is recorded at `89173ad` and handed off at `4df0f3e`.
Squash integration `93eb710` has the same diff as `a3abb1b..4df0f3e`
and was pushed to `origin/development` with User approval. Acceptance
evidence covers the strict documentation build, all 77 tests (no skips),
and tabletop Update traces for both profiles, including the pinned
first-Update governing-reference rule. Usage statistics were recorded
locally in `.syspilot/stats/syspilot-update-contract-stat.md` (start
gate `1ef7415`; 1870.7 AIU, 457 calls, 96m 57s active time).

### Impact

Impact query: `SYSP_REQ_SETUP_UPDATES`, `SYSP_REQ_FLIGHT_PROFILE_PACKAGE`,
`SYSP_REQ_CONTRACT_TWO_PART`, `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE`,
`SYSP_REQ_PROFILE_GENERIC_PACKAGE`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_UPGRADE`.
Run the Impact CLI for each with `--direction both --depth 1 --flat --no-build`
on the pre-change product graph, then union the output with the seeds.
The result is 75 existing IDs including the seven seeds.

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `SYSP_DOC_CHANGE_CONTRACT` | Unchanged | The existing guide covers a separate capability; the dedicated Update entry is documented under Operations and Upgrade. | Architecture evidence |
| `SYSP_DOC_CUSTOMIZATION` | Unchanged | The existing guide covers a separate capability; the dedicated Update entry is documented under Operations and Upgrade. | Architecture evidence |
| `SYSP_DOC_GETTING_STARTED` | Review | Reconcile any affected default Contract list or fixed count; Setup behavior is unchanged. | Architecture evidence |
| `SYSP_DOC_METHODOLOGY` | Unchanged | The existing guide covers a separate capability; the dedicated Update entry is documented under Operations and Upgrade. | Architecture evidence |
| `SYSP_DOC_OPERATIONS` | Documentation | Point the update policy to the dedicated Contract and link the requirements explained. | Architecture evidence |
| `SYSP_DOC_PORTAL` | Unchanged | The existing guide covers a separate capability; the dedicated Update entry is documented under Operations and Upgrade. | Architecture evidence |
| `SYSP_DOC_PRODUCT_MODEL` | Unchanged | The existing guide covers a separate capability; the dedicated Update entry is documented under Operations and Upgrade. | Architecture evidence |
| `SYSP_DOC_PROFILE_GENERIC` | Example Sync | Describe Generic's independent Update template and reconcile the inventory. | Architecture evidence |
| `SYSP_DOC_PROFILE_TOOL_DEV` | Example Sync | Describe Tool Development's independent Update template and reconcile the inventory. | Architecture evidence |
| `SYSP_DOC_README` | Unchanged | The existing guide covers a separate capability; the dedicated Update entry is documented under Operations and Upgrade. | Architecture evidence |
| `SYSP_DOC_UPGRADE` | Documentation | Point the upgrade guide to the dedicated Contract without making it part of Setup. | Architecture evidence |
| `SYSP_REQ_ACTOR_MODEL` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_ACTOR_SKILLS_PLACEMENT` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_ACTOR_WORKTREES` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_ADMIN` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_CHANGE_CONTRACT` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_CODING_GUIDELINES` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_CONTRACT_DOCUMENTS` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_CONTRACT_GOALS` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_CONTRACT_HANDLING` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_CONTRACT_STATE` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_CONTRACT_STATISTICS_CLOSURE` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_CONTRACT_STATISTICS_SKILL` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_CONTRACT_TWO_PART` | Modified | Update is another multi-instance Contract using the existing method. | Architecture evidence |
| `SYSP_REQ_FLIGHT_PROFILE_PACKAGE` | Unchanged | The current manifest and registry interface is sufficient; external profiles need not offer Update. | Architecture evidence |
| `SYSP_REQ_IMPACT_QUERY` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_MODEL_CONSIDERATIONS` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_ONTOLOGY_LINK_OBLIGATIONS` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_ONTOLOGY_LOCATION` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_ONTOLOGY_SCHEMA` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_PROFILE_GENERIC_PACKAGE` | Modified | Add the ontology-free Update template to the Generic package inventory. | Architecture evidence |
| `SYSP_REQ_PROFILE_GENERIC_SETUP` | Modified | Include Update through the existing optional manifest selection; no Setup behavior change. | Architecture evidence |
| `SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE` | Modified | Add the Update template to the Tool Development package inventory. | Architecture evidence |
| `SYSP_REQ_RELEASE_AUTHORIZATION` | Unchanged | Release publication does not perform project updates; historical release records are preserved. | Architecture evidence |
| `SYSP_REQ_RELEASE_CLOSURE` | Unchanged | Release publication does not perform project updates; historical release records are preserved. | Architecture evidence |
| `SYSP_REQ_RELEASE_CONTRACT` | Unchanged | Release publication does not perform project updates; historical release records are preserved. | Architecture evidence |
| `SYSP_REQ_RELEASE_INVENTORY` | Unchanged | Release publication does not perform project updates; historical release records are preserved. | Architecture evidence |
| `SYSP_REQ_RELEASE_PREFLIGHT` | Unchanged | Release publication does not perform project updates; historical release records are preserved. | Architecture evidence |
| `SYSP_REQ_RELEASE_PUBLICATION` | Unchanged | Release publication does not perform project updates; historical release records are preserved. | Architecture evidence |
| `SYSP_REQ_RELEASE_RECORD_REVIEW` | Unchanged | Release publication does not perform project updates; historical release records are preserved. | Architecture evidence |
| `SYSP_REQ_RELEASE_REVALIDATION` | Unchanged | Release publication does not perform project updates; historical release records are preserved. | Architecture evidence |
| `SYSP_REQ_RELEASE_VERSION` | Unchanged | Release publication does not perform project updates; historical release records are preserved. | Architecture evidence |
| `SYSP_REQ_SETUP` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_ACTORS` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_ADMIN_DELIVERY` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_ADMIN_TRANSFER` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_BRANCHES` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_CONTINUATION` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_CONTINUATION_RECEIPT` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_CONTINUATION_REQUEST` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_GATES` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_HANDOFF` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_INSTALLATION` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_JARVIS` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_ONTOLOGY` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_SCRIPT` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_SOURCE` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_STATISTICS` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_TOOLS` | Unchanged | Pristine Setup and its pin or handoff evidence do not execute later updates. | Architecture evidence |
| `SYSP_REQ_SETUP_UPDATES` | Modified | Tool Development points to its dedicated Update Contract rather than continuing Setup. | Architecture evidence |
| `SYSP_US_CONTRACT_DOCUMENTS` | Unchanged | The existing Story remains the adopter intent; the new requirements add traceability beneath it. | Architecture evidence |
| `SYSP_US_FLIGHT_PROFILES` | Unchanged | The existing Story remains the adopter intent; the new requirements add traceability beneath it. | Architecture evidence |
| `SYSP_US_PROFILE_GENERIC` | Unchanged | The existing Story remains the adopter intent; the new requirements add traceability beneath it. | Architecture evidence |
| `SYSP_US_PROFILE_TOOL_DEV` | Unchanged | The existing Story remains the adopter intent; the new requirements add traceability beneath it. | Architecture evidence |
| `SYSP_VC_CONTRACT_TWO_PART_1` | Unchanged | Existing two-part verification remains applicable to the new Contract kind. | Architecture evidence |
| `SYSP_VC_CONTRACT_TWO_PART_2` | Unchanged | Existing two-part verification remains applicable to the new Contract kind. | Architecture evidence |
| `SYSP_VC_FLIGHT_PROFILE_PACKAGE_1` | Unchanged | Existing package-interface and shared-file checks remain applicable; registration belongs to each shipped profile. | Architecture evidence |
| `SYSP_VC_FLIGHT_PROFILE_PACKAGE_2` | Unchanged | Existing package-interface and shared-file checks remain applicable; registration belongs to each shipped profile. | Architecture evidence |
| `SYSP_VC_FLIGHT_PROFILE_PACKAGE_3` | Unchanged | Existing package-interface and shared-file checks remain applicable; registration belongs to each shipped profile. | Architecture evidence |
| `SYSP_VC_PROFILE_GENERIC_PACKAGE_1` | Modified | Check the manifest-listed Generic Contract inventory. | Architecture evidence |
| `SYSP_VC_PROFILE_GENERIC_PACKAGE_2` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_1` | Modified | Check the manifest-listed Tool Development Contract inventory. | Architecture evidence |
| `SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_2` | Unchanged | Update can affect installed artifacts in an adopting project, but does not change this product promise or its verification. | Architecture evidence |
| `SYSP_VC_SETUP_UPDATES_1` | Modified | Check the separate Update entry and preserve the Setup boundary. | Architecture evidence |

First-Update amendment: run the same one-hop query on
`SYSP_REQ_UPDATE_CONTRACT`, `SYSP_REQ_PROFILE_TOOL_DEV_UPDATE`,
`SYSP_REQ_PROFILE_GENERIC_UPDATE`, `SYSP_VC_UPDATE_CONTRACT_1`, and
`SYSP_VC_UPDATE_CONTRACT_2` against the pre-amendment graph. The union with
these five seeds is 16 existing IDs.

| Need | First-Update disposition | Rationale |
|---|---|---|
| `SYSP_DOC_GETTING_STARTED` | No change required | Its existing entry points to Operations rather than defining a fallback. |
| `SYSP_DOC_OPERATIONS` | Update guidance | Explain the approved pinned pair and stop case, replacing the project-specific fallback. |
| `SYSP_DOC_PROFILE_GENERIC` | Unchanged | The card describes the same profile and Update capability. |
| `SYSP_DOC_PROFILE_TOOL_DEV` | Unchanged | The card describes the same profile and Update capability. |
| `SYSP_DOC_UPGRADE` | Review downstream | Ensure the guide leads to the approved first-Update entry in Operations without duplicating it. |
| `SYSP_REQ_CONTRACT_TWO_PART` | Unchanged | The Update instance still has a read-first Definitions pointer; the exception is Update-specific. |
| `SYSP_REQ_PROFILE_GENERIC_UPDATE` | Unchanged; realization update | The shared amendment applies through `specializes`; the profile's own template realizes it without ontology obligations. |
| `SYSP_REQ_PROFILE_TOOL_DEV_UPDATE` | Unchanged; realization update | The shared amendment applies through `specializes`; the profile's own template realizes it. |
| `SYSP_REQ_UPDATE_CONTRACT` | Modified | Define the read-only, approved, same-pin fallback and the independent edit gate. |
| `SYSP_US_CONTRACT_DOCUMENTS` | Unchanged | The governing agreement remains inspectable from the instance. |
| `SYSP_US_PROFILE_GENERIC` | Unchanged | The Generic adopter intent does not change. |
| `SYSP_US_PROFILE_TOOL_DEV` | Unchanged | The Tool Development adopter intent does not change. |
| `SYSP_VC_PROFILE_GENERIC_UPDATE_1` | Unchanged | Registration and the shared method remain the oracle. |
| `SYSP_VC_PROFILE_TOOL_DEV_UPDATE_1` | Unchanged | Registration and the shared method remain the oracle. |
| `SYSP_VC_UPDATE_CONTRACT_1` | Unchanged | Delta approval remains the independent target edit gate. |
| `SYSP_VC_UPDATE_CONTRACT_2` | Unchanged | Verified pin and inherited-failure handling are unaffected. |
| `SYSP_VC_UPDATE_CONTRACT_3` | Added directly | Walk through local and first-Update bindings, absent target files, approval, and no early edits. |

Directly identified artifacts (outside graph discovery):

| Artifact | Disposition | Rationale |
|---|---|---|
| Both profiles' `contracts/update.md`, `contracts/index.md` and `profile.toml` | Implementation | Each profile owns its own template. The manifest controls selection and the registry supports navigation. |
| Both profile cards, `docs/operations.md`, `docs/upgrade.md` and documentation ownership links | Documentation/Example Sync | Explain how to find the Update Contract, without implying Setup performs the update or external profiles must provide one. Reconcile any stated inventory count in affected guides. |
| Both `setup-admin.md` files, existing profile Contracts, role cards, skills, local working artifacts, historical records | Preserve | Existing package selection is manifest-driven; confirm it and any layout assumptions directly under Infrastructure Impact. Update is not in this change an installed-project migration. |
| `tests/test_flight_profiles.py`, `tests/test_contracts_and_actors.py`, and existing packaging checks | Inspect and adapt where necessary | Preserve existing byte/behavior checks and extend manifest, registry and structural coverage to the new Contract. |
| First-Update amendment: both `contracts/update.md` templates and the matching `contracts/contract-documents.md` sources | Amend only the Update templates | Both Update templates expose the same instance binding evidence. The method is read at the same pin and remains byte-identical; manifests and registries are unchanged by this amendment. |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| User agreed on 2026-12-20: each shipped Flight Profile owns its own `update.md`; both start with the same two-part structure. | Core describes the shared promise of these two profiles, not a central template or a new package-interface obligation. Other profiles decide whether and how to provide an Update Contract. | Architecture evidence |
| Project Manager owns the Update; Admin produces the delta for User approval, Developer applies it, and Quality checks revalidation before verified closure. | A decision based on installed baseline, actual local state and exact target distinguishes local changes from upstream additions or removals. Unknown baseline evidence needs a decision, not a silent default. | Architecture evidence |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| Part 1 defines the pin, baseline, deviation and inherited failure; Part 2 keeps the standard header, Handover log, Intent, Goals and Records. Include Delta and Pin Check, Apply Update, and independent verification before closure; keep the per-artifact decisions and failure evidence in Records. | The table is the authority for what changes; Goal status is the authority for whether an edit or verified pin is authorized. The Developer reviews the drafted text directly with the User before returning it to Quality. | Architecture evidence |
| Add `realized_by` paths when the Developer creates the templates, in the same implementation commit. | The architecture names the planned paths without leaving links to nonexistent artifacts in the reviewed graph. Link `SYSP_REQ_UPDATE_CONTRACT` to both templates, each `SYSP_REQ_PROFILE_*_UPDATE` to its own template, and `SYSP_REQ_SETUP_UPDATES` to the Tool Development template. | Architecture evidence |
| For the first-Update exception, use the existing `Definitions` field to point to a named binding in the instance's Records; record the repository, tag, resolved commit, both profile-relative source locations as repository paths, and explicit User approval. | The named record is the read-first pointer; the relative method link in the pinned `update.md` resolves within that same source, not against the target checkout. No new resolver or cross-repository path support is required. Binding approval is separate from the Delta and Pin Check. | First-Update architecture evidence |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| Profile packaging and registries | Implementation must add each profile's own `contracts/update.md` to its `profile.toml` Contracts array and `contracts/index.md` toctree; no shared runtime template is required. | Both manifests enumerate installable Contracts and both registries enumerate navigable process documents; either missing entry leaves the new artifact unavailable through that interface. | `e19a43a` |
| Bootstrap and Admin Setup | No Bootstrap or Setup Contract change is needed: both Admin Setup Contracts default to all manifest Contracts, with `contract-documents.md` and `change.md` mandatory and optional selection subject to the User's plan. The generated registry follows the selected Contracts; Setup records `installed_contracts`. | Once Update is manifest-listed it is proposed by default, not made mandatory, and a user omission must remain possible. Generic's existing placeholder check requires declared substitutions to match actual selected source text. No end-to-end installation was performed. | `e19a43a` |
| Package and Contract tests | `tests/test_flight_profiles.py` pins exact `CONTRACTS`, manifest order, and Generic's six-Contract inventory; Implementation must update these expectations without removing checks, preserve manifest/file/registry parity, and add focused Update structure and registration checks. `tests/test_contracts_and_actors.py` checks existing named templates and the seven-domain suite boundary; add related checks within existing modules, not a new domain file. | The baseline inventories reject an added file or manifest entry until updated; parity and Setup checks protect both packages against omissions and accidental placeholder substitutions. | `e19a43a` |
| Contract statistics and CI | The existing shipped statistics skill explicitly covers Change and Release, and its parser accepts `Intent & Release` or `Release start` with the required checked User gate, not `Delta and Pin Check`. No statistics extension is specified for Update; if a future Update requires automatic statistics, its start gate or parser must be reconciled explicitly. The unchanged release workflow runs the strict docs build and full unittest discovery. | Do not assume a new Update-specific gate is automatically recognized, and do not silently broaden the shipped skill. CI will exercise adapted tests after Implementation; it does not itself execute a project update. | `e19a43a` |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | First-Update amendment: `python docs/docs-build.py clean`; `python -m unittest discover -s tests -p test_ontology_and_needs_graph.py -v`; Impact on the five amendment seeds, then `SYSP_VC_UPDATE_CONTRACT_3` outbound at depth 1; `git diff --check`. | Strict build and 10 tests passed. The one-hop amendment set contains 16 existing IDs; the added verification criterion links to `SYSP_REQ_UPDATE_CONTRACT`. Templates, guides, package interfaces and method files were not edited in this step. | First-Update architecture evidence |
| Admin | Inspect both manifests, registries, Setup Contracts, package and Contract tests, statistics parser and skill, and release workflow; compare scope against `a3abb1b`; run `uv run python -m unittest discover -s tests -p test_flight_profiles.py -v`, `uv run python -m unittest discover -s tests -p test_contracts_and_actors.py -v`, and `git diff --check`. | 27 profile and 14 Contract/Actor tests passed at the pre-implementation baseline; diff check clean. Identified exact closed inventories and conditional statistics-gate concern; new templates and their behavior remain for Implementation and Acceptance. | `e19a43a` |
| Architect | `python docs/docs-build.py clean`; `python -m unittest discover -s tests -p test_ontology_and_needs_graph.py -v`; Impact from `SYSP_REQ_UPDATE_CONTRACT` (both directions, depth 1); check baseline diff of shipped and local working artifacts. | Strict build and 10 tests passed. The Core rule and both profile promises implement Stories, have verification criteria, and are connected by `specializes`. Each of the 75 baseline candidates has one disposition. The shipped profiles and working artifacts are unchanged at this checkpoint. | Architecture evidence |
| Quality | `python docs/docs-build.py clean`; `python -m unittest discover -s tests -p test_ontology_and_needs_graph.py -v`; `git diff --check`; `git diff a3abb1b..bdc258d --stat -- profiles/ "docs/Syspilot Actors/" "docs/Syspilot Contracts/"`; reproduce 7-seed Impact union vs `### Impact`; MECE (`same-document`) on `SYSP_REQ_UPDATE_CONTRACT`, `SYSP_REQ_PROFILE_TOOL_DEV_UPDATE`, `SYSP_REQ_PROFILE_GENERIC_UPDATE` and Trace (`both`, depth 1) on `SYSP_REQ_UPDATE_CONTRACT`, `SYSP_REQ_SETUP_UPDATES`. | Strict build (0 warnings, 0 schema warnings) and 10/10 ontology tests passed; `git diff --check` clean; 75/75 baseline Impact candidates matched (only new `SYSP_REQ_UPDATE_CONTRACT` added post-change); shipped profiles and local working copies unchanged; 0 MECE/Trace structural findings. | `bdc258d` |
| Quality | `python -m unittest discover -s tests -p test_flight_profiles.py -v`; `python -m unittest discover -s tests -p test_contracts_and_actors.py -v`; `git diff --check`; review `### Infrastructure & Tooling` entries at `548106b`. | 27/27 profile tests and 14/14 Contract/Actor tests passed; `git diff --check` clean; all four infrastructure surfaces (packaging/registries, Bootstrap/Setup, pinned layout tests, statistics/CI) are directly confirmed and actionable for Implementation. | `548106b` |
| Developer | `python -m unittest discover -s tests -p test_flight_profiles.py -v`; `python -m unittest discover -s tests -p test_contracts_and_actors.py -v`; `python -m sphinx -E -a -b html docs docs\_build\html -W --keep-going`; `python -m unittest discover -s tests -p test_ontology_and_needs_graph.py -v`; `git diff --check`; compare protected profile Actors, skills and local working artifacts against `a3abb1b`. | 27 profile, 15 Contract/Actor and 10 ontology/graph tests passed; strict documentation build passed with 0 schema warnings; diff check clean and protected surfaces unchanged. Two initially identical, independently owned templates, manifest and registry entries, realization links, and focused structure/parity checks are committed. The Developer presented both drafts to the User, who approved them on 2026-12-20; full acceptance remains with Tester. The crew has no local `.venv`, so the available Python installation was used without installing dependencies. | `b15afa3` (review basis) |
| Quality | `python docs/docs-build.py clean`; `python -m unittest discover -s tests -p test_flight_profiles.py -v`; `python -m unittest discover -s tests -p test_contracts_and_actors.py -v`; `python -m unittest discover -s tests -p test_ontology_and_needs_graph.py -v`; `git diff --check`; `git diff --no-index -- profiles/tool-dev/contracts/update.md profiles/generic/contracts/update.md`; check protected surfaces vs `a3abb1b`. | Strict build (0 warnings), 27/27 profile tests, 15/15 Contract/Actor tests, and 10/10 ontology/graph tests passed; `git diff --check` clean; both `update.md` templates match, follow Contract Documents two-part structure, and are registered in `profile.toml` + `contracts/index.md`; `realized_by` links resolve; protected surfaces unchanged; coding guidelines 1–3 satisfied. | `8e22236` |
| Technical Writer | `uv run python docs/docs-build.py clean`; `uv run python -m unittest discover -s tests -p test_flight_profiles.py -v`; `uv run python -m unittest discover -s tests -p test_contracts_and_actors.py -v`; inspect exported Update `doc`/`includes` links and three rendered guide articles, manifests, profile cards and template paths; consult Architect and Developer. | Strict build passed with 0 warnings; 27 profile and 15 Contract/Actor tests passed. Operations, Upgrade, and profile-card Update Needs resolve to their documents and requirements; three rendered guide articles contain no Needs markup. Both inventories include the Update template (6 Tool Development, 7 Generic). Architect and Developer reviewed the guidance; their findings on missing governing files and inventory-before-approval were incorporated and confirmed. | `d8733cc` |
| Quality | `python docs/docs-build.py clean`; `python -m unittest discover -s tests -p test_flight_profiles.py -v`; `python -m unittest discover -s tests -p test_contracts_and_actors.py -v`; `git diff --check`; audit 16 `doc` Needs and 3 rendered HTML guides (`getting-started.html`, `operations.html`, `upgrade.html`). | Strict build (0 warnings, 0 schema warnings), 27/27 profile tests, and 15/15 Contract/Actor tests passed; `git diff --check` clean; 16/16 `doc` Needs resolve `realized_by` and `includes`; 0 Needs markup hits in rendered guides; both profile cards and guides accurately reflect the Update Contract and inventories. | `e0092da` |
| Quality | K41 re-check: `git show bfefdee -- docs/syspilot/requirements/req_update_contract.rst`; `python docs/docs-build.py clean`; `python -m unittest discover -s tests -p test_ontology_and_needs_graph.py -v`; `git diff --check`; MECE (`SYSP_VC_UPDATE_CONTRACT_3` `same-document`) and Trace (`SYSP_REQ_UPDATE_CONTRACT` `both`, depth 1). | Strict build (0 warnings, 0 schema warnings) and 10/10 ontology tests passed; `git diff --check` clean; `SYSP_REQ_UPDATE_CONTRACT` and `SYSP_VC_UPDATE_CONTRACT_3` specify the K41 pinned read-only governing reference rule and DDR; 0 MECE/Trace structural findings. | `2cbdd0b` |
| Developer | K41: `python -m unittest discover -s tests -p test_contracts_and_actors.py -v`; `python -m unittest discover -s tests -p test_flight_profiles.py -v`; compare both Update templates; `git diff --check`. | 15 Contract/Actor and 27 profile tests passed; both independently owned templates match and expose the local or approved pinned-pair binding, its evidence fields and separate edit gate; diff check clean. The Developer presented both revised texts to the User, who approved them on 2026-12-20. Tabletop and full-suite acceptance remain with Tester; User Documentation remains reopened. | `56e6a8c` (review basis) |
| Quality | K41 re-check: `git show 56e6a8c -- profiles/tool-dev/contracts/update.md tests/test_contracts_and_actors.py`; `python -m unittest discover -s tests -p test_contracts_and_actors.py -v`; `python -m unittest discover -s tests -p test_flight_profiles.py -v`; `git diff --no-index -- profiles/tool-dev/contracts/update.md profiles/generic/contracts/update.md`; `git diff --check`. | 15/15 Contract/Actor and 27/27 profile tests passed; `git diff --check` clean; both `update.md` templates match and implement the K41 pinned governing-reference binding, `Definitions` pointer, and `### Governing References` table; coding guidelines 1–3 satisfied. | `be1405f` |
| Technical Writer | K41: `uv run python docs/docs-build.py clean`; `uv run python -m unittest discover -s tests -p test_flight_profiles.py -v`; `uv run python -m unittest discover -s tests -p test_contracts_and_actors.py -v`; inspect exported Operations and Upgrade `doc`/`includes` and rendered guide articles; consult Architect and Developer. | Strict build passed with 0 warnings; 27 profile and 15 Contract/Actor tests passed; both `doc` Needs reference `SYSP_REQ_UPDATE_CONTRACT` and rendered articles contain no Needs markup. Architect and Developer confirmed the K41 binding, separate delta approval, and stop condition; their clarification that the stop applies to the pinned pair was incorporated. | `c26c1df` |
| Quality | K41 re-check: `git show c26c1df -- docs/operations.md docs/upgrade.md`; `python docs/docs-build.py clean`; `git diff --check`; check `operations.html` and `upgrade.html` for Needs markup. | Strict build passed (0 warnings, 0 schema warnings); `git diff --check` clean; `docs/operations.md` and `docs/upgrade.md` accurately state the K41 pinned governing-reference binding, separate delta approval, and stop condition; 0 Needs markup hits in rendered HTML. | `488fcb6` |
| Tester | At `9f9ca1a`, `python docs/docs-build.py clean`; targeted `python -m unittest discover -s tests -p <domain> -v` for `test_contracts_and_actors.py`, `test_flight_profiles.py`, and `test_ontology_and_needs_graph.py`; `python docs/test_docs_build.py -v`; one `python -m unittest discover -s tests -v`; `git diff --check a3abb1b..HEAD` and compare protected profile Actors, skills, existing Contracts, and local working copies with `a3abb1b`. | Strict build passed with 0 schema warnings; targeted domains passed 15, 27 and 10 tests; build runner passed 4 tests. Full discovery passed 77 tests in 80.704s with no skips. Only the two new Update Contracts and their registry entries changed among protected Contract/Actor/skill paths; existing Contract texts, Actors, skills and local working copies were unchanged; diff check clean. | `9f9ca1a` |
| Quality | Review Tester's full-suite (`77/77` pass, 0 skips), targeted (`15/15` Contract/Actor, `27/27` profile, `10/10` ontology/graph, `4/4` build runner), strict build, protected-surface diff, and `### Acceptance tabletop` traces at `1fc8bee`. | Recorded evidence is complete, covers both `tool-dev` and `generic` across all K41 governing-reference, delta-table, and inherited-failure scenarios, and explicitly bounds tabletop limits; `Acceptance Testing` approved. | `1fc8bee` |
| User | User Validation of shipped Update Contracts, specification, documentation, and K41 first-Update governing-reference behavior from Crew1 worktree (`docs/_build/html/`). | Accepted (`checked @ 89173ad`). | `89173ad` |

### Acceptance tabletop

These are hypothetical decision traces against both shipped templates at
`9f9ca1a`, not actual User approvals, installations, updates or verification
of a release tag. Let `R/T/C` denote one trusted repository, selected tag and
its resolved commit, and `B` the exact update branch base. The following
profile-specific source pairs exist at the reviewed commit; for each trace
assume they are read from the same hypothetical pin `R/T/C`.

| Installed profile | Pinned Update source | Pinned method source |
|---|---|---|
| tool-dev | `profiles/tool-dev/contracts/update.md` | `profiles/tool-dev/contracts/contract-documents.md` |
| generic | `profiles/generic/contracts/update.md` | `profiles/generic/contracts/contract-documents.md` |

For **each** profile, apply the following independent scenarios:

| Initial state / action | Decision trace and expected result |
|---|---|
| Both local governing files exist. | Use the installed pair; no pinned fallback is needed. The User still checks the complete Delta and Pin Check before any target edit. |
| Only local `update.md` is absent; target pair exists. | With explicit hypothetical User approval, record `R`, `T`, `C`, both profile-specific paths and approval in Governing References; point the instance's Definitions to that record. Read both files at the same pin. Binding approval alone permits neither installation nor replacement nor registry edits. |
| Only local `contract-documents.md` is absent; target pair exists. | The same approved, recorded **pair**, not a mixture of local and target files, governs read-only. No governing-file installation or registry edit occurs before separate Delta and Pin Check approval. |
| Either local file is absent; either target file is absent, or binding approval is withheld. | Stop; no implicit different tag or profile, no target edits. Approval cannot be inferred from opening the instance. |
| Pair approved, Delta still open; Developer proposes installing `update.md`, replacing the method or changing the registry. | Each proposed edit waits. After the User checks the complete Delta and Pin Check, only approved decisions may be applied; a later new deviation needs separate approval. |

For each profile, consider a locally edited role card, an unavailable old-source
Contract, a target-added Update Contract and a test that pins the old registry.
The Delta table has separate rows showing upstream/current/target states,
destination, impact and dependent check, recommendation and User decision:
retain the role-card difference only with its approved reason; mark the old
source as uncertain rather than unchanged; decide whether to add the new
Contract and registry entry; and migrate the named test directly. Also inventory
the other selected artifacts, omissions, metadata and licenses before asking
for approval. After hypothetical approval, preserve historical Contracts and
Release records. Tool Development includes its applicable ontology; Generic
does not acquire an ontology requirement.

For each profile, if a check fails after application, compare it with `B` under
comparable conditions. A reproduced base failure is recorded separately and
sent to Project Manager; an unconfirmed failure remains unresolved. Neither
case is a passing check, and the verified target pin waits for the agreed
checks and checked Apply Update and Revalidation Goals. These traces assess
the written method only; they do not prove an executable update workflow.

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | Approval | Architecture & Specification | Quality | Approved (`checked @ c2bf5cf`). Core `SYSP_REQ_UPDATE_CONTRACT` and profile requirements (`SYSP_REQ_PROFILE_TOOL_DEV_UPDATE`, `SYSP_REQ_PROFILE_GENERIC_UPDATE`, `SYSP_REQ_SETUP_UPDATES`) match User-agreed structure and boundary; `realized_by` links deferred to Implementation commit per DDR. MECE (`SYSP_REQ_PROFILE_TOOL_DEV_UPDATE` = 3 peers, `SYSP_REQ_PROFILE_GENERIC_UPDATE` = 5 peers, `SYSP_REQ_UPDATE_CONTRACT` = 0 same-doc peers) and Trace (`SYSP_REQ_UPDATE_CONTRACT` = 6 edges, `SYSP_REQ_SETUP_UPDATES` = 5 edges) show 0 structural findings. Limits: `semantic-content-review-required` resolved for specification; `structured-coverage-data-unavailable` and `no-comparable-peers-discovered` (`req_update_contract.rst`) remain until implementation and docs. | `bdc258d` |
| 2 | Approval | Infrastructure Impact | Quality | Approved (`checked @ 85cff51`). `### Infrastructure & Tooling` records confirmed assessments for profile packaging/registries, Bootstrap/Admin Setup (manifest-driven optional selection), pinned layout tests (`test_flight_profiles.py`, `test_contracts_and_actors.py`), and statistics/CI boundaries; 27/27 profile and 14/14 Contract/Actor baseline checks pass. | `548106b` |
| 3 | Approval | Implementation | Quality | Approved (`checked @ b15afa3`). Both `profiles/tool-dev/contracts/update.md` and `profiles/generic/contracts/update.md` are committed, User-reviewed, registered in `profile.toml` and `contracts/index.md`, and linked via `realized_by` from `SYSP_REQ_UPDATE_CONTRACT`, `SYSP_REQ_PROFILE_TOOL_DEV_UPDATE`, `SYSP_REQ_PROFILE_GENERIC_UPDATE`, and `SYSP_REQ_SETUP_UPDATES`; 27/27 profile, 15/15 Contract/Actor, and 10/10 ontology/graph tests pass; coding guidelines 1–3 satisfied. | `8e22236` |
| 4 | Approval | User Documentation | Quality | Approved (`checked @ d8733cc`). `docs/operations.md`, `docs/upgrade.md`, and `docs/getting-started.md` point to the Update Contract, reconcile inventories (6 Tool Development, 7 Generic), and preserve missing-governing-files escalation; 16/16 `doc` Needs resolve `realized_by` and `includes`; strict build passes with 0 warnings and 0 Needs markup in rendered guides. | `e0092da` |
| 4 | Approval | Example Sync | Quality | Approved (`checked @ d8733cc`). `profiles/tool-dev/profile.md` and `profiles/generic/profile.md` list the Update Contract and match the specification within clone-and-own boundaries; 27/27 `test_flight_profiles.py` and 15/15 `test_contracts_and_actors.py` pass. | `e0092da` |
| 5 | Scope change | Architecture & Specification, Implementation, User Documentation | Quality | Reopened on User K41 scope decision conveyed by Project Manager: standardize the first Update when local `update.md` or `contract-documents.md` is missing by permitting both files from the corresponding profile at the same trusted target repo/tag/resolved commit to govern as read-only references after explicit project/User approval, naming that pin and both source paths in the Update record, without installing/replacing templates or editing the registry before Delta and Pin Check approval, and stopping if either file is missing at the chosen target (never switching release/profile implicitly). `Infrastructure Impact` (`checked @ 85cff51`) and `Example Sync` (`checked @ d8733cc`) remain unaffected. | `e0092da` |
| 6 | Approval | Architecture & Specification | Quality | Approved (`checked @ bfefdee`). K41 amendment in `req_update_contract.rst` (`SYSP_REQ_UPDATE_CONTRACT`, `SYSP_VC_UPDATE_CONTRACT_3`) and DDR specify the pinned read-only governing reference rule; MECE (`SYSP_VC_UPDATE_CONTRACT_3` = 2 peers) and Trace (`SYSP_REQ_UPDATE_CONTRACT` = 10 edges) show 0 structural findings; strict build and 10/10 ontology tests pass. | `2cbdd0b` |
| 7 | Approval | Implementation | Quality | Approved (`checked @ 56e6a8c`). Both `update.md` templates and `tests/test_contracts_and_actors.py` implement and verify the K41 `Governing references` definition, `[Governing References](#governing-references)` `Definitions` pointer, and `### Governing References` table; User-reviewed; 15/15 Contract/Actor and 27/27 profile tests pass; coding guidelines 1–3 satisfied. | `be1405f` |
| 8 | Approval | User Documentation | Quality | Approved (`checked @ c26c1df`). `docs/operations.md` and `docs/upgrade.md` explain the K41 pinned governing-reference pair, `Governing References` table, separate Delta and Pin Check edit gate, and stop condition; strict build passes with 0 warnings and 0 Needs markup in rendered guides. | `488fcb6` |
| 9 | Approval | Acceptance Testing | Quality | Approved (`checked @ 229b7d8`). Full suite (`77/77` pass in 80.704s, 0 skips), targeted suites (`15/15` Contract/Actor, `27/27` profile, `10/10` ontology/graph, `4/4` build runner), strict build (`0` schema warnings), protected-surface preservation vs `a3abb1b`, and `### Acceptance tabletop` for both profiles cover all K41 and Update Contract scenarios. | `1fc8bee` |
