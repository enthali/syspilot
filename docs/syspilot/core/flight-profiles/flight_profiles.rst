Flight Profiles
===============

User Story
----------

.. story:: Selectable Self-Contained Flight Profiles
   :id: US_FLIGHT_PROFILES
   :status: approved
   :tracked_by: AREA_CORE

   As a project adopter, I want to select one self-contained Flight Profile from
   its card or an external path during Setup, so that my project installs only
   the roles, Contracts, skills, and optional ontology that fit its discipline.

.. ac:: Setup presents Flight Profile Cards for single-profile selection
   :id: AC_FLIGHT_PROFILES_SETUP_PRESENTS
   :status: approved
   :validates: US_FLIGHT_PROFILES

   Given a target repository starting Stage 1 Bootstrap, when Setup discovers
   available Flight Profiles from ``profiles/*/profile.toml`` (or an external
   path), then Setup presents each ``profile.md`` card, lets the User select
   one profile (defaulting to ``tool-dev``), and hands off to its
   ``setup-admin.md``.

.. ac:: Each Flight Profile is self-contained and extensible without Core edits
   :id: AC_FLIGHT_PROFILES_EXTENSIBLE_WITHOUT_CORE_EDITS
   :status: approved
   :validates: US_FLIGHT_PROFILES

   Given an external Flight Profile folder implementing the package interface,
   when Setup points to it, then Bootstrap hands off to its ``setup-admin.md``
   and records its ``flight_profile`` ID without changes to Core Bootstrap.

.. ac:: Profile skills stay scoped to the Actor folder instead of global skills
   :id: AC_FLIGHT_PROFILES_ACTOR_FOLDER_SCOPING
   :status: approved
   :validates: US_FLIGHT_PROFILES

   Given a project installed from a Flight Profile, when its profile skills are
   installed, then they live under ``<jarvis-actors-folder>/skills/`` (leaving
   ``.github/skills/`` clean), using roles link them via ``context.md``-relative
   paths, and skill Python scripts resolve the project root from ``cwd``.

Requirements
------------

.. req:: Self-Contained Flight Profile Package
   :id: REQ_FLIGHT_PROFILE_PACKAGE
   :status: approved
   :implements: US_FLIGHT_PROFILES
   :realized_by: profiles/

   Every Flight Profile (shipped under ``profiles/<id>/`` or supplied at an
   external path) shall provide a self-contained Stage 2 package without
   inheritance or multi-profile merging.

   The shipped directories under ``profiles/`` are the authoritative reference
   for package layout (``profile.toml``, ``profile.md``, ``setup-admin.md``,
   ``actors/``, ``seeds/``, ``contracts/``, ``instructions/``, ``skills/``, and
   optional ``ontology/`` and ``scaffold/``); this requirement does not
   duplicate every field inline.

.. vc:: Shipped Flight Profiles conform to the package interface
   :id: VC_FLIGHT_PROFILE_PACKAGE_SHIPPED_PROFILES
   :status: approved
   :verifies: REQ_FLIGHT_PROFILE_PACKAGE

   Inspecting every directory under ``profiles/`` confirms a non-empty
   ``profile.md``, ``setup-admin.md``, ``actors/``, ``seeds/``, ``contracts/``,
   ``instructions/``, and ``skills/`` with no inheritance or multi-profile
   merge configuration.

.. vc:: External Flight Profiles plug in without Core changes
   :id: VC_FLIGHT_PROFILE_PACKAGE_EXTERNAL_PROFILES
   :status: approved
   :verifies: REQ_FLIGHT_PROFILE_PACKAGE

   Inspecting ``profiles/bootstrap.md`` confirms discovery via
   ``profiles/*/profile.toml`` with no hardcoded profile-specific Stage 2 steps
   and acceptance of an external path conforming to the same interface.

.. req:: Single Flight Profile Selection
   :id: REQ_FLIGHT_PROFILE_SINGLE_SELECTION
   :status: approved
   :implements: US_FLIGHT_PROFILES
   :realized_by: profiles/

   At Setup, a target project shall select exactly one Flight Profile.

