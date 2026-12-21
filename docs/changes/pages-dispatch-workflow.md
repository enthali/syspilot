# Change Contract: Separate GitHub Pages Dispatch Workflow and SHA-Pinned Actions

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager@<br>
**Current blocker:** none<br>
**Created:** 2026-12-21<br>
**Assigned crew:** Crew1<br>
**Branch:** `feature/pages-dispatch-workflow`<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-21 20:46 | Project Manager | User | Drafted K43 Change Contract on `feature/pages-dispatch-workflow` (`e079d8e`), including SHA-pinning for both the new Pages workflow and `.github/workflows/release.yml`. Ready for `Intent & Release` check. |
| 2026-12-21 20:48 | Project Manager | Architect@Crew1 | User checked `Intent & Release` (`checked @ cd7a734`) and released K43 in `autonomous` mode. Proceed with `Architecture & Specification` (including SHA-pinning for both the new Pages workflow and `release.yml`). |
| 2026-12-21 20:52 | Architect@Crew1 | Admin@Crew1 | Architecture, Impact, ADR/DDR, and `docs/Syspilot Contracts/release.md` evidence committed at `693efbb`. Confirm exact 40-char commit SHAs for all actions in both workflows, Pages environment/permissions/concurrency, and release workflow parity before Implementation. |
| 2026-12-21 20:52 | Admin@Crew1 | Quality@Crew1 | Review `Infrastructure Impact` (`done @ ff6a9fd`, all 9 action SHAs and `github-pages` branch policy verified) alongside `Architecture & Specification` (`done @ 693efbb`). Mandatory PM consult sent on `release.yml` SHA-pinning. |
| 2026-12-21 20:54 | Quality@Crew1 | Developer@Crew1 | Checked `Architecture & Specification` (`checked @ 693efbb`) and `Infrastructure Impact` (`checked @ ff6a9fd`), reviewed at `7a06d93` (PM confirmed `release.yml` `uses:` SHA-pinning without altering triggers/jobs/gates/permissions). Proceed with `Implementation`. |
| 2026-12-21 20:56 | Developer@Crew1 | Quality@Crew1 | Review `Implementation` at `cffc934`: added standalone `.github/workflows/pages.yml`, SHA-pinned all `uses:` targets in `.github/workflows/release.yml` and `.github/workflows/pages.yml` to Admin's verified 40-char SHAs, and extended `tests/test_release_scripts.py`. 6/6 tests pass and `git diff --check` is clean. |
| 2026-12-21 20:58 | Quality@Crew1 | Technical Writer@Crew1 | Checked `Implementation` (`checked @ cffc934`, reviewed at `945f427`). Proceed with `User Documentation` and `Example Sync` (`n/a` disposition if unchanged). |
| 2026-12-21 20:57 | Technical Writer@Crew1 | Quality@Crew1 | Review `User Documentation` (`done @ a8aa36e`) and `Example Sync` (`n/a`). |
| 2026-12-21 21:00 | Quality@Crew1 | Tester@Crew1 | Checked `User Documentation` (`checked @ a8aa36e`) and confirmed `Example Sync` (`n/a`), reviewed at `77cd960`. Proceed with `Acceptance Testing`. |
| 2026-12-21 21:01 | Tester@Crew1 | Quality@Crew1 | Review `Acceptance Testing` at `a7bbfb3`; strict build (0 warnings), `test_docs_build.py` (4/4), full suite (79/79, 0 skips), and YAML/SHA/tag-regex walkthroughs pass. Live Pages dispatch remains unexecuted until merge to `main`. |
| 2026-12-21 21:04 | Quality@Crew1 | Project Manager@ | Checked `Acceptance Testing` (`checked @ a7bbfb3`) and User accepted `User Validation` (`checked @ bfec505`). Handing off for `Integration & Closure`. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | release after closure push |
| development | Project Manager | held for integration and push; release after closure push |

## Intent

