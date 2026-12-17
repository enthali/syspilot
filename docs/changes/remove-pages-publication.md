# Change Contract: Remove GitHub Pages Publication

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-17<br>
**Assigned crew:** Crew2<br>
**Branch:** `remove-pages-publication`<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-17 14:40 | Project Manager | Architect@Crew2 | User released the Change in autonomous mode. |
| 2026-12-17 | Architect@Crew2 | Admin@Crew2 | Specification and impact evidence committed; confirm infrastructure and tooling before implementation. |
| 2026-12-17 14:44 | Admin@Crew2 | Developer@Crew2 | Infrastructure assessed and release-gate wiring approved by Project Manager; implement the workflow. |
| 2026-12-17 | Developer@Crew2 | Technical Writer@Crew2 | Workflow implementation and focused checks committed; update the affected guides and assess profile sync. |
| 2026-12-17 | Technical Writer@Crew2 | Tester@Crew2 | Guides updated and reviewed; profile Release targets remain project-defined. Proceed with acceptance. |
| 2026-12-17 | Tester@Crew2 | Quality@Crew2 | Acceptance complete on the final content revision; review the evidence and arrange User validation. |
| 2026-12-17 14:55 | Quality@Crew2 | User | Checked all five active technical Goals (`Example Sync` n/a), recorded `No findings` and Quality approval, and presented the verified outcome in the Crew2 worktree for User Validation. |
| 2026-12-17 16:39 | User | Project Manager | User approved the outcome presented at `6e6c20e` directly in the Crew2 Quality chat. Integration & Closure is open. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew2 | Project Manager | release after closure push |
| development | Project Manager | held for integration and push; release after closure push |

## Intent

Remove GitHub Pages deployment from future Syspilot releases. Tagged runs
publish the GitHub Release only after validation, including the strict
documentation build, passes. Manual validation runs do not publish.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | The Intent, operation mode, and feature branch are recorded; User releases the Contract. | User | checked @ 53465c7 |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts accounted for separately. Affected Needs and architecture match the Intent; available strict build and graph checks pass. | Quality | checked @ 24f41c8 |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure and tooling. | Quality | checked @ 92bec20 |
| **Implementation** | Developer | The release workflow realizes the specification. | Quality | checked @ 89f6d1a |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ a33680d |
| **Example Sync** | Technical Writer | Applicable profile artifacts are synchronized within clone-and-own boundaries. | Quality | n/a (both profile Release templates use project-defined targets; no Syspilot-specific publication claim) |
| **Acceptance Testing** | Tester | Verification demonstrates the Intent. | Quality | checked @ 5d92db3 |
| **User Validation** | Quality | The result is presented from the crew worktree and accepted directly by User against the Intent. | User | checked @ 6e6c20e |
| **Integration & Closure** | Project Manager | All other active Goals are checked; the feature is squash-integrated and pushed, statistics recorded, and locks released. | — | done @ 90449bf |

## Records

### Closure

User acceptance is recorded at `ec77ff0`. Squash integration `90449bf`
passed the strict documentation build without warnings, 4 build-runner
tests, 73 full-suite tests, and the v0.13.0 version check before it was
pushed to `origin/development`. The v0.13.0 archive and release records are
unchanged. No hosted validation run or release publication was performed
for this Change. Usage statistics were recorded locally in
`.syspilot/stats/remove-pages-publication-stat.md` (start gate `7a48956`).

### Impact

Baseline Impact queries: `uv run python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat`, starting at `SYSP_REQ_RELEASE_PUBLICATION`, `SYSP_REQ_RELEASE_PREFLIGHT`, and `SYSP_AC_RELEASE_CONTRACT_3`. The table includes all returned IDs and the changed start IDs.