.. vc:: Setup enforces single Flight Profile selection
   :id: VC_FLIGHT_PROFILE_SINGLE_SELECTION_ONE_PROFILE
   :status: approved
   :verifies: REQ_FLIGHT_PROFILE_SINGLE_SELECTION

   Walkthrough confirms Setup accepts exactly one Flight Profile ID and rejects
   multi-profile merging.

.. req:: Flight Profile Manifest Matches Contracts
   :id: REQ_FLIGHT_PROFILE_MANIFEST
   :status: approved
   :implements: US_FLIGHT_PROFILES
   :realized_by: profiles/

   Each Flight Profile's ``profile.toml`` manifest shall declare
   ``schema_version = 1``, ``id``, ``title``, ``summary``,
   ``entry = "setup-admin.md"``, ``card = "profile.md"``, and ``contracts``
   matching its installable ``contracts/*.md`` files (excluding ``index.md``).

.. vc:: Profile manifest matches installable Contracts
   :id: VC_FLIGHT_PROFILE_MANIFEST_MATCHES_INSTALLABLE
   :status: approved
   :verifies: REQ_FLIGHT_PROFILE_MANIFEST

   Parsing each ``profiles/*/profile.toml`` confirms all required keys and an
   exact set match between ``contracts`` and installable ``contracts/*.md``
   (excluding ``index.md``).

.. req:: Shared Core Files Consistency Across Shipped Profiles
   :id: REQ_FLIGHT_PROFILE_SHARED_CORE
   :status: approved
   :implements: US_FLIGHT_PROFILES
   :realized_by: profiles/

   Shipped Flight Profiles shall keep declared shared Core files
   (``contracts/contract-documents.md``,
   ``instructions/syspilot.contract-handling.instructions.md``, and
   ``skills/syspilot.contract-statistics/``) byte-identical unless a Contract
   explicitly scopes a divergence.

.. vc:: Declared shared Core files remain consistent across shipped profiles
   :id: VC_FLIGHT_PROFILE_PACKAGE_SHARED_CORE_CONSISTENCY
   :status: approved
   :verifies: REQ_FLIGHT_PROFILE_SHARED_CORE

   Automated byte comparison confirms ``contracts/contract-documents.md``,
   ``instructions/syspilot.contract-handling.instructions.md``, and
   ``skills/syspilot.contract-statistics/`` are identical across
   ``profiles/tool-dev/`` and ``profiles/generic/``; any unscoped byte
   difference fails the check.

.. req:: Binary Actor-Scoped Skill Placement
   :id: REQ_ACTOR_SKILLS_PLACEMENT
   :status: approved
   :implements: US_FLIGHT_PROFILES
   :realized_by: profiles/

   Syspilot shall place each skill either in ``.github/skills/`` (when every
   Actor session needs it) or in ``<jarvis-actors-folder>/skills/<name>/``
   (default ``.jarvis/actors/skills/<name>/``, Jarvis Core ``>= 0.42.0``),
   with no profile skills in ``.github/skills/``, no selective routing, and no
   ``.syspilot/skills/`` directory.

   The reserved ``skills`` folder loads on demand via ``context.md`` instead of
   auto-surfacing in ``<available_skills>``.

.. vc:: Profile skills install under the Jarvis Actors folder without polluting workspace skills
   :id: VC_ACTOR_SKILLS_PLACEMENT_ACTORS_FOLDER
   :status: approved
   :verifies: REQ_ACTOR_SKILLS_PLACEMENT

   Both shipped ``setup-admin.md`` Contracts install profile skills exclusively
   under ``<jarvis-actors-folder>/skills/<name>/`` and install zero profile
   skills into ``.github/skills/`` or ``.syspilot/skills/``.

.. req:: Relative Markdown Links For Required Profile Skills
   :id: REQ_ACTOR_SKILLS_LINKS
   :status: approved
   :implements: US_FLIGHT_PROFILES
   :realized_by: profiles/

   Each role starter seed shall link every required profile skill for that role
   via ``[<name>]({skills relpath}/<name>/SKILL.md)`` (``../skills`` for root
   Actors, ``../../skills`` for crew Actors).

.. vc:: Role seeds link required skills with context-relative paths
   :id: VC_ACTOR_SKILLS_LINKS_ROLE_SEEDS
   :status: approved
   :verifies: REQ_ACTOR_SKILLS_LINKS

   Inspecting every single-line seed in ``profiles/*/seeds/`` confirms required
   profile skills use ``[<name>]({skills relpath}/<name>/SKILL.md)`` and roles
   that do not use a skill omit it.

