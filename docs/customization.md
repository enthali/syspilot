# Customizing Syspilot

Good customization teaches Syspilot about your project. Risky customization
quietly forks the product and leaves the next update holding a tiny fire
extinguisher.

The useful question is not "Which file can I edit?" It is "How does this project
work, what does it know, what must it explain, and which specialists does it
need?"

## Select a Flight Profile First

Syspilot separates its shared Contract-Driven Development Core from selectable
**Flight Profiles** under `profiles/`:

- **`profiles/tool-dev/`:** Specification-Driven Development with
  Sphinx-Needs for developer tools, VS Code extensions, CLI utilities, and
  libraries. Includes the starting eight-type ontology, Sphinx-Needs scaffold, and
  Impact, Ontology, MECE, Trace, Contract Statistics, Retro, and optional
  Needs-Check (`syspilot.needs-check`) skills.
- **`profiles/generic/`:** Ontology-free Contract-Driven Development for
  audits, reports, migrations, and other repositories without Sphinx-Needs.
  Includes neutral role cards, ontology-free Contracts (including Migration),
  coding guidelines, Contract Statistics, Migration Map, and Retro — with no
  Python, `uv`, Sphinx-Needs, `.venv`, or ontology gate at Setup.
- **External profiles:** An organization or downstream project can supply a
  self-contained profile directory following the same manifest (`profile.toml`),
  Flight Profile Card (`profile.md`), and `setup-admin.md` interface without
  forking Syspilot Core.

Each profile is a self-contained clone-and-own package: Setup installs the
chosen profile once and your project owns and adapts the installed Contracts,
role cards, and ontology afterward.

## Four Levels of Project Customization

### 1. Define Project Contracts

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

### 2. Design the Project Ontology

When using a specification-backed profile such as `tool-dev`, the ontology
defines what the project can trace: artifact types, statuses, options, and named
link kinds (`generic` omits an ontology altogether). Syspilot currently realizes
its own ontology with Sphinx-Needs, as `ontology.toml` in the folder
`docs/Syspilot Ontology/` that sits beside the specifications. A project keeps
its ontology the same way, in `docs/<Project name> Ontology/` with a
reader-oriented `ontology.md`. This is the currently supported realization.

Syspilot's [ontology reference](Syspilot%20Ontology/ontology.md), like the
`tool-dev` profile's starting ontology page (`profiles/tool-dev/ontology/ontology.md`),
is tracked and maintained by hand beside its definition.
The documentation build does not rewrite it. Tests check the type and link
inventory and, after a documentation build, compare the drawn relationships
with the built graph to catch drift without generating the page. Setup seeds
the profile's ontology page when needed; it installs no automatic reference
generator.

The `[needs]` configuration declares Need types, statuses, options, and named
link kinds. Links stored on Needs point outward; Sphinx-Needs also exports
incoming backlinks for traversal. Neither Syspilot type-pair rules nor status
transition metadata is required to navigate those relationships. The
`[syspilot]` schema version is a descriptive baseline label, not a graph
input. The ontology does not assign artifacts to actors: the applicable
Contract declares ownership, Current responsibility, decisions, and evidence
for each change.

Syspilot's ontology and the `tool-dev` starting ontology also define minimum
link checks:
an area needs exactly one `tracked_by` to a root;
a story needs exactly one `tracked_by` to an area, plus incoming
`validates` and `implements`;
a requirement needs incoming `verifies` and outgoing `implements`; the
`tool-dev` starting ontology's detailed design needs incoming `verifies` and
outgoing `details`; a documentation surface (`doc`) needs outgoing `includes`.
Small or flat projects place every story under a single `AREA_CORE` node, so
stories are always two incoming hops from the root.
`specializes` and optional `relates_to` (`story -> story`) carry no warning
obligation. A missing mandatory link fails
the strict build; its non-quiet output names the Need and the rule key or schema ID. The
`tool-dev` starting ontology (`profiles/tool-dev/ontology/ontology.md`) explains where each link belongs.
The ontology's `[needs.warnings]` filters check presence, and its
`[[needs.schema_definitions.schemas]]` rules enforce source and target types for
`tracked_by`, `validates`, `implements`, `verifies`, and `details` (`tool-dev`
only); they also enforce `tracked_by` parent cardinality. A link to or from the
wrong type fails the strict build too. Neither check proves semantic
correctness.

These checks travel with a copied starting ontology. Installing Syspilot into
a project with its own ontology adds no such obligations to that ontology.
Agree project-specific obligations with the User and Architect through the
applicable Change before adjusting them.

This is the one level worth slowing down for. The ontology decides what the
project is able to say about its artifacts, including the ones already written.
Changing it is never a local edit — it reaches backwards through everything the
project has recorded so far.

Treat ontology editing as technical Contract work. Preserve unrelated project
content, change only schema surfaces represented by the current file, and run
the strict documentation and schema build afterward. Resolve every ontology
warning before completing the artifact. Pristine Setup preserves an existing
ontology. When none exists under `tool-dev`, it copies the profile's starting
ontology (`profiles/tool-dev/ontology/ontology.md`)
to `docs/<Project name> Ontology/`: a general-purpose starting point that adds
a `design` level between requirements and their realization to Syspilot's
own types. Setup does not evaluate or redesign an ontology. At handoff, the Project Manager explains the selected
ontology's artifact types, statuses, and relationships and asks the User whether
it fits. Acceptance continues normal intake without an ontology Change. A
requested adjustment starts a normal Change before modification, with the
Ontology skill used only as technical guidance inside that Change.

A project can model different elements within this realization. Backend
neutrality is an intended direction, but another backend is not currently a
supported Syspilot capability; a future Change must establish and verify it.
Whatever the realization, actors need explicit relationships and a validated
model instead of reconstructing structure from prose and search results.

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
worktree crew such as `Crew2` when parallel work needs its own checkout and
resource lock. Root Admin manages the crew and resource pool; the Project
Manager reserves a crew before assigning a Change or Release to it.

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

Actors describe stable responsibility. Skills bind that responsibility to a
tool or environment. When a different tool needs a different procedure, prefer
a focused skill variant over a second almost-identical actor.

Skill placement stays binary and simple: place a skill in `.github/skills/`
only when every Actor session needs it, and place role-specific or profile
skills under `<jarvis-actors-folder>/skills/<name>/` (default
`.jarvis/actors/skills/<name>/`). Only the roles that use those skills
reference them in `context.md` via relative Markdown links (`../skills/...` for
root Actors, `../../skills/...` for crew Actors), so unrelated Actor sessions are
not polluted. Profile Python scripts resolve the project root from `Path.cwd()`
or `--project-root` rather than their installed directory.

Changes to shared product skills or base roles are product changes. Changes to
a customer's Contracts, ontology, documentation matrix, or specialist Actors
are project changes. Run either through the applicable project Contract so
ownership, impact, and update behavior stay visible.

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