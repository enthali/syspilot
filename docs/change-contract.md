# The Change Contract

A Syspilot Change starts with a shared `Intent`: what needs to change, why, and
what observable outcome proves it. It does not start by assigning a cast of
actors and hoping they agree on the destination later.

Every modification to versioned source code or documentation uses a Change
Contract. The canonical definitions live in the
[Change Contract](Syspilot%20Contracts/change.md); this guide is the human-sized
walkthrough.

The sections below follow the order a Change usually takes. Usually is the
operative word. Nothing here is a fixed relay: the open `Goals` decide who can
move next, and a Change that needs less simply marks unneeded Goals `n/a`.

![Example Change Contract Responsibility Flow](change-contract.svg)

That is one real Change, and the order its active Goals happened to require.
A Change that touches no user-facing surface marks `User Documentation` `n/a`;
one that needs no new specification can start at the Developer. The dashed arrow
is a consultation — it returns findings and moves no responsibility at all.

## Agree on the Outcome

Start the instance by copying only Part 2 (`## Template (Part 2)`) of the
[Change Contract](Syspilot%20Contracts/change.md). The instance tracks the
shared Intent, accountable Goals, and hash-anchored Records; its `Definitions`
header points to Part 1 (`## Definitions`), where the domain terms, start gate,
and execution topology live. Read Part 1 as part of taking over a handoff.

The Project Manager reserves an idle crew through the Jarvis Resource Mutex,
then creates the Change's feature branch from `development` in that crew's
worktree. The main checkout stays on `development`. The Contract at
`docs/changes/<change>.md` records `Assigned crew`, `Branch`, `Operation Mode`,
and `Resources`. The Project Manager keeps the crew lock through closure and
hands off to the first active Goal's owner (typically `Architect@<crew>` when
architecture or specification work is in scope). The shared `## Intent` section
directly before `## Goals` contains only two fields:

- **Intent:** what needs to change and why, without prescribing a solution; and
- **Oracle:** what observable result proves the shared Intent.

The Contract selects one `Operation Mode` — `user-guided`, `autonomous`, or
`unattended` — agreed with the User beforehand, and retains only that mode's
rule. The Project Manager owns the `Intent & Release` Goal (`Checked by: User`)
and opens the Contract in the User's editor in the same step that requests
release, because the User reviews it before deciding. Work on other Goals starts
only after `Intent & Release` is `checked @ <sha>` by the User.

## Draw the Boundary

When architecture or specification work is in scope, the first handoff
typically goes to the Architect (`Architecture & Specification`, `Checked by:
Quality`) when that unblocks other Goals; after release, any ready Goal's owner
may start. The Architect decides which product model, specifications, authority
boundaries, and realized artifacts are affected.

In specification-backed profiles, the project's impact skill script is
authoritative for discovered Need IDs. The Architect records the `Impact query`
line (start IDs, direction, and depth) and one row per reported ID with
disposition `no change`, `modified`, `added`, or `removed` and a Git commit hash.
Directly identified artifacts outside the script's reach are recorded as
separate entries. Architecture decisions go into
`### Architecture Decision Records (ADR)` (with an optional `Ontology Binding`
note only when an SDD ontology lacks `doc` Needs or typed links). Naming the
skill by purpose lets a project replace its implementation without rewriting
the Contract.

## Accountable Goals and Records

Every Contract expresses its deliverables and gates in one `## Goals` table:
`Goal | Owner | Oracle | Checked by | Status`. That table is the sole statement
of Goal ownership — section headings name no owner.

Status uses five states with asymmetric write authority:

- `open` — initial state, not yet delivered;
- `done @ <sha>` — set only by `Owner` once the Goal's deliverable is committed
  at `<sha>`;
- `checked @ <sha>` — set only by `Checked by` once the `Oracle` passes against
  `<sha>`;
- `reopened` — set by `Checked by` or a blocked downstream actor with the reason
  recorded in `## Records`, identifying the `Owner` who must act again;
- `n/a (<reason>)` — reasoned tailoring exclusion recorded directly in the Goal
  row, with no central tailoring list.

Syspilot's canonical Change Contract has ten Goals (`Intent & Release`,
`Architecture & Specification`, `Design Review`, `Infrastructure Impact`,
`Implementation`, `User Documentation`, `Example Sync`, `Acceptance Testing`,
`User Validation`, and `Integration & Closure`); installed Flight Profile
templates carry nine (omitting `Example Sync`, and `generic` also omits
`### Impact`).

`Design Review` runs one round before `Implementation`, independent of
`Infrastructure Impact` (either may run first, sequentially under single-writer
`Current responsibility`). The Developer records up to three simpler
alternatives in `### Design Review` — or one row reading `"none"` when none are
proposed — and the Architect accepts or rejects each with reasons.
`n/a (<reason>)` is reserved for skipping the Goal itself.

