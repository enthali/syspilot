Contract Statistics
===================

Figures describe usage, not quality or value; they stay in the local record
outside the Contract and never replace Contract evidence.

User Story
----------

.. story:: Record What A Contract Cost
   :id: US_GEN_CONTRACT_STATISTICS
   :status: approved
   :priority: optional
   :tags: skill, statistics, contract
   :tracked_by: AREA_GENERIC

   As a User directing Syspilot, I want each finished Contract's per-actor
   credit use and running time recorded, so that Contract cost and effort can
   be compared from evidence rather than rebuilt by hand.

.. ac:: A finished Contract has a usage record
   :id: AC_GEN_CONTRACT_STATISTICS_FINISHED_USAGE
   :status: approved
   :validates: US_GEN_CONTRACT_STATISTICS

   Given a Contract has finished, when Project Manager closes it, then a local
   record shows each participating actor's credits and running time within the
   Contract window.

Requirements
------------

.. req:: Contract Statistics Skill Attribution
   :id: REQ_GEN_CONTRACT_STATISTICS_SKILL
   :status: approved
   :implements: US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/skills/syspilot.contract-statistics/scripts/contract_stats.py

   Given a Contract name, ``syspilot.contract-statistics`` shall read the local
   Copilot session store read-only and attribute each model call inside the
   Contract window to the Actor named in the session summary (preserving
   worktree-qualified ``<Role>@<worktree>`` names).

   For a Release Contract, figures cover the release Contract itself rather
   than the Changes inside it.

.. vc:: Explicit times produce the validated figures
   :id: VC_GEN_CONTRACT_STATISTICS_SKILL_EXPLICIT_TIMES
   :status: approved
   :verifies: REQ_GEN_CONTRACT_STATISTICS_SKILL

   Against ``ontology-example``-era data for ``2026-11-16 22:03:00Z`` to
   ``2026-11-16 22:12:00Z``, the skill reports ``79`` calls and ``158.4`` AIU.

.. req:: Contract Statistics Window Selection
   :id: REQ_GEN_CONTRACT_STATISTICS_SKILL_WINDOW
   :status: approved
   :implements: US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/skills/syspilot.contract-statistics/scripts/contract_stats.py

   Unless overridden by explicit start or end times, the skill shall start the
   window at the first commit (across all branches, following renames) whose
   Contract file shows the User's start gate row and end the window when the
   skill runs at checkout.

   Consolidated Contracts match ``Intent & Release`` or ``Release start``
   checked by ``User`` with ``checked @ <sha>``; legacy records match
   ``Contract release`` or ``Release start`` with ``approved``. Commit
   messages, later Goals, and re-releases never start a window.

.. vc:: The window start is found from the gate, not from a message
   :id: VC_GEN_CONTRACT_STATISTICS_SKILL_WINDOW_START
   :status: approved
   :verifies: REQ_GEN_CONTRACT_STATISTICS_SKILL_WINDOW

   Consolidated and legacy Change and Release histories select the first
   committed User start gate (including across renames); open/done Goals,
   checked non-start Goals, and re-releases never start the window.

.. req:: Contract Statistics Repository Worktree Matching
   :id: REQ_GEN_CONTRACT_STATISTICS_SKILL_WORKTREES
   :status: approved
   :implements: US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/skills/syspilot.contract-statistics/scripts/contract_stats.py

   The skill shall match a session to the target repository when its normalized
   ``cwd`` is the main checkout (first entry of
   ``git worktree list --porcelain``, falling back to ``--repo``), an active
   linked worktree reported by Git, or inside ``<repo>.worktrees/<worktree>``
   at a path-segment boundary.

   Path-segment matching keeps historical removed worktrees while excluding
   prefix-sharing siblings such as ``<repo>-other`` and
   ``<repo>.worktrees-other``.

   Before matching, the skill shall resolve symbolic links in the stored
   ``cwd``, so that a link in the path of a checkout, such as a temporary
   folder, does not hide its sessions. Links in the existing part of the path
   of a removed worktree are resolved the same way.

