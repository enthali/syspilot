# Getting Started with Your Project

This guide helps project leads apply Syspilot to their own projects. Setup
follows the Contract included in the Syspilot release you choose.

## What Your Project Setup Defines

A Syspilot project is not merely an extension installation. Its setup selects
one **Flight Profile** — a self-contained bundle of processes, methods, and
skills — and defines:

- the Contracts that describe how work reaches a checkable outcome;
- the project ontology and specification/traceability sources (when using a
  specification-backed profile such as `tool-dev`, omitted by `generic`);
- the documentation matrix for independently maintained user information; and
- any specialist Actors the project needs beyond Syspilot's eight base roles.

The [Customization guide](customization.md) explains these four project-owned
levels and how Flight Profiles package them. The [product model](product-model.md)
shows how Syspilot applies the same approach to its own development.

## First Supported Stack

Syspilot ships two Flight Profiles out of the box (and accepts external
profiles that follow the same package interface):

- **`tool-dev` (default):** Specification-Driven Development with Sphinx-Needs
  for developer tools, VS Code extensions, CLI utilities, and libraries.
  Backend neutrality for SDD tooling is an intended direction that a future
  Change must establish and verify.
- **`generic`:** Ontology-free Contract-Driven Development for audits,
  reports, migrations, and other repositories that do not use Sphinx-Needs.

Core prerequisites for every profile are VS Code with GitHub Copilot, Git, and
`enthali.jarvis-core` 0.42.0 or newer (for worktree Actors, messaging, resource
locks, and shared Actor-Skills under `<jarvis-actors-folder>/skills/`; Setup
can install it for you with your consent).

For `tool-dev`, the current stack also uses:

- Python 3.13 or newer and `uv`;
- Sphinx for the rendered information space; and
- Sphinx-Needs 4.1.0 or newer for ontology-backed Needs and traceability.

Sphinx, Sphinx-Needs, and the project ontology are not installed automatically
by an extension. For `tool-dev`, Admin Setup reuses suitable Python, `uv`, and
Sphinx-Needs tools or asks before installing what is missing. When Admin Setup
has to bind an ontology and the environment's Sphinx-Needs is older than 4.1.0,
it records the version and stops with a blocker; an ontology your project
already configures is left alone whatever the version. For `generic`, Python,
`uv`, Sphinx-Needs, a `.venv`, and an ontology are not required.

## Install Syspilot Into Your Project

There is nothing to clone and nothing to install by hand. Open a GitHub Copilot
chat session in your own project and send this prompt:

```text
Install Syspilot into this project.

1. Look up the version tags of https://github.com/enthali/syspilot, tell me
   the latest one, and ask me which version to install.
2. Fetch `bootstrap/setup.md` from that exact tag.
3. Save it unchanged as `.syspilot/setup-contract.md` in this repository, and
   make sure it is the only change in the working tree.
4. Execute that Contract from top to bottom. It owns every further step,
   question, blocker, and the final handoff.

If the Contract does not describe a step you need, consult me on how to
proceed.
```

That is the whole entry point, and it is deliberately this small. The prompt
settles exactly one question — which tag — and then hands over. Everything
version-specific lives in the Contract at that tag, so the
prompt itself never goes out of date. A bootstrap that knew how to install
Syspilot would have to be updated in lockstep with it forever.

### Switch to Admin After Bootstrap

The Bootstrap Contract (`bootstrap/setup.md`) pins the selected
release, discovers the available Flight Profiles from `profiles/*/profile.toml`
(or accepts an external profile path), presents each Flight Profile Card
(`profile.md`), lets you select one profile (`tool-dev` by default, or
`generic` for ontology-free CDD), and prepares Admin. It checks for Jarvis Core
0.42.0 or newer in the VS Code instance hosting your session and asks before
installing it or the optional Jarvis Flow extension for visualizing Actor
messages. Skipping Jarvis Flow does not block Setup. If Core needs a window
reload, Bootstrap gives you a resume prompt.

Before Bootstrap creates a new Admin, it configures the newest Copilot Terra
model offered by your host, or Haiku 5.5 if no Terra model is offered. If the
choice cannot be established or neither model is available, Bootstrap stops
instead of starting Admin on the host default. It leaves an existing Admin's
model unchanged. This happens independently of Model Considerations.