The owner of each Goal decides when its work is ready (`done @ <sha>`), while
an assigned `Checked by` verifies the `Oracle` (`checked @ <sha>`). Every Goal
produces its own result — an artifact, a changed state, or a decision — and
checking it belongs to its `Oracle` and `Checked by`, not to a separate row. A
terminal administrative Closure can use `Checked by: —`. Nobody marks somebody
else's Goal `done`, and nobody checks their own work where an independent
checker is assigned. When approved `Intent` widens, affected Goals become
`reopened`.

User documentation is included when users need a new or changed explanation.
Incoming `included_in` links on changed requirements tell the Technical Writer
which documentation surfaces deserve an impact review.

The project's impact skill answers the same question for the rest of the graph.
It queries a built Need by ID and follows standard links plus every link option
the active ontology declares, incoming or outgoing, to a chosen depth — so
project-defined relationships work without hard-coded names. What comes back is
a list of candidates and the evidence behind them. The Contract still decides
what is in scope, and a query that failed or returned nothing proves nothing
until its ontology, built data, and other prerequisites are valid.

A Needs graph holds no workflow, CI, or packaging files, so no query over it
can see a change to them. When a Change may affect those, `Infrastructure
Impact` (`Owner: Admin`, `Checked by: Quality`) stays active instead of `n/a`.
Admin confirms each claim against the infrastructure itself rather than
inferring it from a Needs result. Admin owns release workflow wiring and executes
publication under a separate Release Contract. For every change to a release
workflow definition or gate, the Project Manager is the mandatory consultee and
decides whether the change is acceptable; Quality reviews it independently.

## Hand Off a Consistent State

Before handing off responsibility, an actor updates the owned artifacts,
`## Goals`, and `## Records`, commits them as one consistent state, and then
messages the next owner. After `done @ <sha>`, the Owner hands off directly to
`Checked by` (even if it owns no Goal; request `User` checks in chat). The
handoff message (`HANDOFF`) names the Contract path and the commit, nothing
more. The completed outcome is the last Handover log line, and the remaining
work is in open Goals. The brief gap between commit and notification is
intentional: the committed Contract stays authoritative and has one writer
throughout.

The handing-over actor also appends one line to the Contract's `## Handover log`
(`Date-Time | From Actor | To Actor | Note`), owned by the Project Manager, in
the same commit that changes `Current responsibility`. The note states what was
done and the facts that change the next owner's situation. Evidence stays in
`## Records` and open work in `## Goals`. The log explains transitions; the
header's `Current responsibility` stays the only authority.

Before starting work, the receiving actor re-reads its own `context.md`, its
role card, the Contract instance, and the Part 1 `Definitions` document named
in the header (or `Process` in legacy records), and verifies that the
committed header names it. On success, it begins work without sending a
standalone `ACK` when it can proceed. On a mismatch, it reports the concrete
mismatch without acting on the unverified handoff or transferring
responsibility; if verified but unable to proceed, it escalates the concrete
blocker via Kernel escalation.

None of this is special to Change Contracts. The Handover log, scope-widening
reopening, single Goal ownership, and refresh before starting work come from
the shared [Contract Documents](Syspilot%20Contracts/contract-documents.md)
method and workspace handling instruction; the [methodology](methodology.md)
explains why.

There is no universal middle sequence. Open Goals and dependencies decide which
owner receives responsibility next. Independent Goals may progress in either
dependency-permitted order, and bounded consultations (`CONSULT` /
`CONSULTRESPOND`) happen without transferring `Current responsibility` or
editing versioned artifacts. Asking a question or escalating a concern likewise
transfers no responsibility. When no included owner can progress, the
responsible actor records an actionable blocker and escalates it.

## Quality Checks the Whole Outcome

Quality is `Checked by` on every technical Goal except `Design Review`
(checked by `Architect` as an explicit exception): `Architecture &
Specification`, `Infrastructure Impact`, `Implementation`, `User Documentation`,
`Example Sync`, and `Acceptance Testing`. Quality records findings and final
approval under `### Findings & Final Approval`, using `Round | Severity | Goal |
Owner | Finding or approval | Commit`. Severity is `blocker`, `major`, or
`minor`; the `Severity` for `No findings` and final approval is `—`. When clean,
both the explicit `No findings` row and final approval are anchored with a Git
commit hash.

In specification-backed Changes, Quality starts from the objects recorded
under `### Impact` and applies two named methods to them.

**Horizontal coverage** compares each impacted object with its peers of the same
type — Requirement against Requirement, Story against Story — looking for
overlap, duplicated obligation, contradiction, missing coverage, and
responsibility boundaries that collide. The peer set is a deliberate choice and
is reported: either the peers in the same document, or every peer of that type.

