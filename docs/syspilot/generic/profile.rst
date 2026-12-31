Generic Profile (``generic``)
=============================

User Story
----------

.. story:: Generic Ontology-Free Flight Profile
   :id: US_GEN_PROFILE_GENERIC
   :status: approved
   :tracked_by: AREA_GENERIC

   As a project adopter running Contract-Driven Development without
   Sphinx-Needs, I want a ``generic`` Flight Profile, so that my project gets
   ontology-free roles, Contracts, seeds, and helper skills with no Python,
   ``uv``, Sphinx-Needs, or ontology Setup gate.

.. ac:: Generic profile supplies a complete ontology-free CDD package
   :id: AC_GEN_PROFILE_GENERIC_CDD_PACKAGE
   :status: approved
   :validates: US_GEN_PROFILE_GENERIC

   Given ``profiles/generic/``, when inspected or installed, then it delivers
   the ontology-free package (``REQ_GEN_PROFILE_GENERIC_PACKAGE``) including
   optional ``migration.md`` and Actor-scoped skills with no ``ontology/``,
   Sphinx-Needs build files, or Sphinx-Needs skills.

.. ac:: Generic Setup completes without Python, uv, Sphinx-Needs, or ontology gates
   :id: AC_GEN_PROFILE_GENERIC_NO_SDD_GATES
   :status: approved
   :validates: US_GEN_PROFILE_GENERIC

   Given a target repository selecting ``generic``, when Admin runs
   ``profiles/generic/setup-admin.md``, then Setup runs with no Python, ``uv``,
   ``.venv``, ``docs/conf.py``, or ontology gate, writes
   ``flight_profile = "generic"``, and hands off to ``Project Manager``.

.. ac:: Generic Role Cards and Contracts contain no Sphinx-Needs obligations
   :id: AC_GEN_PROFILE_GENERIC_ROLE_CARDS
   :status: approved
   :validates: US_GEN_PROFILE_GENERIC

   Given installed ``generic`` Role Cards and Contracts, when reviewed, then
   they require CDD without referencing Sphinx-Needs, ``doc`` Needs,
   ``ontology.toml``, or ``impact-python``/``mece``/``trace`` skills.

.. ac:: Generic Migration Contract and migration-map skill guide behavioral-oracle ports
   :id: AC_GEN_PROFILE_GENERIC_MIGRATION_ORACLE_PORTS
   :status: approved
   :validates: US_GEN_PROFILE_GENERIC

   Given ``generic`` with ``migration.md`` installed, when a crew executes a
   migration, then ``Architect`` assesses feasibility, ``Tester`` builds and
   runs a behavioral oracle, ``Architect``/``Developer`` port waves via
   ``syspilot.migration-map``, ``Quality`` reviews parity, and ``User``
   controls ``Intent & Release``, scope/divergence, and ``User Validation``.

Requirements
------------

.. req:: Generic Flight Profile Package
   :id: REQ_GEN_PROFILE_GENERIC_PACKAGE
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/profile.toml

   ``profiles/generic/`` shall provide a self-contained ontology-free Flight
   Profile package with no ``ontology/``, ``docs-build.py``,
   ``requirements.txt``, ``scaffold/model-considerations.md``, or Sphinx-Needs
   skills.

   ``profiles/generic/profile.toml`` and its shipped directory layout are the
   authoritative source for the exact package inventory; this requirement does
   not duplicate them inline.

.. vc:: Generic package layout is self-contained and free of Sphinx-Needs assets
   :id: VC_GEN_PROFILE_GENERIC_PACKAGE_LAYOUT_FREE
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_PACKAGE

   Inspecting ``profiles/generic/`` confirms ``profile.toml`` matches
   ``contracts/*.md`` and ``ontology/``, ``docs-build.py``,
   ``requirements.txt``, ``scaffold/model-considerations.md``, and Sphinx-Needs
   skills are absent.

.. req:: Generic Seeds Bind Relative Paths And Skill Links
   :id: REQ_GEN_PROFILE_GENERIC_SEEDS
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/seeds/

   Each single-line starter seed in ``profiles/generic/seeds/`` shall bind
   role-specific project-root-relative paths and ``{skills relpath}`` Markdown
   links (``contract-statistics``, ``retro``,
   ``parallel-change-integration``, and ``root-cause`` for ``Project Manager``;
   ``migration-map`` and ``root-cause`` for ``Architect`` and ``Developer``;
   ``migration-map`` for ``Quality``).

.. vc:: Generic seeds bind required placeholders and relative skill links
   :id: VC_GEN_PROFILE_GENERIC_SEEDS_PLACEHOLDERS_LINKS
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_SEEDS

   Inspecting every file in ``profiles/generic/seeds/`` confirms single-line
   format, project-root-relative path placeholders, and role-scoped
   ``{skills relpath}`` links resolving under ``<jarvis-actors-folder>/skills/``.

.. req:: Generic Profile Omits Sphinx-Needs Obligations
   :id: REQ_GEN_PROFILE_GENERIC_NO_SDD
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/actors/

   ``profiles/generic/`` Role Cards, seeds, and Contracts shall contain zero
   Sphinx-Needs, ``ontology.toml``, or Needs-graph skill obligations while
   preserving CDD, worktree crew execution, and branch placeholders.

.. vc:: Generic Role Cards, seeds, and Contracts omit Sphinx-Needs obligations
   :id: VC_GEN_PROFILE_GENERIC_PACKAGE_ROLE_CARDS
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_NO_SDD

   Scanning ``profiles/generic/actors/``, ``seeds/``, and ``contracts/`` finds
   zero references to ``sphinx-needs``, ``ontology.toml``, ``needs_from_toml``,
   ``syspilot.impact-python``, ``syspilot.ontology``, ``syspilot.mece``, or
   ``syspilot.trace`` while preserving CDD, crew execution, and branch
   placeholders.
