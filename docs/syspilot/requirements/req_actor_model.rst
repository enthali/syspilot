Syspilot Actor Model
====================

.. req:: Actor Model
   :id: SYSP_REQ_ACTOR_MODEL
   :status: approved
   :implements: SYSP_US_ACTOR_MODEL
   :realized_by: docs/Syspilot Actors/index.md

   Every Syspilot actor shall:

   - have a public role card that defines its domain, responsibilities,
     character, and perspective;
   - name its role card and process registry in ``context.md`` as
     project-root-relative paths in code spans that resolve to existing files;
   - obtain artifact ownership and current responsibility from the applicable
     process and Contract Document rather than from a prescribed actor
     sequence;
   - use project-neutral role cards and instructions that name no specific
     project;
   - state required behavior in positive wording in its role card and
     instructions, rather than relying on a negation to imply the bounded
     alternative; and
   - inherit memory, messaging, escalation, and culture from the Jarvis Actor
     Kernel without duplicating that behavior in syspilot.

.. vc:: Actor model exposes role and process authority
   :id: SYSP_VC_ACTOR_MODEL_1
   :status: approved
   :verifies: SYSP_REQ_ACTOR_MODEL

   Each public role card identifies domain, responsibilities, character and
   perspective. Its instructions are project-neutral and express required
   behavior positively.

.. vc:: Actor context resolves its authority sources
   :id: SYSP_VC_ACTOR_MODEL_2
   :status: approved
   :verifies: SYSP_REQ_ACTOR_MODEL

   Every actor's ``context.md`` contains code-span, project-root-relative paths
   to an existing role card and process registry.

.. vc:: Actor authority preserves the kernel boundary
   :id: SYSP_VC_ACTOR_MODEL_3
   :status: approved
   :verifies: SYSP_REQ_ACTOR_MODEL

   Role cards derive artifact authority from Contracts, not an actor sequence,
   and leave memory, messaging, escalation and culture to the Jarvis Kernel.

.. req:: Always-Worktree Crew Topology And Single-Window Discipline
   :id: SYSP_REQ_ACTOR_WORKTREES
   :status: approved
   :implements: SYSP_US_ACTOR_MODEL
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: docs/Syspilot Actors/index.md

   Syspilot shall operate on an always-worktree crew topology with no separate
   Single Flight Crew mode:

   - the main repository checkout (``@``) shall stay on the integration branch
     (``development`` / ``{integration branch}``) and host root Actors:
     ``Project Manager``, ``Research`` and root ``Admin`` (repo-wide
     infrastructure, crew creation/decommissioning and Resource Mutex pool);
   - execution work shall run in Git worktree crews at
     ``<repo>.worktrees/<crew>`` (with ``Crew1`` installed by default and
     ``Crew2``+ added by identical mechanics), each hosting six execution
     Actors addressed ``Role@<crew>``: ``Architect@<crew>``, ``Admin@<crew>``,
     ``Developer@<crew>``, ``Technical Writer@<crew>``, ``Tester@<crew>`` and
     ``Quality@<crew>``, sharing the eight public role cards;
   - shared mutable resources (``Crew1``+, ``{integration branch}``,
     ``{release branch}``, ``release-slot``) shall be coordinated via the
     Jarvis Resource Mutex (``jarvis_createResource``,
     ``jarvis_acquireResource``, ``jarvis_releaseResource``); every hold
     belongs strictly to the calling Actor, Project Manager acquires and
     releases its own crew lock for the full Contract, and crew Actors never
     acquire or release Project Manager's holds; and
   - users shall run all Actors from one main VS Code window (never opening a
     worktree directory directly as a separate VS Code window for shared
     messaging or locking) and be cautioned about stale editor buffers when
     Actors edit files across worktrees.

.. vc:: Root and worktree crew topology uses eight role cards and Resource Mutex
   :id: SYSP_VC_ACTOR_WORKTREES_1
   :status: approved
   :verifies: SYSP_REQ_ACTOR_WORKTREES

   The main checkout hosts root ``Project Manager``, ``Research`` and ``Admin``
   on the integration branch; execution runs in ``<repo>.worktrees/<crew>``
   with six ``Role@<crew>`` Actors sharing the eight role cards; Project
   Manager holds the crew Resource Mutex lock and crew Actors never acquire
   their own crew.

.. vc:: Single-main-window rule and stale-buffer caution are documented
   :id: SYSP_VC_ACTOR_WORKTREES_2
   :status: approved
   :verifies: SYSP_REQ_ACTOR_WORKTREES

   Process and user documentation state the single-main-VS-Code-window rule
   (never open a worktree as a separate window for shared messaging/locking)
   and the stale-editor-buffer caution.