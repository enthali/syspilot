Tool Development Profile (``tool-dev``)
=======================================

User Story
----------

.. story:: Tool Development Flight Profile With Sphinx-Needs
   :id: US_TD_PROFILE_TOOL_DEV
   :status: approved
   :tracked_by: AREA_TOOL_DEV

   As a project adopter building developer tools, VS Code extensions, CLI
   utilities, or libraries with Specification-Driven Development, I want a
   default ``tool-dev`` Flight Profile that installs project-owned Role Cards,
   Contracts, starter memory seeds, a Sphinx-Needs ontology and build
   scaffold, and Actor-scoped analysis, statistics, and Retrospective skills
   so my team can run traceable Changes and Releases from day one.

.. ac:: Setup creates usable Actors and a building documentation
   :id: AC_TD_SETUP_USABLE_ACTORS_DOCS
   :status: approved
   :validates: US_TD_PROFILE_TOOL_DEV

   Given a pristine project (possibly with pre-existing Actors), when Setup
   completes, then root Actors (``Project Manager``, ``Research@Lab``,
   ``Admin``) and ``Crew1`` (six ``Role@Crew1`` Actors) are created via Jarvis
   with Resource Mutex declarations, pre-existing Actors stay unchanged, Actor
   directories have worktree-aware ignore handling, starter ``context.md``
   links resolve, and docs build with zero warnings and zero source-project
   assets.

.. ac:: Setup claims only what its Goal evidence shows
   :id: AC_TD_SETUP_GOAL_EVIDENCE
   :status: approved
   :validates: US_TD_PROFILE_TOOL_DEV

   Given incomplete Actor discovery or a warning in the Tool Development docs
   build, when Admin checks baseline readiness, then the baseline remains
   unverified, the Contract blocks with a named blocker, and no handoff to
   ``Project Manager`` occurs.

.. ac:: Tool Development profile supplies a complete self-contained SDD package
   :id: AC_TD_PROFILE_TOOL_DEV_SDD_PACKAGE
   :status: approved
   :validates: US_TD_PROFILE_TOOL_DEV

   Given ``profiles/tool-dev/``, when inspected or installed by Setup, then it
   supplies ``profile.toml``, ``profile.md``, ``setup-admin.md``, 8 Role Cards
   in ``actors/``, 8 single-line memory seeds in ``seeds/``, 5 flat Contracts
   plus ``index.md`` in ``contracts/``, ``instructions/``, ``ontology/``,
   ``scaffold/``, and Actor-Skills in ``skills/``
   (``REQ_TD_PROFILE_TOOL_DEV_PACKAGE``,
   ``REQ_TD_PROFILE_TOOL_DEV_RETRO``,
   ``REQ_TD_PARALLEL_INTEGRATION_SKILL``,
   ``REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK``,
   ``REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING``,
   ``REQ_TD_NAMING_CONVENTIONS_SKILL``,
   ``REQ_TD_ROOT_CAUSE_SKILL``,
   ``REQ_MODEL_CONSIDERATIONS``) with no remaining ``docs/Example */``
   directories in the repository.

.. ac:: Tool Development profile includes a working Sphinx-Needs ontology
   :id: AC_TD_PROFILE_TOOL_DEV_SPHINX_ONTOLOGY
   :status: approved
   :validates: US_TD_PROFILE_TOOL_DEV

   Given ``profiles/tool-dev/ontology/``, when installed into a target project
   without an existing ontology, then ``ontology.toml`` defines the eight-type
   SDD ontology (including ``area``, ``design`` and ``details``) and ``ontology.md``
   renders cleanly under a strict Sphinx build with zero warnings.

