# Change Process

Use this process for every modification to versioned source code or documentation. Each such modification needs a durable, checkable agreement about intent, owned artifacts, evidence, and closure. The Project Manager owns this process and its canonical template.

This process applies the [Contract Documents](contract-documents.md) method. Part 1 defines the rules once; Part 2 is the runtime template copied to `docs/changes/<change>.md`.

## Process Definition

- **Applicability:** Every modification to versioned source code or documentation.
- **Canonical template:** The `Canonical Change Contract Template` section in this document.
- **Concrete instances:** `docs/changes/<change>.md`.
- **Initial responsibility:** Project Manager, who creates the Change Contract, completes its intent and required fields, and prepares it for the User-owned `Contract release` gate.
- **First handoff:** Architect, who determines the required architecture and specification work before further artifact owners proceed.
- **Closure responsibility:** Project Manager.
- **Closure conditions:** The checklist in the template's `Closure` section.

Only the User's approval of `Contract release` starts artifact work; settled intent and operation mode are not substitutes.

## Contract Rules

These rules apply to each instance and stay in Part 1.

- **Handover log.** The Project Manager owns the log. Append one line last in the commit changing `Current responsibility`, taking `YYYY-MM-DD` and `HH:MM` in 24-hour local time from the system clock. State the outcome and facts that change the next owner's situation; evidence stays in the owner's section and remaining work in open rows. The header is authoritative.

- **Ownership.** The artifact table alone names owners; each decides its row's applicability and updates it.
- **Scope change.** If approved intent widens after a row is terminal, return `Intent and outcome` to `draft` for renewed approval. Each affected owner reopens its terminal row or records why its evidence still holds.

- **Impact and tailoring.** Use the project's impact skill to build Affected Artifacts. Record the query and give every reported ID one row with its disposition; add unreported artifacts such as new ones. The query supplies candidates, not complete scope. Keep `Ontology Binding` only if the active ontology lacks `doc` Needs or typed links.

- **Implementation evidence.** Record implementation decisions that remain relevant to understanding or maintaining the outcome. The evidence explains why the chosen approach fits better than the relevant alternatives.

- **Quality review.** Automated verification covers executable behavior and machine-checkable structural invariants. The Developer runs targeted checks while iterating and records reasoned non-applicability for prose-only implementation. The Tester maintains domain-organized acceptance checks, records adversarial scenario walkthroughs for unautomated process or document behavior, and runs the Change's single full-suite gate. Quality reviews those recorded commands, results, and walkthroughs first, and executes another check only when the record cannot support its judgment, recording why. A Markdown process artifact whose content has no automated check is verified by the Tester's applicable walkthrough and Quality's recorded review and its limits. Quality communicates `proceed` and supporting evidence directly to the Project Manager before handing responsibility directly to the User for validation. A forwarded claim does not establish either decision.

- **Open Quality Issues.** Keep this table synchronized with currently open issues. A missing applicable executable or structural automation is an open issue whose row names the task that closes it, the owner of that task, and the completion evidence. Unautomated Markdown behavior uses the Tester's applicable walkthrough and Quality review rather than fabricated prose-wording tests. For each issue, Quality transfers current responsibility to the owner of the affected artifact. When Quality confirms the required outcome, update the affected artifact or evidence and remove the resolved row. At closure this table contains `None`.

- **User validation.** Quality's `proceed` judgment verifies that the change is ready for validation; it does not validate user value. For an included validation, the Project Manager presents the observable outcome after receiving Quality's direct judgment and evidence. The User communicates the validation decision directly to the Project Manager, who records the decision and evidence. Another actor's forwarded claim does not establish the User's decision. If the user requests changes, the Project Manager transfers responsibility to an included artifact owner that can produce the required outcome. Current responsibility remains with the User from Quality's handoff until the validation decision is recorded. The Project Manager's presentation and recording duties support that User-owned artifact; they do not make the Project Manager the validation owner or an intermediate responsibility relay. Set this artifact to `not applicable` only when the User explicitly delegates validation of the finished outcome and that delegation is recorded in its artifact row. Operation mode does not delegate validation. In unattended mode, keep it `pending` until the User returns.

