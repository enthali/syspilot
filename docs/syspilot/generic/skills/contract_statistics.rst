Contract Statistics
===================

User Story
----------

.. story:: Record What A Contract Cost
   :id: SYSP_US_GEN_CONTRACT_STATISTICS
   :status: approved
   :priority: optional
   :tags: skill, statistics, contract
   :tracked_by: AREA_GENERIC

   **As** a User directing Syspilot,
   **I want** the actors' credit use and running time recorded for each
   finished Contract,
   **so that** the cost and effort of Contracts can be compared with evidence
   and discussed, instead of rebuilt by hand from the local session store.

   **Context:**

   The figures describe usage, not quality or value. They are recorded outside
   the Contract and do not replace its evidence.

.. ac:: A finished Contract has a usage record
   :id: SYSP_AC_GEN_CONTRACT_STATISTICS_1
   :status: approved
   :validates: SYSP_US_GEN_CONTRACT_STATISTICS

   Given a Contract has finished,
   When the Project Manager closes it,
   Then a record shows for each participating actor the credits used and the
   time run within the Contract's window, and a project that runs Syspilot has
   the means to produce it.

Requirements
------------

.. req:: Contract Statistics Skill
   :id: SYSP_REQ_GEN_CONTRACT_STATISTICS_SKILL
   :status: approved
   :implements: SYSP_US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/skills/syspilot.contract-statistics/scripts/contract_stats.py

   The skill ``syspilot.contract-statistics`` shall take a Contract name and
   write the Contract's usage record, for any Contract kind. It shall read the
   local Copilot session store read-only and attribute each model call to the
   Actor whose session made it (preserving the Actor name from the session
   summary, including worktree-qualified names such as ``<Role>@<worktree>``),
   within a window of the Contract.

   A session shall match the target repository when its normalized ``cwd`` is:

   - the main repository checkout (the primary worktree reported first by
     ``git worktree list --porcelain``, falling back to ``--repo``);
   - any active Git worktree reported for the repository by
     ``git worktree list --porcelain``; or
   - inside the repository's Jarvis worktree namespace
     ``<repo>.worktrees/<worktree>`` (matched by path-segment boundary under
     ``<repo>.worktrees/``), so decommissioned worktrees still match historical
     runs without matching unrelated sibling repositories whose names merely
     share a prefix (such as ``<repo>-other`` or ``<repo>.worktrees-other``).

   Session selection shall support crew-scoped filtering for parallel worktree
   crews:

   - ``--crew <name>`` explicitly filters to crew ``<name>``, and ``--all-crews``
     explicitly disables crew filtering across all repository worktrees;
   - when neither flag is given, the skill shall inspect the newest committed
     version of the located Contract file across all branches (when a Contract
     file is located or given via ``--contract-file``) for an
     ``**Assigned crew:** <name>`` header field (ignoring unreplaced ``{...}``
     placeholders and ``none``), filtering to ``<name>`` when present and
     falling back to all repository worktrees when absent or when ``--start``
     is given without a located Contract file; and
   - when filtered to crew ``<name>``, a session matches only when its
     normalized ``cwd`` is the main repository checkout (retaining root Actors
     such as ``Project Manager`` and root ``Admin``), an active
     linked Git worktree from ``git worktree list --porcelain`` whose directory
     name matches ``<name>`` case-insensitively, or inside
     ``<repo>.worktrees/<name>`` matched by path-segment boundary (including
     removed ``<name>`` worktrees while excluding other crews such as ``Crew2``
     and prefix-sharing worktree names such as ``<name>0``).

   The window shall start at the first commit, in the history of the Contract's
   file across all branches and following renames, whose version of the file
   shows the User's start gate. Consolidated Contracts use the ``Intent &
   Release`` or ``Release start`` Goal, with ``User`` as checker and a
   ``checked @ <sha>`` status. Legacy records retain ``Contract release`` or
   ``Release start`` with ``approved``. The rule reads the committed gate
   row, never a commit message, later Goal or re-release. The
   window shall end when the skill runs, which the Project Manager does at
   checkout. Explicit start and end times shall override both.

   The Contract name shall be a plain file name; a name with a path separator
   or a parent reference is rejected, so the record cannot leave
   ``.syspilot/stats/``. A crew name (from ``--crew`` or ``Assigned crew``)
   shall likewise be a plain worktree name without path separators, ``@``,
   whitespace, or ``..``, and ``--crew`` and ``--all-crews`` shall be mutually
   exclusive.

   The skill shall fail explicitly, producing no record, when the session
   store is missing, when conflicting or invalid crew arguments are given, when
   no start gate is found and no start time is given, or when the window holds
   no usage (after any active crew filter). For a Release Contract the figures
   cover the release Contract itself, not the Changes the release contains.

