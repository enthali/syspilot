# Generic Flight Profile

This profile packages ontology-free Contract-Driven Development for audits,
reports, migrations, and other repositories that do not use Sphinx-Needs.
It installs eight neutral role cards, selectable Contract processes (all seven
included by default, including Update, Migration and Model Considerations
Contracts), starter seeds, coding guidelines, the Contract Statistics
Actor-Skill (`syspilot.contract-statistics`), Migration Map Actor-Skill
(`syspilot.migration-map`), Parallel Change Integration Actor-Skill
(`syspilot.parallel-change-integration`), Root Cause Actor-Skill
(`syspilot.root-cause`), and Retro Actor-Skill (`syspilot.retro`).

Its own Update Contract covers reviewed updates without requiring an ontology
or specification toolchain.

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

In the Migration Contract, the crew Architect owns feasibility assessment;
Research may contribute through a read-only consultation. Its template
includes a pre-implementation `### Evidence Matrix`, and `syspilot.migration-map`
supports per-unit `allow_empty` target declarations plus a handoff and
Goal-transition check (`check_migration_contract.py`).

Git, GitHub Copilot, Jarvis Core 0.42.0 or newer, and Jarvis Flow are required.
Python, `uv`, Sphinx-Needs, a `.venv`, an ontology, and a documentation build
are not required at Setup; Actor-scoped helper scripts use standard-library
Python 3 when invoked. Downstream projects own and can adapt the installed
content without changing Syspilot Core.

Select this profile when Contracts and durable evidence are useful but the
repository has no Sphinx-Needs specification method. Select `tool-dev` for the
bundled SDD ontology and analysis skills.
