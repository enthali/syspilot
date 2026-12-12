# Change Process

Use this process for every modification to versioned source code or documentation. Each such modification needs a durable, checkable agreement about intent, owned artifacts, evidence, and closure. The Project Manager owns this process and its canonical template.

This process applies the [Contract Documents](contract-documents.md) method and has two parts. Part 1 (this document up to the template) defines the process rules once. Part 2 is the slim runtime template at the end of this file; a concrete change starts as a copy of it at `docs/changes/<change>.md` and names this file in its `Process` header field.

## Process Definition

- **Applicability:** Every modification to versioned source code or documentation.
- **Canonical template:** The `Canonical Change Contract Template` section in this document.
- **Concrete instances:** `docs/changes/<change>.md`.
- **Initial responsibility:** Project Manager, who creates the Change Contract, completes its intent and required fields, and prepares it for the User-owned `Contract release` gate.
- **First handoff:** `Architect@<crew>`, the Architect of the assigned crew, who determines the required architecture and specification work before further artifact owners proceed.
- **Closure responsibility:** Project Manager.
- **Closure conditions:** The checklist in the template's `Closure` section.

Artifact work starts only after the User sets the `Contract release` gate to `approved`. A settled intent or operation mode provides no alternative start condition. The first responsibility transfer is to the Architect. After Quality can proceed, Quality communicates its judgment and supporting evidence directly to the Project Manager before responsibility transfers directly to the User for validation. The User communicates an applicable validation decision directly to the Project Manager, and responsibility returns to the Project Manager only for Closure. A forwarded claim from another actor is not evidence of Quality's or the User's decision.

## Contract Rules

These rules govern every Change Contract instance; the instance does not repeat them.

- **Handover log.** The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative. The Project Manager owns the log.
- **Scope change.** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.
- **Ownership.** The `Owner` column of the artifact table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner. Each artifact owner decides and updates its own row.
- **Quality review.** Automated verification covers executable behavior and machine-checkable structural invariants. The Developer runs targeted checks while iterating and records reasoned non-applicability for prose-only implementation. The Tester maintains domain-organized acceptance checks, records adversarial scenario walkthroughs for unautomated process or document behavior, and runs the Change's single full-suite gate. Quality reviews those recorded commands, results, and walkthroughs first, and executes another check only when the record cannot support its judgment, recording why. A Markdown process artifact whose content has no automated check is verified by the Tester's applicable walkthrough and Quality's recorded review. Quality communicates its `proceed` judgment and supporting evidence directly to the Project Manager before validation.
- **Open Quality Issues.** Keep the table synchronized with currently open issues. A missing applicable executable or structural automation is an open issue whose row names the task that closes it, the owner of that task, and the completion evidence. Unautomated Markdown behavior uses the Tester's applicable walkthrough and Quality review rather than fabricated prose-wording tests. For each issue, Quality transfers current responsibility to the owner of the affected artifact. At closure the table contains `None`.
- **User validation.** Quality's `proceed` judgment verifies that the change is ready for validation; it does not validate user value. For an included validation, the Project Manager presents the observable outcome after receiving Quality's direct judgment and evidence. The User communicates the validation decision directly to the Project Manager, who records the decision and evidence. Another actor's forwarded claim does not establish the User's decision. If the user requests changes, the Project Manager transfers responsibility to an included artifact owner that can produce the required outcome. Current responsibility remains with the User from Quality's handoff until the validation decision is recorded; the Project Manager's presentation and recording duties support that User-owned artifact and do not make the Project Manager the validation owner or a responsibility relay. Set the artifact to `not applicable` only when the User explicitly delegates validation of the finished outcome and that delegation is recorded in its artifact row. Operation mode does not delegate validation. In unattended mode, keep it `pending` until the User returns.
- **Impact and documentation.** Affected Artifacts come from the impact skill: record the query, give every reported ID one row with its disposition, and add by hand the artifacts the query cannot report, such as new ones. The query output is a candidate list, not a complete scope. Implementation decisions recorded in the Contract stay relevant to understanding or maintaining the outcome, and the evidence explains why the chosen approach fits better than the relevant alternatives.
- **Tailoring.** Set `Example sync` to `not applicable` only with the reason recorded in the artifact row, for example a Change that touches no role card, Contract process, or requirement describing one. Include `Ontology Binding` only when the project's active ontology lacks `doc` Needs or typed links.

## Change Contract Initialization

The Project Manager initializes a change as one consistent version-controlled state:

