Migration Map
=============

.. req:: Generic Actor-Scoped Migration Map Skill
   :id: SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP
   :status: approved
   :implements: SYSP_US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.migration-map/SKILL.md

   ``profiles/generic/skills/syspilot.migration-map/`` shall provide an
   Actor-scoped dependency-wave, target-completion, and Migration Contract
   handoff-check skill consisting of ``SKILL.md`` (YAML frontmatter ``name:
   syspilot.migration-map``, ``description``, and ``requirements``) and pure
   Python 3 standard-library scripts ``scripts/migration_map.py`` and
   ``scripts/check_migration_contract.py``:

   - **CLI and root resolution:**
     ``python "$skill/scripts/migration_map.py" <map-json> [--project-root
     <path>] [--format {markdown,json}] [--require-done]``, defaulting project
     root to ``Path.cwd()`` (``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``);
   - **Input validation:** ``<map-json>`` shall be a JSON object with a
     non-empty ``"units"`` list where each unit defines a unique non-empty
     string ``"id"``, a string or non-empty string list ``"source"``, a string
     or non-empty string list ``"target"``, an optional string list ``"deps"``
     (default ``[]``), and an optional string or string list ``"allow_empty"``
     (default ``[]``) naming target files intentionally kept empty (such as
     ``__init__.py``, ``py.typed``, or placeholders). Every ``source``,
     ``target``, and ``allow_empty`` path shall be project-root-relative
     without escaping ``--project-root``; every ``allow_empty`` path shall
     match a declared ``target`` path of that same unit (no duplicates or
     out-of-unit paths); every ``source`` file shall exist; and duplicate
     ``id`` values, self-referential ``deps``, or unknown ``deps`` targets
     shall exit non-zero with a diagnostic on ``stderr``;
   - **Deterministic waves and disk status:** ``migration_map.py`` shall
     compute Tarjan strongly connected components (marking components of ``>=
     2`` units ``cyclic: true`` with lexically sorted member IDs), assign
     topological ``wave`` numbers (``0`` for components with no external
     dependencies, ``1 + max(dep wave)`` otherwise) ordered lexically within
     each wave, classify each unit's ``status`` across its ``target`` files in
     a byte-safe manner (``"missing"`` if any target regular file is absent,
     even when listed in ``"allow_empty"``; ``"empty"`` if all exist and at
     least one target file not listed in ``"allow_empty"`` has zero
     non-whitespace bytes; ``"done"`` if all exist and every target file
     either has non-whitespace bytes or is explicitly listed in that unit's
     ``"allow_empty"``), set ``ready: true`` iff ``status != "done"`` and
     every external dependency has ``status == "done"``, emit deterministic
     ``markdown`` or ``json`` output (``project_root``, ``summary``,
     ``batches``, ``manifest`` including sorted ``allow_empty``), and exit
     non-zero under ``--require-done`` unless every unit is ``"done"``. This
     structural status check shall be documented as distinct from behavioral
     verification;
   - **Mechanical handoff and Goal-transition check:**
     ``scripts/check_migration_contract.py`` shall run as
     ``python "$skill/scripts/check_migration_contract.py" <contract-md>
     [--project-root <path>] [--recipient <actor>]
     [--kind {handoff,consult}] [--previous <prev-contract-md> |
     --base <git-ref>]`` (stdlib-only, defaulting project root to
     ``Path.cwd()``). ``--kind handoff`` (default, covering both ``HANDOFF``
     and ``ACK``) shall verify ``**Current responsibility:**`` matches
     ``--recipient`` (when supplied) and the last ``## Handover log`` row's
     ``To Actor`` (when rows exist); ``consult`` performs no
     responsibility-transfer check. For ``## Goals``, it shall validate status
     syntax (``open``, ``reopened``, ``n/a`` with optional parenthesized
     reason, ``done @ <sha>``, ``checked @ <sha>`` where ``<sha>`` is a 7–40
     hex commit reference serving as the required evidence pointer and
     ``checked @ <sha>`` requires a non-``—`` checker). It shall not parse
     ``## Records`` tables for per-Goal evidence links. When ``--previous`` or
     ``--base`` is supplied, transitioning a Goal to ``checked @ <sha>`` shall
     require a preceding ``done @ <sha>`` (or prior ``checked @ <sha>``) state
     in the previous snapshot, never ``open`` or ``reopened``. Reopened Goals
     remain valid. Exit codes: ``0`` pass, ``1`` rule violation (diagnostics
     naming conflicting fields and corrective action), ``2`` unreadable or
     malformed input.

.. vc:: Migration map script computes deterministic waves, SCCs, status, and errors
   :id: SYSP_VC_GEN_PROFILE_GENERIC_MIGRATION_MAP_1
   :status: approved
   :verifies: SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP

   Automated tests in ``tests/test_flight_profiles.py`` verify
   ``migration_map.py`` across multi-wave DAGs, mutual-dependency cycle SCCs,
   lexical tie-breaking, ``missing`` / ``empty`` / ``done`` (including non-UTF-8
   binary target bytes), explicit per-unit ``allow_empty`` declarations (declared
   empty target allows ``done`` and ``--require-done`` exit ``0``; missing or
   undeclared empty target still blocks; out-of-unit or duplicate
   ``allow_empty`` fails with exit ``2``), ``ready`` state transitions,
   ``markdown`` and ``json`` output schemas, ``--require-done`` exit codes,
   ``Path.cwd()`` and ``--project-root`` resolution, and non-zero ``stderr``
   failures on malformed JSON, empty ``units``, duplicate/unknown/
   self-referential IDs, missing source files, and absolute or ``..``-escaping
   paths; and verify ``check_migration_contract.py`` for recipient mismatch,
   ``checked @ <sha>`` without preceding ``done @ <sha>`` (via ``--previous``
   and ``--base``), missing/invalid SHA, valid handoffs, ``reopened`` Goals,
   ``consult`` mode without transfer, exit codes ``0``/``1``/``2``, and
   diagnostics naming conflicting fields and corrective action.
