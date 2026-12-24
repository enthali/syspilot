Generic Profile (``generic``)
=============================

User Story
----------

.. story:: Generic Ontology-Free Flight Profile
   :id: SYSP_US_GEN_PROFILE_GENERIC
   :status: approved
   :tracked_by: AREA_GENERIC

   As a project adopter running Contract-Driven Development without
   Sphinx-Needs (for example audits, reports, migrations, or general
   repositories), I want a ``generic`` Flight Profile that installs
   ontology-free Role Cards, Contracts (including an optional Migration
   Contract), starter memory seeds, and Actor-scoped helper skills without
   requiring a Python, ``uv``, Sphinx-Needs, or ontology Setup gate.

.. ac:: Generic profile supplies a complete ontology-free CDD package
   :id: SYSP_AC_GEN_PROFILE_GENERIC_1
   :status: approved
   :validates: SYSP_US_GEN_PROFILE_GENERIC

   Given ``profiles/generic/``, when inspected or installed by Setup, then it
   supplies the complete ontology-free package defined by
   ``SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE`` — including the optional Migration
   Contract (``SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION``) and Actor-scoped
   ``syspilot.contract-statistics``, ``syspilot.migration-map``
   (``SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP``), and ``syspilot.retro``
   (``SYSP_REQ_GEN_PROFILE_GENERIC_RETRO``) skills — with no ``ontology/``, no
   Sphinx-Needs build files, and no Sphinx-Needs skills.

.. ac:: Generic Setup completes without Python, uv, Sphinx-Needs, or ontology gates
   :id: SYSP_AC_GEN_PROFILE_GENERIC_2
   :status: approved
   :validates: SYSP_US_GEN_PROFILE_GENERIC

   Given a target repository selecting ``generic`` during Bootstrap, when
   ``Admin`` runs ``profiles/generic/setup-admin.md``, then Setup requires no
   Python, ``uv``, ``.venv``, ``docs/conf.py``, or ontology check/installation,
   writes ``flight_profile = "generic"`` in ``.syspilot/project.toml``, and
   hands off to ``Project Manager`` without an ontology-fit prompt.

.. ac:: Generic Role Cards and Contracts contain no Sphinx-Needs obligations
   :id: SYSP_AC_GEN_PROFILE_GENERIC_3
   :status: approved
   :validates: SYSP_US_GEN_PROFILE_GENERIC

   Given installed ``generic`` Role Cards and Contracts, when reviewed, then
   they require Contract-Driven Development (explicit scope, affected
   artifacts, verification, quality review, and handover commits) without
   referencing Sphinx-Needs, ``doc`` Needs, ``ontology.toml``, or
   ``impact-python`` / ``mece`` / ``trace`` skills.

.. ac:: Generic Migration Contract and migration-map skill guide behavioral-oracle ports
   :id: SYSP_AC_GEN_PROFILE_GENERIC_4
   :status: approved
   :validates: SYSP_US_GEN_PROFILE_GENERIC

   Given a repository adopting ``generic`` with ``migration.md`` installed,
   when a crew executes ``docs/changes/migration-<name>.md``, then ``Architect``
   assesses feasibility (consulting ``Research`` read-only when needed),
   ``Tester`` establishes and later runs a mechanical
   behavioral oracle against the original system, ``Architect`` and
   ``Developer`` plan and port units in dependency-wave order via
   ``syspilot.migration-map``, ``Quality`` reviews parity and evidence, and
   ``User`` checks ``Intent & Release`` and ``User Validation`` and controls
   scope/divergence decisions.

Requirements
------------