.. vc:: The window start is found from the gate, not from a message
   :id: SYSP_VC_GEN_CONTRACT_STATISTICS_SKILL_1
   :status: approved
   :verifies: SYSP_REQ_GEN_CONTRACT_STATISTICS_SKILL

   Consolidated and legacy Change and Release records select the first
   committed User start gate, including after a move. Open or done Goals,
   checked non-start Goals and re-release do not start a window.

.. vc:: Explicit times produce the validated figures
   :id: SYSP_VC_GEN_CONTRACT_STATISTICS_SKILL_2
   :status: approved
   :verifies: SYSP_REQ_GEN_CONTRACT_STATISTICS_SKILL

   For ``ontology-example``-era data, the start 2026-11-16 22:03:00Z and end
   2026-11-16 22:12:00Z give 79 calls and 158.4 AIU, the figures the Project
   Manager validated against the session store.

.. vc:: Missing inputs fail without a record
   :id: SYSP_VC_GEN_CONTRACT_STATISTICS_SKILL_3
   :status: approved
   :verifies: SYSP_REQ_GEN_CONTRACT_STATISTICS_SKILL

   A missing session store, a Contract without a start gate and without a
   given start, an empty window, and a name that is not a plain file name each
   end with a non-zero exit and a message
   naming the cause; no record is written.

.. vc:: Sessions in repository worktrees are included and unrelated siblings excluded
   :id: SYSP_VC_GEN_CONTRACT_STATISTICS_SKILL_4
   :status: approved
   :verifies: SYSP_REQ_GEN_CONTRACT_STATISTICS_SKILL

   For a session store containing main-checkout sessions, active Git worktree
   sessions (reported by ``git worktree list --porcelain``), historical
   ``<repo>.worktrees/<worktree>`` sessions whose worktree was removed, and
   unrelated sibling-repository sessions (including prefix-sharing names such
   as ``<repo>-other`` and ``<repo>.worktrees-other``), the skill attributes
   all main-checkout and worktree Actor sessions (including ``<Role>@<worktree>``
   names) to the usage and activity tables and excludes all unrelated sibling
   sessions.

.. vc:: Crew filtering isolates the assigned crew while retaining root Actors and historical fallback
   :id: SYSP_VC_GEN_CONTRACT_STATISTICS_SKILL_5
   :status: approved
   :verifies: SYSP_REQ_GEN_CONTRACT_STATISTICS_SKILL

   For parallel worktree sessions (such as ``Crew1`` and ``Crew2``) and
   main-checkout root Actor sessions within the same window: automatic
   detection of ``**Assigned crew:** Crew1`` and explicit ``--crew Crew1`` each
   include main-checkout sessions and ``Crew1`` sessions (active Git worktree
   named ``Crew1`` and ``<repo>.worktrees/Crew1``, including removed ``Crew1``
   worktrees) while excluding ``Crew2`` and prefix-sharing ``Crew10`` sessions;
   ``--all-crews`` and Contracts without ``Assigned crew`` include all
   repository worktrees; and ``--crew`` combined with ``--all-crews`` or a
   non-plain crew name exits non-zero without writing a record.

