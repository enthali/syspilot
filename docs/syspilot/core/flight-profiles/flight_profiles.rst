Flight Profiles
===============

User Story
----------

.. story:: Selectable Self-Contained Flight Profiles
   :id: US_FLIGHT_PROFILES
   :status: approved
   :tracked_by: AREA_CORE

   As a project adopter choosing Syspilot for a repository, I want to pick one
   self-contained Flight Profile from its Flight Profile Card during Setup
   (or supply an external profile path) so that my project receives only the
   roles, Contracts, skills, and optional ontology that fit its discipline
   without coupling to unrelated tools or polluting every Actor session with
   unused skills.

.. ac:: Setup presents Flight Profile Cards for single-profile selection
   :id: AC_FLIGHT_PROFILES_1
   :status: approved
   :validates: US_FLIGHT_PROFILES

   Given a target repository starting Stage 1 Bootstrap, when Setup discovers
   available Flight Profiles from ``profiles/*/profile.toml`` (or an external
   profile path), then each profile's ``profile.md`` Flight Profile Card is
   presented so the User selects exactly one Flight Profile (defaulting to
   ``tool-dev``) and Setup hands off to that profile's ``setup-admin.md``.

.. ac:: Each Flight Profile is self-contained and extensible without Core edits
   :id: AC_FLIGHT_PROFILES_2
   :status: approved
   :validates: US_FLIGHT_PROFILES

   Given a new or external Flight Profile folder implementing the Flight
   Profile package interface, when Setup points to it, then Bootstrap hands
   off to its ``setup-admin.md`` and records its ``flight_profile`` ID without
   requiring changes to Core Bootstrap.

.. ac:: Profile skills stay scoped to the Actor folder instead of global skills
   :id: AC_FLIGHT_PROFILES_3
   :status: approved
   :validates: US_FLIGHT_PROFILES

   Given a target project installed from a Flight Profile, when its profile
   skills are installed, then they live under ``<jarvis-actors-folder>/skills/``
   rather than ``.github/skills/``, roles that use them reference them from
   their starter ``context.md`` via ``context.md``-relative Markdown links
   (``../skills/<name>/SKILL.md`` for root Actors and
   ``../../skills/<name>/SKILL.md`` for crew Actors), and skill Python scripts
   resolve the project root from the working directory rather than their own
   file path.

Requirements
------------

.. req:: Self-Contained Flight Profile Package Interface
   :id: REQ_FLIGHT_PROFILE_PACKAGE
   :status: approved
   :implements: US_FLIGHT_PROFILES
   :realized_by: profiles/

   Every Flight Profile shall be a self-contained directory (shipped under
   ``profiles/<id>/`` or provided at an external local directory or repository
   path) that owns everything installed from Setup Stage 2 onward without
   inheritance or multi-profile merging at Setup:

   - ``profile.toml``: machine-readable manifest with ``schema_version = 1``,
     ``id`` (matching the folder name for shipped profiles), ``title``,
     ``summary``, ``entry = "setup-admin.md"``, ``card = "profile.md"``, and
     ``contracts`` listing the profile's installable Contract filenames in
     ``contracts/`` (excluding ``index.md``);
   - ``profile.md``: human-readable Flight Profile Card stating the intended
     domain, prime examples, methodology and ontology posture, included roles,
     Contracts, and skills, prerequisites, and boundaries;
   - ``setup-admin.md``: the profile's Stage 2 Admin Setup Contract, which
     records ``flight_profile = "<id>"`` in ``.syspilot/project.toml``;
   - ``actors/``: public role cards (one file per role, plus ``index.md``)
     whose role cards are copied 1:1 into ``docs/<Project name> Actors/``
     alongside a generated ``index.md``;
   - ``seeds/``: single-line starter memory templates read at Actor creation
     and never installed into the target repository;
   - ``contracts/``: flat installable Contract processes (plus ``index.md``
     preamble) copied into ``docs/<Project name> Contracts/``;
   - ``instructions/``: workspace instruction files (including
     ``syspilot.contract-handling.instructions.md``) copied into
     ``.github/instructions/``;
   - ``skills/``: profile skills installed once into
     ``<jarvis-actors-folder>/skills/<name>/`` (default
     ``.jarvis/actors/skills/<name>/``);
   - optional ``ontology/`` (``ontology.toml`` and ``ontology.md``) and
     optional ``scaffold/`` (profile-specific starter files such as
     ``coding-guidelines.md`` and build/dependency files).

   A target project selects exactly one Flight Profile at Setup. Shipped
   profiles remain independent clone-and-own packages; an automated repository
   consistency check shall verify that declared shared Core files
   (``contracts/contract-documents.md``,
   ``instructions/syspilot.contract-handling.instructions.md``, and
   ``skills/syspilot.contract-statistics/``) stay identical across shipped
   profiles unless a Contract explicitly scopes a divergence.

.. vc:: Shipped Flight Profiles conform to the package interface
   :id: VC_FLIGHT_PROFILE_PACKAGE_1
   :status: approved
   :verifies: REQ_FLIGHT_PROFILE_PACKAGE

   Every directory under ``profiles/`` contains a valid ``profile.toml``
   (``schema_version = 1``, ``id``, ``title``, ``summary``, ``entry``,
   ``card``, and ``contracts`` matching its installable ``contracts/*.md``
   files), a non-empty ``profile.md`` Flight Profile Card,
   ``setup-admin.md``, ``actors/``, ``seeds/``, ``contracts/``,
   ``instructions/``, and ``skills/``.

.. vc:: External Flight Profiles plug in without Core changes
   :id: VC_FLIGHT_PROFILE_PACKAGE_2
   :status: approved
   :verifies: REQ_FLIGHT_PROFILE_PACKAGE

   ``profiles/bootstrap.md`` discovers shipped profiles from
   ``profiles/*/profile.toml`` without hardcoding profile-specific Stage 2
   steps and accepts an external profile path conforming to the same manifest
   and entry contract.

