# Change Contract: add-contributing-guide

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
| 2026-12-12 | 16:26 | Project Manager | Technical Writer@Crew2 | User approved Contract release for this documentation-only Change (no spec/code/test changes); handing over directly to Technical Writer@Crew2 to create repository-root `CONTRIBUTING.md`. |
| 2026-12-12 | 16:28 | Technical Writer@Crew2 | Quality@Crew2 | Created repository-root `CONTRIBUTING.md` adapted for `enthali/syspilot`; Project Manager factual review (`CONSULTRESPOND`) and clean Sphinx build (0 warnings) pass. |
| 2026-12-12 | 16:29 | Quality@Crew2 | User | Quality recorded `proceed` with no open issues and communicated the evidence directly to Project Manager; User validation is pending. |
| 2026-12-12 | 16:32 | User | Project Manager | User approved and accepted the verified outcome for Closure, squash integration, and push to origin/development. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew2 | Project Manager | released |
| development | Project Manager | released |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** User directed adding a repository-root `CONTRIBUTING.md` adapted from `C:\workspace\jarvis\CONTRIBUTING.md` on 2026-12-12 as a small documentation-only Change routed directly to `Technical Writer@Crew2` (no specification change required).

### Goal

Add a concise, user-facing `CONTRIBUTING.md` in the Syspilot repository root, adapted from Jarvis's `CONTRIBUTING.md` (`C:\workspace\jarvis\CONTRIBUTING.md`), stating:
1. The three accepted contribution forms for Syspilot:
   - GitHub Issue (`https://github.com/enthali/syspilot/issues`),
   - Change Contract proposal following `docs/Syspilot Contracts/change.md` under `docs/changes/`,
   - Complete vertical-slice Pull Request against `development` (updated specification/Needs in `docs/syspilot/`, implementation/process artifacts, automated tests, and local checks passing — no code-only feature PRs without specification).
2. Local checks to run from the repository root before opening a PR (`uv run python docs/docs-build.py clean` and `uv run python -m unittest discover -s tests`).
3. Pointers to `docs/` and the published documentation at `https://enthali.github.io/syspilot` (and a brief MIT license / provenance note if appropriate).

### Value

External and internal contributors immediately see how Syspilot accepts contributions, which branch to target (`development`), and which local checks must pass before opening a pull request — reducing rework and unaligned PRs.

### Scope

- Create `CONTRIBUTING.md` at the repository root (adapted from `C:\workspace\jarvis\CONTRIBUTING.md` for `enthali/syspilot`).
- Verify `uv run python docs/docs-build.py clean` passes with 0 warnings.

### Observable Outcome

- `CONTRIBUTING.md` exists at the repository root, accurately states Syspilot's three accepted contribution forms, target branch (`development`), local verification commands, and documentation links, and contains no Jarvis-specific paths or URLs.
- Strict documentation build (`uv run python docs/docs-build.py clean`) passes with 0 warnings.

## Artifacts, Ownership And Process Gates