**User story:** As a Syspilot maintainer, I want a standalone manual GitHub Pages workflow that builds and deploys a chosen release tag on demand, with all actions pinned to exact commit SHAs across both workflows, so that documentation publication is decoupled from release creation and protected against moving action tags.<br>
**Scope:** Add a separate `workflow_dispatch` workflow under `.github/workflows/` that takes a release tag input (e.g. `v0.13.0`), checks out that exact tag, runs the strict documentation build, and deploys the built site to GitHub Pages with least-privilege permissions and commit-SHA-pinned actions (using version comments for readability). Pin every third-party action in `.github/workflows/release.yml` to its exact commit SHA while keeping release execution independent of Pages. Update the affected specification, documentation, and workflow tests so both workflows and their decoupling are covered. Note that the new workflow becomes dispatchable only after it reaches `main` with `v0.14.0`.<br>
**Observable outcome:** A standalone manual Pages workflow exists under `.github/workflows/` with a tag input, strict docs build, Pages deployment, and full-SHA-pinned actions; `.github/workflows/release.yml` uses full-SHA-pinned actions and remains independent of Pages; any affected requirements, docs, and tests agree; the strict documentation build and full test suite pass.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Goal, Value, Scope, Observable Outcome, mode, and feature branch are recorded; User releases the Contract. | User | checked @ cd7a734 |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; available strict build and graph checks pass. | Quality | checked @ 693efbb |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for GitHub Actions workflows, Pages deployment permissions/concurrency, exact commit SHAs, and release workflow parity. | Quality | checked @ ff6a9fd |
| **Implementation** | Developer | The standalone `workflow_dispatch` Pages workflow and SHA-pinned `.github/workflows/release.yml` realize the specification, with focused workflow tests covering tag input, strict build, Pages decoupling, and SHA pinning. | Quality | checked @ cffc934 |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ a8aa36e |
| **Example Sync** | Technical Writer | Applicable `profiles/tool-dev/` and `profiles/generic/` artifacts are synchronized within clone-and-own boundaries, or marked `n/a` with reason. | Quality | n/a (neither shipped profile ships Syspilot's GitHub Actions workflows) |
| **Acceptance Testing** | Tester | Domain checks, YAML/workflow walkthroughs, and one full-suite gate prove the outcome. | Quality | checked @ a7bbfb3 |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ bfec505 |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | done @ 559f4a5 |

## Records

### Closure

User acceptance is recorded at `bfec505` and handed off at `361a8a8`.
Squash integration `559f4a5` has the same diff as `e079d8e..361a8a8`
and was pushed to `origin/development` with User approval. Acceptance
evidence covers the strict documentation build (91 sources, 0 warnings),
`test_docs_build.py` (4/4), the full test suite (79/79, 0 skips), and
YAML/SHA/tag-regex walkthroughs; live `workflow_dispatch` execution
waits until `.github/workflows/pages.yml` reaches `main` with `v0.14.0`.
Usage statistics were recorded locally in
`.syspilot/stats/pages-dispatch-workflow-stat.md` (start gate `612e989`;
556.7 AIU, 124 calls, 19m 51s wall clock).

### Impact

Impact query: `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat` for seeds `SYSP_REQ_RELEASE_PUBLICATION`, `SYSP_REQ_RELEASE_PREFLIGHT`, and `SYSP_AC_RELEASE_CONTRACT_3`, unioned with the seeds (14 unique Need IDs).

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `SYSP_REQ_RELEASE_PUBLICATION` | Unchanged | Already project-agnostic ("configured publication targets"); does not embed Syspilot's GitHub Actions workflow layout. | — |
| `SYSP_REQ_RELEASE_PREFLIGHT` | Unchanged | Local preflight and evidence-limit rules remain unaffected by a separate manual Pages workflow or action SHA pinning. | — |
| `SYSP_AC_RELEASE_CONTRACT_3` | Unchanged | Version consistency still governs built documentation and release records, not a manually dispatched Pages site. | — |
| `SYSP_DOC_BRANCHING` | Guide review; Need unchanged | Technical Writer reviews `docs/branching.md` to confirm release/Pages wording stays coherent; `includes` stays unchanged. | — |
| `SYSP_DOC_OPERATIONS` | Guide update; Need unchanged | Technical Writer documents the separate manual Pages workflow alongside the existing Release workflow description; `includes` stays unchanged. | — |
| `SYSP_REQ_RELEASE_CONTRACT` | Unchanged | Governance, role ownership, and project-specific destinations remain valid. | — |
| `SYSP_US_RELEASE_CONTRACT` | Unchanged | Auditable, verified release publication remains the outcome. | — |
| `SYSP_VC_RELEASE_PREFLIGHT_1` | Unchanged | The four local checks and candidate evidence remain unchanged. | — |
| `SYSP_VC_RELEASE_PREFLIGHT_2` | Unchanged | Platform and publication-limit statements remain accurate. | — |
| `SYSP_VC_RELEASE_PUBLICATION_1` | Unchanged | Pre-push authorization, preflight, and Quality evidence remain unchanged. | — |
| `SYSP_VC_RELEASE_PUBLICATION_2` | Unchanged | Post-tag evidence continues to cover the configured Release target without moving the tag. | — |
| `SYSP_VC_RELEASE_PUBLICATION_3` | Unchanged | Post-tag failure escalation remains unchanged. | — |
| `SYSP_VC_RELEASE_PUBLICATION_4` | Unchanged | Branch-first push and tag placement remain unchanged. | — |
| `SYSP_VC_RELEASE_PUBLICATION_5` | Unchanged | Release publication evidence still corresponds to the recorded target and tag; manual dispatch runs are not Release evidence. | — |

Directly identified artifacts outside the graph:

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `.github/workflows/pages.yml` | Added (Implementation) | New standalone `workflow_dispatch` workflow that builds and deploys a chosen release tag to GitHub Pages with SHA-pinned actions and least-privilege permissions. | `cffc934` |
| `.github/workflows/release.yml` | Changed (Implementation) | Pin every third-party action (`uses:`) to its exact 40-character lowercase commit SHA with a version comment; keep triggers, jobs, permissions, and Pages decoupling unchanged. | `cffc934` |
| `docs/Syspilot Contracts/release.md` | Changed (Architecture & Specification) | Clarifies that Syspilot's Release Contract still covers only GitHub Release creation while a separate manual Pages workflow deploys a chosen tag outside release execution. | — |
| `tests/test_release_scripts.py` | Changed (Implementation / Acceptance Testing) | Extend existing `ReleaseWorkflowTests` (avoiding a new standalone test file) to verify SHA pinning across both workflows and the Pages workflow's trigger, input, strict build, least-privilege permissions, concurrency, and decoupling. | `cffc934` |
| `docs/operations.md` | Changed (User Documentation) | Technical Writer notes the separate manual Pages workflow, tag input, decoupling from `release.yml`, and availability after merge to `main`. | `a8aa36e` |
| `docs/branching.md` | Review / optional note (User Documentation) | Technical Writer keeps release/local-rendering guidance consistent with Operations. | `a8aa36e` |
| `profiles/tool-dev/`, `profiles/generic/` | `n/a` (Example Sync) | Both shipped profiles keep project-defined release targets and do not ship Syspilot's GitHub Actions workflows. | — |
| `docs/releases/*`, historical `docs/changes/*` | Unchanged | Historical records remain immutable. | — |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Decouple GitHub Pages deployment into a standalone `workflow_dispatch` workflow (`.github/workflows/pages.yml`) outside the Release Contract and keep `.github/workflows/release.yml` independent of Pages. | Documentation site publication on demand can target any existing release tag (e.g. `v0.13.0`) without tying release creation to Pages availability or permissions. | — |
| Keep Syspilot-specific GitHub Actions workflow details and SHA-pinning rules out of the Core `.rst` specification; record the decoupling in `docs/Syspilot Contracts/release.md` and `docs/operations.md`. | Preserves the Core/product boundary established by `core-profile-boundary`: adopter profiles do not inherit Syspilot's repository workflows. | — |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| `.github/workflows/pages.yml` structure: `workflow_dispatch` trigger only with required string input `tag` (e.g. `v0.13.0`); top-level `permissions: { contents: read }`; `concurrency: { group: "pages", cancel-in-progress: false }`; two jobs (`build`, `deploy`). | Follows GitHub's official Pages deployment pattern with least-privilege scoping: `build` reads the repo and builds docs without Pages write authority, and `deploy` (`needs: build`) alone holds `pages: write` and `id-token: write` with `environment: { name: github-pages, url: ${{ steps.deployment.outputs.page_url }} }`. | — |
| Tag validation and safe checkout in `build`: validate `TAG` via `env:` against `^v[0-9]+\.[0-9]+\.[0-9]+$` before checkout, then check out `ref: refs/tags/${{ inputs.tag }}` and run `uv run python docs/docs-build.py clean` (Python 3.13, Graphviz, `uv`, `docs/requirements.txt`), followed by `actions/configure-pages` and `actions/upload-pages-artifact` (`path: docs/_build/html`). | Prevents arbitrary branch/ref checkout or shell injection from `inputs.tag` and ensures only strictly built documentation from an exact release tag is deployed. | — |
| Full commit-SHA pinning in both `.github/workflows/release.yml` and `.github/workflows/pages.yml`: every `uses:` target uses a 40-character lowercase hex commit SHA (`owner/repo@<40-hex> # vX`). | Protects both workflows against moving action tags while keeping readable version comments. Admin confirms exact resolved SHAs in `Infrastructure Impact` before Implementation. | — |
| Fold workflow assertions into existing `tests/test_release_scripts.py` (`ReleaseWorkflowTests`). | Avoids creating a new standalone `tests/test_*.py` file and keeps release/workflow checks in one durable domain module. | — |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| Action commit SHAs (`.github/workflows/release.yml` and `.github/workflows/pages.yml`) | Confirmed via `gh api repos/<owner>/<repo>/git/ref/tags/<tag>` (dereferencing annotated tag `astral-sh/setup-uv@v6`): `actions/checkout@11d5960a326750d5838078e36cf38b85af677262` (`# v4`), `actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065` (`# v5`), `astral-sh/setup-uv@d0cc045d04ccac9d8b7881df0226f9e82c39688e` (`# v6`, Release v6.8.0), `actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02` (`# v4`), `actions/download-artifact@d3f86a106a0bac45b974a628896c90dbdf5c8093` (`# v4`), `softprops/action-gh-release@3bb12739c298aeb8a4eeaf626c5b8d85266b0e65` (`# v2`), `actions/configure-pages@983d7736d9b0ae728b81ab479565c72886d7745b` (`# v5`), `actions/upload-pages-artifact@56afc609e74202658d3ffba0e8f6dda462b719fa` (`# v3`), `actions/deploy-pages@d6db90164ac5ed86f2b6aed7e0febac5b3c0c03e` (`# v4`). | All 9 targets are verified 40-character lowercase commit SHAs ready for Implementation. | `900219f` |
| GitHub Pages & `github-pages` environment | Confirmed via `gh api`: Pages is enabled (`build_type: "workflow"`, `https_enforced: true`, `https://enthali.github.io/syspilot/`); environment `github-pages` exists with custom branch/tag deployment policies allowing only branch `main` and tag `v*` (`protected_branches: false`, `custom_branch_policies: true`). | Manual `workflow_dispatch` runs of `.github/workflows/pages.yml` will be allowed only when dispatched from `main` (after merge with `v0.14.0`); dispatching from `development` or feature branches is blocked by the environment policy. | `900219f` |
| `.github/workflows/pages.yml` permissions & concurrency | Proposed DDR design is confirmed appropriate: top-level `permissions: { contents: read }`, `concurrency: { group: "pages", cancel-in-progress: false }`, `build` job without Pages write permission, `deploy` job (`needs: build`) with `pages: write` and `id-token: write` targeting `environment: { name: github-pages, url: ${{ steps.deployment.outputs.page_url }} }`. | Least-privilege scoping prevents the build job from holding Pages/OIDC write permissions and prevents concurrent deployments from canceling an active publish. | `900219f` |
| `.github/workflows/release.yml` parity & coupling | Confirmed `release.yml` triggers (`push.tags: v*.*.*`, `workflow_dispatch`), jobs (`validate`, `build-docs`, `create-release`), `contents: read` / `contents: write` scoping, and Pages decoupling match `docs/Syspilot Contracts/release.md` and `tests/test_release_scripts.py`. | Pinning `uses:` lines to the exact SHAs above changes no trigger, step, gate, or permission; mandatory `Project Manager` consult requested on `release.yml` wiring change. | `900219f` |
| `tests/test_release_scripts.py` | Confirmed `ReleaseWorkflowTests` uses `startswith("actions/upload-artifact@")`, `startswith("actions/download-artifact@")`, and `startswith("softprops/action-gh-release@")`, and asserts `"pages"` and `"id-token"` are absent from `release.yml`. | Existing assertions already tolerate SHA-pinned `uses:` values; Implementation should add explicit 40-hex SHA assertions for both workflows plus Pages workflow coverage inside `ReleaseWorkflowTests`. | `900219f` |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | `python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat` on `SYSP_REQ_RELEASE_PUBLICATION`, `SYSP_REQ_RELEASE_PREFLIGHT`, and `SYSP_AC_RELEASE_CONTRACT_3`. | 14 unique Need IDs returned and individually dispositioned; Core `.rst` Needs remain unchanged and project-agnostic. | — |
| Architect | `python docs/docs-build.py clean`; `python -m unittest tests.test_ontology_and_needs_graph tests.test_release_scripts -v`; `git diff --check`. | Strict docs build and schema validation passed with 0 warnings; 14 tests passed in 31.695 s; no whitespace errors. | — |
| Admin | `gh api repos/<owner>/<repo>/git/ref/tags/<tag>` (plus `/git/tags/<sha>` dereference for annotated `setup-uv@v6`); `gh api repos/enthali/syspilot/pages`; `gh api repos/enthali/syspilot/environments`; `gh api repos/enthali/syspilot/environments/github-pages/deployment-branch-policies`; `gh api repos/enthali/syspilot/actions/workflows`; inspect `.github/workflows/release.yml`, `tests/test_release_scripts.py`, and `docs/Syspilot Contracts/release.md`. | Resolved all 9 exact 40-char commit SHAs; confirmed Pages `build_type: workflow` and `github-pages` policy (`main` branch, `v*` tag); confirmed `release.yml` parity with `release.md` and `tests/test_release_scripts.py` (which already uses `startswith(...)` matching on `uses:`). Only `release.yml` is currently active in GitHub Actions. | `900219f` |
| Quality | Reproduced 3-seed Impact union vs `### Impact` (14/14); `python docs/docs-build.py clean`; `python -m unittest tests.test_ontology_and_needs_graph tests.test_release_scripts -v`; `git diff --check`; `git show 693efbb -- "docs/Syspilot Contracts/release.md"`; MECE (`SYSP_REQ_RELEASE_PUBLICATION` `same-document`) and Trace (`SYSP_REQ_RELEASE_PUBLICATION` `both`, depth 1); review `### Infrastructure & Tooling` entries at `7a06d93`. | 14/14 Impact candidates match (0 missing, 0 extra); strict build (91 sources, 0 warnings, 0 schema warnings) and 14/14 tests passed; `git diff --check` clean; 0 MECE/Trace structural findings; all 9 action SHAs, `github-pages` policy, least-privilege permissions, and `release.yml` parity confirmed. | `7a06d93` |
| Developer | `python -m unittest tests.test_release_scripts -v`; `git diff --check`. | 6/6 tests passed in 0.055 s; `git diff --check` clean. Added `.github/workflows/pages.yml` (`workflow_dispatch`, required string `tag`, regex validation via `env:` before checkout, `refs/tags/${{ inputs.tag }}`, strict docs build, `configure-pages`, `upload-pages-artifact`, `deploy-pages` in `deploy` with `pages: write`/`id-token: write`, `github-pages` environment, `concurrency` non-canceling). Pinned all `uses:` targets in `.github/workflows/release.yml` and `.github/workflows/pages.yml` to Admin's verified 40-char commit SHAs with version comments without altering `release.yml` triggers/jobs/gates/permissions. Full-suite acceptance remains with Tester. | `cffc934` |
| Quality | Inspect `git show cffc934 -- .github/workflows/pages.yml .github/workflows/release.yml tests/test_release_scripts.py`; run `python -m unittest tests.test_release_scripts -v` and `git diff --check` at `945f427`. | 6/6 tests passed; `git diff --check` clean; all 9 action SHAs in `pages.yml` and `release.yml` match Admin's verified 40-char SHAs; `pages.yml` enforces `workflow_dispatch`, tag regex validation before checkout, strict docs build, least-privilege `deploy` permissions, `github-pages` environment, and release decoupling; `release.yml` triggers/jobs/permissions unchanged; coding guidelines 1–3 satisfied. | `945f427` |
| Technical Writer | `uv run python docs/docs-build.py clean`; inspect `SYSP_DOC_OPERATIONS` and `SYSP_DOC_BRANCHING` `includes` links and rendered `operations.html`/`branching.html` articles; verify neither `profiles/tool-dev/` nor `profiles/generic/` ships GitHub Actions workflows; `git diff --check`. | Strict build passed (91 sources, 0 warnings, 0 schema warnings); `doc` Needs resolve all `includes` to Requirements including `SYSP_REQ_RELEASE_PUBLICATION`; rendered guide articles contain no Needs markup; `diff --check` clean. `Example Sync` marked `n/a`. | `a8aa36e` |
| Quality | `git show a8aa36e -- docs/operations.md docs/branching.md`; `python docs/docs-build.py clean`; `git diff --check`; check `operations.html` and `branching.html` for Needs markup; `git diff cd7a734..77cd960 --stat -- profiles/`. | `docs/operations.md` and `docs/branching.md` accurately document `.github/workflows/pages.yml`, tag validation, least-privilege `deploy` permissions, SHA-pinning, `release.yml` decoupling, and `main` dispatch availability; strict build (0 warnings) and `git diff --check` pass; 0 Needs markup hits in rendered HTML; `profiles/` untouched. | `77cd960` |
| Tester | At `08b7cd0`, `python docs/docs-build.py clean`; `python docs/test_docs_build.py -v`; one `python -m unittest discover -s tests -v`; YAML/SHA audit across `.github/workflows/pages.yml` and `.github/workflows/release.yml` plus `gh api repos/actions/configure-pages/git/ref/tags/v5`; tag regex edge-case check (11 valid/invalid/injection inputs); `git diff --stat` and `--check development..HEAD`. | Strict build passed (91 sources, 0 schema warnings); `test_docs_build.py` passed 4/4 in 0.016s; full suite passed 79/79 in 65.105s (0 skips, 0 failures). In `release.yml`, only the 10 `uses:` lines changed (all match verified 40-char SHAs); triggers, jobs, gates, permissions, and Pages decoupling are unchanged. In `pages.yml`, all 6 `uses:` lines are 40-char SHAs matching Admin's table (`configure-pages` independently confirmed via `gh api`), `workflow_dispatch` requires string `tag`, regex validation runs via `env:` before `refs/tags/${{ inputs.tag }}` checkout (11/11 cases matched, rejecting `main`, `development`, prereleases, traversal, and injection/newline strings), `build` lacks Pages/OIDC permissions, and `deploy` alone holds `pages: write`/`id-token: write` under `github-pages` with non-canceling `pages` concurrency. Diff check clean. Static/YAML walkthrough only: live `workflow_dispatch` execution is blocked until `.github/workflows/pages.yml` reaches `main`. | `08b7cd0` |
| Quality | Review Tester's full-suite (`79/79` pass, 0 skips), `test_docs_build.py` (`4/4`), strict build (91 sources, 0 schema warnings), YAML/SHA/tag-regex walkthroughs, and `git diff --check development..HEAD` at `c101110`. | Recorded evidence is complete, consistent with Quality's prior checks, and explicitly bounds static/YAML walkthrough limits until `main` merge; `Acceptance Testing` approved. | `c101110` |
| User | User Validation of standalone manual Pages workflow, SHA-pinned actions across both workflows, documentation, and test coverage from Crew1 worktree (`docs/_build/html/`). | Accepted (`checked @ bfec505`). | `bfec505` |

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | Approval | Architecture & Specification | Quality | Approved (`checked @ 693efbb`). 14/14 Impact candidates and directly identified surfaces dispositioned; `docs/Syspilot Contracts/release.md` records decoupled manual `.github/workflows/pages.yml` while keeping Core `.rst` Needs project-agnostic; MECE (`SYSP_REQ_RELEASE_PUBLICATION` = 7 peers) and Trace (`SYSP_REQ_RELEASE_PUBLICATION` = 9 edges) show 0 structural findings; strict build and 14/14 tests pass. Limits: `semantic-content-review-required` resolved for architecture; `structured-coverage-data-unavailable` remains until implementation and acceptance. | `7a06d93` |
| 1 | Approval | Infrastructure Impact | Quality | Approved (`checked @ ff6a9fd`). `### Infrastructure & Tooling` confirms all 9 exact 40-char commit SHAs, `github-pages` environment branch/tag policies (`main`, `v*`), least-privilege `pages.yml` permissions/concurrency, `release.yml` parity, and `tests/test_release_scripts.py` compatibility. | `7a06d93` |
| 2 | Approval | Implementation | Quality | Approved (`checked @ cffc934`). `.github/workflows/pages.yml`, SHA-pinned `.github/workflows/release.yml`, and `tests/test_release_scripts.py` satisfy the DDR and Infrastructure Impact SHAs/permissions; 6/6 tests pass; coding guidelines 1–3 satisfied. | `945f427` |
| 3 | Approval | User Documentation | Quality | Approved (`checked @ a8aa36e`). `docs/operations.md` and `docs/branching.md` accurately describe `.github/workflows/pages.yml`, SHA-pinning, `release.yml` decoupling, and `main` branch availability; strict build passes with 0 warnings and 0 Needs markup in rendered guides; `Example Sync` confirmed `n/a` (`profiles/` untouched). | `77cd960` |
| 4 | Approval | Acceptance Testing | Quality | Approved (`checked @ a7bbfb3`). Full suite (`79/79` in 65.105s, 0 skips), `test_docs_build.py` (`4/4`), strict build (`0` schema warnings), YAML/SHA/tag-regex walkthroughs, and `git diff --check development..HEAD` pass; live dispatch limitation until `main` merge is explicitly bounded. | `c101110` |
