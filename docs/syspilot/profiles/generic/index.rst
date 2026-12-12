Generic Profile (``generic``)
=============================

User Story
----------

.. story:: Generic Ontology-Free Flight Profile
   :id: SYSP_US_PROFILE_GENERIC
   :status: approved
   :tracked_by: ROOT_SYSPILOT

   As a project adopter running Contract-Driven Development without
   Sphinx-Needs (for example audits, reports, migrations, or general
   repositories), I want a ``generic`` Flight Profile that installs
   ontology-free Role Cards, Contracts, starter memory seeds, and Contract
   statistics without requiring Python, ``uv``, Sphinx-Needs, or an ontology.

.. ac:: Generic profile supplies a complete ontology-free CDD package
   :id: SYSP_AC_PROFILE_GENERIC_1
   :status: approved
   :validates: SYSP_US_PROFILE_GENERIC

   Given ``profiles/generic/``, when inspected or installed by Setup, then it
   supplies ``profile.toml``, ``profile.md``, ``setup-admin.md``, 8
   ontology-free Role Cards in ``actors/``, 8 single-line memory seeds in
   ``seeds/``, 4 flat ontology-free Contracts plus ``index.md`` in
   ``contracts/``, ``instructions/``, ``scaffold/`` (``coding-guidelines.md``
   and ``model-considerations.md``), and ``skills/syspilot.contract-statistics/``
   with no ``ontology/``, no Sphinx-Needs build files, and no Sphinx-Needs
   skills.

.. ac:: Generic Setup completes without Python, uv, Sphinx-Needs, or ontology gates
   :id: SYSP_AC_PROFILE_GENERIC_2
   :status: approved
   :validates: SYSP_US_PROFILE_GENERIC

   Given a target repository selecting ``generic`` during Bootstrap, when
   ``Admin`` runs ``profiles/generic/setup-admin.md``, then Setup requires no
   Python, ``uv``, ``.venv``, ``docs/conf.py``, or ontology check/installation,
   writes ``flight_profile = "generic"`` in ``.syspilot/project.toml``, and
   hands off to ``Project Manager`` without an ontology-fit prompt.

.. ac:: Generic Role Cards and Contracts contain no Sphinx-Needs obligations
   :id: SYSP_AC_PROFILE_GENERIC_3
   :status: approved
   :validates: SYSP_US_PROFILE_GENERIC

   Given installed ``generic`` Role Cards and Contracts, when reviewed, then
   they require Contract-Driven Development (explicit scope, affected
   artifacts, verification, quality review, and handover commits) without
   referencing Sphinx-Needs, ``doc`` Needs, ``ontology.toml``, or
   ``impact-python`` / ``mece`` / ``trace`` skills.

Requirements
------------

.. req:: Generic Flight Profile Package
   :id: SYSP_REQ_PROFILE_GENERIC_PACKAGE
   :status: approved
   :implements: SYSP_US_PROFILE_GENERIC
   :realized_by: profiles/generic/profile.toml

   ``profiles/generic/`` shall be a self-contained Flight Profile for
   ontology-free Contract-Driven Development. It shall contain:

   - ``profile.toml`` (``id = "generic"``, ``title = "Generic"``,
     ``entry = "setup-admin.md"``, ``card = "profile.md"``) and ``profile.md``
     (Flight Profile Card stating intended use, prime examples, ontology-free
     CDD method, roles, Contracts, skills, prerequisites, and boundaries);
   - ``setup-admin.md`` realizing the lean Stage 2 Admin Setup
     (``SYSP_REQ_PROFILE_GENERIC_SETUP``);
   - ``actors/`` with ``index.md`` and 8 neutral, ontology-free Role Cards
     (``Project Manager``, ``Architect``, ``Developer``, ``Tester``,
     ``Technical Writer``, ``Quality``, ``Research``, ``Admin``) that omit
     Sphinx-Needs, ``ontology.toml``, ``doc`` Needs, and Needs-graph skills
     while preserving Syspilot's Contract ownership, worktree crew execution,
     and coding-guidelines discipline;
   - ``seeds/`` with one single-line starter memory seed per Role Card plus
     ``index.md``, binding project-root-relative code spans
     ``{role card path}``, ``{contract registry path}`` (Project Manager), and
     ``{coding guidelines path}`` (Developer, Tester, Quality) for repository
     files, plus the ``context.md``-relative Markdown link
     ``[syspilot.contract-statistics]({skills relpath}/syspilot.contract-statistics/SKILL.md)``
     (``{skills relpath}`` = ``../skills`` for root ``Project Manager``;
     read-only reference to shared ``<jarvis-actors-folder>/skills/``) for
     Project Manager;
   - ``contracts/`` with ``index.md`` preamble and 4 flat Contracts
     (``contract-documents.md``, ontology-free ``change.md``, ``release.md``,
     ``process-change.md``) with ``{integration branch}`` and
     ``{release branch}`` placeholders in ``change.md`` and ``release.md``;
   - ``instructions/syspilot.contract-handling.instructions.md``;
   - ``scaffold/`` containing ``coding-guidelines.md`` and
     ``model-considerations.md`` (no ``docs-build.py`` or
     ``requirements.txt``);
   - ``skills/`` containing only ``syspilot.contract-statistics/`` with
     working-directory root resolution (``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``),
     and no ``ontology/`` directory.

.. vc:: Generic package layout is self-contained and free of Sphinx-Needs assets
   :id: SYSP_VC_PROFILE_GENERIC_PACKAGE_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_PACKAGE

   ``profiles/generic/`` contains valid ``profile.toml``, ``profile.md``,
   ``setup-admin.md``, 8 Role Cards, 8 single-line seeds + ``index.md``,
   4 flat Contracts + ``index.md``, instruction file, 2 scaffold files, and
   only ``skills/syspilot.contract-statistics/``; ``ontology/``,
   ``docs-build.py``, ``requirements.txt``, and Sphinx-Needs skills are absent.