1. Choose a lowercase, hyphenated change name.
2. Acquire the `Crew1` resource lock (or the lock of another idle crew) with `jarvis_acquireResource`; when it is queued, end the turn and wait for the wake-up. The Project Manager holds the crew lock for the full Contract, and no Crew Actor acquires its own crew.
3. Create the Change's feature branch from `development` using that change name inside the crew worktree `<repo>.worktrees/<crew>`, with `git switch -c <change> development` run there. The main checkout stays on `development` and is never switched.
4. Copy the canonical template from `# Change Contract: {NAME}` through the end of this file to `docs/changes/<change>.md`.
5. Select the agreed Operation Mode, remove the template note and the two non-applicable mode rules, replace the remaining placeholders, tailor the artifact set, and complete the header and `Intent And Outcome` section.
6. Record evidence that the intent and outcome text is settled, and set its status to `approved`.
7. Ask the User to set the User-owned `Contract release` gate to `approved`, and in that same step open the Contract document in the User's editor, because the User reviews it before deciding; no other actor may set the gate, and artifact work remains blocked until it reads `approved`.
8. Record the assigned crew in the header field `Assigned crew` and the held resources in the `Resources` table, then commit the branch and initialized Change Contract from the crew worktree.
9. Transfer current responsibility to `Architect@<crew>` as the first artifact owner.

At closure the Project Manager takes the `development` resource lock for the squash integration, pushes, releases the `development` lock and then the crew lock, and marks both rows of the `Resources` table released. `Assigned crew` and `Resources` are Part 2 runtime items of this Contract. Run all Actors from the one main VS Code window and never open a crew worktree as a separate window, because that window shares neither messaging nor locks; a file buffer opened from the main checkout can be stale after a crew Actor commits.

## Canonical Change Contract Template

# Change Contract: {NAME}

**Status:** proposed | approved | active | blocked | review | accepted | closed<br>
**Process:** docs/Syspilot Contracts/change.md. Read it first; its rules apply to this Contract.<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none | {decision or action currently needed}<br>
**Created:** {DATE}<br>
**Assigned crew:** {crew, e.g. Crew1}<br>
- **Operation Mode**: user-guided (default) | autonomous | unattended; select one with the User before Contract release

*(Template note - delete this line and the two non-applicable mode bullets once the mode is picked.)*

- **user-guided** - every actor involves the user in its decision-making before proceeding.
- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.
- **unattended** - the user is not reachable. When unsure, the actor flags `USER REVIEW REQUIRED` in this document, takes the simplest KISS path that is cheapest to reverse or amend, and keeps the change moving. The PM reviews flagged points once reachable again; decision ownership remains with the actor that made the decision.

## Handover log

| Date | Time | From | To | Note |
|--|--|--|--|--|

## Resources

| Resource | Held by | Status |
|---|---|---|
| {crew, e.g. Crew1} | Project Manager | held / released |
| development | Project Manager | not held / held at closure / released |

## Intent And Outcome

**Status:** draft | approved<br>
**Approval evidence:** pending | {evidence that the intent and outcome text is settled}

### Goal

{What should become true?}

### Value

{Who benefits, and why does this matter?}

### Scope

{Which product behavior and artifacts may change?}

### Observable Outcome

{What evidence will demonstrate that the goal was achieved?}

## Artifacts, Ownership And Process Gates

