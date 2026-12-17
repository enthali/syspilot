# Change Contract: actor-registry-path-spec-cleanup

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
| 2026-12-12 | 06:25 | Project Manager | Architect@Crew2 | User approved Contract release; handing over on `Crew2` for specification and architecture impact analysis. |
| 2026-12-12 | 06:36 | Architect@Crew2 | Developer@Crew2 | Updated `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, and `SYSP_AC_SETUP_3` to match the role-specific starter-path rules; clean Sphinx build (0 warnings), MECE/Trace, and 70 targeted tests pass; `Affected Artifacts` dispositioned (including `docs/Syspilot Actors/index.md` line 7). |
| 2026-12-12 | 06:40 | Developer@Crew2 | Technical Writer@Crew2 | Added regression coverage linking the three corrected Needs to the shipped role-specific seed mapping; 72 related tests and `git diff --check` pass, and `docs/Syspilot Actors/index.md` line 7 remains for documentation disposition. |
| 2026-12-12 | 06:43 | Technical Writer@Crew2 | Tester@Crew2 | Aligned `docs/Syspilot Actors/index.md` line 7 with `SYSP_REQ_ACTOR_MODEL` and `SYSP_REQ_ACTOR_SEEDS` and confirmed remaining user-facing guides make no blanket Contract-registry claim; Architect factual review and clean Sphinx build (0 warnings) pass. |
| 2026-12-12 | 06:49 | Tester@Crew2 | Quality@Crew2 | Added and mutation-checked exact rendered-path and Actor-guide acceptance scenarios; 577 tests pass (1 skipped), strict docs build passes with 0 warnings, and targeted MECE/Trace checks report no findings. |
| 2026-12-12 | 06:50 | Quality@Crew2 | Reviewed the role mapping and verification evidence; returned to Architect because duplicated rules and acceptance gaps leave the original drift risk open. |
| 2026-12-12 | 06:57 | Architect@Crew2 | Technical Writer@Crew2 | Replaced duplicated eight-role lists in `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, and `SYSP_AC_SETUP_3` with direct references to `SYSP_REQ_ACTOR_SEEDS` while keeping each Need's distinct obligation/check; cross-read all eight shipped seeds and verified clean Sphinx build (0 warnings) and MECE/Trace (`findings: []`). |
| 2026-12-12 | 07:00 | Technical Writer@Crew2 | Developer@Crew2 | Aligned `docs/Syspilot Actors/index.md` line 7 to defer to `docs/Example Actor Memory Seeds/index.md` without repeating the eight-role partition (Open Quality Issue 1); Architect factual review and clean Sphinx build (0 warnings) pass. |
| 2026-12-12 | 07:02 | Developer@Crew2 | Tester@Crew2 | Replaced Developer-owned prose pins with canonical-reference and no-duplication regressions; both focused checks pass, while the Tester-owned Actor-guide acceptance assertion still expects the superseded duplicated wording. |
| 2026-12-12 | 07:07 | Tester@Crew2 | Quality@Crew2 | Replaced stale guide-policy pins with canonical-authority checks, tightened exact code-span enforcement, and mutation-checked extra `docs/conf.py` and blanket-registry additions; 32 focused and 577 full-suite tests pass (1 skipped), with a clean strict docs build. |
| 2026-12-12 | 07:08 | Quality@Crew2 | User | Quality recorded `proceed` with no open issues and communicated the evidence directly to Project Manager; User validation is pending. |
| 2026-12-12 | 10:59 | User | Project Manager | User approved and accepted the verified outcome for Closure, squash integration, and push to origin/development. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew2 | Project Manager | released |
| development | Project Manager | released |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User directed starting Backlog #24 (`actor-registry-path-spec-cleanup`) on `Crew2` on 2026-12-12 to resolve the pre-existing Actor registry-path specification conflict surfaced by Quality during `retire-release-actor` and `worktree-crew-default-and-simple-setup`.

### Goal

