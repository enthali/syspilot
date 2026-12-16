# Process Change Contract

This optional adopter Contract follows the [Contract Documents](contract-documents.md)
method and uses the project's [Change process](change.md). It has authority only
when installed and tailored by an adopting project.

## Definitions

- **Included process documents:** Contract templates, registries, role cards,
  governing instructions, and skills named in the instance.
- **Operation Mode:** use the project's adopted Change definition; retain User
  ownership of start and validation checks.
- **Consultation:** each changed process owner and, for a role card, the
  described actor receives a read-only review request; consultation does not
  transfer responsibility.
- **Same-kind review:** manually enumerated peer documents compared for overlap,
  contradiction, missing coverage, and responsibility collision. Unlisted
  peers are unexamined; a clean result covers listed peers only.
- **Integration target:** User-agreed repository and branch or other durable
  integration arrangement.

## Template (Part 2)

# Process Change Contract: {NAME}

**Status:** active | blocked | closed<br>
**Definitions:** `docs/<Project name> Contracts/process-change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Admin<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none | {action needed}<br>
**Created:** {DATE}<br>
**Operation Mode:** {agreed mode}<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|

## Intent

**User story:** {which process state needs to change, for whom, and why}.<br>
**Scope:** {enumerated templates, registry, role cards, instructions, and skills}.<br>
**Observable outcome:** {inspectable documents and evidence demonstrating the change}.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, integration target, mode, and affected paths are recorded and released by User. | User | open |
| **Changed process documents** | Admin | Every included path, rationale, check, and required consultation disposition is recorded. | Quality | open |
| **User Validation** | Project Manager | Quality's direct proceed and evidence are presented; User accepts the observable outcome. | User | open |
| **Integration & Closure** | Project Manager | Integration target and actual commit are recorded; all other active Goals are checked. | — | open |

## Records

### Integration

**Target:** {repository / branch / arrangement}<br>
**Working branch:** {branch or n/a with reason}<br>
**Integration commit:** {sha after it exists}

### Changed Process Documents

| Document | Change and rationale | Consultation | Check / evidence |
|---|---|---|---|

### Quality Review

| Affected document / kind | Same-kind peer set | Evidence | Finding | Limits |
|---|---|---|---|---|

### Supporting Checks

| Scope | Command / result |
|---|---|

### Findings & Final Approval

| Round | Severity | Goal / artifact | Owner | Finding or final approval | Commit |
|---|---|---|---|---|---|
