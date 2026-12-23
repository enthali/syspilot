# The Syspilot Product Model

Syspilot is not a collection of elaborate chat personas. It is a small system
for keeping intent, authority, implementation, and evidence connected while AI
collaborators help with the work.

This document describes Syspilot's own product model. Treat it as a worked
example of specification-driven development, not as the only structure another
project may use. Your project can define a different ontology, different
Contracts, and additional specialist Actors while keeping the same principles
of explicit intent, authority, realization, and evidence.

## Start with the Graph

Following incoming links from the Root, the live specification groups Stories
under Product Areas:

```text
Graph Root -> Product Areas -> User Stories (why) -> Requirements (what)
                                                        |
                                                        +-> realized_by -> the file that does it
```

The starting ontology also permits a flat project whose Stories point directly
to its Root.

Acceptance criteria ask whether the right outcome was built. Verification
criteria ask whether a requirement was implemented correctly. User
documentation has its own `doc` Needs, which point to readable documents and
declare the requirements they contain in user-oriented form.

The `realized_by` link points directly to the role card, process, skill,
instruction, or code artifact that supplies the how, rather than duplicating
that realization in a separate prose design specification. Less duplicate
truth means less stale truth.

## Why Actors?

The name is inspired by Carl Hewitt's Actor Model (1973): independent participants
with local state that communicate through messages. Each Syspilot actor has
its own identity, perspective, and memory, not an automatically synchronized
global view. The Contract and work products hold explicit shared state that
actors read when they need it.

Actors can communicate directly with one another, not only along a prescribed
handoff chain. Where their tools and project authority allow, they can also
create new actors. The organization can therefore grow beyond its initial
roster, with [project-owned specialist roles](customization.md)
for work that needs them.

## Actors Have a Public Role and Local Memory

Every actor combines four pieces:

1. The **Jarvis Actor Kernel** supplies identity, memory, messaging,
   escalation, and collaboration culture.
2. A concise **public role card** states the actor's domain and perspective.
3. The applicable **process** assigns durable ownership of artifacts.
4. The actor-owned local **`context.md`** retains only long-lived local
  knowledge. Other actors may read it as contextual evidence, but only its
  owner may modify it.

After Setup, the main checkout stays on the integration branch and hosts root
Project Manager and Admin. `Research@Lab` runs in `<repo>.worktrees/Lab`
(without a `Lab` mutex or docs environment). The default `Crew1` worktree hosts
Architect, Admin, Developer, Technical Writer, Tester, and Quality, addressed as
`Role@Crew1`. Eight roles serve nine initial Actor instances because root
Admin manages shared infrastructure and crew Admin manages its worktree.

The base roles are:

| Actor | Durable area of authority |
|---|---|
| Project Manager | Strategy, intake, portfolio, Change closure, and Release Contract ownership |
| Architect | Architecture, specifications, and design guidance |
| Developer | Implementation and unit verification |
| Tester | Adversarial acceptance testing |
| Quality | Independent judgment, coverage/relationship analysis, Goal checking, and User Validation |
| Research | Investigation and technical due diligence |
| Technical Writer | User-facing product documentation and release notes |
| Admin | Tools, repository infrastructure, process maintenance, model alignment (`Model Considerations`), release preflight and publication |

For Copilot model choices, the Admin owns the `Decision` and `Agent files`
Goals of the [Model Considerations Contract](Syspilot%20Contracts/model-considerations.md)
and applies model assignments only after the User checks `Decision`; model
choice does not change an actor's authority.

The [actor registry](Syspilot%20Actors/index.md) and individual role cards are
the authority for these roles. This guide explains the model; it does not get
to quietly rewrite anyone's job description. A customer project may add a
specialist Actor when its Contracts need durable expertise that the base roster
does not provide, such as operating test hardware or a laboratory system.

## The Organization Learns Too

Learning is central to the method. An actor retains useful experience in its
own memory; organizational learning goes further. Interactions reveal recurring
problems, useful practices, and missing responsibilities. When those lessons are
reviewed and retained in shared specifications, skills, roles, or Contracts,
they can change how the group works next time.

Experience with Syspilot so far suggests that not only individual actors but
the organization can learn. That is an observation, not an automatic consequence
of exchanging messages. [Customization](customization.md)
describes how to turn such lessons into lasting changes.

## Contracts Hold the Shared State

