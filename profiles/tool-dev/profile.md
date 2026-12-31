# Tool Development Flight Profile

The Syspilot Tool Development profile packages Specification-Driven Development with
Sphinx-Needs for developer tools, VS Code extensions, CLI utilities, and
libraries. It installs eight project-owned role cards, selectable Contract
processes (all six included by default, including Update and Model Considerations),
starter seeds, a strict documentation scaffold, a Sphinx-Needs
ontology with Product Areas, and the Impact, Ontology, Need Authoring
(`syspilot.need-authoring`), Naming Conventions (`syspilot.naming-conventions`),
MECE, Trace, Contract Statistics, Parallel Change Integration
(`syspilot.parallel-change-integration`), Root Cause (`syspilot.root-cause`),
Retro, and optional Needs-Check (`syspilot.needs-check`) Actor-Skills.

Its own Update Contract covers reviewed updates, including affected ontology,
specification checks, and tooling.

The root Admin exchanges Retro lessons with every participating crew Admin,
even in a one-crew Retro. During peer sync, same-role counterparts also
reconcile new or changed private Actor-Skills toward one shared copy under
`<actors-folder>/skills/` when authorized, flagging pending promotions
otherwise. After consolidation, the Project Manager queues `/compact` for
participating sessions shown idle and reports dispatch, deferral, or failure;
dispatch does not prove compaction completed.

The Project Manager uses `syspilot.parallel-change-integration` when
integrating a parallel Change after `development` has moved: rebase the local
branch, reopen affected Goals, collect fresh evidence, verify affected outcomes
of the earlier Change, and confirm the checked base and candidate SHAs under
the integration lock.

Python 3.13 or newer, `uv`, Git, GitHub Copilot, Sphinx-Needs, Jarvis Core
0.42.0 or newer, and Jarvis Flow are required. The profile supports worktree
crews and keeps shared profile skills under the configured Jarvis Actors
folder rather than loading them into every workspace session.

Use this profile when a repository can adopt the supplied Sphinx-Needs method.
It is a self-contained clone-and-own package: downstream projects may retain or
adapt its role cards, Contracts, ontology, scaffold, and skills without changing
Syspilot Core. For ontology-free Contract-Driven Development, select
`generic` instead.
