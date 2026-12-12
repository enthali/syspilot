# The Change Contract

A Syspilot Change starts with a useful sentence: what should become true? It does
not start by assigning a cast of actors and hoping they agree on the destination
later.

Every modification to versioned source code or documentation uses a Change
Contract. The canonical rules live in the
[Change process](Syspilot%20Contracts/change.md); this guide is the human-sized
walkthrough.

The sections below follow the order a Change usually takes. Usually is the
operative word. Nothing here is a fixed relay: the open artifacts decide who can
move next, and a Change that needs less simply visits fewer of these sections.

```{mermaid}
flowchart LR
    PM["Project Manager<br/>intent and outcome"] --> ARCH["Architect<br/>specification"]
    ARCH --> DEV["Developer<br/>implementation"]
    DEV --> TW["Technical Writer<br/>user documentation"]
    TW --> TEST["Tester<br/>acceptance"]
    TEST --> QA["Quality<br/>judgment"]
    QA --> USER["User<br/>validation"]
    USER --> CLOSE["Project Manager<br/>closure"]
    TW -.->|"consultation"| ARCH
```

That is one real Change, and the order its open artifacts happened to require.
A Change that touches no user-facing surface never reaches the Technical Writer;
one that needs no new specification can start at the Developer. The dashed arrow
is a consultation — it returns findings and moves no responsibility at all.

## Agree on the Outcome

Start the instance by copying only Part 2 of the
[Change process](Syspilot%20Contracts/change.md). The instance tracks the
work and evidence; its `Process` header points to Part 1, where the rules
live. Read that process as part of taking over a handoff.

The Project Manager reserves an idle crew through the Jarvis Resource Mutex,
then creates the Change's feature branch from `development` in that crew's
worktree. The main checkout stays on `development`. The tailored Contract
at `docs/changes/<change>.md` records `Assigned crew` and `Resources`. The
Project Manager keeps the crew lock through closure and hands off first to
`Architect@<crew>`. The opening section records:

- the goal;
- who benefits and why;
- the scope;
- the observable outcome; and
- how and when the user wants to collaborate.

The Contract also selects one Operation Mode — user-guided, autonomous, or
unattended — agreed with the User beforehand, and keeps that mode's rule in its
own text rather than pointing elsewhere. It records the User's release exactly
once, in a `Contract release` gate that only the User may set. Artifact work
starts when that gate reads `approved`, and nothing else starts it: a settled
intent is not an authorization to begin. The Project Manager opens the Contract
document in the User's editor in the same step that asks for the gate, because
the User reviews it before deciding and an unopened Contract is not reviewed.

## Draw the Boundary

The first handoff goes to the Architect. The Architect decides which product
model, specifications, authority boundaries, and realized artifacts are
affected.

The Architect builds the `Affected Artifacts` table with the project's impact
skill and records an `Impact query` line: start IDs, direction, and depth.
Every reported ID gets its own row with one disposition: `no change`, `modified`,
`added`, or `removed`, and a rationale. The Architect adds by hand the artifacts
the query cannot report, such as new ones. This is how the existing table is
filled, not a separate artifact or gate, and it forms part of the Architect's
completion evidence. The Contract names the skill by purpose, so a project can
replace its implementation without rewriting the Contract.

This is the point where a request becomes a checkable change rather than a
plausible collection of edits.

## Include Only What the Change Needs

Each artifact row says whether it is included, who owns it, what completion
looks like, and its current status. Common artifacts include architecture,
implementation, acceptance tests, user documentation, quality review, user
validation, and version control.

Version control is an artifact like any other, which is what keeps the branch
out of the prose. The Project Manager owns it, its evidence is the branch name
and integration state, and a Change that needs no branch marks the row as not
included instead of inventing a placeholder.

The same table carries process gates alongside artifacts — the User's release of
the Contract is one. Each gate has exactly one owner, and only that owner may
set it. An authorization stated in a row with a visible owner cannot later be
asserted in prose by whoever happened to be holding the pen.

An optional artifact that does not apply is marked `not applicable` with a
reason, and its now-empty section is deleted in the same step. The row
itself says so, next to the choice, rather than in a rule somewhere else —
because the moment you are deciding is the moment you need to be told what the
decision obliges you to do. Required artifacts offer no such option. An empty
section under a heading tells a reader nothing
except that somebody may have forgotten it.

The owner of each artifact decides whether that artifact is complete. Current
responsibility may move between actors, but it never lets one actor approve
somebody else's work. Otherwise a review would measure nothing more than how
convincing the last writer was.

The artifact table is also the only place a Contract names an artifact's owner. Section
headings carry none, because an owner restated in a heading can drift from the
table, and then nobody can tell which copy to believe.

Intent can grow after work has started. When the approved intent widens after an
artifact reached a terminal status, `Intent and outcome` returns to `draft` until
it is approved again. Each owner whose finished row the wider intent may affect
then reassesses it: the owner sets the row back to `pending`, or records in the
row why its evidence still holds. Nobody sets another owner's row, so a row
never keeps a `complete` status over evidence that no longer fits.

User documentation is included when users need a new or changed explanation.
Incoming `included_in` links on changed requirements tell the Technical Writer
which documentation surfaces deserve an impact review.

The project's impact skill answers the same question for the rest of the graph. It queries a
built Need by ID and follows standard links plus every link option the active
ontology declares, incoming or outgoing, to a chosen depth — so project-defined
relationships work without hard-coded names. What comes back is a list of
candidates and the evidence behind them. The Contract still decides what is in
scope, and a query that failed or returned nothing proves nothing until its
ontology, built data, and other prerequisites are valid.

