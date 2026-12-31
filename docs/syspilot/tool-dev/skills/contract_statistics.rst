Contract Statistics
===================

User Story
----------

.. story:: Record What A Contract Cost
   :id: US_TD_CONTRACT_STATISTICS
   :status: approved
   :priority: optional
   :tags: skill, statistics, contract
   :tracked_by: AREA_TOOL_DEV

   **As** a User directing Syspilot,
   **I want** the actors' credit use and running time recorded for each
   finished Contract,
   **so that** the cost and effort of Contracts can be compared with evidence
   and discussed, instead of rebuilt by hand from the local session store.

   **Context:**

   The figures describe usage, not quality or value. They are recorded outside
   the Contract and do not replace its evidence.

.. ac:: A finished Contract has a usage record
   :id: AC_TD_CONTRACT_STATISTICS_FINISHED_USAGE
   :status: approved
   :validates: US_TD_CONTRACT_STATISTICS

   Given a Contract has finished,
   When the Project Manager closes it,
   Then a record shows for each participating actor the credits used and the
   time run within the Contract's window, and a project that runs Syspilot has
   the means to produce it.

Requirements
------------

.. req:: Contract Statistics Skill
   :id: REQ_TD_CONTRACT_STATISTICS_SKILL
   :status: approved
   :implements: US_TD_CONTRACT_STATISTICS
   :realized_by: profiles/tool-dev/skills/syspilot.contract-statistics/scripts/contract_stats.py

   When invoked with a plain Contract name at checkout,
   ``syspilot.contract-statistics`` shall read the local Copilot session store
   read-only and attribute usage to matching repository sessions (main
   checkout, active Git worktrees, and path-segment-bounded
   ``<repo>.worktrees/<worktree>``, excluding unrelated siblings, with symbolic
   links in the stored session path resolved) within the
   Contract window (first committed User start gate across branches/renames to
   invocation time, or explicit start/end overrides).

   For a Release Contract, figures cover the release Contract itself, not
   included Changes. ``scripts/contract_stats.py`` is the single source for
   exact CLI options and parsing rules.

.. vc:: The window start is found from the gate, not from a message
   :id: VC_TD_CONTRACT_STATISTICS_SKILL_WINDOW_START
   :status: approved
   :verifies: REQ_TD_CONTRACT_STATISTICS_SKILL

   Consolidated and legacy Change and Release records select the first
   committed User start gate, including after a move. Open or done Goals,
   checked non-start Goals and re-release do not start a window.

.. vc:: Explicit times produce the validated figures
   :id: VC_TD_CONTRACT_STATISTICS_SKILL_EXPLICIT_TIMES
   :status: approved
   :verifies: REQ_TD_CONTRACT_STATISTICS_SKILL

   For ``ontology-example``-era data, the start 2026-11-16 22:03:00Z and end
   2026-11-16 22:12:00Z give 79 calls and 158.4 AIU, the figures the Project
   Manager validated against the session store.

.. vc:: Sessions in repository worktrees are included and unrelated siblings excluded
   :id: VC_TD_CONTRACT_STATISTICS_SKILL_SESSIONS_REPOSITORY
   :status: approved
   :verifies: REQ_TD_CONTRACT_STATISTICS_SKILL

   For a session store containing main-checkout sessions, active Git worktree
   sessions (reported by ``git worktree list --porcelain``), historical
   ``<repo>.worktrees/<worktree>`` sessions whose worktree was removed, and
   unrelated sibling-repository sessions (including prefix-sharing names such
   as ``<repo>-other`` and ``<repo>.worktrees-other``), the skill attributes
   all main-checkout and worktree Actor sessions (including ``<Role>@<worktree>``
   names) to the usage and activity tables and excludes all unrelated sibling
   sessions.

.. vc:: Sessions stored under a symbolic link are found
   :id: VC_TD_CONTRACT_STATISTICS_SKILL_SESSIONS_LINKED_PATH
   :status: approved
   :verifies: REQ_TD_CONTRACT_STATISTICS_SKILL

   For a session store whose main-checkout and removed
   ``<repo>.worktrees/<worktree>`` sessions name the repository through a
   symbolic link, the skill attributes both sessions and still excludes
   sessions of other directories.

.. req:: Contract Statistics Crew Filter Precedence
   :id: REQ_TD_CONTRACT_STATISTICS_CREW_FILTER
   :status: approved
   :implements: US_TD_CONTRACT_STATISTICS
   :realized_by: profiles/tool-dev/skills/syspilot.contract-statistics/scripts/contract_stats.py

   When filtering sessions by crew, ``syspilot.contract-statistics`` shall
   apply precedence strictly as: ``--all-crews`` disables filtering across all
   repository worktrees; explicit ``--crew <name>`` overrides the Contract
   header's ``**Assigned crew:** <name>``; and the header field applies only
   when neither flag is passed (retaining main-checkout root sessions and
   matching ``<name>`` case-insensitively on a path-segment boundary).

