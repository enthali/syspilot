# Release Contract

This Contract follows the [Contract Documents](contract-documents.md) method.
It governs publication of a prepared integration state.

## Definitions

- **Candidate P:** final `release/v{version}` commit prepared and checked
  locally before release-commit R.
- **Release commit R:** in two-branch mode, a single-parent squash-merge of
  `release/v{version}` into the release branch (sole parent equals the prior
  release branch tip; `R` does not descend from `P`). In single-branch mode, a
  normal merge of `release/v{version}` into the shared branch. In both modes,
  `git diff P R` (comparing tree states directly) contains only
  publication-evidence lines inside this release record (recording `P`'s full
  SHA and the User's `Release notes` publication authorization); any
  non-evidence change or path outside this release record blocks reuse of
  preflight.
- **Preflight:** build-runner checks, strict documentation build, release QA,
  and shared version check on P.
- **Revalidation trigger:** changed workflow/input environment or no comparable
  successful tag run. A triggered validation-only branch push needs separate
  User permission naming that run.
- **Release start:** User authorization to prepare the release; it never
  authorizes a branch or tag push.
- **Release notes authorization:** the User-checked `Release notes` Goal is
  the single combined notes review and publication authorization. It is
  committed on `release/v{version}` after `P` and before forming `R`, and
  exact local `R` carries the matching authorization with all acknowledgements
  of local-only evidence, first runner proof at tag time, and new-version
  remediation without moving a failed tag (in two-branch squash mode,
  provenance is verified on `release/v{version}` because `R` does not descend
  from it). Release start and any triggered validation-only push permission
  remain distinct.
- **Evidence limits:** local preflight does not prove runner or publication
  behavior. Tag failure leaves the tag unmoved and is a blocker; partial
  publication remains a failure requiring User escalation.
- **Syspilot publication target:** the tagged workflow creates only a GitHub
  Release after validation, the strict documentation build, and release QA
  pass. Manual runs do not publish; there is no Pages deployment in the tagged
  release workflow. A separate manual GitHub Pages workflow
  (`.github/workflows/pages.yml`) may deploy a chosen release tag on demand
  outside release execution.
- **Optional Pages dispatch (Closure):** after the release tag exists and
  `Publication` is checked, Project Manager may optionally dispatch
  `.github/workflows/pages.yml` manually following the dispatch prerequisites
  in `docs/operations.md` (from `main` with the released `vMAJOR.MINOR.PATCH`
  tag input) and record the disposition (`dispatched`, `skipped`, or `failed`
  when an attempted dispatch is not accepted) in `### Closure`. An accepted
  dispatch confirms only that the manual request was queued, not that Pages
  deployment succeeded or that it constitutes release publication evidence.
  This step stays decoupled from `.github/workflows/release.yml` and never
  blocks publication or closure.
- **Execution:** immediately after `Release start`, `Admin@<crew>` prepares
  `release/v{version}` in the assigned crew worktree (preparation never
  authorizes publication). Only after all pre-`R` gates, `Quality` `proceed` /
  `No findings`, and `Release notes` authorization pass — and under the
  release-branch lock — the publishing Admin (`Admin@<crew>` in two-branch
  mode; root `Admin` on a clean shared branch in single-branch mode) forms
  local `R` (two-branch: single-parent squash-merge; single-branch: normal
  merge), completes both evidence-only `git diff P R` reviews after local `R`
  exists and before either push, pushes `{release branch}` before the tag on
  `R`, and commits post-tag hash/evidence entries (typically 1–2 commits)
  without moving, rewriting, or deleting existing published tags or prior
  release-branch history (prior release tip remains an ancestor of the final
  published tip). At `Closure`, `Project Manager` performs the final branch
  publication: in two-branch mode, a normal (two-parent) merge of the final
  post-tag evidence tip of `{release branch}` back into `{integration branch}`
  with both branches pushed; in single-branch mode, pushing the shared branch's
  final post-tag evidence tip while the release tag stays on exact `R`.

## Template (Part 2)

# Release Contract: {VERSION}

**Status:** proposed | active | blocked | published | closed<br>
**Definitions:** `docs/Syspilot Contracts/release.md`. Read it first; this Contract applies.<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none | {action needed}<br>
**Created:** {DATE}<br>
**Assigned crew:** {crew}<br>
**Operation Mode:** autonomous | user-guided<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|

## Resources

| Resource | Held by | Status |
|---|---|---|
| release-slot | Project Manager | held / released |
| {crew} | Project Manager | held / released |
| development | Project Manager / root Admin | not held / held / released |
| main | Admin | not held / held / released |

## Intent

**Intent:** {what this version makes available}.<br>
**Oracle:** {verified release candidate, publication target, and post-tag evidence}.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Release start** | Project Manager | The User has checked the opened Contract at the recorded commit. | User | open |
| **Change inventory** | Admin | Every included Change is closed or explicitly included by User; release-notes classification and Example Sync disposition are recorded in the crew worktree. | Quality | open |
| **Version** | Admin | Tag, newest release-notes heading, and documentation version agree. | Quality | open |
| **Archive** | Admin | Every included Change is content-unchanged in `docs/changes/v{version}/` before P; no included record remains directly in `docs/changes/`. | Quality | open |
| **Infrastructure** | Admin | Workflow, revalidation inputs, environment change, branch/tag wiring, and publication target are confirmed directly. | Quality | open |
| **Preflight** | Admin | The four local checks pass on P; any triggered validation-only run also passes. | Quality | open |
| **Release notes** | Technical Writer | One entry exists for every and only user-facing Change, in integration order; the User's check is the combined notes review and publication authorization after technical gates pass. | User | open |
| **Documentation** | Technical Writer | Release-facing docs and version evidence are coherent and strictly build. | Quality | open |
| **Release verification** | Quality | Preflight, revalidation, inventory, notes, and no-open-issue judgment support publication. | Admin | open |
| **Publication** | Admin@<crew> | Publishing Admin (`Admin@<crew>` in two-branch mode; root `Admin` in single-branch mode) acts only after pre-`R` gates, `Quality` `proceed` / `No findings`, `Release notes` authorization, and the release-branch lock are in place: form local `R` (two-branch: single-parent squash-merge; single-branch: normal merge); Admin and Quality record passing tree-state `git diff P R` reviews after local `R` exists and before either push (evidence-only lines inside this release record recording `P`'s full SHA and User authorization; any non-evidence change or other path blocks reuse of preflight); push release branch before the tag on `R`; prior release tip remains reachable and existing published tags are unchanged; post-tag hash/evidence entries (typically 1–2 commits) and tagged workflow/targets are verified without moving the tag. | Project Manager | open |
| **Closure** | Project Manager | Post-tag evidence, two-branch normal (two-parent) back-merge of the final post-tag evidence tip into `{integration branch}` with both branches pushed (or single-branch push of the shared branch's final post-tag evidence tip while the tag stays on exact `R`), statistics, lock release, and optional manual Pages dispatch disposition (`dispatched`, `skipped`, or `failed`; never blocking, and distinct from deployment/publication evidence) are recorded. | — | open |

## Records

### Version

**Version:** {MAJOR.MINOR.PATCH}<br>
**Tag:** v{MAJOR.MINOR.PATCH}<br>
Record `Release commit R`, the tag, and unavailable-at-P workflow/publication
evidence later under `### Publication` and `### Closure`; those fields are
post-R evidence, not preflight-protected version inputs.

### Change Inventory

**Included Changes and publication target:** {closed Changes and publication target}.<br>
**Known limitations:** {constraints that remain true}.

| Change | Integrated commit | Closed or User decision | Release notes classification | Example Sync |
|---|---|---|---|---|

### Preflight

1. `{documentation build-runner check command}`
2. `uv run python docs/docs-build.py clean`
3. `{release QA suite command}`
4. `uv run python scripts/check_release_version.py {tag}`

| Check | Command / evidence at P | Timing | Result |
|---|---|---|---|
| Preflighted commit P | `{full 40-character SHA}` | after P exists and before R | recorded |

### Revalidation

| Trigger | Observable evidence | Fired |
|---|---|---|
| Workflow input changed | `{git diff against last successful tag run and trigger paths}` | yes / no |
| Environment change | `{comparison with last successful runner/tool baseline}` | yes / no |

| Validation-only run | User permission | Result |
|---|---|---|

### Release Verification

**Version and tag:** {version} / v{version}<br>
**Judgment:** pending | proceed<br>
**Open issues:** None | {finding}

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| — | — | — | — | No findings | — |

### Publication

| Release notes authorization | Commit / reference | Admin full-diff review | Quality full-diff review |
|---|---|---|---|

| P-to-R full diff review | Branch push | Tag push | Workflow / publication evidence |
|---|---|---|---|

### Closure

| Back-merge / branch disposition | Pushes | Statistics | Lock release | Commit |
|---|---|---|---|---|