**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User approved Contract release on 2026-12-12 | approved |
| Version control | yes | Project Manager | Branch `feature/add-contributing-guide` created from `development` at `54b19a1` in `Crew2`; squash-integrated into `development` at `def0bb6` and `development` pushed to `origin` after the closure commit | merged |
| Infrastructure impact | not applicable: adding a repository-root `CONTRIBUTING.md` affects no workflow, CI, or packaging artifact | Admin | — | not applicable |
| Product specification and architecture decisions | not applicable: User-directed documentation-only Change adding repository-root `CONTRIBUTING.md` with no product behavior or specification change (first handoff goes directly to `Technical Writer@Crew2`) | Architect | — | not applicable |
| User-facing documentation | yes | Technical Writer | Created repository-root `CONTRIBUTING.md` for `enthali/syspilot`; Project Manager factual review recorded (`CONSULTRESPOND`); `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings | complete |
| Example sync | not applicable: repository-root `CONTRIBUTING.md` is specific to the `enthali/syspilot` repository and not a generic Example Actor, Contract, or Ontology | Technical Writer | — | not applicable |
| Implementation and unit verification | not applicable: documentation-only Change with no code changes | Developer | — | not applicable |
| Acceptance test design and results | not applicable: documentation-only Change with no new requirement or behavioral code; verified by strict documentation build and Quality review | Tester | — | not applicable |
| Quality review | yes | Quality | Quality independently verified `CONTRIBUTING.md` against the approved outcome and reviewed the recorded zero-warning build; judgment is `proceed` with no open quality issues | complete |
| User validation and approval | yes | User | User approved and accepted the verified outcome on 2026-12-12 (recorded by Project Manager) | accepted |
| Closure decision | yes | Project Manager | Final outcome, User acceptance, checkout statistics run, and squash integration at `def0bb6` recorded; pushing `development` to `origin` and detaching/releasing `Crew2` and `development` follow this closure commit | complete |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| `CONTRIBUTING.md` | none (repository-root contributor guide, no new spec Need per User direction) | — | complete |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| `CONTRIBUTING.md` | Project Manager | Do the contribution forms, branch target, and local checks accurately reflect Syspilot's Change process? | Confirmed accurate and clear by `Project Manager@` via `CONSULTRESPOND` with no findings |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `CONTRIBUTING.md` | Created repository-root contributor guide adapted for `enthali/syspilot` (three accepted contribution forms, `development` target branch, local verification commands, `docs/` and `https://enthali.github.io/syspilot` links, and MIT License link) | `Project Manager@` factual review (`CONSULTRESPOND`); `.venv\Scripts\python.exe docs/docs-build.py clean` passed with 0 warnings; `git diff --check` exit 0 |

## Quality Review

**Status:** proceed

**Current judgment:** `proceed` to User validation. The guide meets the approved contributor-facing outcome.

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| pending | Document and build evidence | Repository-root `CONTRIBUTING.md` and the approved outcome | Compared the guide with the requested contribution forms and Syspilot's release checks. Verified repository-relative targets, the project issue and documentation URLs against repository references, and the MIT license target. Reviewed Technical Writer's recorded strict build (0 warnings) and checked whitespace. | All three contribution forms, the `development` target, the two local commands, and both documentation entry points are present. No Jarvis-specific paths or URLs remain. | The root guide is not a Sphinx page; its content and links were reviewed directly. The recorded build verifies the existing documentation was not regressed. |
| MECE and Trace applicability | Changed artifacts at `2a30b87` | The diff adds only the root guide and this Contract. The guide has no Need and the approved Change identifies no impacted Needs. | The three contribution forms are distinct. The guide points to the existing Change process and documentation rather than redefining them. | No impacted Need IDs exist for ontology peer or chain analysis; the review used the guide's direct references instead. |
| Process conformance | Initial routing and approval evidence | The normal first handoff is to Architect. The release commit `aba95f1` records direct routing to Technical Writer, and Project Manager confirmed in `CONSULTRESPOND` that the User explicitly authorized that one-time deviation before and at release. | No open routing issue for this Change. | The authorization applies only to this documentation-only Change; it does not change the process or create a general exception. |

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | — | — |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

**Decision and evidence:** Accepted by the User on 2026-12-12 (`für crew2 approved`) after reviewing Quality@Crew2's `proceed` judgment at `ee0d21f` (strict docs build 0 warnings, direct guide verification, one-time direct-to-Technical-Writer routing deviation authorized by User).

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

**Final outcome:** Accepted by the User on 2026-12-12 and squash-integrated into `development` at `def0bb6` (`feat: add-contributing-guide`). Repository-root `CONTRIBUTING.md` is now in place for `enthali/syspilot`. Checkout statistics generated in `.syspilot/stats/add-contributing-guide-stat.md`; `development` pushed to `origin` and `Crew2`/`development` locks released immediately after this closure commit.
