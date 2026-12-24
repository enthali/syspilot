# Migration Contract

This optional Contract follows the [Contract Documents](contract-documents.md)
method and ports an existing system to a target stack against the original as
behavioral oracle.

## Definitions

- **Baseline:** original source version, target stack, and external interface
  boundary.
- **Intentional drop:** behavior or capability explicitly excluded with User
  approval; an unapproved drop blocks.
- **Oracle:** byte-capable differential harness over the external interface that
  passes on the original and rejects an intentional defect.
- **Migration map:** dependency-wave manifest consumed by
  `syspilot.migration-map`; a unit is complete only at `done`. Structural
  target completion (including explicitly declared `allow_empty` files) is
  distinct from behavioral verification.
- **Evidence matrix:** pre-implementation agreement in `### Evidence Matrix`
  distinguishing original-side oracle, target-side interface, and acceptance
  verification scopes before implementation begins.
- **Escalation:** immediately record a blocker and ask the Project Manager for a
  User decision when feasibility is not `migrate`, a drop exceeds approved
  scope, or behavioral divergence is unapproved.
- **Execution:** default path `docs/changes/migration-<name>.md`, feature branch
  from `{integration branch}` in `<repo>.worktrees/<crew>`, with a Project
  Manager-held crew lock. Closure records integration, remote disposition,
  `syspilot.contract-statistics`, and lock release.

## Template (Part 2)

# Migration Contract: {NAME}

**Status:** active | blocked | closed<br>
**Definitions:** `docs/<Project name> Contracts/migration.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none | {action needed}<br>
**Created:** {DATE}<br>
**Assigned crew:** {crew}<br>
**Branch:** feature/migration-{name}<br>
**Operation Mode:** user-guided | autonomous | unattended<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|

## Resources

| Resource | Held by | Status |
|---|---|---|
| {crew} | Project Manager | held / released |
| `{integration branch}` | Project Manager | not held / held at closure / released |

## Intent

**Intent:** Port the original system to the target stack using the original as behavioral oracle.<br>
**Oracle:** Build, differential oracle, edge-case, and full-suite evidence prove behavioral parity against approved decisions.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Baseline, target, interface, drops, parity, and branch are recorded and released by User. | User | open |
| **Infrastructure impact** | Admin | Workflows, environment, dependencies, and packaging effects are confirmed directly. | Quality | open / n/a (reason) |
| **Feasibility assessment** | Architect | Source census, reusable-test inventory, effort/risk band, drop check, and verdict are recorded; optional read-only Research consultation may inform it. | Quality | open |
| **Behavioral oracle** | Tester | Differential harness passes the original, fails an intentional defect, and records approved divergences. | Quality | open |
| **Target architecture and migration map** | Architect | Target layout, translation policy, and dependency-wave map are recorded. | Quality | open |
| **Incremental port and parity verification** | Developer | Wave-ordered port builds cleanly, oracle checks pass, no stub/deferred marker remains, and every unit is `done`. | Quality | open |
| **User-facing documentation** | Technical Writer | Target documentation is updated and factually reviewed. | Quality | open / n/a (reason) |
| **Acceptance verification** | Tester | Differential, edge-case, and full-suite checks pass. | Quality | open |
| **User Validation** | Project Manager | Observable parity outcome is accepted directly by User after Quality's proceed. | User | open |
| **Integration & Closure** | Project Manager | All other active Goals are checked; integration, remote disposition, statistics, and locks are recorded. | — | open |

## Records

### Baseline And Decisions

**Source baseline and target stack:** {original system, version, target stack}.<br>
**External interface boundary:** {oracle-visible interface}.<br>
**Approved intentional drops:** {none or explicit User-approved exclusions}.

| Decision / drop / disposition | Owner | Evidence | Commit |
|---|---|---|---|

### Feasibility Assessment

**Verdict:** migrate | build oracle first | do not migrate<br>
**Source census:** {units, files, dependencies}<br>
**Portable tests:** {inventory}<br>
**Effort band and risk:** {evidence}<br>
**Drop check:** {result}

### Behavioral Oracle

| Command / scenario | Original result | Defect rejection / approved divergence | Commit |
|---|---|---|---|

### Target Architecture And Migration Map

| Wave / unit | Target | Translation / dependency evidence | Status |
|---|---|---|---|

### Evidence Matrix

Agree before implementation starts. Distinguish original-side oracle,
target-side interface, and acceptance scopes without mandating a single test
framework.

| Scope | Comparison method (`exact` / `shape-only` / `error-only`) & limits | Nondeterministic fields & approved normalization | Test environment | Approved divergences | Decision owner |
|---|---|---|---|---|---|
| Original-side oracle | | | | | |
| Target-side interface | | | | | |
| Acceptance | | | | | |

### Port And Acceptance Verification

| Check | Result | Evidence / commit |
|---|---|---|

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or final approval | Commit |
|---|---|---|---|---|---|

### Closure

| Integration commit | Remote disposition | `syspilot.contract-statistics` | Locks | Outcome |
|---|---|---|---|---|
