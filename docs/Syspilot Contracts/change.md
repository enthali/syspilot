# Change Contract

This Contract follows the [Contract Documents](contract-documents.md) method.
It governs every versioned source, specification, or documentation change.

## Definitions

- **Operation Mode:** `user-guided` involves the User in decisions;
  `autonomous` pauses only when genuinely unsure; `unattended` records
  `USER REVIEW REQUIRED`, takes the simplest reversible path, and leaves User
  checks open. The User agrees one mode before start.
- **Start gate:** no other Goal starts before `Intent & Release` is
  `checked @ <sha>` by User. Project Manager opens the Contract in the User's
  editor when requesting release.
- **Execution topology:** Project Manager acquires an available crew lock,
  creates the feature branch in `<repo>.worktrees/<crew>`, leaves the main checkout on
  `development`, and acquires the integration lock only to integrate and push.
  Crew Actors never acquire their own crew lock. Promotion to `main` belongs to
  a Release Contract.
- **Look-back:** If findings remain open in review round 3, before handing
  back, Quality shall commission a fresh subagent with the Intent, handover
  log, findings history, and current diff asking *"What is the actual problem?
  Do we know the root cause? Is there a simpler way, including dropping a part
  or a requirement?"*. Quality revises its findings accordingly and records the
  outcome as a `Look-back:` row in `### Findings & Final Approval`. Intent stays
  fixed unless changed by User; the max-5 rounds limit is unchanged.
- **Retained findings:** resolved findings stay in
  `### Findings & Final Approval`, marked `resolved @ <sha>` in their row (no
  new column), because squash integration does not reliably preserve cited
  commits. Prototype local to `change.md`; `contract-documents.md` stays
  unchanged until promoted.

## Template (Part 2)

# Change Contract: {NAME}

**Status:** active | blocked | closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none | {action needed}<br>
**Created:** {DATE}<br>
**Assigned crew:** {crew}<br>
**Branch:** {feature branch} | n/a ({reason})<br>
**Operation Mode:** user-guided | autonomous | unattended<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|

## Resources

| Resource | Held by | Status |
|---|---|---|
| {crew} | Project Manager | held / released |
| development | Project Manager | not held / held at closure / released |

## Intent

**User story:** {who needs which changed truth, and why}.<br>
**Scope:** {included boundary}.<br>
**Observable outcome:** {observable result proving the shared Intent}.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Goal, Value, Scope, Observable Outcome, mode, and feature branch are recorded; User releases the Contract. | User | open |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; available strict build and graph checks pass. | Quality | open / n/a (reason) |
| **Design Review** | Developer | One round before `Implementation`: `### Design Review` records up to 3 simpler alternatives (or `none`) with what each drops, and Architect records accept/reject decisions with reasons. Prototype deviation: checked by Architect rather than Quality. | Architect | open / n/a (reason) |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure and tooling. | Quality | open / n/a (reason) |
| **Implementation** | Developer | Code/templates realize the specification. | Quality | open / n/a (reason) |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | open / n/a (reason) |
| **Example Sync** | Technical Writer | Applicable `profiles/tool-dev/` and `profiles/generic/` artifacts are synchronized within clone-and-own boundaries. | Quality | open / n/a (reason) |
| **Acceptance Testing** | Tester | Domain checks, adversarial Markdown walkthroughs, and one full-suite gate prove the outcome. | Quality | open / n/a (reason) |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | open |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | open |

## Records

### Impact

Impact query: {start IDs; direction; depth}

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|

### Design Review

| Suggestion | Drops | Architect decision | Reason | Commit |
|---|---|---|---|---|

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
