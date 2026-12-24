# Release Contract

This Contract follows the [Contract Documents](contract-documents.md) method.
It governs publication of a prepared integration state without imposing
Syspilot's toolchain.

## Definitions

- **Candidate P:** final `release/v{version}` commit prepared and checked
  locally before release-commit R.
- **Release commit R:** merge into `{release branch}` that differs from P only
  by this release record.
- **Preflight:** the adopting project's build, strict documentation, QA, and
  version checks on P.
- **Revalidation:** changed workflow/input environment or no comparable tag
  run; a triggered validation-only branch push needs separate named User
  permission.
- **Release start:** User authorization to prepare; it does not authorize
  branch/tag pushes.
- **Release notes authorization:** the User-checked `Release notes` Goal is the
  single combined notes review and publication authorization. Release start and
  any triggered validation-only push permission remain distinct.
- **Execution:** immediately after Release start, `Admin@<crew>` prepares and
  executes two-branch publication in the crew; root Admin handles only a single
  shared branch, with a dirty checkout as a blocker rather than stashing.

## Template (Part 2)

# Release Contract: {VERSION}

**Status:** proposed | active | blocked | published | closed<br>
**Definitions:** `docs/<Project name> Contracts/release.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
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
| `{integration branch}` | Project Manager / root Admin | not held / held / released |
| `{release branch}` (omit if shared) | Admin | not held / held / released |

## Intent

**Intent:** {what this version makes available}.<br>
**Oracle:** {verified release candidate, publication target, and post-tag evidence}.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Release start** | Project Manager | User checks the opened Contract at the recorded commit. | User | open |
| **Change inventory** | Admin | Included Changes have closure or a User decision plus release-notes classification in the crew worktree. | Quality | open |
| **Version** | Admin | Tag, newest release-notes heading, and version metadata agree. | Quality | open |
| **Archive** | Admin | Included Contracts are content-unchanged under `docs/changes/v{version}/` before P. | Quality | open |
| **Infrastructure** | Admin | Workflow, trigger inputs, environment, branches, and publication target are directly confirmed. | Quality | open / n/a (reason) |
| **Preflight** | Admin | The project's protected checks pass on P and every triggered validation-only run passes. | Quality | open |
| **Release notes** | Technical Writer | One entry exists for each and only each user-facing Change; the User's check is the combined notes review and publication authorization after technical gates pass. | User | open |
| **Documentation** | Technical Writer | Release-facing docs and version evidence are coherent and verified. | Quality | open / n/a (reason) |
| **Release verification** | Quality | Recorded evidence supports proceed with no open issue. | Admin | open |
| **Publication** | Admin@<crew> | Admin and Quality record passing full P-to-R diff reviews; two-branch publication runs in the crew; release branch precedes tag and publication succeeds. | Project Manager | open |
| **Closure** | Project Manager | Post-tag evidence, branch disposition, statistics, and locks are complete. | — | open |

## Records

### Version

**Version:** {MAJOR.MINOR.PATCH}<br>
**Tag:** `{tag form}`<br>
Record `Release commit R`, the tag, and unavailable-at-P workflow/publication
evidence later under `### Publication` and `### Closure`; those fields are
post-R evidence, not preflight-protected version inputs.

### Change Inventory

**Included Changes and publication target:** {closed Changes and publication target}.<br>
**Known limitations:** {remaining constraints}.

| Change | Integrated commit | Closed or User decision | Release notes classification |
|---|---|---|---|

### Preflight

1. `{project build check command}`
2. `{strict documentation build command}`
3. `{project QA suite command}`
4. `{version check command} {tag form}`

| Check | Command / evidence at P | Timing | Result |
|---|---|---|---|
| Preflighted commit P | `{full 40-character SHA}` | after P exists and before R | recorded |

### Revalidation

| Trigger | Observable evidence | Fired |
|---|---|---|
| Workflow input changed | `{comparison paths}` | yes / no |
| Environment change | `{comparison with last successful baseline}` | yes / no |

| Validation-only run | User permission | Result |
|---|---|---|

### Release Verification

**Version and tag:** {version} / {tag form}<br>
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
