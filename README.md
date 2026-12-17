<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/syspilot-logo-dark.svg">
    <img src="assets/syspilot-logo.svg" alt="Syspilot" width="200">
  </picture>
</p>

<p align="center"><strong>Requirements engineering that scales with AI-assisted development.</strong></p>

Syspilot gives AI collaborators a traceable product model and durable process
state. Instead of asking an agent to rediscover your entire project on every
change, you hand it explicit links, owned artifacts, and an outcome somebody can
actually check.

> Syspilot is a method for contract-driven development, used to
> build Syspilot itself and other successful projects, including
> [Jarvis](https://github.com/enthali/Jarvis) and
> [zonal-rc-car](https://github.com/enthali/zonal-rc-car). Expect some rough
> edges — let us know about your experience.

## Install It

Nothing to clone, nothing to copy into place. Open a GitHub Copilot chat session
in your own project and send this:

```text
Install Syspilot into this project.

1. If I did not name an explicit SemVer version tag, look up the published
   SemVer version tags of https://github.com/enthali/syspilot and select the
   latest one automatically (stop with a concrete blocker if tags cannot be
   queried).
2. Fetch `profiles/bootstrap.md` from that exact tag.
3. Save it unchanged as `.syspilot/bootstrap.md` in this project.
4. Follow Bootstrap. It owns every further step,
   question, blocker, and the final handoff.
```

That is the entire entry point. It resolves the latest SemVer tag (or uses the
tag you named), selects `setup/syspilot-<tag>`, lets you choose one
**Flight Profile** (`tool-dev` for Sphinx-Needs SDD, or `generic` for
ontology-free Contract-Driven Development), and hands off to Admin.
Bootstrap commits uncommitted project changes, respecting `.gitignore`, in a
separate pre-Setup commit before committing Setup records.
When Bootstrap hands off, switch to the Admin chat and enable its Jarvis tools
if needed. For an existing Admin approved for reuse, pass it the continuation
prompt Bootstrap provides.
See [Getting started](docs/getting-started.md) for what happens next, and for
an overview of the supported setup.

## Start Here

| You want to... | Read... |
|---|---|
| See what works today | [Getting started](docs/getting-started.md) |
| Understand why it works this way | [Contract Driven Development](docs/methodology.md) |
| Understand actors, Needs, and Contracts | [The product model](docs/product-model.md) |
| Run a change from intent to closure | [The Change Contract](docs/change-contract.md) |
| Inspect actor usage and cost per Contract | [Contract Statistics](docs/contract-statistics.md) |
| Choose and refresh Copilot models per actor | [Model Considerations](docs/Syspilot%20Contracts/model-considerations.md) |
| Know which branch your work belongs on | [Branching](docs/branching.md) |
| Tailor Syspilot to a project | [Customization](docs/customization.md) |
| Build, update, or troubleshoot it | [Operations](docs/operations.md) |
| Move an existing project to Contract-driven actors | [Upgrade checklist](docs/upgrade.md) |

The [documentation source](docs/) also includes the authoritative
specifications, actor roles, process definitions, and historical Field Notes.
To browse the rendered documentation and traceability views locally, follow
the [build instructions](docs/operations.md#current-tooling).

## The Short Version

Syspilot connects three kinds of truth:

- **Needs** describe why the product exists and what it must do.
- **Realized artifacts** are the files that make those requirements real.
- **Contract Documents** hold the current intent, ownership, evidence, and
  responsibility of one piece of work — so nobody has to reconstruct it from
  chat history later.

Eight roles contribute through distinct areas of authority. Setup runs the
root Actors in the main checkout and the execution crew in a `Crew1` worktree;
the Admin role serves both locations. There is
no giant scripted relay race, because a fixed sequence eventually prescribes a
step some change plainly does not need — and a rule nobody can follow is a rule
everybody learns to ignore. Instead, the open artifacts in the current Contract
decide who can make the next useful move.

## Current Reference Stack

- VS Code with GitHub Copilot.
- **[Jarvis](https://github.com/enthali/Jarvis)** — the framework that makes
  persistent actors possible in the first place. It gives each actor an
  identity, a memory that survives the session, a shared Actor-Skills folder
  (`<jarvis-actors-folder>/skills/`) for profile skills, and a way to message
  the others. Without it, Syspilot is a filing system with strong opinions.
  Install [`enthali.jarvis-core`](https://marketplace.visualstudio.com/items?itemName=enthali.jarvis-core)
  (version 0.42.0 or newer) and you have actors.
- [`enthali.jarvis-flow`](https://marketplace.visualstudio.com/items?itemName=enthali.jarvis-flow)
  is a separate extension that visualizes messages between actors. Bootstrap
  requires both Core and Flow to be available in the hosting VS Code profile.
- For the `tool-dev` Flight Profile: Python 3.13 or newer, `uv`, and
  [Sphinx-Needs](https://sphinx-needs.readthedocs.io/) on top of Sphinx, which
  turns requirements into a linked, validated graph instead of a folder of
  hopeful prose. For ontology-free Contract-Driven Development (`generic`),
  Git, GitHub Copilot, Jarvis Core, and Jarvis Flow are enough — no Python, `uv`,
  Sphinx-Needs, or ontology is required.

Sphinx and Sphinx-Needs are the currently supported specification-graph
realization for `tool-dev`. Backend neutrality is an intended direction for the
SDD tooling rather than a feature you have today; a future Change has to
establish and verify it. Syspilot installs no Python packages behind your back —
the repository preview uses `docs/requirements.txt`.

The Contract-driven method itself travels across Flight Profiles and external
toolchains. **[enthali/zonal-rc-car](https://github.com/enthali/zonal-rc-car)**
runs the same Contract-driven actor organisation on a SysML v2 model instead of
Sphinx-Needs — stakeholder intent, architecture, independent review and physical
evidence, on an actual RC vehicle. What is tied to `tool-dev`'s stack is that
profile's tooling, not Syspilot's Core Contracts.

## Optional Extensions

- **[`enthali.jarvis-kanban`](https://marketplace.visualstudio.com/items?itemName=enthali.jarvis-kanban)**
  gives actors, projects, and events their own kanban boards as plain YAML in
  the entity folder. Handy for project management, and pleasantly hard to
  desynchronise from reality, since the board is a file the actors read and
  write like any other.

`enthali.jarvis-core`, `enthali.jarvis-flow`, and `enthali.jarvis-kanban` are
developed in the **[`enthali/Jarvis`](https://github.com/enthali/Jarvis)**
repository.

## License

See [LICENSE](LICENSE).
