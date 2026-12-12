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
   ontology-free Role Cards, Contracts (including an optional Migration
   Contract), starter memory seeds, and Actor-scoped helper skills without
   requiring a Python, ``uv``, Sphinx-Needs, or ontology Setup gate.

.. ac:: Generic profile supplies a complete ontology-free CDD package
   :id: SYSP_AC_PROFILE_GENERIC_1
   :status: approved
   :validates: SYSP_US_PROFILE_GENERIC

   Given ``profiles/generic/``, when inspected or installed by Setup, then it
   supplies the complete ontology-free package defined by
   ``SYSP_REQ_PROFILE_GENERIC_PACKAGE`` — including the optional Migration
   Contract (``SYSP_REQ_PROFILE_GENERIC_MIGRATION``) and Actor-scoped
   ``syspilot.contract-statistics`` and ``syspilot.migration-map`` skills
   (``SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP``) — with no ``ontology/``, no
   Sphinx-Needs build files, and no Sphinx-Needs skills.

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

.. ac:: Generic Migration Contract and migration-map skill guide behavioral-oracle ports
   :id: SYSP_AC_PROFILE_GENERIC_4
   :status: approved
   :validates: SYSP_US_PROFILE_GENERIC

   Given a repository adopting ``generic`` with ``migration.md`` installed,
   when a crew executes ``docs/changes/migration-<name>.md``, then ``Research``
   assesses feasibility, ``Tester`` establishes and later runs a mechanical
   behavioral oracle against the original system, ``Architect`` and
   ``Developer`` plan and port units in dependency-wave order via
   ``syspilot.migration-map``, ``Quality`` reviews parity and evidence, and
   ``User`` controls ``Contract release``, scope/divergence escalations, and
   ``User validation and approval``.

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
     CDD method, roles, Contracts including optional ``migration.md``,
     Actor-scoped skills ``syspilot.contract-statistics`` and
     ``syspilot.migration-map``, prerequisites, and boundaries, noting that
     Setup requires no Python or SDD toolchain while Actor-scoped helper
     scripts use standard-library Python 3 when invoked);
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
     ``{role card path}``, ``{contract registry path}`` (``Project Manager``),
     and ``{coding guidelines path}`` (``Developer``, ``Tester``, ``Quality``)
     for repository files, plus ``context.md``-relative Markdown links into
     shared ``<jarvis-actors-folder>/skills/`` via ``{skills relpath}``
     (``../skills`` for root Actors, ``../../skills`` for crew Actors):
     ``[syspilot.contract-statistics]({skills relpath}/syspilot.contract-statistics/SKILL.md)``
     in ``Project Manager``, and
     ``[syspilot.migration-map]({skills relpath}/syspilot.migration-map/SKILL.md)``
     in ``Architect``, ``Developer``, and ``Quality``;
   - ``contracts/`` with ``index.md`` preamble and 5 flat ontology-free
     Contracts (``contract-documents.md``, ``change.md``, ``release.md``,
     ``process-change.md``, and ``migration.md`` per
     ``SYSP_REQ_PROFILE_GENERIC_MIGRATION``), with ``{integration branch}`` in
     ``change.md``, ``release.md``, and ``migration.md``, and
     ``{release branch}`` in ``release.md``;
   - ``instructions/syspilot.contract-handling.instructions.md``;
   - ``scaffold/`` containing ``coding-guidelines.md`` and
     ``model-considerations.md`` (no ``docs-build.py`` or
     ``requirements.txt``);
   - ``skills/`` containing ``syspilot.contract-statistics/`` and
     ``syspilot.migration-map/`` (``SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP``)
     with working-directory root resolution
     (``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``), and no ``ontology/`` directory.

