Migration Map
=============

``profiles/generic/skills/syspilot.migration-map/`` ships ``SKILL.md``
(frontmatter ``name: syspilot.migration-map`` and ``description``) plus pure
stdlib Python 3 scripts ``scripts/migration_map.py``
and ``scripts/check_migration_contract.py``. Structural disk status is distinct
from behavioral verification.

.. req:: Migration Map Input Validation And CLI
   :id: REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.migration-map/SKILL.md

   When ``scripts/migration_map.py <map-json> [--project-root <path>]
   [--format {markdown,json}] [--require-done]`` runs (defaulting root to
   ``Path.cwd()`` per ``REQ_ACTOR_SKILLS_PLACEMENT``), it shall validate that
   ``units`` is non-empty with unique IDs, existing root-relative ``source``
   files, root-relative ``target`` paths, valid optional ``deps``, and
   per-unit non-duplicate ``allow_empty`` entries matching declared targets,
   exiting non-zero on ``stderr`` otherwise.

.. vc:: Migration map validates input schema and project-root paths
   :id: VC_GEN_PROFILE_GENERIC_MIGRATION_MAP_VALIDATES_INPUT
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP

   Automated tests confirm ``Path.cwd()`` and ``--project-root`` resolution and
   non-zero ``stderr`` exits on malformed JSON, empty ``units``, duplicate/
   unknown/self-referential IDs, missing source files, absolute or ``..``-
   escaping paths, and duplicate or out-of-unit ``allow_empty`` entries.

.. req:: Migration Map Deterministic Waves And Disk Status
   :id: REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP_WAVES
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.migration-map/SKILL.md

   Given a valid map, ``migration_map.py`` shall compute deterministic Tarjan
   SCC waves, byte-safe target status (``missing``, ``empty`` unless in
   ``allow_empty``, ``done``), and ``ready`` flags, emitting ``markdown`` or
   ``json`` output.

   ``profiles/generic/skills/syspilot.migration-map/SKILL.md`` owns the exact
   JSON schema and sorting rules; this requirement does not duplicate them
   inline.

.. vc:: Migration map computes deterministic waves, SCCs, status, and ready flags
   :id: VC_GEN_PROFILE_GENERIC_MIGRATION_MAP_WAVES_COMPUTES_DETERMINISTIC
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP_WAVES

   Automated tests confirm multi-wave DAGs, cycle SCCs, lexical tie-breaking,
   byte-safe ``missing``/``empty``/``done`` (including non-UTF-8 bytes and
   ``allow_empty``), ``ready`` transitions, and ``markdown``/``json`` schemas.

.. req:: Migration Map Require-Done Exit Gate
   :id: REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP_REQUIRE_DONE
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.migration-map/SKILL.md

   Where ``--require-done`` is passed, ``migration_map.py`` shall exit non-zero
   unless every unit has status ``done``.

.. vc:: Migration map require-done exits non-zero on incomplete units
   :id: VC_GEN_PROFILE_GENERIC_MIGRATION_MAP_INCOMPLETE_EXIT
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP_REQUIRE_DONE

   Running with ``--require-done`` exits ``0`` when all units are ``done`` and
   non-zero when any unit is ``missing`` or undeclared ``empty``.

.. req:: Migration Contract Handoff Consistency Check
   :id: REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP_CONTRACT
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.migration-map/SKILL.md

   In ``handoff`` mode, ``scripts/check_migration_contract.py`` shall verify
   ``Current responsibility`` matches ``--recipient`` and the last
   ``Handover log`` ``To Actor`` (skipping transfer checks in ``consult``
   mode).

.. vc:: Migration Contract checker enforces handoff consistency
   :id: VC_GEN_PROFILE_GENERIC_MIGRATION_MAP_CONTRACT_HANDOFF
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP_CONTRACT

   Automated tests verify recipient mismatch detection, valid handoffs,
   ``consult`` mode skipping transfer checks, and exit codes ``0``/``1``/``2``
   with diagnostics naming conflicting fields.

.. req:: Migration Contract Goal Transition Check
   :id: REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP_TRANSITIONS
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.migration-map/SKILL.md

   ``scripts/check_migration_contract.py`` shall validate Goal status syntax
   (7–40 hex SHA on ``done``/``checked``; non-``—`` checker on ``checked``; no
   ``Records`` parsing) and require prior ``done @ <sha>`` or
   ``checked @ <sha>`` before transitioning to ``checked @ <sha>``.

.. vc:: Migration Contract checker enforces Goal syntax and transitions
   :id: VC_GEN_PROFILE_GENERIC_MIGRATION_MAP_TRANSITIONS_CONTRACT_CHECKER
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP_TRANSITIONS

   Automated tests verify missing/invalid SHAs, ``checked @ <sha>`` without
   prior ``done @ <sha>`` (via ``--previous`` and ``--base``), and valid
   ``reopened`` Goals.