.. req:: Conditional Code Spans For Optional Profile Skills
   :id: REQ_ACTOR_SKILLS_OPTIONAL_REFS
   :status: approved
   :implements: US_FLIGHT_PROFILES
   :realized_by: profiles/

   Each role starter seed shall reference any optional profile skill that an
   installation may omit as a conditional code span naming ``<name>`` and
   ``{skills relpath}/<name>/SKILL.md`` rather than a Markdown link.

   Code spans prevent dead links in ``context.md`` when optional skills are
   omitted.

.. vc:: Optional profile skills use conditional code spans without dead links
   :id: VC_ACTOR_SKILLS_OPTIONAL_REFS_CODE_SPANS
   :status: approved
   :verifies: REQ_ACTOR_SKILLS_OPTIONAL_REFS

   Inspecting every seed mentioning an optional skill confirms it uses a code
   span naming ``<name>`` and ``{skills relpath}/<name>/SKILL.md`` rather than
   a Markdown link.

.. req:: Working-Directory Root Resolution In Skill Scripts
   :id: REQ_ACTOR_SKILLS_ROOT_RESOLUTION
   :status: approved
   :implements: US_FLIGHT_PROFILES
   :realized_by: profiles/

   When a Python script shipped in a Flight Profile skill runs, it shall
   resolve the target project root from ``Path.cwd()`` (overridden by
   ``--project-root`` when supplied) rather than from ``__file__``.

.. vc:: Skill scripts resolve project root from working directory and explicit override
   :id: VC_ACTOR_SKILLS_PLACEMENT_SKILL_SCRIPTS
   :status: approved
   :verifies: REQ_ACTOR_SKILLS_ROOT_RESOLUTION

   Copying ``syspilot.impact-python``, ``syspilot.mece``, ``syspilot.trace``,
   and ``syspilot.contract-statistics`` outside the target repository and
   running each succeeds with both ``Path.cwd()`` and ``--project-root``
   without ``__file__`` ancestor traversal.

.. req:: Sibling Skill Script Discovery Order
   :id: REQ_ACTOR_SKILLS_SIBLING_LOOKUP
   :status: approved
   :implements: US_FLIGHT_PROFILES
   :realized_by: profiles/

   When a Flight Profile skill script invokes a sibling skill script, it shall
   resolve that sibling relative to its own installed skill directory before
   falling back to ``<project-root>/.github/skills/``.

.. vc:: Skill scripts locate sibling scripts locally before fallback
   :id: VC_ACTOR_SKILLS_SIBLING_LOOKUP_SKILL_SCRIPTS
   :status: approved
   :verifies: REQ_ACTOR_SKILLS_SIBLING_LOOKUP

   Running copied ``syspilot.mece`` and ``syspilot.trace`` outside the target
   repository locates the sibling ``syspilot.impact-python`` first, falling
   back to ``<project-root>/.github/skills/`` only when absent beside itself.

.. req:: Shipped Skill Frontmatter Excludes Internal Need IDs
   :id: REQ_SKILL_FRONTMATTER_CLEAN
   :status: approved
   :implements: US_FLIGHT_PROFILES
   :realized_by: profiles/

   Every ``SKILL.md`` shipped under ``profiles/`` or mirrored under
   ``.github/skills/`` shall omit ``requirements`` and ``design`` metadata keys
   and any internal Syspilot requirement or design IDs (as YAML keys or values)
   from its YAML frontmatter (without restricting valid metadata or skill-body
   examples).

   Traceability remains in ``docs/syspilot/`` specifications rather than in
   skill files installed into adopting projects.

.. vc:: Shipped skill frontmatter contains no internal Need IDs
   :id: VC_SKILL_FRONTMATTER_NO_IDS
   :status: approved
   :verifies: REQ_SKILL_FRONTMATTER_CLEAN

   Automated structural checks parse YAML frontmatter (not skill-body prose or
   examples) for every ``SKILL.md`` under ``profiles/`` and ``.github/skills/``
   and reject ``requirements`` or ``design`` keys as well as internal
   ``REQ_``/``DES_`` IDs used as YAML keys or values.