Resolve the pre-existing specification conflict between older Actor-model Needs (`SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, and `SYSP_AC_SETUP_3`) and the settled v0.12.0 role-specific Actor seed design (`SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_ACTOR_SEEDS`, and `docs/Example Actor Memory Seeds/`):
- Update `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, and `SYSP_AC_SETUP_3` so that every Actor's starter context names its role card, only the `Project Manager` starter context requires the Contract-registry pointer (because other Actors receive active Contract instances through handoff), and `Developer`, `Tester`, and `Quality` carry the coding-guidelines pointer as specified in `SYSP_REQ_ACTOR_SEEDS`.

### Value

Quality flagged this specification contradiction in two consecutive reviews (`retire-release-actor` and `worktree-crew-default-and-simple-setup`). Aligning the three older Needs eliminates the false conflict and keeps the entire specification graph internally consistent with the shipped role-specific starter seeds.

### Scope

- Product specifications and verification criteria in `docs/syspilot/requirements/req_actor_model.rst` (`SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`) and `docs/syspilot/userstories/us_setup.rst` (`SYSP_AC_SETUP_3`).
- Any user-facing documentation or tests that still assert the superseded "every Actor's context names the Contract registry" rule.

### Observable Outcome

- `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, and `SYSP_AC_SETUP_3` agree with `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_ACTOR_SEEDS`, and `docs/Example Actor Memory Seeds/`: every Actor names its role card, only `Project Manager` requires the Contract-registry pointer, and `Developer`/`Tester`/`Quality` name the coding-guidelines path.
- Strict documentation build (`uv run python docs/docs-build.py clean`) passes with 0 warnings, MECE/Trace checks pass with zero baseline conflict, and the full test suite passes.

## Artifacts, Ownership And Process Gates

**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User approved Contract release on 2026-12-12 | approved |
| Version control | yes | Project Manager | Branch `feature/actor-registry-path-spec-cleanup` created from `development` at `8988baf` in `Crew2`; squash-integrated into `development` at `24024df` and `development` pushed to `origin` after the closure commit | merged |
| Infrastructure impact | not applicable: this Change aligns three existing specification Needs (and any affected guide wording/tests) with the already-shipped role-specific Actor seeds; no workflow, CI, or packaging artifact is affected | Admin | — | not applicable |
| Product specification and architecture decisions | yes | Architect | `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, and `SYSP_AC_SETUP_3` reference `SYSP_REQ_ACTOR_SEEDS` as the single canonical starter-path authority while retaining each Need's distinct obligation/check; cross-read against all eight shipped seeds in `docs/Example Actor Memory Seeds/`; all 24 Impact-reported Need IDs plus hand-added artifacts dispositioned; `uv run python docs/docs-build.py clean` (0 warnings) and MECE/Trace (`findings: []`) passed | complete |
| User-facing documentation | yes | Technical Writer | Updated `docs/Syspilot Actors/index.md` line 7 to defer to `docs/Example Actor Memory Seeds/index.md` without duplicating the eight-role partition and confirmed no other user-facing guide claims every Actor holds the Contract registry; Architect factual review recorded; `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings | complete |
| Example sync | not applicable: `docs/Example Actor Memory Seeds/` and `docs/Example Actors/` already implement the settled v0.12.0 PM-only Contract-registry seed design | Technical Writer | — | not applicable |
| Implementation and unit verification | yes | Developer | Updated `tests/test_acceptance_coding_guidelines_seeds.py` so regressions require the three corrected Needs to reference `SYSP_REQ_ACTOR_SEEDS`, retain distinct obligations, and avoid copied Contract-registry/coding-guideline policy; focused checks pass and `git diff --check` passes | complete |
| Acceptance test design and results | yes | Tester | `tests/test_acceptance_coding_guidelines_seeds.py` adds exact rendered-path resolution and Actor-guide consistency acceptance scenarios; both scenarios killed by targeted mutations; full suite, strict documentation build, MECE/Trace, and whitespace checks pass | complete |
| Quality review | yes | Quality | Confirmed canonical starter-path references, reviewed the recorded build and test results, and found no remaining quality issues | complete |
| User validation and approval | yes | User | User approved and accepted the verified outcome on 2026-12-12 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, crew-filtered checkout statistics run, and squash integration at `24024df` recorded; pushing `development` to `origin` and detaching/releasing `Crew2` and `development` follow this closure commit | complete |

## Architecture And Specification

**Status:** complete

### Affected Artifacts

Impact query: `uv run python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat --no-build` run for `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, and `SYSP_AC_SETUP_3`.

| Artifact | Change | Rationale |
|---|---|---|
| `SYSP_REQ_ACTOR_MODEL` (`docs/syspilot/requirements/req_actor_model.rst`) | modified | Replaced the blanket role-card-and-process-registry requirement (and removed duplicated per-role enumeration) so every actor's starter `context.md` carries the exact role-specific authority paths defined for its role in `SYSP_REQ_ACTOR_SEEDS` as project-root-relative code spans that resolve to existing files |
| `SYSP_VC_ACTOR_MODEL_2` (`docs/syspilot/requirements/req_actor_model.rst`) | modified | Updated verification criterion to check that each actor's starter `context.md` contains exact code-span paths matching its role in `SYSP_REQ_ACTOR_SEEDS`, each written as a project-root-relative path resolving to an existing file |
| `SYSP_AC_SETUP_3` (`docs/syspilot/userstories/us_setup.rst`) | modified | Updated acceptance criterion so each created Actor's `context.md` carries the exact starter paths defined for its role in `SYSP_REQ_ACTOR_SEEDS` as project-root-relative code spans resolving to installed or confirmed target files, without copying the per-role table |
| `SYSP_DOC_CUSTOMIZATION` (`docs/customization.md`) | no change | Customization guide discusses local actor memory and role cards without claiming every actor's `context.md` carries the Contract registry path; Technical Writer confirms user-facing surfaces |
| `SYSP_DOC_EXAMPLE_ACTORS` (`docs/Example Actors/index.md`) | no change | Example Actors index describes role-card copying and deviations without claiming non-PM contexts carry the Contract registry path; `Example sync` is `not applicable` |
| `SYSP_DOC_GETTING_STARTED` (`docs/getting-started.md`) | no change | Getting-started guide describes Bootstrap and Admin Setup without asserting the superseded registry-path rule; Technical Writer confirms user-facing surfaces |
| `SYSP_DOC_METHODOLOGY` (`docs/methodology.md`) | no change | Methodology guide distinguishes durable role cards, Contract processes, and actor memory without asserting the superseded registry-path rule; Technical Writer confirms user-facing surfaces |
| `SYSP_DOC_PORTAL` (`docs/index.rst`) | no change | Documentation portal lists product and user-guide entry points without starter-seed claims |
| `SYSP_DOC_PRODUCT_MODEL` (`docs/product-model.md`) | no change | Product-model guide describes the Actor/Contract/Ontology split without asserting the superseded registry-path rule; Technical Writer confirms user-facing surfaces |
| `SYSP_DOC_README` (`README.md`) | no change | Repository overview makes no claim about per-actor starter `context.md` paths |
| `SYSP_DOC_UPGRADE` (`docs/upgrade.md`) | no change | Already documents the v0.12.0 role-specific seed rule (role card for all, Contract registry for `Project Manager` only, coding guidelines for `Developer`, `Tester`, and `Quality`) |
| `SYSP_REQ_ACTOR_WORKTREES` (`docs/syspilot/requirements/req_actor_model.rst`) | no change | Specializes `SYSP_REQ_ACTOR_MODEL` for root vs. worktree crew topology and Jarvis Resource Mutex lifetime, which is orthogonal to starter `context.md` authority pointers |
| `SYSP_REQ_ADMIN` (`docs/syspilot/requirements/req_actors.rst`) | no change | Defines public `Admin` role-card obligations; `Admin` starter seed carries its role card alone |
| `SYSP_REQ_ARCHITECT` (`docs/syspilot/requirements/req_actors.rst`) | no change | Defines public `Architect` role-card obligations; `Architect` starter seed carries its role card alone |
| `SYSP_REQ_DEVELOPER` (`docs/syspilot/requirements/req_actors.rst`) | no change | Defines public `Developer` role-card obligations (including coding guidelines adherence); `Developer` starter seed carries role card and coding guidelines |
| `SYSP_REQ_PROJECT_MANAGER` (`docs/syspilot/requirements/req_actors.rst`) | no change | Defines public `Project Manager` role-card obligations (including Contract initialization from templates); `Project Manager` starter seed carries role card and Contract registry |
| `SYSP_REQ_QUALITY` (`docs/syspilot/requirements/req_actors.rst`) | no change | Defines public `Quality` role-card obligations (including coding guidelines review); `Quality` starter seed carries role card and coding guidelines |
| `SYSP_REQ_RESEARCH` (`docs/syspilot/requirements/req_actors.rst`) | no change | Defines public `Research` role-card obligations; `Research` starter seed carries its role card alone |
| `SYSP_REQ_TECHNICAL_WRITER` (`docs/syspilot/requirements/req_actors.rst`) | no change | Defines public `Technical Writer` role-card obligations; `Technical Writer` starter seed carries its role card alone |
| `SYSP_REQ_TESTER` (`docs/syspilot/requirements/req_actors.rst`) | no change | Defines public `Tester` role-card obligations (including coding guidelines adherence); `Tester` starter seed carries role card and coding guidelines |
| `SYSP_US_ACTOR_MODEL` (`docs/syspilot/userstories/us_actor_model.rst`) | no change | User-story goal (clear roles and explicit process authority without duplicating Jarvis Kernel behavior) remains satisfied because `Project Manager` initializes Contracts from the registry and active Contract instances name their governing `Process` on handoff |
| `SYSP_US_SETUP` (`docs/syspilot/userstories/us_setup.rst`) | no change | User-story goal (pristine setup installing working Actors, Contracts, ontology, and building docs) remains satisfied and is validated by updated `SYSP_AC_SETUP_3` |
| `SYSP_VC_ACTOR_MODEL_1` (`docs/syspilot/requirements/req_actor_model.rst`) | no change | Verifies public role-card fields, project neutrality, and positive wording, which are unchanged |
| `SYSP_VC_ACTOR_MODEL_3` (`docs/syspilot/requirements/req_actor_model.rst`) | no change | Verifies Contract/process responsibility assignment and non-duplication of Jarvis Actor Kernel behavior, which are unchanged |
| `SYSP_AC_ACTOR_MODEL_1` (`docs/syspilot/userstories/us_actor_model.rst`, added by hand) | no change | Inspected at depth 2 via `SYSP_US_ACTOR_MODEL`: following an actor's `context.md` and public documentation still identifies its role, the applicable process registry, and the Jarvis Kernel boundary |
| `SYSP_REQ_ACTOR_SEEDS` (`docs/syspilot/requirements/req_examples.rst`, added by hand) | no change | Authoritative role-specific seed requirement with which `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, and `SYSP_AC_SETUP_3` are now aligned |
| `SYSP_REQ_SETUP_ACTORS` (`docs/syspilot/requirements/req_setup.rst`, added by hand) | no change | Authoritative Setup Actor-provisioning requirement whose rendered starter `context.md` and pre-existing Actor checks already follow the role-specific seed rule |
| `docs/Syspilot Actors/index.md` (added by hand) | modified | Non-Need `:realized_by:` target of `SYSP_REQ_ACTOR_MODEL` (and rendered page in `docs/index.rst`); aligns line 7 so it defers to the canonical starter-seed authority (`docs/Example Actor Memory Seeds/index.md`) instead of asserting a blanket Contract-registry rule or duplicating the eight-role partition |
| `tests/` (added by hand) | modified | Non-Need test suite covering canonical-authority regression checks and exact code-span acceptance checks for `SYSP_VC_ACTOR_MODEL_2` and `SYSP_AC_SETUP_3` |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Reference `SYSP_REQ_ACTOR_SEEDS` as the single canonical starter-path authority (Coding Guidelines rule 3) | `SYSP_REQ_ACTOR_SEEDS` owns the per-role placeholder partition (`{role card path}` for all eight; `{contract registry path}` for `Project Manager`; `{coding guidelines path}` for `Developer`, `Tester`, and `Quality`; none beyond role card for `Admin`, `Architect`, `Research`, and `Technical Writer`). Enumerating that partition again in `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, and `SYSP_AC_SETUP_3` recreated the multi-copy drift risk flagged in `Open Quality Issues`. Each Need now cites `SYSP_REQ_ACTOR_SEEDS` and states only its distinct obligation or check: Actor-model authority resolution (`SYSP_REQ_ACTOR_MODEL`), exact starter code-span set and file-existence verification (`SYSP_VC_ACTOR_MODEL_2`), and Pristine Setup target-project acceptance (`SYSP_AC_SETUP_3`) |
| Require exact code-span path set in `SYSP_VC_ACTOR_MODEL_2` and cross-read all eight shipped seeds | Cross-read all eight files in `docs/Example Actor Memory Seeds/` (`Project Manager.md`, `Architect.md`, `Developer.md`, `Tester.md`, `Quality.md`, `Research.md`, `Technical Writer.md`, `Admin.md`): every code span in every shipped seed is a starter-path placeholder (`{role card path}`, `{contract registry path}`, or `{coding guidelines path}`). Requiring starter `context.md` to contain **exact** code-span paths matching `SYSP_REQ_ACTOR_SEEDS` rejects unexpected non-Markdown code spans (such as `docs/conf.py`) while preserving actor-owned memory evolution after creation |
| Surface `docs/Syspilot Actors/index.md` line 7 in `Affected Artifacts` | `SYSP_REQ_ACTOR_MODEL` sets `:realized_by: docs/Syspilot Actors/index.md`, which is a plain path option not returned as a Need ID by `get_need_links.py`; Technical Writer aligns line 7 to reference the authoritative starter-seed documentation rather than maintaining a competing prose copy |
| Strict documentation build, MECE/Trace, and whitespace check after specification revision | `uv run python docs/docs-build.py clean` (0 warnings, schema validation 0 warnings); `uv run python docs/test_docs_build.py -v` (4/4 OK); `analyze_mece.py --scope same-document` and `analyze_trace.py --direction both --depth 1` on `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, and `SYSP_AC_SETUP_3` (`findings: []`); `git diff --check` (exit 0). Existing phrase-pinning assertions in `tests/test_acceptance_coding_guidelines_seeds.py` remain queued in `Open Quality Issues` for Developer and Tester after Technical Writer updates `docs/Syspilot Actors/index.md` |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| `docs/Syspilot Actors/index.md` | Non-Need `:realized_by:` target of `SYSP_REQ_ACTOR_MODEL` | `SYSP_REQ_ACTOR_MODEL`, `SYSP_REQ_ACTOR_SEEDS` | complete |
| Existing user-facing guides (`README.md`, `docs/index.rst`, `docs/getting-started.md`, `docs/product-model.md`, `docs/customization.md`, `docs/methodology.md`, `docs/operations.md`, `docs/upgrade.md`, `docs/Example Actors/index.md`) | `SYSP_DOC_README`, `SYSP_DOC_PORTAL`, `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_PRODUCT_MODEL`, `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_UPGRADE`, `SYSP_DOC_EXAMPLE_ACTORS` | `SYSP_REQ_ACTOR_MODEL` | complete (no change needed) |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| `docs/Syspilot Actors/index.md` and user-facing guides | `Architect@Crew2` | Is this accurate and understandable for the intended user? | Confirmed factually accurate and approved by `Architect@Crew2` via `CONSULTRESPOND` against revised `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, and `SYSP_REQ_ACTOR_SEEDS` |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Syspilot Actors/index.md` | Updated line 7 to defer to `[Example Actor Memory Seeds](../Example%20Actor%20Memory%20Seeds/index.md)` for the role-specific starter `context.md` paths without duplicating the eight-role partition | `Architect@Crew2` factual review (`CONSULTRESPOND`); `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings; `git diff --check` exit 0 |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Guard the canonical authority relationship rather than duplicate its role partition | Assert that the three corrected Needs reference `SYSP_REQ_ACTOR_SEEDS`, retain their distinct obligation or check, and do not copy the per-role authority policy | Pin the full role mapping independently in each Need; record no Developer change because seed tests already cover mapping | Existing seed tests own the role mapping, while focused regressions now protect the references and Coding Guidelines rule 3 without recreating the drift risk |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `tests/test_acceptance_coding_guidelines_seeds.py` | Replaced copied role-partition assertions for `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, and `SYSP_AC_SETUP_3` with canonical-reference, trace, and no-duplication checks | `.venv\Scripts\python.exe -m unittest tests.test_acceptance_coding_guidelines_seeds.ActorModelSpecificationTests -v`: 2/2 passed; `git diff --check`: exit 0. Tester updated the remaining Actor-guide acceptance assertion in the same suite; the complete focused file then passed 32/32 tests. |

## Acceptance Testing

**Status:** passed

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Every role's rendered starter context contains exactly its resolving role-specific code-span paths | `SYSP_VC_ACTOR_MODEL_2`, `SYSP_AC_SETUP_3`, Observable Outcome | pass | `ActorStarterAcceptanceTests.test_rendered_starter_paths_are_exact_resolving_per_role_paths` compares every rendered code span, including non-Markdown values; temporarily adding `docs/conf.py` to Admin's seed made the scenario fail, then the artifact was restored |
| The Actor guide defers to the canonical starter authority without reintroducing a competing policy | `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, Observable Outcome | pass | `ActorStarterAcceptanceTests.test_actor_guide_defers_to_the_canonical_starter_authority`; temporarily adding “Every actor also names the Contract registry” made the scenario fail, then the artifact was restored |
| The complete intended outcome remains internally consistent and buildable | `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, `SYSP_AC_SETUP_3`, Observable Outcome | pass | `.venv\Scripts\python.exe -m unittest tests.test_acceptance_coding_guidelines_seeds -v`: 32/32 passed; `.venv\Scripts\python.exe -m unittest discover -s tests -p "test*.py"`: 577 passed, 1 skipped; `.venv\Scripts\python.exe docs/docs-build.py clean`: build succeeded with 0 warnings; `git diff --check` exited 0 |

## Quality Review

**Status:** proceed

**Current judgment:** `proceed` to User validation. The three Needs and Actor guide defer to the canonical starter mapping, and the revised verification covers the two previously missed cases.

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| MECE | Same-document peers of the three changed Needs | `SYSP_REQ_ACTOR_MODEL`: `SYSP_REQ_ACTOR_WORKTREES`; `SYSP_VC_ACTOR_MODEL_2`: `SYSP_VC_ACTOR_MODEL_1`, `SYSP_VC_ACTOR_MODEL_3`, `SYSP_VC_ACTOR_WORKTREES_1`, `SYSP_VC_ACTOR_WORKTREES_2`; `SYSP_AC_SETUP_3`: `SYSP_AC_SETUP_1`, `_2`, `_4`, `_5`, `_6`. Analyzer found no structural issues on re-review. | Peer responsibilities remain distinct. The revised Needs no longer duplicate the role partition. | Structured coverage data unavailable; assessed content and boundaries by reading. |
| Trace | Both directions, depth 1, from the three changed Needs | `SYSP_REQ_ACTOR_MODEL`: eight `SYSP_DOC_*` includes (Customization, Example Actors, Getting Started, Methodology, Portal, Product Model, README, Upgrade), nine specializations (topology plus eight roles), three Actor Model VCs, and `SYSP_US_ACTOR_MODEL`; `SYSP_VC_ACTOR_MODEL_2`: `SYSP_REQ_ACTOR_MODEL`; `SYSP_AC_SETUP_3`: `SYSP_US_SETUP`. Rechecked all 23 edges; no findings or unresolved targets. | Cross-read the Needs, `SYSP_REQ_ACTOR_SEEDS`, `SYSP_REQ_SETUP_ACTORS`, all eight shipped seeds, `SYSP_AC_ACTOR_MODEL_1`, and the Actor guide. The three Needs reference the seed authority and the guide links to the seed index. Non-PM actors can find the registry through public documentation without their starters carrying the pointer. | Named links alone do not check prose references, path realizations, or policy semantics. |
| Verification evidence | Recorded Developer and Tester runs and revised tests at `c7de36e` | Reviewed 32 focused and 577 full-suite passes (1 skipped), zero strict-docs warnings, and the two mutation failures reported by Tester. | The regression checks protect the canonical reference rather than pinning role assignments in each Need. The exact code-span check rejects an extra non-Markdown path and the guide check rejects the reintroduced blanket statement. | Seed rendering is simulated; the guide assertion checks the Actor Model section and does not prove arbitrary prose is consistent. Quality read the guide directly. |

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | — | — |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

**Decision and evidence:** Accepted by the User on 2026-12-12 (`ok beide approved`) after reviewing Quality@Crew2's `proceed` judgment at `fabdbf3` (577 tests OK, 1 skipped, strict docs build 0 warnings, MECE/Trace 23 edges clean).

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

**Final outcome:** Accepted by the User on 2026-12-12 and squash-integrated into `development` at `24024df` (`feat: actor-registry-path-spec-cleanup`). `SYSP_REQ_ACTOR_MODEL`, `SYSP_VC_ACTOR_MODEL_2`, `SYSP_AC_SETUP_3`, and `docs/Syspilot Actors/index.md` now reference `SYSP_REQ_ACTOR_SEEDS` / `docs/Example Actor Memory Seeds/index.md` as the single canonical starter-path authority without role-partition duplication. Crew-filtered checkout statistics generated in `.syspilot/stats/actor-registry-path-spec-cleanup-stat.md`; `development` pushed to `origin` and `Crew2`/`development` locks released immediately after this closure commit.