.. vc:: Sessions in repository worktrees are included and unrelated siblings excluded
   :id: VC_GEN_CONTRACT_STATISTICS_SKILL_SESSIONS_REPOSITORY
   :status: approved
   :verifies: REQ_GEN_CONTRACT_STATISTICS_SKILL_WORKTREES

   Given main-checkout, active linked worktree, removed
   ``<repo>.worktrees/<worktree>``, and prefix-sharing sibling sessions, the
   skill includes all repository and worktree Actor sessions (preserving
   ``<Role>@<worktree>``) and excludes every unrelated sibling.

.. vc:: Sessions stored under a symbolic link are found
   :id: VC_GEN_CONTRACT_STATISTICS_SKILL_SESSIONS_LINKED_PATH
   :status: approved
   :verifies: REQ_GEN_CONTRACT_STATISTICS_SKILL_WORKTREES

   Given a session store whose main-checkout and removed
   ``<repo>.worktrees/<worktree>`` sessions name the repository through a
   symbolic link, the skill includes both sessions and still excludes sessions
   of other directories.

.. req:: Contract Statistics Crew Filtering
   :id: REQ_GEN_CONTRACT_STATISTICS_SKILL_CREW
   :status: approved
   :implements: US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/skills/syspilot.contract-statistics/scripts/contract_stats.py

   When ``--crew <name>`` is passed or the newest committed Contract file
   declares ``**Assigned crew:** <name>`` (ignoring ``{...}`` placeholders and
   ``none``), the skill shall restrict sessions to the main checkout, active
   worktrees named ``<name>`` (case-insensitive), and
   ``<repo>.worktrees/<name>`` at a path-segment boundary unless
   ``--all-crews`` is passed.

   When neither flag nor ``Assigned crew`` is present (or ``--start`` is given
   without a located Contract file), filtering falls back to all repository
   worktrees.

.. vc:: Crew filtering isolates the assigned crew while retaining root Actors and historical fallback
   :id: VC_GEN_CONTRACT_STATISTICS_SKILL_CREW_FILTERING
   :status: approved
   :verifies: REQ_GEN_CONTRACT_STATISTICS_SKILL_CREW

   For parallel ``Crew1``/``Crew2``/``Crew10`` and main-checkout sessions,
   both auto-detected ``**Assigned crew:** Crew1`` and ``--crew Crew1`` keep
   main-checkout and ``Crew1`` sessions (including removed ``Crew1``
   worktrees) while excluding ``Crew2`` and ``Crew10``; ``--all-crews`` or
   absent ``Assigned crew`` includes all repository worktrees.

.. req:: Contract Statistics Input Validation And Failure
   :id: REQ_GEN_CONTRACT_STATISTICS_SKILL_ERRORS
   :status: approved
   :implements: US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/skills/syspilot.contract-statistics/scripts/contract_stats.py

   If the Contract name is not a plain file name, ``--crew`` and
   ``--all-crews`` conflict, a crew name contains path separators, ``@``,
   whitespace, or ``..``, the session store is missing, no start gate or
   ``--start`` exists, or the filtered window has no usage, then the skill
   shall exit non-zero naming the cause without writing a record.

.. vc:: Missing or invalid inputs fail without a record
   :id: VC_GEN_CONTRACT_STATISTICS_SKILL_MISSING_INVALID
   :status: approved
   :verifies: REQ_GEN_CONTRACT_STATISTICS_SKILL_ERRORS

   Each invalid Contract name, conflicting ``--crew``/``--all-crews``, invalid
   crew name, missing session store, absent start gate without ``--start``, and
   empty window exits non-zero naming the cause and leaves ``.syspilot/stats/``
   untouched.

.. req:: Contract Statistics Record Tables
   :id: REQ_GEN_CONTRACT_STATISTICS_RECORD
   :status: approved
   :implements: US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/skills/syspilot.contract-statistics/SKILL.md

   The skill shall write ``.syspilot/stats/<contract>-stat.md`` containing the
   header metadata, usage table, and activity table with total rows and one
   summary line under each table.

   ``SKILL.md`` is the authoritative source for exact header fields and table
   columns; this requirement does not duplicate them inline.