.. ac:: Tool Development profile scopes its skills to the relevant roles
   :id: AC_TD_PROFILE_TOOL_DEV_ROLE_SKILL_SCOPING
   :status: approved
   :validates: US_TD_PROFILE_TOOL_DEV

   Given a target project installed with ``tool-dev``, when skills are
   installed into ``<jarvis-actors-folder>/skills/``, then root
   ``Project Manager`` links
   ``[syspilot.contract-statistics](../skills/syspilot.contract-statistics/SKILL.md)``,
   ``[syspilot.retro](../skills/syspilot.retro/SKILL.md)``
   (``REQ_TD_PROFILE_TOOL_DEV_RETRO``), and
   ``[syspilot.parallel-change-integration](../skills/syspilot.parallel-change-integration/SKILL.md)``
   (``REQ_TD_PARALLEL_INTEGRATION_SKILL``), and
   ``[syspilot.root-cause](../skills/syspilot.root-cause/SKILL.md)``
   (``REQ_TD_ROOT_CAUSE_SKILL``),
   ``Architect@<Crew>`` links
   ``syspilot.impact-python``, ``syspilot.ontology``, ``syspilot.mece``,
   ``syspilot.trace``, ``syspilot.need-authoring``,
   ``syspilot.naming-conventions``, and ``syspilot.root-cause`` via
   ``../../skills/<name>/SKILL.md``, ``Developer@<Crew>`` links
   ``syspilot.root-cause`` via ``../../skills/<name>/SKILL.md``, ``Quality@<Crew>``
   links ``syspilot.mece``, ``syspilot.trace``, ``syspilot.need-authoring``,
   and ``syspilot.naming-conventions``
   (plus conditional optional ``syspilot.needs-check`` code-span reference)
   via ``../../skills/<name>/SKILL.md`` for linked skills, ``Tester@<Crew>``
   conditionally references optional ``syspilot.needs-check`` as a code span
   (avoiding dead links when omitted), and ``.github/skills/`` receives no
   profile skills.

Requirements
------------

.. req:: Tool Development Flight Profile Package
   :id: REQ_TD_PROFILE_TOOL_DEV_PACKAGE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/profile.toml

   ``profiles/tool-dev/`` shall ship a self-contained Sphinx-Needs Flight
   Profile containing ``profile.toml``, ``profile.md``, ``setup-admin.md``,
   ``actors/`` (8 neutral role cards + ``index.md``), ``seeds/`` (8
   single-line seeds + ``index.md`` with ``{skills relpath}`` Markdown links
   for required skills and conditional code spans for optional
   ``syspilot.needs-check``), ``contracts/`` (6 flat two-part Contracts +
   ``index.md``), ``instructions/syspilot.contract-handling.instructions.md``,
   ``scaffold/`` (``docs-build.py``, ``requirements.txt``,
   ``coding-guidelines.md``), and ``skills/`` (Actor-Skills).

   ``profiles/tool-dev/profile.toml`` and its sibling directories are the
   single source for the exact file list; this requirement does not duplicate
   role-by-role descriptions owned by the linked skill and role Requirements.

.. vc:: Tool Development package layout, seeds, and neutral content are complete
   :id: VC_TD_PROFILE_TOOL_DEV_PACKAGE_LAYOUT_SEEDS
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_PACKAGE

   ``profiles/tool-dev/`` contains the required manifest (including the
   ``contracts`` inventory), Flight Profile Card,
   ``setup-admin.md``, 8 neutral Role Cards, 8 single-line seeds with exact
   placeholder and skill-link bindings, the listed flat Contracts + ``index.md``,
   instruction file, 3 scaffold files, and Actor-Skills in ``skills/`` per
   ``REQ_TD_PROFILE_TOOL_DEV_PACKAGE``; the former ``docs/Example */``
   directories are absent.

.. vc:: Tool Development skills and seeds obey Actor-scoped placement
   :id: VC_TD_PROFILE_TOOL_DEV_PACKAGE_SKILL_PLACEMENT
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_PACKAGE

   ``profiles/tool-dev/setup-admin.md`` installs the shipped skills per
   ``REQ_TD_PROFILE_TOOL_DEV_PACKAGE`` into
   ``<jarvis-actors-folder>/skills/<name>/``, installs zero profile skills into
   ``.github/skills/``, and renders role seeds with ``context.md``-relative
   Markdown links (``../skills/<name>/SKILL.md`` for root ``Project Manager``
   and ``../../skills/<name>/SKILL.md`` for ``Architect@<Crew>``,
   ``Developer@<Crew>``, and ``Quality@<Crew>``) for required profile skills
   only; optional
   ``syspilot.needs-check`` is referenced conditionally as a code span in
   ``Quality@<Crew>`` and ``Tester@<Crew>`` seeds (using
   ``../../skills/<name>/SKILL.md``) so no dead Markdown link appears when
   omitted.
