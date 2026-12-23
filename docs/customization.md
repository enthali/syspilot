# Customizing Syspilot

Good customization teaches Syspilot about your project. Risky customization
quietly forks the product and leaves the next update holding a tiny fire
extinguisher.

The useful question is not "Which file can I edit?" It is "How does this project
work, what does it know, what must it explain, and which specialists does it
need?"

## Select a Flight Profile First

Syspilot separates its shared Contract-Driven Development Core from selectable
**Flight Profiles** under `profiles/`. Before customizing individual files,
pick the shipped profile that comes closest to your project and use it as the
base for your own profile — or install it directly and tailor the copy:

- **`profiles/tool-dev/`:** Specification-Driven Development with
  Sphinx-Needs for developer tools, VS Code extensions, CLI utilities, and
  libraries.
- **`profiles/generic/`:** Ontology-free Contract-Driven Development for
  audits, reports, migrations, and other repositories without Sphinx-Needs.

Each profile is a self-contained clone-and-own package. You can copy one to a
directory or repository you control, adjust its role count, Contracts, skills,
and optional ontology, and point Bootstrap to it without forking Syspilot Core.
See [Flight Profiles](profiles.md) for the full comparison, package structure,
and external-profile setup.

## Four Levels of Profile Customization

### 1. Define Profile Contracts

Contracts are the main way a project customizes actor behavior. A project can
define Contract X for one outcome and Contract Y for another, each with its own
applicability, artifacts, owners, evidence, operation mode, and closure
conditions.

For a recurring Contract, put durable terms, sources, and standing constraints
in Part 1 (`## Definitions`) and copy only Part 2 for each instance (`## Intent`,
`## Goals`, and `## Records`). Set its `Definitions` header field to the
project-root-relative path to the adopted Part 1 document so receivers can read
the right rules. Keep single-run Setup runbooks whole.

Tell the actors which Contract is active and the document supplies the shared
state and work agreement. The same base actors can therefore behave differently
in different projects without forking their public roles. A Contract coordinates
declared authority; it does not silently grant an actor ownership or expertise
that the project has never assigned.

The Process Change example (`profiles/<selected-id>/contracts/process-change.md`)
shows one such Contract: how a project maintains its own process documents.
It is an example to adopt and tailor, not a process Syspilot imposes.

### 2. Design the Profile Ontology

In a specification-backed profile such as `tool-dev`, the ontology defines what
you can trace: artifact types, statuses, options, and named links (`generic`
omits an ontology altogether). Syspilot currently realizes this with
Sphinx-Needs (`ontology.toml` plus a hand-maintained `ontology.md` in
`docs/<Project name> Ontology/`). The ontology describes the graph shape —
ownership, decisions, and evidence live in the Contract.

This is the level worth slowing down for: changing the ontology reaches
backward through everything already recorded. Treat changes as technical
Contract work, run the strict documentation and schema build afterward, and
resolve every warning before closing.

See [Syspilot Ontology Reference](Syspilot%20Ontology/ontology.md) for
Syspilot's types, links, and required checks (and
`profiles/tool-dev/ontology/ontology.md` for the starting `tool-dev` ontology,
which adds a `design` layer). For how Setup preserves or seeds an ontology and
checks fit at handoff, see [Getting Started](getting-started.md). Backend
neutrality is an intended direction; Sphinx-Needs is the currently supported
realization.

### 3. Build the Documentation Matrix

Each project decides which independently maintained user-facing documents it
needs. In the current Sphinx-Needs implementation, one `doc` Need represents
each surface, `realized_by` points to the readable document, and `includes`
declares the requirements that document contains in user-oriented form.

That collection is the project's documentation matrix. When a requirement
changes, incoming `included_in` links expose the guides that deserve an impact
review. The Technical Writer can establish the same pattern in a customer
project without putting Needs markup into the user-facing prose.

A document that no requirement points at is a document nobody thinks of when the
truth underneath it moves. That is how guides quietly go stale while everyone
assumes somebody is watching them.

### 4. Add Specialist Actors

The eight Syspilot roles are a reusable base roster, not a closed
cast. Add a project-owned specialist Actor when work needs durable expertise,
authority, memory, and a perspective that none of the base roles should pretend
to have.

`Crew1` is the default execution crew, not a separate set of roles. Add a
worktree crew such as `Crew2` if you want to scale your team and run flights
(Contracts) in parallel — simply ask root Admin to set it up. Root Admin
manages the crew and resource pool; the Project Manager reserves a crew before
assigning a Change or Release to it.

For example, a Test Hardware Actor could own safe operation of a rig and the
evidence it produces. Project Contracts can then include that artifact and
owner like any other. Keep the role concise, connect it to the actor kernel and
process registry, and make its ownership boundaries explicit.

## Put Knowledge in the Right Place

Once the four structural levels are in place, local memory and skills decide how
actors work inside them.

| Kind of knowledge | Best home |
|---|---|
| A durable fact one actor needs | That actor's `.jarvis/actors/<name>/context.md` |
| Shared product behavior | An approved specification and its realized artifact |
| Process state for one piece of work | The active Contract Document |
| Tool-specific operating procedure | A skill or instruction owned as a product artifact |
| A hypothesis or observed pattern | Research or a Field Note until it earns stronger status |

Actor memory is not a diary. Keep decisions, findings, constraints, and next
actions that will still matter in a future session. Replace stale entries and
let Git preserve the history.

Whether that memory is versioned with the project or kept private is a project
decision, not a default. Setup resolves it with you during installation, because
the answer determines who gets to read an actor's working notes later.

### Prefer Memory over Persona Forks

An actor's public role should stay lean and reusable. Project-specific facts
belong in local actor memory, linked back to the public role and applicable
process. That gives the actor continuity without duplicating its entire
definition.

Do not edit another actor's memory. Read it for context if needed, then message
the owner when you need action, clarification, or a decision.

### Skills Carry Tool-Specific Behavior

Actors describe stable responsibility; skills bind that responsibility to a tool
or environment. Prefer a focused skill variant over a second almost-identical
actor.

See [Actor-Skills](actor-skills.md) for where skills live, how Actors index
them in `context.md`, and how helper scripts resolve the project root.

Changes to shared product skills or base roles are product changes. Changes to
your profile's Contracts, ontology, documentation matrix, or specialist Actors
are profile changes. Run either through the applicable Contract so ownership,
impact, and update behavior stay visible.

The distinction is not paperwork. It decides who has to agree before the change
lands, and whether the next update will quietly take it away again.

## Build a Learning Organization, Not a Memory Heap

Syspilot can improve through two complementary loops:

1. **Explicit learning:** A durable lesson is reviewed and placed in the actor
   memory, skill, process, or specification that should change future behavior.
2. **Organizational learning:** Repeated actor interactions expose structural
   gaps. A missing owner, recurring clarification, or useful new role becomes a
   candidate product change.

The Field Notes provide evidence that these patterns have appeared in practice.
They are valuable precisely because they show the system in the field. They are
not automatically current architecture, though. Before promoting an insight,
check it against today's actor model and make the authority transition explicit.

## A Small Customization Checklist

Before changing anything, ask:

- Is this project knowledge, process state, or product behavior?
- Does the project need a new Contract, ontology element, document surface, or
  specialist Actor?
- Who owns it?
- Will it still matter in two weeks?
- Could an update overwrite this location?
- Does another actor need to review the factual claim?
- Should this be a local memory update or a proper Change?

That short pause prevents most customization debt. For installation and update
boundaries, continue with [Operations](operations.md).