Bootstrap records your selected `Flight Profile`, validated profile source
(the pinned Core commit for shipped profiles, or the validated external local
directory or repository revision for an external profile), and concrete next
Contract in `.syspilot/setup-contract.md`, creates or reuses Admin, queues a
request for the recorded Stage 2 Admin Setup Contract
(`profiles/<selected-id>/setup-admin.md` or the external profile's entry path),
and ends without waiting for a reply. Open Admin from the **ACTORS** view,
enable the Jarvis tools in that chat's tool picker, then use
`jarvis_receiveMessage` or the play action in **MESSAGES**. Bootstrap does not
change automatic delivery. If it cannot queue the request, use the manual
instructions and prompt in `.syspilot/setup-contract.md`.

### Complete Installation in Admin

Admin continues from the recorded profile source and next Contract in
`.syspilot/setup-contract.md` (the pinned Core commit for shipped profiles, or
the validated external source for an external profile), while Core release
identity and `.syspilot/LICENSE` / `.syspilot/NOTICE` remain pinned to the
Core commit. Its committed acknowledgement in `.syspilot/setup-admin-contract.md`,
not a queue entry, shows that Admin continued. If tools are missing, Admin
records which ones are blocked and tells you how to proceed. It confirms the
project name, persists `flight_profile` in `.syspilot/project.toml`, confirms
which profile Contracts to install, and asks before resolving collisions.

Setup keeps Syspilot's MIT license from the pinned Core commit at
`.syspilot/LICENSE` and copies a notice to `.syspilot/NOTICE` only if the
selected release includes one. It leaves your project's root `LICENSE` and
`NOTICE` untouched. See [Operations](operations.md) if Git ignores either
destination.

Admin shows the local and remote branches it found and asks you to confirm
which branch carries releases and which receives Changes. The integration
branch defaults to `development`; using the release branch for both requires
your explicit choice. Setup puts the confirmed names into the installed Change
Contract and, if selected, the Release Contract. The main checkout runs Setup
on the dedicated Setup branch. In Phase 6 (Phase 4 in `generic`), Setup merges
that branch into the confirmed integration branch and leaves the main checkout
there. A separate release branch is untouched.

Admin Setup creates root Project Manager and Research alongside the root Admin
from Bootstrap. It creates six execution Actors in `<repo>.worktrees/Crew1`,
addressed as `Role@Crew1`. The same eight role cards and
starter texts (`seeds/index.md` in the recorded profile source, such as
`profiles/<selected-id>/seeds/index.md`) serve nine instances
because Admin runs in both locations. There is no shared-checkout
crew option. Keep all Actor chats in the main VS Code window; a separate
worktree window does not share Jarvis messaging or locks.

If the creation tool is unavailable, the **ACTORS** `+` fallback is for root
Actors only. To create the crew Actors, enable `jarvis_core_createActor` in
the Admin chat tool picker and resume Setup.

Setup installs profile skills once under `<jarvis-actors-folder>/skills/<name>/`
(default `.jarvis/actors/skills/<name>/`) instead of `.github/skills/`, so
unrelated Actor sessions are not polluted. Starter seeds reference only the
skills each role uses via `context.md`-relative Markdown links (`../skills/...`
for root Actors, `../../skills/...` for crew Actors). Each profile skill script
resolves the target project root from its working directory (`--project-root`
is also supported) rather than its installed location.

Setup checks which Git worktree, if any, actually contains each Actor
directory. A folder inside the main checkout can belong to a nested Git
repository, and a folder outside it can belong to another worktree. See
"Worktree Crew and Resource Locks" in [Operations](operations.md). Setup declares
resource locks for the crew, the distinct branch names, and `release-slot`.
If you selected `generic`, Setup checks no Python, `uv`, Sphinx-Needs, or
ontology environment and runs no documentation build gate; after the mandatory
gates pass and the Setup branch is integrated into the integration branch, it
hands off directly to the Project Manager.

For `tool-dev`, if your project has no
Sphinx-Needs environment, Setup creates `Crew1/.venv` from the recorded profile
source's dependencies (`profiles/tool-dev/scaffold/requirements.txt`). If you
already have a shared or external
documentation environment that `Crew1` can use directly, Setup reuses it
unchanged. If your environment is local to the main checkout, Setup leaves it
untouched and creates `Crew1/.venv` from your project's declared dependencies.
After integration, Setup advances the detached `Crew1` worktree and verifies
the recorded documentation build there.

For existing Actors, Admin checks their memory without editing it and shows
you any missing starter references. The existing Admin adds any missing
reference to its own memory.
Other Actors with missing references receive a request to update their own
memory only with your consent. A queued request does not mean the Actor has
already updated its memory.

Admin keeps your confirmed coding guidelines or installs a navigable, editable
copy of the [example guidelines](coding-guidelines.md).

Admin Setup cannot claim success until every mandatory gate has passed. A gate
is either `pending`, `passed`, or `failed`. While any gate is not `passed`,
the baseline stays unverified and nothing is handed to the Project Manager.
This includes missing registration evidence for any expected Actor instance
or for `Crew1`, or (under `tool-dev`) a documentation build with warnings. Registration does not
verify a live Actor session's working directory. Git integration follows the
passed gates. The record then reads `verified` with the Project Manager named and the handoff
pending; it reads `handed off` only after the Project Manager has acknowledged
it, and Setup reports completion only then. If the message cannot be sent, the
record stays unchanged and Setup tells you to give the Project Manager's chat the
path of the record.

In `tool-dev`, the documentation Setup generates is deliberately plain. Its `docs/conf.py` has
no Syspilot project metadata, loads MyST, Sphinx-Needs, and Mermaid from the installed
requirements, and binds the ontology with a literal `needs_from_toml`
setting, because Syspilot's skills read that setting directly. Its
`docs/index.rst` lists only the Actor and Contract registries, the ontology
page and coding guidelines when Setup installed them, and
`model-considerations` when you chose to adopt that guide. A project without
an ontology receives a copy of the profile's starting ontology
(`profiles/tool-dev/ontology/`) in `docs/<Project name> Ontology/`;
Setup never copies Syspilot's own ontology or its hand-maintained reference
page, and installs no automatic ontology-reference generator. Change Contracts
stay out of the rendered site.

For `tool-dev`, that handoff identifies the selected ontology and its configured path. The
Project Manager first re-reads its own context, its role card, and the Setup
record (`.syspilot/setup-admin-contract.md`), and checks that the committed
header names it. Then it explains the
ontology's artifact types, statuses, and relationships, and asks whether it fits
the project. If the User accepts it, normal project intake
continues without an ontology Change. If the User requests an adjustment, the
Project Manager starts a normal Change before anyone modifies the ontology;
the existing Ontology skill supplies technical guidance inside that Change.

If you adopt [Model Considerations](model-considerations.md), Admin Setup
installs the guide, prepares the agent file for a new `Technical Writer@Crew1`
at the canonical path in the crew worktree, and gives the Technical Writer
a follow-up task. Setup leaves any existing model line unchanged.
It does not change Admin's model. Reading the crew file confirms its
contents, not the model a live session used.

## Read the Reference Implementation

This is optional, and it is not how you install anything. Syspilot develops
itself with its own model, so its repository is the one worked example where
every Need, Contract, and actor decision is visible at once. Clone it, create a
virtual environment, install the Python dependencies, and run the clean build:

```powershell
python -m venv docs/.venv
docs/.venv/Scripts/Activate.ps1
python -m pip install -r docs/requirements.txt
python docs/docs-build.py clean
```

Open `docs/_build/html/index.html` after the build succeeds. The most useful
first stops are:

1. **Syspilot Actors** for the roster and shared actor model.
2. **Syspilot Contracts** for Contract Documents and the Change process.
3. **Traceability** for the graph connecting stories, requirements, criteria,
   documentation, and realized artifacts.

## Follow One Real Contract

Open any file in `docs/changes/` (where shipped Changes are archived under
`docs/changes/v<version>/`, alongside active Changes at the folder root). Each
one is a Contract that actually governed a piece of this project: approved
intent, artifact owners, decisions, review evidence, and the actor who was
responsible at each point.

This is more representative than a perfect toy example. Real work has pending
reviews, explicit boundaries, and occasional sentences that improve after a
human reads them.

## Where to Go Next

- [The product model](product-model.md) explains the moving parts.
- [The Change workflow](change-contract.md) turns the process definition into a
  practical journey.
- [Customization](customization.md) shows where project knowledge belongs.
- [Operations](operations.md) collects build and maintenance guidance.

Later Syspilot updates are not routine setup work. Each update requires a
separate project-specific Change that records the old and proposed baselines,
impact analysis, revalidation scope, authorization, and technical executor.
A project moving from an earlier setup to Contract-driven actors finds a
starting checklist in [the upgrade guide](upgrade.md).