**Relationship analysis** walks the object's declared relationships to a chosen
depth and reports observed named links in their direction, targets that do not
resolve, and objects with no observed links in the selected neighborhood. It
cannot infer which links ought to exist, whether the graph is complete, or
whether a same-type link points to the semantically right neighbor. Reviewing
the meaning and coverage of those relationships remains a human judgment.

Both methods are read-only, and both record their scope, evidence, findings, and
limits — including what they could not check. A method that reports nothing
because its data was missing is not the same as a method that looked and found
nothing, and a reviewer has to be able to tell those two apart. Quality also
guards Contracts against procedural workflow-prose creep.

Quality does not re-run everything. Automated checks follow Rule 3 of the
[Coding Guidelines](coding-guidelines.md). While iterating, the Developer runs
targeted checks for changed executable or structural behavior (or records
reasoned non-applicability when only explanatory or process prose changed) in
`### Design Decision Records (DDR)` and `### Verification`. The Tester maintains
durable domain-organized requirement checks, records adversarial scenario
walkthroughs for unautomated process or document behavior, runs the Change's
single full-suite gate, and provides the means for User validation in
`### Verification`. Standard templates need no separate executed-test-case
register; projects with formal evidence requirements can add one. Admin
records tooling and infrastructure changes or no-change assessments in
`### Infrastructure & Tooling` and any verification commands and results in
`### Verification`. Quality reviews those recorded commands, results, and
walkthroughs first, and runs another check itself only when the record cannot
support its judgment, recording why. A missing applicable executable or
structural check reopens the target Goal directly to its `Owner` in
`### Findings & Final Approval`; unautomated Markdown behavior uses the Tester's
applicable walkthrough and Quality's recorded review rather than fabricated
prose-wording tests.

Resolved findings stay in `### Findings & Final Approval` marked
`resolved @ <sha>` in their existing row (no new column), where `<sha>` is the
commit on the working branch that resolves the finding (not the re-check
commit), because squash integration does not reliably preserve cited commits.
Open findings retain their discovery round. If findings remain open in review
round 3, Quality runs a **Look-back** before handing back: commissioning a
fresh subagent with the Intent, handover log, findings history, and current
diff to ask whether the real problem and root cause are known and whether a
simpler way exists, revising findings accordingly, and recording a `Look-back:`
row in `### Findings & Final Approval`. Intent stays fixed unless changed by the
User. If findings remain open after Round 5, Quality stops the review loop,
sets `Current blocker`, and escalates a status report of open and identified
issues to Project Manager and User. The User may authorize further rounds,
adjust scope, or abort.

## The User Validates Value

Quality can show that the work is coherent and verified; only the User can say
whether the observable outcome delivers the intended value. In the consolidated
Change Contract, `Quality` owns `User Validation` inside the assigned crew
worktree (where the feature branch and built environment are active) and
presents the observable outcome directly to the User once all active technical
Goals are `checked @ <sha>` and `### Findings & Final Approval` records
`No findings` and final approval.

The User checks `User Validation` directly (`checked @ <sha>`). A forwarded
claim from another actor does not establish the User's decision. If the User
requests changes, the affected Goal's `Checked by` actor (or a blocked
downstream actor) sets it to `reopened` with the reason recorded in `## Records`
so its `Owner` can produce the missing outcome (while `User` or `Quality`
handles reopened `User Validation` / technical Goals under `REQ_CONTRACT_GOALS`).
`User Validation` may be marked `n/a` only when the User explicitly delegates it
and that delegation is recorded directly in the row — `Operation Mode` never
delegates it (`unattended` leaves User-checked Goals open until the User
returns).

## The Project Manager Closes

Once every other active Goal is `checked @ <sha>`, `Current responsibility`
moves to the Project Manager for `Integration & Closure` (`Owner: Project
Manager`, `Checked by: —`). This administrative Goal completes as
`done @ <sha>` with recorded evidence rather than a self-check. Closure:

- squash-integrates the feature branch into `development` (unless `Branch` is
  recorded `n/a (<reason>)`) under the `development` lock;
- commits the closure record and pushes only `development` to its configured
  remote (recording local-only when no remote is configured; a failed push
  blocks closure; feature branches stay local);
- runs `syspilot.contract-statistics` after validation to write the local usage
  record to `.syspilot/stats/<contract-name>-stat.md` (see
  [Contract Statistics](contract-statistics.md) for the window, commands, figures,
  and attribution limits); and
- releases the `development` and crew Resource Mutex locks.

A closed Contract is worth more than a finished one. It is the record a future
reader consults when they need to know why the system looks the way it does.

The Contracts in `docs/changes/` (with shipped Changes archived under
`docs/changes/v<version>/`) are real instances rather than tidy examples,
which is why they stay in the repository instead of the rendered documentation.
Open one there to see the shape of actual work, then start the next change from
`## Template (Part 2)` in the Change Contract.