A Needs graph holds no workflow, CI, or packaging files, so no query over it
can see a change to them. When a Change may affect those, the Contract includes
an optional `Infrastructure impact` artifact owned by Admin. Admin confirms each
claim against the infrastructure itself rather than inferring it from a Needs
result. Admin owns the workflow wiring and executes publication under a
separate Release Contract. For every change to a release workflow definition
or gate, the Project Manager is the mandatory consultee and decides whether
the change is acceptable. Quality reviews it independently.

## Hand Off a Consistent State

Before handing off responsibility, an actor updates the owned artifact and the
Contract, commits them as one consistent state, and then messages the next
owner. The handoff message names the Contract path and the commit, nothing
more. The completed outcome is the last Handover log line, and the remaining
work is in the open rows. The brief gap between commit and notification is
intentional:
the committed Contract stays authoritative and has one writer throughout.

The handing-over actor also appends one line to the Contract's `Handover log`,
owned by the Project Manager, in the same commit that changes `Current
responsibility`. The line names date, time, sender, receiver, and a note, and
the actor takes date and time from the system clock. The note says what the
owner did and the facts that change the next owner's situation. Evidence stays
in the owner's section, and remaining work in the open rows. The log explains
transitions; the header stays the only authority. The receiving actor re-reads
its own `context.md`, its role card, and the Contract, and checks that the
committed header names it before sending its acknowledgment. If the header says
something else, it escalates that discrepancy instead of acknowledging.

None of this is special to Change Contracts. The Handover log, the scope-change
rule, the single ownership statement, and the refresh before an acknowledgment
are shared by every Contract kind; the [methodology](methodology.md) lists them
all.

There is no universal middle sequence. Open artifacts and dependencies decide
which owner receives responsibility next. Independent artifacts may be
completed in either dependency-permitted order, and bounded consultations can
happen without a handoff, but the Contract always names exactly one currently
responsible actor.

A consultant stays read-only for the Contract and versioned work artifacts and
returns advice or findings. Asking a question or escalating a concern does not
transfer Current responsibility. When no included artifact owner can make
progress, the responsible actor records an actionable blocker and escalates
instead of inventing an undeclared owner or route.

## Quality Checks the Whole Outcome

Quality records one current judgment:

- `proceed` when the evidence supports validation; or
- `blocked` with a concrete required outcome for each open issue.

That judgment is not a general impression. Quality starts from the objects the
Contract records as impacted and applies two named methods to them.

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
nothing, and a reviewer has to be able to tell those two apart.

Quality does not re-run everything. Automated checks follow Rule 3 of the
[Coding Guidelines](coding-guidelines.md). While iterating, the Developer runs
targeted checks for changed executable or structural behavior (or records
reasoned non-applicability when only explanatory or process prose changed). The
Tester maintains durable domain-organized requirement checks, records
adversarial scenario walkthroughs for unautomated process or document behavior,
runs the Change's single full-suite gate, and provides the means for User
validation. Quality reviews those recorded commands, results, and walkthroughs
first, and runs another check itself only when the record cannot support its
judgment, recording why. A missing applicable executable or structural check is
an open quality issue whose row names the task that closes it, the owner of
that task, and the completion evidence; unautomated Markdown behavior uses the
Tester's applicable walkthrough and Quality's recorded review rather than
fabricated prose-wording tests.

When Quality can proceed, it sends that judgment and its supporting evidence
directly to the Project Manager. A forwarded summary from another actor does
not establish Quality's decision. The Project Manager can then present the
verified outcome while responsibility moves directly from Quality to the User.

Resolved issues leave the open-issues table. The Contract is a dashboard, not
an attic.

## The User Validates Value

Quality can show that the work is coherent and verified. Only the user can say
whether the observable outcome delivers the intended value in a user-guided
Change. After Quality can proceed, the User owns validation responsibility. The
Project Manager supports validation by presenting the observable outcome and
recording the user's decision and evidence, without becoming the validation
owner or responsibility relay.

The User communicates that decision directly to the Project Manager. A
forwarded claim does not establish the User's decision. Responsibility remains
with the User until the direct decision is recorded, then returns to the
Project Manager only for Closure.

If the user requests changes, responsibility returns to an artifact owner who
can produce the missing outcome. Validation can be marked `not applicable` only
when the User explicitly delegates it and that delegation is recorded in the
validation row itself. No Operation Mode does this on its own: autonomous
governs how actors decide within authority they already hold, and it cannot hand
over authority that belongs to the User. Unattended does not waive anything
either — the decision stays pending until the user returns.

## The Project Manager Closes

After validation has an explicit disposition, responsibility returns to the
Project Manager for Closure. The Contract closes only when included artifacts
have terminal evidence, Quality can proceed, blockers are gone, and the feature
branch is squash-integrated into the integration branch, unless the Version
control row is `not applicable` with its reason recorded.

After squash integration and the closure commit, the Project Manager pushes
only the integration branch to its configured remote, not the feature branch.
The Project Manager holds the integration-branch lock through this operation
and releases the branch and crew locks at closure.
A local-only repository satisfies this step by recording that no remote is
configured. If the push fails, the checklist item stays open and blocks closure.

At checkout, after validation, the Project Manager runs the
`syspilot.contract-statistics` skill. It writes the usage record to
`.syspilot/stats/<contract-name>-stat.md`, outside the Contract and ignored by
Git. This is a closure-checklist step, not a separate artifact or gate.
[Contract Statistics](contract-statistics.md) explains the window, commands,
figures and attribution limits.

A closed Contract is worth more than a finished one. It is the record a future
reader consults when they need to know why the system looks the way it does.

The Contracts in `docs/changes/` (with shipped Changes archived under
`docs/changes/v<version>/`) are real instances rather than tidy examples,
which is why they stay in the repository instead of the rendered documentation.
Open one there to see the shape of actual work, then start the next change from
the canonical template in the Change process.