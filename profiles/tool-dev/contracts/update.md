# Update Contract

This Contract follows the [Contract Documents](contract-documents.md) method.
It governs a reviewed update of an installed Flight Profile.

## Definitions

- **Governing references:** Use the installed `update.md` and
  `contract-documents.md` when both exist. If either is missing, the User may
  approve both files from the corresponding profile at the same trusted target
  repository, tag and resolved commit as read-only references. Record the pin,
  both repository-relative source paths and User approval under Governing
  References, and point this instance's `Definitions` field there. Read both
  files directly from their pinned commit objects (`git show` / `git archive`),
  never from an unchecked working tree; the method link in the pinned
  `update.md` resolves at that same source. If either target file is absent or
  the binding is not approved, stop; do not silently select another release or
  profile. Binding approval does not authorize installing or replacing either
  file or changing the project registry before Delta and Pin Check approval.
- **Baseline:** the recorded installed profile, configured trusted source
  repository (never a local sibling checkout), source tag and commit, installed
  selections, and exact update branch base. Read baseline sources from their
  commit objects (`git show` / `git archive`), never from an unchecked working
  tree. Missing or unverifiable old-source evidence is uncertainty, not
  evidence that an installed artifact is unchanged.
- **Target pin:** the selected release tag and the exact 40-character commit it
  resolves to in the configured trusted repository (never a local sibling
  checkout), using the corresponding installed profile rather than a floating
  branch or an implicit profile switch. An untagged target pin requires
  explicit User approval, records `source_tag = ""` alongside the exact
  40-character commit, and verifies which branch or ref contains it.
- **Delta:** start with `git diff --stat <baseline> <target> -- profiles/<id>`
  and summarize non-profile changes in one line. Account for each installed
  artifact and target addition, including selected Contracts, role cards,
  skills, instructions, scaffold, applicable ontology, baseline metadata and
  license assets. Distinguish installed files, package-only files,
  intentionally omitted files, and `project-owned equivalent` artifacts (with a
  short behavior comparison). Group unchanged-upstream items with retained
  local deviations where practical. Identify affected tests, parsers and
  workflows.
- **Authorization:** `Delta and Pin Check` = `checked @ <sha>` by the User is
  the single authoritative approval gate before Admin hands off to Developer;
  per-row `User decision / deviation reason` records the artifact decisions.
  Admin walks the User through every non-mechanical decision in chat with
  background, diff context, concrete implications, and a clear recommendation
  (one by one when several exist), rather than dumping only a raw delta table
  or bulk approval form. A new or changed deviation requires User approval
  before application, regardless of operation mode. Recording this Contract is
  not a target edit.
- **Application:** use target content unchanged by default, including
  prescribed profile substitutions; record the reason for every approved
  local deviation. Upstream changes to User-owned parameters (such as
  `Min Index` in `model-considerations.md`) always require an explicit User
  decision, never a default 1:1 adoption. Migrate dependent checks, parsers and
  workflows directly; a compatibility shim requires an explicit User decision.
  Preserve historical Contracts and Release records.
- **Inherited failure:** a suspected pre-existing failure is checked on the
  exact update branch base under comparable conditions. A reproduced failure
  is recorded separately from update regressions and sent to Project Manager
  for disposition. An unconfirmed failure remains unresolved; neither
  attribution nor notification is a passing check.
- **Verified pin:** the exact target is recorded as verified in the installed
  baseline only after the agreed checks succeed.

## Template (Part 2)

# Update Contract: {NAME}

**Status:** active | blocked | closed<br>
**Definitions:** {docs/<Project name> Contracts/update.md or [Governing References](#governing-references)}. Read the selected reference first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none | {action needed}<br>
**Created:** {DATE}<br>
**Assigned crew:** {crew}<br>
**Branch:** {update branch}<br>
**Operation Mode:** user-guided | autonomous | unattended<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|

## Resources

| Resource | Held by | Status |
|---|---|---|
| {crew} | Project Manager | held / released |
| {integration resource} | Project Manager | not held / held at closure / released |

## Intent

**Installed profile:** {profile and recorded baseline}.<br>
**Target release:** {source, tag and exact commit}.<br>
**Observable outcome:** {reviewed update and verified project behavior}.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Profile, target, branch and outcome are recorded; User releases the Contract. | User | open |
| **Delta and Pin Check** | Admin | Baseline evidence is assessed and the exact target is verified; the complete per-artifact delta, dependent checks and proposed deviations are recorded and approved before target edits. Unknown baseline evidence has a User decision. | User | open |
| **Apply Update** | Developer | Approved decisions are applied against the target, deviations have reasons, dependent checks are migrated, and historical records remain unchanged. | Quality | open |
| **Revalidation** | Tester | Agreed checks pass; failures and exact-base comparisons are recorded and unresolved failures block. | Quality | open |
| **Verified Baseline** | Admin | After Apply Update and Revalidation are checked and agreed checks succeed, the installed baseline records the exact verified target pin and approved selections. | Quality | open |
| **Integration & Closure** | Project Manager | All other Goals are checked; integration, remote disposition and resource release are recorded. | — | open |

## Records

### Governing References

For an approved read-only pair:

| Target repository | Tag | Resolved commit | update.md source path | contract-documents.md source path | User approval |
|---|---|---|---|---|---|

### Baseline and Target

**Installed profile and selections:** {profile, installed Contracts and omissions}<br>
**Baseline source:** {repository, tag, commit and evidence or uncertainty}<br>
**Update branch base:** {exact commit}<br>
**Target source:** {configured trusted repository, tag (or `source_tag = ""` with User approval), resolved 40-char commit, containing branch/ref, and evidence}

### Delta and Decisions

| Artifact / destination | Installed upstream state | Current state | Target upstream state | Impact / dependent checks | Recommendation | User decision / deviation reason |
|---|---|---|---|---|---|---|

### Verification

| Check / command | Target result and evidence | Commit |
|---|---|---|

### Failure Disposition

| Failure / check | Exact branch base and comparable conditions | Base result / evidence | Classification | Project Manager disposition |
|---|---|---|---|---|

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|

### Closure

| Verified baseline commit | Integration / remote disposition | Resource release | Evidence |
|---|---|---|---|