A Contract Document is the durable state of a goal-driven agreement, structured
around **Definitions**, **Intent**, **Goals**, and **Records**. It records the
shared intent, each accountable `Goal` with its `Owner`, `Oracle`, `Checked by`,
and `Status` (`open`, `done @ <sha>`, `checked @ <sha>`, `reopened`, or `n/a`),
who currently holds responsibility, and durable records needed to check Oracles.

That distinction matters:

- **Ownership (`Owner` and `Checked by`)** is lasting authority over a Goal:
  only `Owner` sets `done @ <sha>`, only `Checked by` sets `checked @ <sha>`,
  and `Checked by` or a blocked downstream actor may set `reopened` with a
  reason in `## Records`.
- **Current responsibility** is temporary authority to maintain one Contract
  instance and keep the currently active work consistent. It does not change
  durable Goal ownership or checker authority.
- **Messaging** gets another actor's attention. It does not replace the
  Contract or silently transfer authority.

After completing work, the responsible actor selects the next included owner
whose Goal can progress. It first updates and commits the Contract,
records, responsibility, and owned artifacts as one consistent state, then
sends the handoff. This brief notification gap is deliberate: the committed
Contract remains authoritative and has only one writer.

Consultation is different. Any actor may request advice or review without
transferring Current responsibility. The consultant remains read-only for the
Contract and versioned work artifacts and returns findings rather than edits.
Questions and escalation likewise do not transfer responsibility. If no
included owner can progress, the responsible actor records an actionable
blocker and escalates it.

Contracts store current truth, not a transcript. When a blocker is resolved or
responsibility changes, the current field is replaced. Git already remembers
the archaeology. The one bounded exception is the append-only Handover log carried
by every Contract kind, which records each responsibility transition as a
single short line: what the owner did and what changes for the next owner. The header's
`Current responsibility` stays the only authority.

Syspilot's [Change Contract](Syspilot%20Contracts/change.md) is the canonical
Contract definition for modifying versioned artifacts; its other recurring
Contracts ([Release](Syspilot%20Contracts/release.md) and
[Model Considerations](Syspilot%20Contracts/model-considerations.md)) follow the
same two-part `Definitions / Intent / Goals / Records` structure. The archived
repository file `docs/changes/v0.10.0/documentation-foundation.md` is a
historical instance: it records real decisions, ownership, reviews, and evidence
behind these guides. One defines the reusable agreement; the other shows that
agreement doing actual work.

## The Document Drives the Work

Syspilot does not prescribe one actor sequence for every situation. Open Goals
determine which owner can progress next. Independent work can
happen independently; dependent work waits for the state it needs.

The result feels less like passing a baton down a fixed line and more like
maintaining a shared control panel. Everyone can see the intended outcome, the
open work, and who currently owes the next state change.

## Product and Instance Are Different Things

The [product specification](syspilot/index.rst) distinguishes shared Core
rules from the Tool Development and Generic Flight Profiles. Core covers the
shared Actor and Contract method and the Bootstrap and package interfaces;
each self-contained profile owns the content and procedures it ships. Syspilot's
own `docs/Syspilot Actors/` and `docs/Syspilot Contracts/` are working project
artifacts, not the profile copies installed in an adopting project.

Bootstrap (`profiles/bootstrap.md`) and the shipped profiles (`profiles/`) live
in the product repository. In an adopting project, `.github/` holds
installed agents and instructions, `docs/<Project name> */` holds the
profile's role cards and Contracts (plus ontology when the profile uses one),
and `<jarvis-actors-folder>/skills/` holds the profile's Actor-scoped skills.
For a pristine project, the initiating Copilot session runs Bootstrap and pins
the Core release commit. The User selects one Flight Profile (`tool-dev`,
`generic`, or an external profile); Bootstrap records its source, commits its
entry as `.syspilot/setup-admin-contract.md`, and prepares Admin. Admin verifies
the handoff and runs that committed Stage 2 record. The profile source is the
pinned Core commit for shipped profiles or the recorded external source for an
external profile, while Core release identity and `.syspilot/LICENSE` /
`.syspilot/NOTICE` remain pinned to the Core commit. Neither step creates a persistent
Setup actor or a second source of truth in the product repository. After successful `tool-dev` Setup, the Project
Manager presents the selected ontology to the User for an explicit fit
decision. Acceptance starts normal intake; an adjustment request starts a
normal Change before ontology modification. After `generic` Setup, intake
continues directly without an ontology step.

Keeping that boundary visible makes updates safer. Project knowledge belongs
in actor memory or declared project customization, not in an accidental fork
of a generated or installed product file.

Continue with [the Change Contract](change-contract.md) to see the model in
motion, or [Customization](customization.md) to decide where local knowledge
should live.