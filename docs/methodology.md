# Contract Driven Development

Syspilot is built by separate actors — a project manager, an architect, a developer,
a tester, a quality reviewer, a researcher, a technical writer
and an admin for tools and repository infrastructure. Each keeps its own memory
and forms its own view of the work. That separation is
deliberate: an actor that has not already convinced itself is the one most likely to
notice the thing everyone else walked past.

Separation has a price. The moment work crosses from one actor to another, everything
that was obvious to the first becomes invisible to the second. Contract Driven
Development is how Syspilot pays that price on purpose instead of discovering it
later.

## What a Contract Is

A Contract Document is durable shared state for a goal-driven agreement. It
defines what must become true, not how Actors work, around four parts:

- **Definitions** — domain terms, sources, and standing constraints (Part 1);
- **Intent** — the shared outcome stated once before `## Goals`;
- **Goals** — accountable deliverables and gates (`Goal | Owner | Oracle |
  Checked by | Status`) using five asymmetric states (`open`, `done @ <sha>`,
  `checked @ <sha>`, `reopened`, and `n/a`); and
- **Records** — replace-in-place durable facts and evidence needed to check
  Oracles (resolved findings are an explicit exception retained in
  `### Findings & Final Approval` marked `resolved @ <sha>`), plus one
  append-only `## Handover log` (`Date-Time | From Actor | To Actor | Note`)
  where `Current responsibility` stays authoritative.

Consolidated multi-instance Contracts — including the
[Change Contract](Syspilot%20Contracts/change.md),
[Release Contract](Syspilot%20Contracts/release.md), and
[Model Considerations Contract](Syspilot%20Contracts/model-considerations.md)
(the canonical reference for Contract tone and compactness) — as well as the
shipped Process Change and Migration templates — use a two-part layout: Part 1
holds `## Definitions`, and Part 2 (`## Template (Part 2)`) is copied per
instance with its `Definitions` header pointing back to Part 1. Single-run Setup
Contracts stay whole as runbooks. Each process is listed in the
[Contract registry](Syspilot%20Contracts/index.md).

Change, Release, and Migration also record `Assigned crew` and `Resources`. The
Project Manager reserves the crew worktree for the full execution Contract
through the Jarvis Resource Mutex. The table records the holds; it does not
acquire them. Crew Actors use their qualified addresses and do not acquire
their own crew lock.

Shared rules hold across every consolidated Contract kind and are stated once
in [Contract Documents](Syspilot%20Contracts/contract-documents.md) (summarized
in `.github/instructions/syspilot.contract-handling.instructions.md`), rather
than repeated inside individual Contracts: the `## Goals` table is the sole
ownership statement; each Goal produces its own result (an artifact, a changed
state, or a decision), with checking handled by its `Oracle` and `Checked by`;
only `Owner` sets `done @ <sha>`; only `Checked by` sets `checked @ <sha>`;
`Checked by` or a blocked downstream actor sets `reopened` with a reason in
`## Records`; scope widening reopens affected Goals; after `done @ <sha>`, the
Owner hands off directly to `Checked by` (even if it owns no Goal); requesting
a `User` check presents the Contract in that step; handing-over actors commit
Contract state, records, responsibility, and owned artifacts before `HANDOFF`
and append one `## Handover log` line; and receiving actors re-read `context.md`,
role card, Contract, and named `Definitions` (or `Process` on legacy records
in flight) and verify `Current responsibility` before starting work (starting
silently on success when they can proceed, reporting a concrete mismatch on
verification failure, or escalating a concrete blocker via Kernel escalation
when verified but unable to proceed). A
Contract closes when every active Goal with an assigned checker is
`checked @ <sha>` and any terminal administrative Closure with `Checked by: —`
is `done @ <sha>` with recorded evidence.

Syspilot also ships an adopter example in its Flight Profiles
(`profiles/<selected-id>/contracts/`), the Process Change Contract
(`profiles/<selected-id>/contracts/process-change.md`).
It shows how a project can maintain its own Contract templates, process
registry, role cards, and the instructions and skills that govern them: the
Admin updates the documents (`Changed process documents`, checked by Quality
after same-kind peer comparison), and after Quality's direct `proceed`
judgment and evidence, the Project Manager presents the verified outcome to
the User for `User Validation` before `Integration & Closure`. Because that
peer comparison is a reading and not a script, the example states its limits:
the reviewer lists the peers, a peer that is not listed is not examined, the
judgment rests on a recorded reading that another reader may judge differently,
and a clean result covers the listed peers only. It is not one of Syspilot's
own processes, and Syspilot's own process documents still change through the
Change Contract.

Every Contract kind carries what must be named in the shape that fits it. A
required Goal cannot be dropped; an optional one that does not apply is
marked `n/a (<reason>)` directly in the Goal row, with no central tailoring
list. What is fixed is *what must be named*, not procedural boilerplate.

## Ownership Is Per Goal, Not Per Document

Inside a Contract, every active Goal produces its own result — an artifact, a
changed state, or a decision — and has one `Owner` (who delivers it and sets
`done @ <sha>`). An assigned `Checked by` actor verifies its `Oracle` and sets
`checked @ <sha>`; after `done @ <sha>`, the Owner hands off directly to
`Checked by` even when that actor owns no Goal (requesting `User` checks in
chat). A terminal Project Manager-owned administrative Closure can instead have
`Checked by: —`. Nobody marks an independent check as `checked` for their own
work.