.. vc:: Crew filtering isolates the assigned crew while retaining root Actors and historical fallback
   :id: VC_TD_CONTRACT_STATISTICS_SKILL_CREW_FILTERING
   :status: approved
   :verifies: REQ_TD_CONTRACT_STATISTICS_CREW_FILTER

   For parallel worktree sessions (such as ``Crew1`` and ``Crew2``) and
   main-checkout root Actor sessions within the same window: automatic
   detection of ``**Assigned crew:** Crew1`` and explicit ``--crew Crew1`` each
   include main-checkout sessions and ``Crew1`` sessions (active Git worktree
   named ``Crew1`` and ``<repo>.worktrees/Crew1``, including removed ``Crew1``
   worktrees) while excluding ``Crew2`` and prefix-sharing ``Crew10`` sessions;
   ``--all-crews`` and Contracts without ``Assigned crew`` include all
   repository worktrees; and ``--crew`` combined with ``--all-crews`` or a
   non-plain crew name exits non-zero without writing a record.

.. req:: Contract Statistics Input And Empty-Window Errors
   :id: REQ_TD_CONTRACT_STATISTICS_ERRORS
   :status: approved
   :implements: US_TD_CONTRACT_STATISTICS
   :realized_by: profiles/tool-dev/skills/syspilot.contract-statistics/scripts/contract_stats.py

   If the session store is missing, arguments are invalid or conflicting
   (non-plain Contract or crew name, or ``--crew`` combined with
   ``--all-crews``), no start gate or explicit start time exists, or the
   filtered window contains no matching usage, then
   ``syspilot.contract-statistics`` shall exit non-zero without writing a
   record.

.. vc:: Missing inputs fail without a record
   :id: VC_TD_CONTRACT_STATISTICS_SKILL_MISSING_INPUTS
   :status: approved
   :verifies: REQ_TD_CONTRACT_STATISTICS_ERRORS

   A missing session store, a Contract without a start gate and without a
   given start, an empty window, and a name that is not a plain file name each
   end with a non-zero exit and a message
   naming the cause; no record is written.

.. req:: Contract Statistics Record
   :id: REQ_TD_CONTRACT_STATISTICS_RECORD
   :status: approved
   :implements: US_TD_CONTRACT_STATISTICS
   :realized_by: profiles/tool-dev/skills/syspilot.contract-statistics/SKILL.md

   The skill shall write ``.syspilot/stats/<contract>-stat.md`` with header
   metadata (window, start-gate source, active crew filter, commits,
   extraction time, AIU definition), per-Actor + total usage and activity
   tables with summary lines, a Quality-handoff AIU phase split, and explicit
   data limits (scope, concurrent sessions, unavailable tool metrics, usage
   not judgment).

.. vc:: The record holds the specified tables and limits
   :id: VC_TD_CONTRACT_STATISTICS_RECORD_HOLDS_SPECIFIED
   :status: approved
   :verifies: REQ_TD_CONTRACT_STATISTICS_RECORD

   A generated record has the header fields (including the crew filter and its
   source), both tables with total rows, the phase split (including
   ``Quality@<crew>``), a summary line under each table, and the stated limits
   reflecting filtered or unfiltered worktree scope.

.. req:: Contract Statistics At Closure
   :id: REQ_TD_CONTRACT_STATISTICS_CLOSURE
   :status: approved
   :implements: US_TD_CONTRACT_STATISTICS
   :realized_by: profiles/tool-dev/contracts/change.md

   The closure Goal of the Change and Release Contracts in ``profiles/tool-dev/contracts/``
   shall require the Project Manager to run the statistics
   skill at checkout after validation. It is not a separate Goal or gate;
   the usage figures remain in the local statistics record.

.. vc:: Closure Goals require statistics at checkout
   :id: VC_TD_CONTRACT_STATISTICS_CLOSURE_GOALS_REQUIRE
   :status: approved
   :verifies: REQ_TD_CONTRACT_STATISTICS_CLOSURE

   The Change and Release Contracts in ``profiles/tool-dev/contracts/`` require statistics at closure without
   a separate statistics Goal or a Contract field containing the figures.

.. req:: Setup Prepares Contract Statistics
   :id: REQ_TD_SETUP_STATISTICS
   :status: approved
   :implements: US_TD_CONTRACT_STATISTICS
   :realized_by: profiles/tool-dev/setup-admin.md

   Setup shall install ``syspilot.contract-statistics`` under
   ``<jarvis-actors-folder>/skills/`` (per ``REQ_ACTOR_SKILLS_PLACEMENT``),
   create ``.syspilot/stats/``, and add that folder to the project's
   ``.gitignore``.
   The ignore entry is an additive edit under Setup's rule for such edits: it
   never overwrites the file and never duplicates an existing entry. The
   ignored folder is Setup's own and does not trigger the blocker for ignored
   generated destinations.

.. vc:: Setup prepares the ignored statistics folder
   :id: VC_TD_SETUP_STATISTICS_PREPARES_IGNORED
   :status: approved
   :verifies: REQ_TD_SETUP_STATISTICS

   A fresh Setup installs the skill and creates the folder with its ignore
   entry; a second run, and a ``.gitignore`` that already holds the entry,
   change nothing, and other content of that file stays as it was.