.. vc:: The record holds the header, tables, totals, and summary lines
   :id: VC_GEN_CONTRACT_STATISTICS_RECORD_HOLDS_HEADER
   :status: approved
   :verifies: REQ_GEN_CONTRACT_STATISTICS_RECORD

   Inspecting a generated record confirms header fields (including crew filter
   source), usage and activity tables with total rows, and one summary line
   under each table matching ``SKILL.md``.

.. req:: Contract Statistics AIU Phase Split
   :id: REQ_GEN_CONTRACT_STATISTICS_RECORD_PHASE
   :status: approved
   :implements: US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/skills/syspilot.contract-statistics/SKILL.md

   The statistics record shall split AIU before and from the first commit
   assigning ``Quality`` (including ``Quality@<crew>``) as
   ``Current responsibility``, collapsing to one phase otherwise or on explicit
   start.

.. vc:: The record splits AIU around first Quality responsibility
   :id: VC_GEN_CONTRACT_STATISTICS_AIU_QUALITY_SPLIT
   :status: approved
   :verifies: REQ_GEN_CONTRACT_STATISTICS_RECORD_PHASE

   Records with ``Quality`` or ``Quality@<crew>`` handoff show pre-/from-
   Quality AIU totals; runs without Quality or with explicit start show one
   phase.

.. req:: Contract Statistics Scope And Limits
   :id: REQ_GEN_CONTRACT_STATISTICS_RECORD_LIMITS
   :status: approved
   :implements: US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/skills/syspilot.contract-statistics/SKILL.md

   The statistics record shall state active session scope, concurrent in-scope
   inclusion, unavailable per-Actor commit/tool metrics, and that figures
   measure usage rather than work quality.

.. vc:: The record discloses scope and session-store limits
   :id: VC_GEN_CONTRACT_STATISTICS_RECORD_LIMITS_DISCLOSES_SCOPE
   :status: approved
   :verifies: REQ_GEN_CONTRACT_STATISTICS_RECORD_LIMITS

   Inspecting a generated record confirms active scope, concurrent in-scope
   inclusion, missing commit/tool metrics, and usage-not-quality disclaimer.

.. req:: Contract Statistics At Closure
   :id: REQ_GEN_CONTRACT_STATISTICS_CLOSURE
   :status: approved
   :implements: US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/contracts/change.md

   The closure Goal of the Change and Release Contracts in
   ``profiles/generic/contracts/`` shall require ``Project Manager`` to run
   ``syspilot.contract-statistics`` at checkout after validation, keeping usage
   figures in the local record rather than in the Contract or a separate Goal.

.. vc:: Closure Goals require statistics at checkout
   :id: VC_GEN_CONTRACT_STATISTICS_CLOSURE_GOALS_REQUIRE
   :status: approved
   :verifies: REQ_GEN_CONTRACT_STATISTICS_CLOSURE

   The Change and Release Contracts in ``profiles/generic/contracts/`` require
   statistics at closure with no separate statistics Goal or figures field.

.. req:: Setup Prepares Contract Statistics
   :id: REQ_GEN_SETUP_STATISTICS
   :status: approved
   :implements: US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/setup-admin.md

   Setup shall install ``syspilot.contract-statistics`` under
   ``<jarvis-actors-folder>/skills/`` (``REQ_ACTOR_SKILLS_PLACEMENT``), create
   ``.syspilot/stats/``, and add that folder to ``.gitignore`` additively
   without overwriting existing lines, duplicating entries, or triggering the
   ignored-destination blocker.

.. vc:: Setup prepares the ignored statistics folder
   :id: VC_GEN_SETUP_STATISTICS_PREPARES_IGNORED
   :status: approved
   :verifies: REQ_GEN_SETUP_STATISTICS

   A fresh Setup installs the skill and creates ``.syspilot/stats/`` with its
   ``.gitignore`` entry; a repeat run or pre-existing entry makes no edit and
   preserves all other ``.gitignore`` lines.