## Change Contract Initialization

The Project Manager initializes a change as one consistent version-controlled state:

1. Choose a lowercase, hyphenated change name.
2. The Project Manager acquires the `Crew1` lock or another idle crew lock through the Jarvis Resource Mutex and holds it for the full Contract. If queued, end the turn and wait for the wake-up. Crew Actors never acquire their own crew lock.
3. Create the Change's feature branch from `{integration branch}` inside `<repo>.worktrees/<crew>`. Leave the main checkout on `{integration branch}`.
4. Copy the canonical template from `# Change Contract: {NAME}` through the end of this file to `docs/changes/<change>.md`.
5. Fill `Process` with the project-root-relative path to this adopted document. Select the agreed Operation Mode, remove the template note and the two non-applicable mode rules, replace the remaining placeholders, tailor the artifact set, and complete the header and `Intent And Outcome` section.
6. Record evidence that the intent and outcome text is settled, and set its status to `approved`.
7. Ask the User to set the User-owned `Contract release` gate to `approved`, and in that same step open the Contract document in the User's editor, because the User reviews it before deciding; no other actor may set the gate, and artifact work remains blocked until it reads `approved`.
8. Record `Assigned crew` and `Resources`, then commit the branch and initialized Change Contract from the crew worktree.
9. Transfer current responsibility to `Architect@<crew>` as the first artifact owner.

At closure the Project Manager takes the `{integration branch}` lock for squash integration and the push, releases it and then the crew lock, and records the resource states. Run all Actors from the main VS Code window, not a separate crew window: separate windows do not share messaging or locks. A buffer from the main checkout can be stale after a crew commit; verify the path and refresh before editing.

## Canonical Change Contract Template

# Change Contract: {NAME}

**Status:** proposed | approved | active | blocked | review | accepted | closed<br>
**Process:** {project-root-relative path to the adopted Change process document}. Read it first; its rules apply to this Contract.<br>
**Assigned crew:** {crew, e.g. Crew1}<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none | {decision or action currently needed}<br>
**Created:** {DATE}<br>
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
| `{integration branch}` | Project Manager | not held / held at closure / released |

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
| Version control | yes / not applicable: {reason; delete the corresponding empty section} | Project Manager | Feature branch name and integration state; the branch is squash-integrated into `{integration branch}` at closure and `{integration branch}` is pushed to its configured remote after the closure commit | active / merged / not applicable |
| Infrastructure impact | yes / not applicable: {reason; delete the corresponding empty section} | Admin | Affected workflow, CI, and packaging artifacts are updated, confirmed by their current owner rather than inferred from a Needs-only impact query | pending / complete / not applicable |
| Product specification and architecture decisions | yes / not applicable: {reason; delete the corresponding empty section} | Architect | Changed specification and architecture artifacts are linked and checked; Affected Artifacts built from the impact query, every reported ID dispositioned | pending / not applicable |
| User-facing documentation | yes / not applicable: {reason; delete the corresponding empty section} | Technical Writer | Agreed documentation surface is coherent and user-oriented; factual-owner review is recorded; `doc` Needs and `includes` links are current; documentation builds cleanly | pending / complete / not applicable |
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
- [ ] The feature branch is squash-integrated into `{integration branch}`, or the `Version control` row is `not applicable` with its recorded reason.
- [ ] After the closure commit, `{integration branch}` is pushed to its configured remote; a local-only repository records that no remote is configured, and a failed push leaves this item open.
- [ ] Current blocker is `none`.
- [ ] The observable outcome is demonstrated.
- [ ] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.

**Final outcome:** {accepted result, integration reference, or reason for closure without integration}
