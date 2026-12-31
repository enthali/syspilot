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

- **`tool-dev`:** Specification-Driven Development with Sphinx-Needs
  for developer tools, VS Code extensions, CLI utilities, and libraries.
  Backend neutrality for SDD tooling is an intended direction that a future
  Change must establish and verify.
- **`generic`:** Ontology-free Contract-Driven Development for audits,
  reports, migrations, and other repositories that do not use Sphinx-Needs.

Setup prerequisites for every profile are VS Code with GitHub Copilot, Git,
`enthali.jarvis-core` 0.42.0 or newer, and the separate `enthali.jarvis-flow`
extension. Bootstrap establishes Core and Flow in the hosting VS Code profile.
Core supplies worktree Actors, messaging, resource locks, and shared Actor-Skills
under `<jarvis-actors-folder>/skills/`.

For `tool-dev`, the current stack also uses:

- Python 3.13 or newer and `uv`;
- Sphinx for the rendered information space; and
- Sphinx-Needs 7.0.0 or newer for installing the shipped modern ontology (`fields`/`links`) and traceability.

Sphinx, Sphinx-Needs, and the project ontology are not installed automatically
by an extension. For `tool-dev`, Admin Setup reuses suitable Python, `uv`, and
Sphinx-Needs tools or asks before installing what is missing. When Admin Setup
has to install the shipped modern ontology and create its `needs_from_toml`
binding and the environment's Sphinx-Needs is older than 7.0.0, it records the
version and stops with upgrade guidance; an ontology your project already
configures is left alone whatever the version. For `generic`, Python,
`uv`, Sphinx-Needs, a `.venv`, and an ontology are not required.

## Install Syspilot Into Your Project

There is nothing to clone and nothing to install by hand. Open a GitHub Copilot
chat session in your own project and send this prompt:

```text
Install Syspilot into this project.

1. Look up the published SemVer version tags of https://github.com/enthali/syspilot and select the
   latest one.
2. Fetch `profiles/bootstrap.md` from that exact tag.
3. Save it unchanged as `.syspilot/bootstrap.md` in this project.
4. Follow the steps in the Bootstrap. 
```

That is the whole entry point, and it is deliberately this small. When you do
not name a specific SemVer tag, it automatically picks the latest published
SemVer tag and hands over to Bootstrap. Everything version-specific lives in
the Bootstrap at that tag. If an explicitly chosen older tag has no
`profiles/bootstrap.md`, use that release's own Setup prompt without silently
switching versions.

### Switch to Admin After Bootstrap

Bootstrap (`profiles/bootstrap.md`) checks Git and the workspace, pins the Core
release commit, and selects `setup/syspilot-<tag>`. Before committing Setup
records, it commits uncommitted project changes, respecting `.gitignore`, in a
separate pre-Setup commit. An existing `.syspilot/project.toml` requires your
confirmation before proceeding, including before that project commit.
Bootstrap makes `enthali.jarvis-core` 0.42.0 or newer and
`enthali.jarvis-flow` available in the hosting VS Code profile.
You select one qualifying Flight Profile from the pinned Core source or an
explicitly supplied external source. On the normal path, that is Bootstrap's
only question; conflicts and failures may require a decision.

Bootstrap preserves an existing root `Admin` and asks before reuse; refusal
stops the transfer. Before handoff, it commits the selected profile's `entry`
as `.syspilot/setup-admin-contract.md` and the `Initiator -> Admin` entry and
Setup Decision Records in `.syspilot/bootstrap.md`. The recorded profile source
is the pinned Core commit for shipped profiles or the validated external source
for an external profile.

After that commit, Bootstrap creates a new Admin through Jarvis, requests a
listed Terra or Sonnet model, and supplies the continuation as its initial
message. If an existing Admin is approved for reuse, Bootstrap gives you a
continuation prompt to pass to it instead. Open Admin from the **ACTORS** view,
enable its Jarvis tools if needed, and continue from the initial message or
manual prompt. The requested model and supplied message do not prove the
inference model or receipt.