| Need | Disposition | Rationale |
|---|---|---|
| `SYSP_REQ_RELEASE_PUBLICATION` | Changed | Defines the Syspilot workflow target, gates, post-tag evidence, and unchanged failure handling. |
| `SYSP_REQ_RELEASE_PREFLIGHT` | Changed | Removes the assumption that documentation is a separate publication target without changing local preflight or evidence limits. |
| `SYSP_AC_RELEASE_CONTRACT_3` | Changed | Version consistency covers the built documentation, not a deployed site. |
| `SYSP_DOC_BRANCHING` | Guide update; Need unchanged | Replace Pages claims in Branching; its `includes` still covers the same Needs. |
| `SYSP_DOC_OPERATIONS` | Guide update; Need unchanged | Replace Pages claims in Operations; its `includes` still covers the same Needs. |
| `SYSP_REQ_RELEASE_CONTRACT` | Unchanged | Governance, role ownership, and project-specific destinations remain valid. |
| `SYSP_US_RELEASE_CONTRACT` | Unchanged | Auditable, verified publication is still the outcome. |
| `SYSP_VC_RELEASE_PREFLIGHT_1` | Unchanged | The four local checks and exact candidate evidence are unchanged. |
| `SYSP_VC_RELEASE_PREFLIGHT_2` | Changed | Checks configured gates and platform limits without requiring a partial-publication scenario for Syspilot. |
| `SYSP_VC_RELEASE_PUBLICATION_1` | Unchanged | Pre-push authorization, preflight, and Quality evidence are still required. |
| `SYSP_VC_RELEASE_PUBLICATION_2` | Changed | Post-tag evidence covers the configured target; no Pages URL is needed for Syspilot. |
| `SYSP_VC_RELEASE_PUBLICATION_3` | Changed | Post-tag failures still block and escalate; partial publication is conditional on project configuration. |
| `SYSP_VC_RELEASE_PUBLICATION_4` | Unchanged | Branch-first push and tag placement are unchanged. |
| `SYSP_VC_RELEASE_PUBLICATION_5` | Added | Checks tag-only release creation, successful validation prerequisites, manual non-publication, and no Pages deployment. |

Directly identified artifacts outside the graph:

| Artifact | Disposition | Rationale |
|---|---|---|
| `.github/workflows/release.yml` | Implementation | Remove the Pages job, its permissions/environment and its dependency; GitHub Release creation must depend on both validation jobs. Keep strict build, QA, existing release-note extraction, and the documentation build artifact. |
| `docs/Syspilot Contracts/release.md` | Changed | The canonical Definitions identify Syspilot's sole hosted publication target without changing shared Goal ownership or failure handling. |
| `docs/branching.md`, `docs/operations.md`, `README.md`, `CONTRIBUTING.md` | User Documentation | Remove forward-looking Pages claims and links presented as current; point to source and local rendering. |
| `docs/syspilot/requirements/req_release_version.rst`, `scripts/check_release_version.py` | Unchanged | The version check compares tag, release-notes heading, and documentation metadata rather than a deployed site. |
| Flight Profile Release templates | No sync expected | Both use project-defined targets and have no Syspilot Pages requirement. |
| Existing Pages site, `v0.13.0`, historical release records and notes | Out of scope | Removal affects future release runs only; do not mutate settings, site, tags, or historical evidence. |

### Architecture Decision Records (ADR)

| Decision | Rationale |
|---|---|
| GitHub Release is Syspilot's only publication target for future releases. | The Project Manager concurred as release-gate owner; existing authorization, validation and strict build gates remain intact, and adopter destinations stay project-owned. |

### Design Decision Records (DDR)

| Decision | Rationale |
|---|---|
| Retain `validate` and `build-docs` as the successful prerequisites for the tag-only `create-release` job. | The workflow must not create the GitHub Release on failure, skip, or manual dispatch. The existing documentation artifact serves build inspection, not site publication. |

### Infrastructure & Tooling

| Surface | Change or assessment |
|---|---|
| `.github/workflows/release.yml` | Direct inspection confirms `publish-docs` downloads the documentation artifact and deploys Pages with `pages: write`, `id-token: write`, and the `github-pages` environment; `create-release` currently depends on `validate` and `publish-docs`. Remove that job and make `create-release` depend on `validate` and `build-docs`, retaining its push-only condition and job-scoped `contents: write`. |
| Validation and artifacts | Retain the Python 3.13 Ubuntu jobs, version and release-notes validation, strict documentation build, release QA, and both existing artifacts; manual dispatch remains validation-only. The Project Manager approved this wiring as release-gate consultee on 2026-12-17; approval does not authorize a push, dispatch, or publication. |
| Version tooling and profiles | `scripts/check_release_version.py` compares the tag with release notes and `docs/conf.py` and extracts notes without a Pages dependency; its tests pass unchanged. Both profile Release templates use project-defined targets and need no Pages-specific infrastructure change. |
| Release revalidation | The workflow change is a revalidation input for the next Release; any triggered validation-only branch push requires separate User permission. Local inspection and tests do not establish hosted runner or publication behavior. Existing site, settings, tags, and historical evidence are outside this Change. |

### Verification

