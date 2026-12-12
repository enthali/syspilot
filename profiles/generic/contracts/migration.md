# Migration Process

Use this optional process when porting an existing program, library, or service to a target stack while using the original system as the behavioral oracle. Each migration needs a durable, checkable agreement about baseline scope, feasibility, oracle parity, wave order, evidence, and closure. The Project Manager owns this process and its canonical template.

This process applies the [Contract Documents](contract-documents.md) method. Part 1 defines the rules once; Part 2 is the runtime template copied to `docs/changes/migration-<name>.md`.

## Process Definition

- **Applicability:** Optional Contract for porting an existing program, library, or service to a target stack against the original system's external behavior.
- **Canonical template:** The `Canonical Migration Contract Template` section in this document.
- **Concrete instances:** `docs/changes/migration-<name>.md`.
- **Initial responsibility:** Project Manager, who creates the Migration Contract, completes its intent and required fields, and prepares it for the User-owned `Contract release` gate.
- **First handoff:** Research, who performs feasibility assessment before oracle construction, architecture planning, and porting proceed.
- **Closure responsibility:** Project Manager.
- **Closure conditions:** The checklist in the template's `Closure` section.

Only the User's approval of `Contract release` starts artifact work; settled intent and operation mode are not substitutes.

## Contract Rules

These rules apply to each instance and stay in Part 1.

- **Worktree execution.** Root `Project Manager` and root `Research` read and commit `docs/changes/migration-<name>.md` in the assigned crew worktree `<repo>.worktrees/<crew>` while leaving the main checkout on `{integration branch}`. Crew Actors execute and commit in `<repo>.worktrees/<crew>`.
- **Handover log.** The Project Manager owns the log. Append one line last in the commit changing `Current responsibility`, taking `YYYY-MM-DD` and `HH:MM` in 24-hour local time from the system clock. State the outcome and facts that change the next owner's situation; evidence stays in the owner's section and remaining work in open rows. The header is authoritative.
- **Acknowledgement.** Before starting work from a handoff, the receiving actor re-reads its own `context.md`, role card, Contract instance, and named Part 1 `Process`, and verifies that committed `Current responsibility` names itself before sending `ACK`.
- **Ownership.** The artifact table alone names owners; each decides its row's applicability (where tailorable) and updates it. Section headings in Part 2 name no owner or role.
- **Escalations.** Immediately set `Current blocker` and escalate to the Project Manager for a User decision whenever:
  1. `Research`'s feasibility verdict is `build oracle first` or `do not migrate`;
  2. source capabilities would be dropped outside approved `Intent And Outcome`; or
  3. unapproved behavioral divergences from the original system arise.
- **Scope change.** If approved intent widens after a row is terminal, return `Intent and outcome` to `draft` for renewed approval. Each affected owner reopens its terminal row or records why its evidence still holds.
- **Behavioral oracle.** Establish a mechanical, byte-capable differential harness over the external interface before porting units, prove it passes on the original system and fails on at least one intentional defect, and record any User-approved divergences explicitly.
- **Dependency waves.** `Architect`, `Developer`, and `Quality` use `syspilot.migration-map` to compute deterministic topological waves and verify target completion status (`done`).
- **Quality review.** Quality reviews the recorded feasibility, oracle, wave-order, parity, and full-suite evidence holistically, runs a check only when recorded evidence cannot support the judgment (recording why), and communicates `proceed` and supporting evidence directly to the Project Manager before handing responsibility directly to the User for validation.
- **Open Quality Issues.** Keep this table synchronized with currently open issues. For each issue, Quality transfers current responsibility to the owner of the affected artifact. When confirmed resolved, update the affected artifact or evidence and remove the row. At closure this table contains `None`.
- **User validation.** Quality's `proceed` judgment verifies readiness for validation; it does not validate user value. The Project Manager opens the Contract document in the User's editor when presenting the observable outcome after receiving Quality's direct judgment and evidence, and records the User's direct decision and evidence. Current responsibility remains with the User until the validation decision is recorded.

## Migration Contract Initialization

The Project Manager initializes a migration as one consistent version-controlled state:

1. Choose a lowercase, hyphenated migration name `<name>`.
2. Acquire an idle crew lock (such as `Crew1`) through the Jarvis Resource Mutex and hold it for the full Contract. If queued, end the turn and wait for the wake-up. Crew Actors never acquire their own crew lock.
3. Create the feature branch `feature/migration-<name>` from `{integration branch}` inside `<repo>.worktrees/<crew>`. Leave the main checkout on `{integration branch}`.
4. Copy the canonical template from `# Migration Contract: {NAME}` through the end of this file to `docs/changes/migration-<name>.md`.
5. Fill `Process` with the project-root-relative path to this adopted document. Select the agreed Operation Mode, remove the template note and the two non-applicable mode bullets, replace the remaining placeholders, tailor optional rows, and complete the header and `Intent And Outcome` section.
6. Record evidence that the intent and outcome text is settled, and set its status to `approved`.
7. Ask the User to set the User-owned `Contract release` gate to `approved`, and in that same step open the Contract document in the User's editor; artifact work remains blocked until it reads `approved`.
8. Record `Assigned crew` and `Resources`, then commit the branch and initialized Migration Contract from `<repo>.worktrees/<crew>`.
9. Transfer current responsibility to `Research` as the first artifact owner (on a clean `migrate` verdict, `Research` hands off to `Tester@<crew>` / `Architect@<crew>`, both completing before `Developer@<crew>` ports waves).

At closure the Project Manager takes the `{integration branch}` lock for squash integration and push, releases it and then the crew lock, and records the resource states.

