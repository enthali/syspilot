Syspilot Actor Model
====================

User Story
----------

.. story:: Syspilot Actor Model
   :id: SYSP_US_ACTOR_MODEL
   :status: approved
   :priority: mandatory
   :tags: architecture, actor, model
   :tracked_by: AREA_CORE

   **As** a participant in a syspilot process,
   **I want** every Syspilot actor to expose its distinct role through one
   common actor model,
   **so that** I can understand the judgment each actor contributes and where
   its process authority comes from without relying on prescribed workflow
   prose.

   **Context:**

   Syspilot defines method-specific roles and process authority. Every actor
   inherits memory, messaging, escalation, and culture from the Jarvis Actor
   Kernel; syspilot does not duplicate that behavior.

.. ac:: Actor role and authority are inspectable
   :id: SYSP_AC_ACTOR_MODEL_1
   :status: approved
   :validates: SYSP_US_ACTOR_MODEL

   Given a participant inspects a Syspilot actor,
   When they follow the actor's context and public documentation,
   Then they can identify its role, its applicable process registry, and the
   boundary between syspilot method behavior and the Jarvis Actor Kernel.

Requirements
------------

.. req:: Actor Model
   :id: SYSP_REQ_ACTOR_MODEL
   :status: approved
   :implements: SYSP_US_ACTOR_MODEL

   Every Syspilot actor shall:

   - have a public role card that defines its domain, responsibilities,
     character, and perspective;
   - carry in its starter ``context.md`` the role-specific repository authority
     paths defined for its role by its Flight Profile seeds
     (``SYSP_REQ_FLIGHT_PROFILE_PACKAGE``) as project-root-relative code spans
     that resolve to existing files, plus ``context.md``-relative Markdown
     links (``../skills/`` for root Actors, ``../../skills/`` for crew Actors)
     to any profile skills installed under ``<jarvis-actors-folder>/skills/``
     (``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``);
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

.. vc:: Actor starter context resolves its canonical authority paths
   :id: SYSP_VC_ACTOR_MODEL_2
   :status: approved
   :verifies: SYSP_REQ_ACTOR_MODEL

   Each actor's starter ``context.md`` contains the project-root-relative
   repository code-span paths defined for its role (and, when installed from a
   Flight Profile, its role's ``context.md``-relative Markdown skill links to
   ``<jarvis-actors-folder>/skills/``), each resolving to an existing file.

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

   Syspilot shall operate on an always-worktree crew topology with no separate
   Single Flight Crew mode:

   - the main repository checkout (``@``) shall stay on the integration branch
     (``{integration branch}``) and host two root Actors:
     ``Project Manager`` and root ``Admin`` (repo-wide infrastructure, crew
     creation/decommissioning and Resource Mutex pool);
   - ``Research`` shall run in its own isolated Git worktree at
     ``<repo>.worktrees/Lab`` (addressed ``Research@Lab``) without a Resource
     Mutex lock;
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
     acquire or release Project Manager's holds. Each declared crew resource
     description shall state the crew worktree path, that Project Manager
     holds the lock for the full Contract, and that ``<crew>`` members never
     acquire their own crew lock (because Jarvis propagates the description
     into every worktree's generated resource catalog instruction); and
   - users shall run all Actors from one main VS Code window (never opening a
     worktree directory directly as a separate VS Code window for shared
     messaging or locking) and be cautioned about stale editor buffers when
     Actors edit files across worktrees.

.. vc:: Root and worktree crew topology uses eight role cards and Resource Mutex
   :id: SYSP_VC_ACTOR_WORKTREES_1
   :status: approved
   :verifies: SYSP_REQ_ACTOR_WORKTREES

   The main checkout hosts two root Actors (``Project Manager`` and ``Admin``)
   on the integration branch; ``Research@Lab`` runs in
   ``<repo>.worktrees/Lab`` without a Resource Mutex lock; execution runs in
   ``<repo>.worktrees/<crew>`` with six ``Role@<crew>`` Actors sharing the
   eight role cards; Project    Manager holds the crew Resource Mutex lock, crew Actors never acquire
   their own crew, and each declared crew resource description states the
   worktree path, the Project Manager's full-Contract hold, and that crew
   members never acquire their own crew lock.

.. vc:: Single-main-window rule and stale-buffer caution are documented
   :id: SYSP_VC_ACTOR_WORKTREES_2
   :status: approved
   :verifies: SYSP_REQ_ACTOR_WORKTREES

   Process and user documentation state the single-main-VS-Code-window rule
   (never open a worktree as a separate window for shared messaging/locking)
   and the stale-editor-buffer caution.