This matters more than it first appears. If one actor summarised everyone else's work,
that summary is where accurate statements quietly acquire inaccurate reasons. When the
actor who knows a thing is the actor who writes it down, disagreements stay
visible in `## Records` instead of being smoothed away by whoever held the pen.

Current responsibility is a different thing from Goal ownership. It is the
temporary duty to keep one Contract instance consistent, and it never transfers
authority over another owner's deliverable or checker gate. Before handing it on,
the responsible actor commits its completed artifact, Goal status, records, and
next responsibility together, then sends `HANDOFF`. The brief gap between commit
and message is deliberate: the committed document stays authoritative and has one
writer.

Consultation stays outside that mechanism. Any actor may ask another for advice
or a factual review (`CONSULT` / `CONSULTRESPOND`); the consultant remains
read-only for the Contract and versioned work artifacts and returns findings
rather than edits. Questions and escalation do not move responsibility either.
When no included owner can progress, the responsible actor records an
actionable blocker and escalates it.

The boundary itself — `Intent`, active Goals, and the `Operation Mode` — is
checked by the User in `Intent & Release` before other Goals start. Afterwards
it can still change, but through an explicit revision that reopens affected
Goals for renewed checking, never through a quiet edit.

## How Much the User Is in the Loop

Individual Contracts (not the Contract Documents method) fix how actors make
decisions with respect to the User's availability. The Change Contract selects
exactly one `Operation Mode` — `user-guided`, `autonomous`, or `unattended` —
agreed with the User before start.

The selected mode is named in the Contract header. The Release Contract offers
only `user-guided` and `autonomous`, because publication requires the User to be
reachable. Putting the mode on the individual Contract keeps the shared method
independent of collaboration style while giving an actor reading an active
Contract its exact decision rule.

## Why a Contract Rather Than a Fixed Workflow

The obvious alternative is a standing workflow: every change goes from A to B to C,
always in that order. An earlier version of Syspilot tried that and moved away
from it, for three reasons.

The first is that a fixed sequence prescribes work a given change does not need. When a
rule requires a step that is plainly pointless in the case at hand, the rule does not
get followed — it gets ignored, and the habit of ignoring it spreads to the rules that
mattered.

The second is subtler. A standing workflow is itself an authority. Once it exists,
there are two documents describing who does what, and they drift apart without anyone
noticing, because nothing forces them to be read together.

The third is the most fundamental. A coding agent already brings knowledge of
how to plan work toward a goal with the means available. Syspilot's earlier
workflows were themselves written almost entirely by generative AI. Freezing
one such plan into a standing workflow misses the more useful contribution:
an explicit, verifiable goal. The agent's plan may be wrong. Checks against the
agreed outcome let it detect a mismatch and revise its approach. Reliability
depends on the quality of those criteria and checks, not on the model getting
its first plan right.

This is where specification-driven and test-driven development meet in a
Contract. The specification makes the intended outcome explicit; tests and
other verification provide feedback against it. The Contract brings together
the goal, guardrails, and required evidence, while the responsible actor finds
the route. The means depend on the project: a Sphinx-Needs ontology or a SysML v2
model can structure the specification, and GoogleTest or pytest can provide
executable checks. The
[zonal-rc-car project](https://github.com/enthali/zonal-rc-car) adapted the
Syspilot method by replacing Sphinx-Needs with SysML v2. That required
project-specific tooling integration; the principle stayed the same.

So the roles were separated from the orchestration. Each
[Actor role card](Syspilot%20Actors/index.md) describes what a role durably is and may
decide. It never says when that actor participates. That is decided per goal, in the
Contract, and nowhere else.

## What a Contract Does Not Do

A Contract assigns work; it does not make the decisions inside that work. Requirements,
architecture, implementation behavior, verification verdicts, and documentation wording
stay with the actors that own them, and a Contract that tried to settle them in advance
would only be guessing.

It is also not an event log. It holds the currently valid state: when responsibility,
blockers, or findings change, the current field is replaced rather than appended to.
Git already remembers the archaeology. Completion is read from committed artifacts — a
specification diff, a test result, a documentation commit — never from the fact that a
step was expected to happen. An expected step and a finished step look identical in a
plan and nothing alike in a repository.

## The Realization Boundary

Contract Driven Development and the ontology concept are not inherently tied to any one
toolchain. Syspilot's current realization is Sphinx with Sphinx-Needs, and that is the
only supported one today. Backend neutrality is an intended direction that a future
Change must establish and verify; until then, treat the reference stack as the
supported path rather than an incidental detail.

## Where the Pieces Live

| | |
|---|---|
| Syspilot's working roles | [docs/Syspilot Actors/](Syspilot%20Actors/index.md) |
| Syspilot's working processes and templates | [docs/Syspilot Contracts/](Syspilot%20Contracts/index.md) |
| Self-contained Flight Profile packages that Setup installs into a project | `profiles/tool-dev/` (Sphinx-Needs SDD) and `profiles/generic/` (ontology-free CDD), with `actors/`, `contracts/`, `skills/`, and optional `ontology/` |
| Contract Documents in Syspilot's working process | [Contract Documents](Syspilot%20Contracts/contract-documents.md) |
| One bounded change in Syspilot's working process | [The Change process](Syspilot%20Contracts/change.md) |
| Installing Syspilot into a project | Pristine Setup (`profiles/bootstrap.md`) |
| The method in motion | [The Change Contract](change-contract.md) |