.. req:: Generic Flight Profile Package
   :id: SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE
   :status: approved
   :implements: SYSP_US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/profile.toml

   ``profiles/generic/`` shall be a self-contained Flight Profile for
   ontology-free Contract-Driven Development. It shall contain:

   - ``profile.toml`` (``id = "generic"``, ``title = "Generic"``,
     ``entry = "setup-admin.md"``, ``card = "profile.md"``, and ``contracts``
     listing its installable Contracts) and ``profile.md``
     (Flight Profile Card stating intended use, prime examples, ontology-free
     CDD method, roles, Contracts including optional ``migration.md`` and
     ``model-considerations.md``,
     Actor-scoped skills ``syspilot.contract-statistics``,
     ``syspilot.migration-map``, and Markdown-only ``syspilot.retro``,
     prerequisites, and boundaries, noting that Setup requires no Python or SDD
     toolchain while Actor-scoped helper scripts use standard-library Python 3
     when invoked);
   - ``setup-admin.md`` realizing the lean Stage 2 Admin Setup
     (``SYSP_REQ_GEN_PROFILE_GENERIC_SETUP``);
   - ``actors/`` with ``index.md`` and 8 neutral, ontology-free Role Cards
     (``Project Manager``, ``Architect``, ``Developer``, ``Tester``,
     ``Technical Writer``, ``Quality``, ``Research``, ``Admin``) that omit
     Sphinx-Needs, ``ontology.toml``, ``doc`` Needs, and Needs-graph skills
     while preserving Syspilot's Contract ownership, worktree crew execution,
     and coding-guidelines discipline;
   - ``seeds/`` with one single-line starter memory seed per Role Card plus
     ``index.md``, binding project-root-relative code spans
     ``{role card path}``, ``{contract registry path}`` (``Project Manager``),
     and ``{coding guidelines path}`` (``Developer``, ``Tester``, ``Quality``)
     for repository files, plus ``context.md``-relative Markdown links into
     shared ``<jarvis-actors-folder>/skills/`` via ``{skills relpath}``
     (``../skills`` for root Actors, ``../../skills`` for crew Actors):
     ``[syspilot.contract-statistics]({skills relpath}/syspilot.contract-statistics/SKILL.md)``
     and ``[syspilot.retro]({skills relpath}/syspilot.retro/SKILL.md)`` in
     ``Project Manager``, and
     ``[syspilot.migration-map]({skills relpath}/syspilot.migration-map/SKILL.md)``
     in ``Architect``, ``Developer``, and ``Quality``;
   - ``contracts/`` with ``index.md`` preamble and flat ontology-free
     Contracts (``contract-documents.md``, ``change.md``, ``release.md``,
     ``process-change.md``, ``migration.md`` per
     ``SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION``, ``model-considerations.md``
     per ``SYSP_REQ_MODEL_CONSIDERATIONS``, and ``update.md`` per
     ``SYSP_REQ_GEN_PROFILE_GENERIC_UPDATE``), with ``{integration branch}`` in
     ``change.md``, ``release.md``, and ``migration.md``, and
     ``{release branch}`` in ``release.md``;
   - ``instructions/syspilot.contract-handling.instructions.md``;
   - ``scaffold/`` containing ``coding-guidelines.md`` (no ``docs-build.py``,
     ``requirements.txt``, or ``model-considerations.md``);
   - ``skills/`` containing Python-script skills
     ``syspilot.contract-statistics/`` and ``syspilot.migration-map/``
     (``SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP``) with working-directory root
     resolution (``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``), plus Markdown-only
     ``syspilot.retro/`` (``SYSP_REQ_GEN_PROFILE_GENERIC_RETRO``), and no
     ``ontology/`` directory.

.. vc:: Generic package layout is self-contained and free of Sphinx-Needs assets
   :id: SYSP_VC_GEN_PROFILE_GENERIC_PACKAGE_1
   :status: approved
   :verifies: SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE

   ``profiles/generic/`` satisfies the complete file inventory and single-line
   seed placeholder and skill-link bindings defined by
   ``SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE`` (including its listed Contracts + ``index.md``,
   matching ``profile.toml`` ``contracts``, ``scaffold/coding-guidelines.md``,
   and ``skills/{syspilot.contract-statistics,syspilot.migration-map,syspilot.retro}/``),
   and ``ontology/``, ``docs-build.py``, ``requirements.txt``,
   ``scaffold/model-considerations.md``, and Sphinx-Needs skills are absent.

.. vc:: Generic Role Cards, seeds, and Contracts omit Sphinx-Needs obligations
   :id: SYSP_VC_GEN_PROFILE_GENERIC_PACKAGE_2
   :status: approved
   :verifies: SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE

   Automated inspection of ``profiles/generic/actors/``, ``seeds/``, and
   ``contracts/`` confirms zero references to ``sphinx-needs``,
   ``ontology.toml``, ``needs_from_toml``, ``syspilot.impact-python``,
   ``syspilot.ontology``, ``syspilot.mece``, or ``syspilot.trace``, while
   preserving Contract-Driven Development, worktree crew execution, and
   ``{integration branch}`` / ``{release branch}`` placeholders.
