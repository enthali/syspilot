Flight Profiles
===============

.. story:: Selectable Self-Contained Flight Profiles
   :id: SYSP_US_FLIGHT_PROFILES
   :status: approved
   :tracked_by: ROOT_SYSPILOT

   As a project adopter choosing Syspilot for a repository, I want to pick one
   self-contained Flight Profile from its Flight Profile Card during Setup
   (or supply an external profile path) so that my project receives only the
   roles, Contracts, skills, and optional ontology that fit its discipline
   without coupling to unrelated tools or polluting every Actor session with
   unused skills.

.. ac:: Setup presents Flight Profile Cards for single-profile selection
   :id: SYSP_AC_FLIGHT_PROFILES_1
   :status: approved
   :validates: SYSP_US_FLIGHT_PROFILES

   Given a target repository starting Stage 1 Bootstrap, when Setup discovers
   available Flight Profiles from ``profiles/*/profile.toml`` (or an external
   profile path), then each profile's ``profile.md`` Flight Profile Card is
   presented so the User selects exactly one Flight Profile (defaulting to
   ``tool-dev``) and Setup hands off to that profile's ``setup-admin.md``.

.. ac:: Each Flight Profile is self-contained and extensible without Core edits
   :id: SYSP_AC_FLIGHT_PROFILES_2
   :status: approved
   :validates: SYSP_US_FLIGHT_PROFILES

   Given a new or external Flight Profile folder implementing the Flight
   Profile package interface, when Setup points to it, then Bootstrap hands
   off to its ``setup-admin.md`` and records its ``flight_profile`` ID without
   requiring changes to Core Bootstrap.

.. ac:: Profile skills stay scoped to the Actor folder instead of global skills
   :id: SYSP_AC_FLIGHT_PROFILES_3
   :status: approved
   :validates: SYSP_US_FLIGHT_PROFILES

   Given a target project installed from a Flight Profile, when its profile
   skills are installed, then they live under ``<jarvis-actors-folder>/skills/``
   rather than ``.github/skills/``, roles that use them reference them from
   their starter ``context.md`` via ``context.md``-relative Markdown links
   (``../skills/<name>/SKILL.md`` for root Actors and
   ``../../skills/<name>/SKILL.md`` for crew Actors), and skill Python scripts
   resolve the project root from the working directory rather than their own
   file path.