## Canonical Migration Contract Template

# Migration Contract: {NAME}

**Status:** proposed | approved | active | blocked | review | accepted | closed<br>
**Process:** {project-root-relative path to the adopted Migration process document}. Read it first; its rules apply to this Contract.<br>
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

### Source Baseline And Target Stack

{Original system, commit/version, target language/runtime, and external interface boundary.}

### Approved Intentional Drops

{Explicit capabilities or behaviors intentionally excluded from the port, or `None`.}

### Observable Parity Outcome

{What differential oracle, build, and verification evidence will demonstrate parity?}

## Artifacts, Ownership And Process Gates

**Status:** pending | complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Source baseline, target stack, external interface, drops, and observable parity outcome are explicit and approved | draft / approved |
| Contract release | yes | User | User authorization to start the Migration; no other actor may set this gate | pending / approved |
| Version control | yes | Project Manager | Feature branch name and integration state; squash-integrated into `{integration branch}` at closure and `{integration branch}` pushed to its configured remote after the closure commit | active / merged |
| Infrastructure impact | yes / not applicable: {reason; delete the corresponding empty section} | Admin | Affected workflow, CI, and packaging artifacts are updated and confirmed against the infrastructure itself | pending / complete / not applicable |
| Feasibility assessment | yes | Research | Source census, portable-test inventory, rough effort band, drop check, and verdict (`migrate` / `build oracle first` / `do not migrate`) recorded | pending / complete |
| Behavioral oracle | yes | Tester | Byte-capable differential harness proven to pass on the original and fail on at least one intentional defect, plus approved divergences | pending / complete |
| Target architecture and migration map | yes | Architect | Target layout, library/construct translation policy, and `syspilot.migration-map` batch waves recorded | pending / complete |
| Incremental port and parity verification | yes | Developer | Wave-ordered port completed with clean build, oracle runs, zero unresolved stub/deferred markers, and all units `done` in `syspilot.migration-map` | pending / complete |
| User-facing documentation | yes / not applicable: {reason; delete the corresponding empty section} | Technical Writer | Ported target documentation updated and reviewed by factual owner | pending / complete / not applicable |
| Acceptance verification | yes | Tester | Black-box differential, edge-case, and full-suite checks passed and recorded | pending / passed / failed |
| Quality review | yes | Quality | Quality reviewed recorded commands, parity evidence, and `syspilot.migration-map` status; judgment is `proceed` and no open issue remains | pending |
| User validation and approval | yes | User | Observable parity outcome is accepted or changes are requested | pending / accepted / changes requested |
| Closure decision | yes | Project Manager | Final outcome, validation disposition, and integration state are recorded | pending |

## Infrastructure Impact

**Status:** pending | complete | not applicable

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| {workflow, CI, packaging, or configuration} | {what the migration requires} | {action and evidence} |

## Feasibility Assessment

**Status:** pending | complete

- **Source census:** {modules/files, lines/units, external dependencies}
- **Portable-test inventory:** {existing tests reusable or adaptable as behavioral checks}
- **Rough effort band:** {estimate and key risk drivers}
- **Drop check:** {any source capabilities at risk of omission vs. Approved Intentional Drops}
- **Verdict:** `migrate` | `build oracle first` | `do not migrate`

## Behavioral Oracle

**Status:** pending | complete

- **Differential harness:** {command and byte-capable interface comparison details}
- **Baseline pass on original:** {command and result}
- **Intentional-defect rejection proof:** {injected defect and observed failure}
- **Approved divergences:** {none | list with User approval reference}

## Target Architecture And Migration Map

**Status:** pending | complete

- **Target layout:** {modules, build/test tooling, runtime boundaries}
- **Translation policy:** {library replacements and handling of constructs without direct equivalents}
- **Migration map:** {path to manifest JSON and `syspilot.migration-map` wave output}

## Incremental Port And Parity Verification

**Status:** pending | in progress | complete

| Wave / Unit | Target | Oracle / Build Check | `syspilot.migration-map` Status |
|---|---|---|---|
| {wave and unit ID} | {target path} | {command and result} | `missing` / `empty` / `done` |

- **Stub / deferred marker check:** {command and zero-unresolved-marker result}

## User-Facing Documentation

**Status:** pending | complete | not applicable

| Artifact | Change | Factual Review And Verification |
|---|---|---|
| {path} | {what changed} | {reviewer and check result} |

## Acceptance Verification

**Status:** pending | passed | failed

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| {black-box differential or edge-case scenario} | {baseline capability or parity outcome} | pending / pass / fail | {command and result} |

## Quality Review

**Status:** pending | in progress | proceed | blocked

**Current judgment:** {holistic assessment of parity, evidence, and completion}

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| {review method} | {scope} | {inputs and reproducible result} | {observed issues or no finding} | {analysis limits} |

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | — | — |

## Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** pending | accepted | changes requested

**Decision and evidence:** {user decision and reference}

## Closure

**Status:** pending | accepted | closed

- [ ] Every included artifact or gate has terminal status and completion evidence.
- [ ] Intent and outcome are `approved`.
- [ ] Quality has recorded a `proceed` judgment.
- [ ] Open Quality Issues contains `None`.
- [ ] User validation is `accepted`.
- [ ] The feature branch is squash-integrated into `{integration branch}`.
- [ ] After the closure commit, `{integration branch}` is pushed to its configured remote; a local-only repository records that no remote is configured, and a failed push leaves this item open.
- [ ] Current blocker is `none`.
- [ ] The observable parity outcome is demonstrated.
- [ ] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.

**Final outcome:** {accepted result, integration reference, or reason for closure without integration}