.. vc:: Generic package layout is self-contained and free of Sphinx-Needs assets
   :id: SYSP_VC_PROFILE_GENERIC_PACKAGE_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_PACKAGE

   ``profiles/generic/`` satisfies the complete file inventory and single-line
   seed placeholder and skill-link bindings defined by
   ``SYSP_REQ_PROFILE_GENERIC_PACKAGE`` (including 5 Contracts + ``index.md``
   and ``skills/{syspilot.contract-statistics,syspilot.migration-map}/``), and
   ``ontology/``, ``docs-build.py``, ``requirements.txt``, and Sphinx-Needs
   skills are absent.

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
     ``release.md``, ``process-change.md``, and ``migration.md`` optional,
     substituting ``{integration branch}`` in ``change.md``, ``release.md``,
     and ``migration.md``, and ``{release branch}`` in ``release.md``), and
     optional ``scaffold/model-considerations.md``;
   - it shall install ``docs/<Project name> Actors/``, ``docs/<Project name>
     Contracts/``, ``.github/instructions/syspilot.contract-handling.instructions.md``,
     ``.syspilot/LICENSE`` (plus ``.syspilot/NOTICE`` if present),
     ``.syspilot/stats/`` (ignored in ``.gitignore``), all profile skills from
     ``skills/`` under ``<jarvis-actors-folder>/skills/`` (zero profile skills
     in ``.github/skills/``), and ``.syspilot/project.toml`` recording
     ``flight_profile = "generic"``, ``release_branch``,
     ``integration_branch``, ``project_name``, ``source_repo``,
     ``source_tag``, ``source_commit``, and ``installed_contracts``;
   - it shall create or reuse the 3 root Actors (``Project Manager``,
     ``Research``, root ``Admin``), the 6 worktree crew Actors (``Role@Crew1``),
     and the Jarvis Resource Mutex resources (``Crew1``,
     ``{integration branch}``, ``{release branch}``, ``release-slot``), writing
     each created Actor's rendered single-line seed per
     ``SYSP_REQ_PROFILE_GENERIC_PACKAGE`` into its ``context.md`` while
     preserving pre-existing Actors' memory (replacing a Bootstrap-created
     ``Admin``'s temporary Bootstrap context with the rendered ``generic``
     ``Admin`` seed once ``docs/<Project name> Actors/Admin.md`` is installed,
     while a pre-existing ``Admin`` applies the deferred role-card self-check
     without overwriting existing memory);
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

.. vc:: Generic Setup persists profile metadata and Actor-scoped skills
   :id: SYSP_VC_PROFILE_GENERIC_SETUP_2
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_SETUP

   ``profiles/generic/setup-admin.md`` records ``flight_profile = "generic"``
   in ``.syspilot/project.toml``, offers optional ``migration.md`` with
   ``{integration branch}`` substitution, installs all ``generic`` profile
   skills under ``<jarvis-actors-folder>/skills/`` (leaving ``.github/skills/``
   free of profile skills), installs ``.syspilot/LICENSE`` (plus conditional
   ``NOTICE``), and creates the 3 root + 6 ``Role@Crew1`` Actors with rendered
   seeds matching ``SYSP_REQ_PROFILE_GENERIC_PACKAGE``.

.. vc:: Generic Setup handoff matches ontology-free completion
   :id: SYSP_VC_PROFILE_GENERIC_SETUP_3
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_SETUP

   ``profiles/generic/setup-admin.md`` integrates into ``{integration branch}``
   before sending ``Installation complete, welcome to this project`` to
   ``Project Manager`` with ``flight_profile = "generic"``, confirmed
   branches, and installed Contracts, and without an ontology-fit prompt.

.. req:: Generic Optional Migration Contract
   :id: SYSP_REQ_PROFILE_GENERIC_MIGRATION
   :status: approved
   :implements: SYSP_US_PROFILE_GENERIC
   :realized_by: profiles/generic/contracts/migration.md

   ``profiles/generic/contracts/migration.md`` shall define an optional,
   ontology-free two-part Migration Contract (``SYSP_REQ_CONTRACT_TWO_PART``)
   for porting an existing program, library, or service to a target stack using
   the original system as behavioral oracle:

   - **Part 1** shall define applicability, ``Project Manager`` process
     ownership, default concrete instance path
     ``docs/changes/migration-<name>.md``, feature-branch execution from
     ``{integration branch}`` inside ``<repo>.worktrees/<crew>`` under a
     ``Project Manager``-held crew lock (with root ``Project Manager`` and root
     ``Research`` reading and committing the Contract in the assigned crew
     worktree while leaving the main checkout on ``{integration branch}``),
     squash integration into ``{integration branch}`` at closure, and shared
     Contract rules from ``contract-documents.md``;
   - **Gates and escalations** shall use two fixed ``User``-owned gates —
     ``Contract release`` before artifact work starts and ``User validation and
     approval`` before closure — and require immediate blocker escalation to
     ``Project Manager`` for a ``User`` decision whenever ``Research``'s
     feasibility verdict is not ``migrate``, source capabilities would be
     dropped outside approved ``Intent And Outcome``, or unapproved behavioral
     divergences from the original system arise;
   - **Part 2** (``Canonical Migration Contract Template``) shall carry header
     fields (``Status``, ``Process``, ``Assigned crew``, ``Process owner``,
     ``Current responsibility``, ``Current blocker``, ``Created``, and
     ``Operation Mode``), ``Handover log``, ``Resources``, ``Intent And
     Outcome`` (source baseline, target stack, external interface boundary,
     approved intentional drops, observable parity outcome), a single-owner
     ``Artifacts, Ownership And Process Gates`` table with zero owner names in
     section headings, and closure including ``syspilot.contract-statistics``:
     ``Intent and outcome``, ``Version control``, and ``Closure decision``
     (``Project Manager``); ``Contract release`` and ``User validation and
     approval`` (``User``); tailorable ``Infrastructure impact`` (``Admin``);
     ``Feasibility assessment`` with source census, portable-test inventory,
     rough effort band, drop check, and verdict ``migrate`` / ``build oracle
     first`` / ``do not migrate`` (``Research``); ``Behavioral oracle`` with a
     byte-capable differential harness proven to pass on the original and fail
     on at least one intentional defect, plus approved divergences (``Tester``);
     ``Target architecture and migration map`` with target layout, library and
     construct translation policy, and ``syspilot.migration-map`` batch waves
     (``Architect``); ``Incremental port and parity verification`` in wave
     order with clean build, oracle runs, zero unresolved stub/deferred
     markers, and all units ``done`` in ``syspilot.migration-map``
     (``Developer``); tailorable ``User-facing documentation`` (``Technical
     Writer``); ``Acceptance verification`` running black-box differential,
     edge-case, and full-suite checks (``Tester``); and ``Quality review``
     (``Quality``).