### Complete Installation in Admin

Admin verifies the committed handoff and executes
`.syspilot/setup-admin-contract.md`, the selected entry already committed by
Bootstrap. Core release identity and `.syspilot/LICENSE` / `.syspilot/NOTICE`
remain pinned to the Core commit. Admin's committed acknowledgement in the
Setup record shows that it continued. If tools are missing, Admin
records them as blockers and directs you to open the Admin workspace window and
enable them (such as `#jarvis_core_createActor`).

After verifying continuation, Admin runs Stage 2 preflight checks (accounting for
Bootstrap's `# BEGIN JARVIS MANAGED` `.gitignore` block, `.github/agents/*.agent.md`,
and untracked `<jarvis-actors-folder>/Admin/` as expected Core side effects) and
executes a `--dry-run` on the execution path. Admin commits a reviewable
**Setup Plan** and asks you to check that committed plan once. The plan covers:

- the required **project name** (proposing the target folder name);
- under `tool-dev`, required **Python 3.13+, `uv`, and Sphinx-Needs**
  (`7.0.0+` when installing the shipped modern `fields`/`links` ontology and
  creating its binding; existing compatible configurations are preserved
  without forced migration) tooling and `.venv` / `Crew1/.venv` provisioning (or
  host tool install authorization when missing);
- **branch topology** (defaulting to the detected trunk as release branch plus
  `development` as integration branch; new repositories start on `main`;
  single-branch mode requires your
  explicit choice);
- **Contract selection**, defaulting to **all** profile Contracts (`tool-dev`: 6;
  `generic`: 7 including `migration.md`; both include `update.md` and
  `model-considerations.md`), deselectable in the plan except mandatory
  `contract-documents.md` and `change.md`;