.. req:: Contract Statistics Record
   :id: SYSP_REQ_GEN_CONTRACT_STATISTICS_RECORD
   :status: approved
   :implements: SYSP_US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/skills/syspilot.contract-statistics/SKILL.md

   The record shall be ``.syspilot/stats/<contract>-stat.md`` and contain:

   - a header with the window and how its start was found, the crew filter
     (naming the filtered crew and whether it came from ``Assigned crew`` or
     ``--crew``, or ``none`` when unfiltered via ``--all-crews`` or absence of
     ``Assigned crew``, noting main-checkout inclusion), the commits in the
     window, the extraction time and the definition of the credit;
   - a usage table with one row per Actor and a total row: calls, model time,
     active time, AIU, premium requests, input tokens, cached share, cache
     write tokens, output tokens, reasoning tokens, and model with reasoning
     effort;
   - an activity table with one row per Actor and a total row: turns, files
     changed and sub-agent calls;
   - an AIU split by phase, before and from the first commit whose Contract
     file shows Quality (including ``Quality@<crew>``) as ``Current
     responsibility`` (one phase when Quality never held it or the start is
     explicit), and one generated summary line under each table; and
   - the limits of the figures, stating the active session-selection scope
     (restricted to the named crew plus the main checkout with other worktrees
     excluded, or unfiltered across all repository worktrees) and that
     concurrent in-scope sessions inside the window still count.

   AIU is the credit. The record shall state that per-Actor commit counts,
   tool calls and tool durations are not available from the session store, and
   that the figures are usage, not a judgment of the work.

.. vc:: The record holds the specified tables and limits
   :id: SYSP_VC_GEN_CONTRACT_STATISTICS_RECORD_1
   :status: approved
   :verifies: SYSP_REQ_GEN_CONTRACT_STATISTICS_RECORD

   A generated record has the header fields (including the crew filter and its
   source), both tables with total rows, the phase split (including
   ``Quality@<crew>``), a summary line under each table, and the stated limits
   reflecting filtered or unfiltered worktree scope.

.. req:: Contract Statistics At Closure
   :id: SYSP_REQ_GEN_CONTRACT_STATISTICS_CLOSURE
   :status: approved
   :implements: SYSP_US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/contracts/change.md

   The closure Goal of the Change and Release Contracts in ``profiles/generic/contracts/``
   shall require the Project Manager to run the statistics
   skill at checkout after validation. It is not a separate Goal or gate;
   the usage figures remain in the local statistics record.

.. vc:: Closure Goals require statistics at checkout
   :id: SYSP_VC_GEN_CONTRACT_STATISTICS_CLOSURE_1
   :status: approved
   :verifies: SYSP_REQ_GEN_CONTRACT_STATISTICS_CLOSURE

   The Change and Release Contracts in ``profiles/generic/contracts/`` require statistics at closure without
   a separate statistics Goal or a Contract field containing the figures.

.. req:: Setup Prepares Contract Statistics
   :id: SYSP_REQ_GEN_SETUP_STATISTICS
   :status: approved
   :implements: SYSP_US_GEN_CONTRACT_STATISTICS
   :realized_by: profiles/generic/setup-admin.md

   Setup shall install ``syspilot.contract-statistics`` under
   ``<jarvis-actors-folder>/skills/`` (per ``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``),
   create ``.syspilot/stats/``, and add that folder to the project's
   ``.gitignore``.
   The ignore entry is an additive edit under Setup's rule for such edits: it
   never overwrites the file and never duplicates an existing entry. The
   ignored folder is Setup's own and does not trigger the blocker for ignored
   generated destinations.

.. vc:: Setup prepares the ignored statistics folder
   :id: SYSP_VC_GEN_SETUP_STATISTICS_1
   :status: approved
   :verifies: SYSP_REQ_GEN_SETUP_STATISTICS

   A fresh Setup installs the skill and creates the folder with its ignore
   entry; a second run, and a ``.gitignore`` that already holds the entry,
   change nothing, and other content of that file stays as it was.