.. vc:: Declared shared Core files remain consistent across shipped profiles
   :id: VC_FLIGHT_PROFILE_PACKAGE_3
   :status: approved
   :verifies: REQ_FLIGHT_PROFILE_PACKAGE

   Automated verification confirms that ``contracts/contract-documents.md``,
   ``instructions/syspilot.contract-handling.instructions.md``, and
   ``skills/syspilot.contract-statistics/`` are byte-identical across
   ``profiles/tool-dev/`` and ``profiles/generic/``.

.. req:: KISS Actor-Scoped Skill Placement And Working-Directory Root Resolution
   :id: REQ_ACTOR_SKILLS_PLACEMENT
   :status: approved
   :implements: US_FLIGHT_PROFILES
   :realized_by: profiles/

   Syspilot shall keep skill placement binary and simple (KISS): either a
   skill is workspace-wide in ``.github/skills/`` (only when every Actor
   session needs it) or it is Actor-scoped under
   ``<jarvis-actors-folder>/skills/<name>/`` (default
   ``.jarvis/actors/skills/<name>/``), with no selective multi-actor routing
   machinery and no separate ``.syspilot/skills/`` directory.

   Flight Profile skills shall install once under
   ``<jarvis-actors-folder>/skills/<name>/`` (Jarvis Core ``>= 0.42.0`` shared
   Actor-Skills directory, where ``skills`` is reserved from Actor creation and
   skills are loaded on demand via ``context.md`` rather than auto-surfaced in
   ``<available_skills>``) so ``.github/skills/`` receives no profile skills
   and unrelated Actor sessions are not polluted. Each role that uses a profile
   skill shall reference it on its single-line starter seed (written to
   ``actor.yaml`` ``summary`` and ``context.md``) via a ``context.md``-relative
   Markdown link ``[<name>]({skills relpath}/<name>/SKILL.md)``, where
   ``{skills relpath}`` expands to ``../skills`` for root Actors
   (``<jarvis-actors-folder>/<Role>/context.md``) and ``../../skills`` for
   worktree crew Actors (``<jarvis-actors-folder>/<Crew>/<Role>/context.md``),
   resolving identically across default ``.jarvis/actors``,
   ``<repo>.worktrees/<Crew>`` sessions, and external
   ``jarvis.actors.folder`` repositories without absolute paths. An optional
   profile skill that an installation may omit shall be referenced conditionally
   as a code span naming ``<name>`` and ``{skills relpath}/<name>/SKILL.md``
   instead of a Markdown link, so ``context.md`` never contains a dead link when
   that optional skill is absent.

   Every Python script shipped inside a Flight Profile skill shall resolve the
   target project root from the current working directory (``Path.cwd()``),
   with an optional ``--project-root`` CLI override, rather than from its own
   file location (``__file__``). Skills that call sibling skill scripts
   (``syspilot.mece`` and ``syspilot.trace`` calling
   ``syspilot.impact-python``) shall locate the sibling script relative to
   their own installed skill directory first, with fallback to
   ``<project-root>/.github/skills/``, so scripts work identically whether
   installed under ``<jarvis-actors-folder>/skills/``, an external
   ``actor-context`` repository, or ``.github/skills/``.

.. vc:: Profile skills install under the Jarvis Actors folder without polluting workspace skills
   :id: VC_ACTOR_SKILLS_PLACEMENT_1
   :status: approved
   :verifies: REQ_ACTOR_SKILLS_PLACEMENT

   Both shipped ``setup-admin.md`` Contracts install profile skills under
   ``<jarvis-actors-folder>/skills/<name>/``, install zero profile skills into
   ``.github/skills/``, and render single-line role seeds with
   ``context.md``-relative Markdown links (``../skills/<name>/SKILL.md`` for
   root Actors and ``../../skills/<name>/SKILL.md`` for crew Actors) for
   required profile skills, and conditional code-span references for optional
   profile skills that an installation may omit, only for roles that use those
   skills.

.. vc:: Skill scripts resolve project root from working directory and explicit override
   :id: VC_ACTOR_SKILLS_PLACEMENT_2
   :status: approved
   :verifies: REQ_ACTOR_SKILLS_PLACEMENT

   Automated tests copying ``syspilot.impact-python``, ``syspilot.mece``,
   ``syspilot.trace``, and ``syspilot.contract-statistics`` to a directory
   outside the target repository (simulating ``.jarvis/actors/skills/`` or an
   external ``actor-context`` repo) verify that each script resolves the
   target repository from ``Path.cwd()`` and from ``--project-root`` without
   relying on ``__file__`` ancestor traversal into the repository.