- **coding guidelines** (keeping an existing `docs/coding-guidelines.md` or
  custom confirmed path, or seeding the selected profile's guidelines starter);
- any additive edits or destination collisions surfaced by `--dry-run`; and
- **up-front authorization** to execute, commit, merge the Setup branch into the
  confirmed integration branch, synchronize `Crew1`, and hand off to the Project
  Manager without further normal-path prompts.

`model-considerations.md` is installed through the single Contract selection
above (copied without branch-placeholder substitution as `docs/<Project name>
Contracts/model-considerations.md`), with no separate prompt, no standalone
guide copy in `docs/`, and no `model:` line writes for crew Actors during Setup.
Once confirmed, Setup executes unless a failure or collision occurs. A
material change requires approval of the revised committed plan.

Setup keeps Syspilot's MIT license from the pinned Core commit at
`.syspilot/LICENSE` and copies a notice to `.syspilot/NOTICE` only if the
selected release includes one. It leaves your project's root `LICENSE` and
`NOTICE` untouched, and additively ignores `.github/agents/` in `.gitignore`
unless already tracked. See [Operations](operations.md) if Git ignores either
`.syspilot/` destination.

Setup puts the confirmed branch names into the installed `change.md` (and
`release.md` or `generic`'s `migration.md` when installed). The
`Integration & Crew1 Sync` Goal merges the Setup branch into the confirmed
integration branch and leaves the main checkout there. A separate release
branch is untouched.

Admin Setup creates root Project Manager alongside the root Admin from
Bootstrap, `Research@Lab` in `<repo>.worktrees/Lab` (no `Lab` mutex or docs
env), and six execution Actors in `<repo>.worktrees/Crew1`, addressed as
`Role@Crew1`. The same eight role cards and
starter texts (`seeds/index.md` in the recorded profile source, such as
`profiles/<selected-id>/seeds/index.md`) serve nine instances
because Admin runs in both locations. There is no shared-checkout
crew option. Keep all Actor chats in the main VS Code window; a separate
worktree window does not share Jarvis messaging or locks.

Stage 2 checks deferred tools (e.g. via tool search) before blocking on any
missing Jarvis tool, and uses `jarvis_core_createActor` (legacy alias:
`jarvis_createActor`). If the creation tool is unavailable, the **ACTORS** `+`
fallback is for root Actors (`Admin` and `Project Manager`) only. To create
`Research@Lab` and the `Crew1` Actors, enable `#jarvis_core_createActor` in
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
ontology environment and runs no documentation build gate; after verification
and integration, it hands off to the Project Manager without an ontology-fit
prompt.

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

Admin keeps your confirmed coding guidelines or installs an editable copy of
the selected profile's `scaffold/coding-guidelines.md`. Tool Development Setup
also adds the installed copy to navigation. Syspilot's own
[guidelines](coding-guidelines.md) are its local working copy.

Admin tracks the seven Stage 2 Goals in the committed Setup Contract. The
baseline stays `preparing` until Continuation, the User-checked Setup Plan,
Project Installation and Actors, Crew & Resources are complete and
verification evidence is satisfied. Missing Actor or `Crew1` registration
evidence, or a documentation build with warnings under `tool-dev`, prevents
verification. Registration does not verify a live Actor session's working
directory.

`Verification & Baseline` records `baseline_status = "verified"` in
`.syspilot/project.toml`; Admin checks that the Contract agrees before
integration. Integration failure blocks handoff without reverting a verified
baseline. After integration and `Crew1` synchronization (including a
zero-warning `tool-dev` build), Admin commits the handoff evidence. In one
subsequent transfer commit, it marks `Handoff Readiness` `done @ <evidence-sha>`,
appends the Handover log, and assigns responsibility to Project Manager.
Notification follows; if it fails, the transfer stays unchanged and Setup gives
you the manual chat, record path, and refresh route. When
`model-considerations.md` is installed, the handoff includes one optional note
suggesting a refresh after the first Change with own statistics, or when model
drift or offering changes occur. Until Project Manager
refreshes, verifies the handoff, checks the Goal, and closes the Contract in its
ACK commit, Setup reports only sent/awaiting when sent or manual recovery when
sending fails.

In `tool-dev`, the documentation Setup generates is deliberately plain. Its
`docs/conf.py` has no Syspilot project metadata, loads MyST and Sphinx-Needs
from the installed requirements, and binds the ontology with a literal
`needs_from_toml` setting, because Syspilot's skills read that setting
directly. Its `docs/index.rst` lists only the Actor and Contract registries,
the ontology page when Setup installed it, and `coding-guidelines` when Setup
seeded it. A project without
an ontology receives a copy of the profile's starting ontology
(`profiles/tool-dev/ontology/`) in `docs/<Project name> Ontology/`;
Setup never copies Syspilot's own ontology or its hand-maintained reference
page, and installs no automatic ontology-reference generator. Change Contracts
stay out of the rendered site.

For `tool-dev`, that handoff identifies the selected ontology and its configured
path. The Project Manager first re-reads its own context, its role card, and the
Setup record (`.syspilot/setup-admin-contract.md`), and checks that the committed
header names it. Then it explains the
ontology's artifact types, statuses, and relationships, and asks whether it fits
the project. If the User accepts it, normal project intake
continues without an ontology Change. If the User requests an adjustment, the
Project Manager starts a normal Change before anyone modifies the ontology;
the existing Ontology skill supplies technical guidance inside that Change.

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

1. **Syspilot Specification** for shared Core rules and shipped profile promises.
2. **Syspilot Actors** and **Syspilot Contracts** for this project's working
   role cards and processes, not the profile copies installed in a new project.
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

Later Syspilot updates are not routine setup work. The shipped profiles provide
an Update Contract for a separate, reviewed update; see [Operations](operations.md)
under "Updates Are Separate Changes".
A project moving from an earlier setup to Contract-driven actors finds a
starting checklist in [the upgrade guide](upgrade.md).