.. vc:: Generic Role Cards, seeds, and Contracts omit Sphinx-Needs obligations
   :id: SYSP_VC_PROFILE_GENERIC_PACKAGE_2
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_PACKAGE

   Automated inspection of ``profiles/generic/actors/``, ``seeds/``, and
   ``contracts/`` confirms zero references to ``sphinx-needs``,
   ``ontology.toml``, ``needs_from_toml``, ``syspilot.impact-python``,
   ``syspilot.ontology``, ``syspilot.mece``, or ``syspilot.trace``, while
   preserving Contract-Driven Development, worktree crew execution, and
   ``{integration branch}`` / ``{release branch}`` placeholders.

.. req:: Generic Profile Lean Stage 2 Admin Setup
   :id: SYSP_REQ_PROFILE_GENERIC_SETUP
   :status: approved
   :implements: SYSP_US_PROFILE_GENERIC
   :realized_by: profiles/generic/setup-admin.md

   ``profiles/generic/setup-admin.md`` shall continue from the Bootstrap
   record ``.syspilot/setup-contract.md`` (reading the pinned commit and
   ``flight_profile = "generic"``) and execute a lean, ontology-free Stage 2
   Setup:

   - it shall require no Python, ``uv``, Sphinx-Needs, ``.venv``,
     ``docs/conf.py``, or ontology check, installation, or documentation build
     gate;
   - it shall confirm the target project name (with the same validation rules
     as Core Setup), branch topology (``{release branch}``,
     ``{integration branch}``, default ``Crew1``), coding-guidelines source
     (preserve existing or install ``scaffold/coding-guidelines.md``),
     selected Contracts (``contract-documents.md`` + ``change.md`` mandatory;
     ``release.md`` and ``process-change.md`` optional), and optional
     ``scaffold/model-considerations.md``;
   - it shall install ``docs/<Project name> Actors/``, ``docs/<Project name>
     Contracts/``, ``.github/instructions/syspilot.contract-handling.instructions.md``,
     ``.syspilot/LICENSE`` (plus ``.syspilot/NOTICE`` if present),
     ``.syspilot/stats/`` (ignored in ``.gitignore``),
     ``<jarvis-actors-folder>/skills/syspilot.contract-statistics/`` (zero
     profile skills in ``.github/skills/``), and ``.syspilot/project.toml``
     recording ``flight_profile = "generic"``, ``release_branch``,
     ``integration_branch``, ``project_name``, ``source_repo``,
     ``source_tag``, ``source_commit``, and ``installed_contracts``;
   - it shall create or reuse the 3 root Actors (``Project Manager``,
     ``Research``, root ``Admin``), the 6 worktree crew Actors (``Role@Crew1``),
     and the Jarvis Resource Mutex resources (``Crew1``,
     ``{integration branch}``, ``{release branch}``, ``release-slot``), writing
     each created Actor's rendered single-line seed into its ``context.md``
     while preserving pre-existing Actors' memory (replacing a
     Bootstrap-created ``Admin``'s temporary Bootstrap context with the
     rendered ``generic`` ``Admin`` seed once ``docs/<Project name>
     Actors/Admin.md`` is installed, while a pre-existing ``Admin`` applies the
     deferred role-card self-check without overwriting existing memory);
   - it shall verify its mandatory gates (Discovery, Source, Installation,
     Actors) with recorded evidence, persist ``verified`` in both
     ``.syspilot/setup-admin-contract.md`` and ``.syspilot/project.toml``
     (``baseline_status = "verified"``) and verify agreement before integration
     and handoff, integrate into ``{integration branch}`` (leaving
     ``{release branch}`` untouched when distinct), sync ``Crew1``, and hand
     off to ``Project Manager`` with
     ``Installation complete, welcome to this project``, naming the profile
     (``generic``), branches, and installed Contracts, with no ontology-fit
     prompt.

.. vc:: Generic Setup omits Python, uv, Sphinx-Needs, and ontology steps
   :id: SYSP_VC_PROFILE_GENERIC_SETUP_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_SETUP

   ``profiles/generic/setup-admin.md`` contains no Python, ``uv``,
   ``sphinx-build``, ``docs-build.py``, ``.venv``, ``docs/conf.py``, or
   ontology check/installation step, and its verification table omits a
   Sphinx-Needs Documentation gate.

.. vc:: Generic Setup persists profile metadata and Actor-scoped statistics skill
   :id: SYSP_VC_PROFILE_GENERIC_SETUP_2
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_SETUP

   ``profiles/generic/setup-admin.md`` records ``flight_profile = "generic"``
   in ``.syspilot/project.toml``, installs ``syspilot.contract-statistics``
   under ``<jarvis-actors-folder>/skills/`` (leaving ``.github/skills/`` free
   of profile skills), installs ``.syspilot/LICENSE`` (plus conditional
   ``NOTICE``), and creates the 3 root + 6 ``Role@Crew1`` Actors with rendered
   seeds (including ``[syspilot.contract-statistics](../skills/syspilot.contract-statistics/SKILL.md)``
   in root ``Project Manager``'s ``context.md``).

.. vc:: Generic Setup handoff matches ontology-free completion
   :id: SYSP_VC_PROFILE_GENERIC_SETUP_3
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_SETUP

   ``profiles/generic/setup-admin.md`` integrates into ``{integration branch}``
   before sending ``Installation complete, welcome to this project`` to
   ``Project Manager`` with ``flight_profile = "generic"``, confirmed
   branches, and installed Contracts, and without an ontology-fit prompt.