| Owner | Command, walkthrough, or review | Outcome |
|---|---|---|
| Architect | `uv run python docs/docs-build.py clean`; `uv run python -m unittest tests.test_ontology_and_needs_graph.BuiltNeedsGraphTests tests.test_contracts_and_actors.ContractStructureTests`; `git diff --check` | Strict docs build and schema validation completed without warnings; 11 tests passed; no whitespace errors. |
| Architect | Same-document MECE and bidirectional depth-1 Trace on the seven added or changed Needs above; read the release requirements, criteria, and linked guide sections. | No structural findings or unresolved targets. The same-document scope has 7 peer Requirements per Requirement, 23 peer Verification Criteria per Verification Criterion, and 3 peer Acceptance Criteria for the changed Acceptance Criterion. Version, authorization, revalidation, and failure handling remain consistent; Branching and Operations still require the recorded guide updates. Graph checks do not prove hosted workflow behavior. |
| Admin | Directly inspected release workflow, version checker, documentation build configuration, and both profile Release templates; `uv run python -m unittest tests.test_release_scripts -v`. | Current infrastructure and proposed wiring assessed above; 3 version-tooling tests passed locally. No hosted run or publication was attempted. |
| Developer | `.\.venv\Scripts\python.exe -m unittest tests.test_release_scripts -v`; `git diff --check`. | 4 tests passed, including workflow trigger, successful gate, strict build, QA, documentation artifact and Pages-removal structure; no whitespace errors. Changed `.github/workflows/release.yml` and `tests/test_release_scripts.py` at `89f6d1a`. Static checks do not prove hosted runner behavior; no workflow was dispatched. |
| Technical Writer | Reviewed the four affected guides, documentation ownership map and both profile Release templates and cards; Architect factual consultation. | Updated source/local-rendering pointers and release gate/failure descriptions at `a33680d`; Architect's QA-gate and tag-trigger corrections incorporated. Existing README, Branching and Operations `doc` Needs and `includes` remain applicable; CONTRIBUTING has no `doc` Need. Profiles retain project-defined targets and need no sync. Historical release records and notes remain unchanged. |
| Technical Writer | `.\.venv\Scripts\python.exe docs\docs-build.py clean`; `.\.venv\Scripts\python.exe -m unittest tests.test_contracts_and_actors tests.test_flight_profiles tests.test_release_scripts`; `.\.venv\Scripts\python.exe docs\test_docs_build.py -v`; rendered-guide markup and superseded-claim searches; `git diff --check`. | Strict build and schema validation passed with zero warnings; 45 domain tests and 4 documentation-build tests passed; rendered Branching and Operations contain no Needs markup, and changed guides have no superseded Pages claims. |
| Tester | Strengthened `tests/test_release_scripts.py` at `5d92db3`; focused release tests; in-memory mutation of the parsed workflow. | 4 tests passed; the unchanged workflow passed the detector and all 10 seeded defects were rejected: branch push, extra trigger, missing docs dependency, manual publication, skipped strict build, tolerated QA failure, missing version validation, broken notes handoff, missing release action, and Pages deployment. No workflow or fixture was published. |
| Tester | Tabletop walkthrough of tag success, failed or skipped validation/build/QA, manual dispatch, artifact handoff, and post-tag failure guidance, against the workflow and release specification. | A matching tag reaches release creation only after both required jobs succeed; a manual run validates and builds without the push-only release job. The documentation artifact remains an artifact, not a Pages deployment; failure after tagging blocks and escalates without moving the tag. This is static and process evidence, not a hosted run or proof of platform behavior. |
| Tester | On `5d92db3`: `.\.venv\Scripts\python.exe docs\docs-build.py clean`; `.\.venv\Scripts\python.exe docs\test_docs_build.py -v`; timed `.\.venv\Scripts\python.exe -m unittest discover -s tests -v`; current-guide Pages search; `git diff --check`. | Strict build and Needs validation passed with zero warnings; 4 documentation-build tests and 73 full-suite tests passed, with no skips (14.252 s unittest; 14.488 s wall). No superseded Pages claims found in the four changed guides. No hosted dispatch, site, setting, tag, or release was changed. |
| Quality | Same-document MECE and bidirectional depth-1 Trace across all 7 changed/added Need IDs and 2 guide Need IDs; full branch diff and Coding Guidelines 1–3 review on `0bb3da1` (final executable/spec commit `5d92db3`). | Zero structural findings or unresolved targets (same-document peers: 7 req, 23 vc, 3 ac, 15 doc; limitations: `semantic-content-review-required`, `structured-coverage-data-unavailable`); semantic review of specifications, `.github/workflows/release.yml`, `tests/test_release_scripts.py`, `docs/Syspilot Contracts/release.md`, profile Release templates, and all four updated guides passed. Local static/test checks do not prove hosted Linux runner execution. |

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | — | Technical Goals | Quality | No findings; Quality review passed and Coding Guidelines 1–3 satisfied. Direct proceed judgment for User Validation. | 0bb3da1 |
