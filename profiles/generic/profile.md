# Generic Flight Profile

This profile packages ontology-free Contract-Driven Development for audits,
reports, migrations, and other repositories that do not use Sphinx-Needs.
It installs eight neutral role cards, selectable Contract processes (all seven
included by default, including Update, Migration and Model Considerations
Contracts), starter seeds, coding guidelines, the Contract Statistics
Actor-Skill (`syspilot.contract-statistics`), Migration Map Actor-Skill
(`syspilot.migration-map`), and Retro Actor-Skill (`syspilot.retro`).

Its own Update Contract covers reviewed updates without requiring an ontology
or specification toolchain.

The root Admin exchanges Retro lessons with every participating crew Admin,
even in a one-crew Retro. After consolidation, the Project Manager queues
`/compact` for participating sessions shown idle and reports dispatch,
deferral, or failure; dispatch does not prove compaction completed.

In the Migration Contract, the crew Architect owns feasibility assessment;
Research may contribute through a read-only consultation.

Git, GitHub Copilot, Jarvis Core 0.42.0 or newer, and Jarvis Flow are required.
Python, `uv`, Sphinx-Needs, a `.venv`, an ontology, and a documentation build
are not required at Setup; Actor-scoped helper scripts use standard-library
Python 3 when invoked. Downstream projects own and can adapt the installed
content without changing Syspilot Core.

Select this profile when Contracts and durable evidence are useful but the
repository has no Sphinx-Needs specification method. Select `tool-dev` for the
bundled SDD ontology and analysis skills.