**Status:** pending | complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | draft / approved |
| Contract release | yes | User | User authorization to start the Change; no other actor may set this gate | pending / approved |
| Version control | yes / not applicable: {reason; delete the corresponding empty section} | Project Manager | Feature branch name and integration state; the branch is squash-integrated into `development` at closure and `development` is pushed to its configured remote after the closure commit | active / merged / not applicable |
| Infrastructure impact | yes / not applicable: {reason; delete the corresponding empty section} | Admin | Affected workflow, CI, and packaging artifacts are updated, confirmed by their current owner rather than inferred from a Needs-only impact query | pending / complete / not applicable |
| Product specification and architecture decisions | yes / not applicable: {reason; delete the corresponding empty section} | Architect | Changed specification and architecture artifacts are linked and checked; Affected Artifacts built from the impact query, every reported ID dispositioned | pending / not applicable |
| User-facing documentation | yes / not applicable: {reason; delete the corresponding empty section} | Technical Writer | Agreed documentation surface is coherent and user-oriented; factual-owner review is recorded; `doc` Needs and `includes` links are current; documentation builds cleanly | pending / complete / not applicable |
| Example sync | yes (default) / not applicable: {reason; delete the corresponding empty section} | Technical Writer | Changes of this Change that hold for a shipped profile are carried into the affected `profiles/<id>/` package within its clone-and-own boundary; each deliberate deviation of a shipped role card is declared in that profile's `actors/index.md`; documentation builds cleanly | pending / complete / not applicable |
| Implementation and unit verification | yes / not applicable: {reason; delete the corresponding empty section} | Developer | Changed artifacts and durable technical decisions are linked; targeted executable/structural checks and results are recorded, or reasoned non-applicability is recorded for prose-only work | pending / not applicable |
| Acceptance test design and results | yes / not applicable: {reason; delete the corresponding empty section} | Tester | Domain-organized requirement checks or recorded adversarial walkthroughs, the Change's single full-suite gate result, and the means for User validation trace to the intended outcome | pending / not applicable |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; current verification judgment is `proceed` and no open quality issue remains | pending |
| User validation and approval | yes / not applicable: {explicit User delegation recorded in this row; retain the section below as evidence} | User | Observable outcome is accepted or changes are requested; a delegated `not applicable` status records that User validation did not occur | pending / accepted / changes requested / not applicable |
| Closure decision | yes | Project Manager | Final outcome, validation disposition, and integration state are recorded | pending |

## Architecture And Specification

**Status:** pending | in progress | complete | not applicable

### Affected Artifacts

Impact query: {start IDs; direction; depth}

| Artifact | Change | Rationale |
|---|---|---|
| {path or specification ID} | {no change / modified / added / removed} | {why} |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| {architecture decision, consistency check, or traceability result} | {link or result} |

### Ontology Binding

*(Tailoring: include this subsection only when the project's active ontology lacks `doc` Needs or typed links; delete it otherwise.)*

| Contract artifact | Realized as | Owner |
|---|---|---|
| {role, e.g. Product specification} | {project-specific artifact kind and location} | {owner} |

## Infrastructure Impact

**Status:** pending | complete | not applicable

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| {workflow, CI, packaging, or configuration} | {what the change requires} | {action and evidence} |

## User-Facing Documentation

**Status:** pending | in progress | complete | not applicable

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| {path or surface} | {Need ID and `realized_by` path} | {requirement IDs linked through `includes`} | pending / complete |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| {path or surface} | {owner} | Is this accurate and understandable for the intended user? | {result or link} |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| {path or `doc` Need} | {what changed} | {review and clean-build result} |

## Example Sync

**Status:** pending | in progress | complete | not applicable

| Artifact | Change | Verification evidence |
|---|---|---|
| {example path or `doc` Need} | {what changed, or why the change does not hold for a general project} | {review and clean-build result} |

## Implementation And Unit Verification

**Status:** pending | in progress | complete | not applicable

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| {implementation question} | {selected algorithm, structure, or technique} | {alternatives considered} | {why this choice fits and what supports it} |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| {path} | {what changed} | {test or check and result} |

## Acceptance Testing

**Status:** pending | in progress | passed | failed | not applicable

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| {black-box scenario} | {outcome, story, or acceptance criterion} | pending / pass / fail | {result or link} |

## Quality Review

**Status:** pending | in progress | proceed | blocked

**Current judgment:** {holistic assessment of the currently valid artifacts and evidence}

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| {review method} | {objects, peer scope, traversal depth, or other selected boundary} | {inputs and reproducible result} | {observed issues or no finding} | {data, semantic, or analysis limits} |

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| {artifact} | {observable issue} | {positive condition needed for proceed} |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** pending | accepted | changes requested | not applicable

**Decision and evidence:** {user decision and reference | explicit User delegation from the artifact row and statement that User validation did not occur}

## Closure

**Status:** pending | accepted | closed

- [ ] Every included artifact or gate has terminal status and completion evidence.
- [ ] Intent and outcome are `approved`.
- [ ] Quality has recorded a `proceed` judgment.
- [ ] Open Quality Issues contains `None`.
- [ ] User validation is `accepted`, or its `not applicable` status and explicit User delegation are recorded in the artifact row.
- [ ] The feature branch is squash-integrated into `development`, or the `Version control` row is `not applicable` with its recorded reason.
- [ ] After the closure commit, `development` is pushed to its configured remote; a local-only repository records that no remote is configured, and a failed push leaves this item open.
- [ ] Current blocker is `none`.
- [ ] The observable outcome is demonstrated.
- [ ] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.

**Final outcome:** {accepted result, integration reference, or reason for closure without integration}