.. vc:: Generic Migration Contract obeys two-part structure and behavioral-oracle flow
   :id: SYSP_VC_PROFILE_GENERIC_MIGRATION_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_MIGRATION

   Automated structural checks verify that
   ``profiles/generic/contracts/migration.md`` is ontology-free, contains Part
   1 rules and a Part 2 ``# Migration Contract: {NAME}`` template with
   ``**Process:**``, ``**Assigned crew:**``, ``## Handover log``,
   ``## Resources``, ``{integration branch}``, ``Contract release``,
   ``User validation and approval``, ``syspilot.contract-statistics``, and zero
   role names in Part 2 section headings; and a recorded adversarial scenario
   walkthrough verifies handoff and blocker behavior for happy-path parity,
   non-``migrate`` feasibility or unapproved drops, defective-port oracle
   rejection, cyclic dependency batches, and unapproved behavioral divergence.

.. req:: Generic Actor-Scoped Migration Map Skill
   :id: SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP
   :status: approved
   :implements: SYSP_US_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.migration-map/SKILL.md

   ``profiles/generic/skills/syspilot.migration-map/`` shall provide an
   Actor-scoped dependency-wave and target-completion skill consisting of
   ``SKILL.md`` (YAML frontmatter ``name: syspilot.migration-map``,
   ``description``, and ``requirements``) and pure Python 3 standard-library
   ``scripts/migration_map.py``:

   - **CLI and root resolution:**
     ``python "$skill/scripts/migration_map.py" <map-json> [--project-root
     <path>] [--format {markdown,json}] [--require-done]``, defaulting project
     root to ``Path.cwd()`` (``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``);
   - **Input validation:** ``<map-json>`` shall be a JSON object with a
     non-empty ``"units"`` list where each unit defines a unique non-empty
     string ``"id"``, a string or non-empty string list ``"source"``, a string
     or non-empty string list ``"target"``, and an optional string list
     ``"deps"`` (default ``[]``). Every ``source`` and ``target`` path shall
     be project-root-relative without escaping ``--project-root``, every
     ``source`` file shall exist, and duplicate ``id`` values, self-referential
     ``deps``, or unknown ``deps`` targets shall exit non-zero with a
     diagnostic on ``stderr``;
   - **Deterministic waves and disk status:** ``migration_map.py`` shall
     compute Tarjan strongly connected components (marking components of ``>=
     2`` units ``cyclic: true`` with lexically sorted member IDs), assign
     topological ``wave`` numbers (``0`` for components with no external
     dependencies, ``1 + max(dep wave)`` otherwise) ordered lexically within
     each wave, classify each unit's ``status`` across its ``target`` files in
     a byte-safe manner (``"missing"`` if any target regular file is absent,
     ``"empty"`` if all exist and at least one has zero non-whitespace bytes,
     ``"done"`` if all exist with non-whitespace bytes), set ``ready: true``
     iff ``status != "done"`` and every external dependency has ``status ==
     "done"``, emit deterministic ``markdown`` or ``json`` output
     (``project_root``, ``summary``, ``batches``, ``manifest``), and exit
     non-zero under ``--require-done`` unless every unit is ``"done"``.

.. vc:: Migration map script computes deterministic waves, SCCs, status, and errors
   :id: SYSP_VC_PROFILE_GENERIC_MIGRATION_MAP_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP

   Automated tests in ``tests/test_flight_profiles.py`` verify
   ``migration_map.py`` across multi-wave DAGs, mutual-dependency cycle SCCs,
   lexical tie-breaking, ``missing`` / ``empty`` / ``done`` (including non-UTF-8
   binary target bytes) and ``ready`` state transitions, ``markdown`` and
   ``json`` output schemas, ``--require-done`` exit codes, ``Path.cwd()`` and
   ``--project-root`` resolution, and non-zero ``stderr`` failures on malformed
   JSON, empty ``units``, duplicate/unknown/self-referential IDs, missing
   source files, and absolute or ``..``-escaping paths.
