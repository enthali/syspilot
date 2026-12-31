Syspilot Actor Model
====================

Syspilot defines method-specific roles and Contract authority. Memory,
messaging, escalation, and culture come from the Jarvis Actor Kernel.

User Story
----------

.. story:: Syspilot Actor Model
   :id: US_ACTOR_MODEL
   :status: approved
   :priority: mandatory
   :tags: architecture, actor, model
   :tracked_by: AREA_CORE

   As a process participant, I want every Syspilot actor to expose its role and
   authority through one common model, so that I can see what each actor owns
   and what the Jarvis Kernel supplies.

.. ac:: Actor role and authority are inspectable
   :id: AC_ACTOR_MODEL_ROLE_AUTHORITY
   :status: approved
   :validates: US_ACTOR_MODEL

   Given a participant inspects a Syspilot actor, when they read its context
   and role card, then they can identify its role, applicable process
   registry, and boundary with the Jarvis Actor Kernel.

Requirements
------------

.. req:: Public Role Card Structure
   :id: REQ_ACTOR_MODEL
   :status: approved
   :implements: US_ACTOR_MODEL

   Every Syspilot actor shall have a public role card defining its domain,
   responsibilities, character, and perspective.

.. vc:: Role card exposes required sections
   :id: VC_ACTOR_MODEL_ROLE_CARD
   :status: approved
   :verifies: REQ_ACTOR_MODEL

   Inspecting every public role card confirms explicit domain,
   responsibilities, character, and perspective sections; any missing section
   fails the check.

.. req:: Starter Context Authority Paths
   :id: REQ_ACTOR_MODEL_CONTEXT
   :status: approved
   :implements: US_ACTOR_MODEL

   Every Syspilot actor's starter ``context.md`` shall list the
   project-root-relative authority code-span paths defined by its Flight
   Profile seed (``REQ_FLIGHT_PROFILE_PACKAGE``) and ``context.md``-relative
   skill references (``REQ_ACTOR_SKILLS_LINKS``).

.. vc:: Actor starter context resolves its canonical authority paths
   :id: VC_ACTOR_MODEL_STARTER_CONTEXT
   :status: approved
   :verifies: REQ_ACTOR_MODEL_CONTEXT

   Checking every actor's starter ``context.md`` confirms each listed
   project-root-relative path and ``context.md``-relative skill link resolves
   to an existing file; any unresolved path fails verification.

.. req:: Contract-Derived Actor Authority
   :id: REQ_ACTOR_MODEL_AUTHORITY
   :status: approved
   :implements: US_ACTOR_MODEL

   Every Syspilot actor shall obtain artifact ownership and
   ``Current responsibility`` from the applicable process and Contract
   Document rather than from a prescribed actor sequence.

.. vc:: Actor authority preserves the kernel boundary
   :id: VC_ACTOR_MODEL_KERNEL_BOUNDARY
   :status: approved
   :verifies: REQ_ACTOR_MODEL_AUTHORITY

   Reviewing role cards confirms artifact ownership and handoff authority trace
   to Contracts rather than a fixed actor sequence.

.. req:: Project-Neutral Positive Role Wording
   :id: REQ_ACTOR_MODEL_STYLE
   :status: approved
   :implements: US_ACTOR_MODEL

   Every Syspilot role card and instruction shall remain project-neutral and
   state required behavior positively.

.. vc:: Role cards and instructions are project-neutral and positive
   :id: VC_ACTOR_MODEL_STYLE_ROLE_CARDS
   :status: approved
   :verifies: REQ_ACTOR_MODEL_STYLE

   Inspecting role cards and instructions confirms no specific project name
   appears and required behavior is stated positively.

.. req:: Jarvis Actor Kernel Boundary
   :id: REQ_ACTOR_MODEL_KERNEL
   :status: approved
   :implements: US_ACTOR_MODEL

   Every Syspilot actor shall inherit memory, messaging, escalation, and
   culture from the Jarvis Actor Kernel without duplicating that behavior in
   Syspilot.

.. vc:: Syspilot does not duplicate Jarvis Kernel behavior
   :id: VC_ACTOR_MODEL_KERNEL_SYSPILOT_DUPLICATE
   :status: approved
   :verifies: REQ_ACTOR_MODEL_KERNEL

   Reviewing role cards confirms memory, messaging, escalation, and culture
   rules are delegated to the Jarvis Actor Kernel without local restatement.

.. req:: Root Checkout And Root Actors
   :id: REQ_ACTOR_WORKTREES
   :status: approved
   :implements: US_ACTOR_MODEL
   :specializes: REQ_ACTOR_MODEL

   Syspilot shall keep the main repository checkout (``@``) on
   ``{integration branch}`` hosting two root Actors: ``Project Manager`` and
   root ``Admin`` (repo-wide infrastructure, crew creation/decommissioning, and
   Resource Mutex pool).

   Syspilot operates exclusively on an always-worktree crew topology with no
   separate Single Flight Crew mode.

.. vc:: Main checkout stays on integration branch with two root Actors
   :id: VC_ACTOR_WORKTREES_MAIN_CHECKOUT
   :status: approved
   :verifies: REQ_ACTOR_WORKTREES

   Process and Setup docs specify that the main checkout stays on the
   integration branch with ``Project Manager`` and root ``Admin`` and define no
   Single Flight Crew mode.

.. req:: Research Lab Worktree
   :id: REQ_ACTOR_WORKTREES_LAB
   :status: approved
   :implements: US_ACTOR_MODEL

   Syspilot shall run ``Research`` in its own isolated Git worktree at
   ``<repo>.worktrees/Lab`` (addressed ``Research@Lab``) without a Resource
   Mutex lock.

.. vc:: Research@Lab runs without a Resource Mutex lock
   :id: VC_ACTOR_WORKTREES_LAB_RESEARCH_RESOURCE
   :status: approved
   :verifies: REQ_ACTOR_WORKTREES_LAB

   Process and Setup docs place ``Research@Lab`` in ``<repo>.worktrees/Lab``
   with no declared Resource Mutex lock.

.. req:: Execution Crew Worktrees
   :id: REQ_ACTOR_WORKTREES_CREW
   :status: approved
   :implements: US_ACTOR_MODEL

   Syspilot shall execute Contracts in Git worktree crews at
   ``<repo>.worktrees/<crew>`` (``Crew1`` by default; ``Crew2``+ by identical
   mechanics), each hosting ``Architect@<crew>``, ``Admin@<crew>``,
   ``Developer@<crew>``, ``Technical Writer@<crew>``, ``Tester@<crew>``, and
   ``Quality@<crew>`` sharing the eight public role cards.

.. vc:: Execution crews host six Actors sharing eight role cards
   :id: VC_ACTOR_WORKTREES_CREW_EXECUTION_CREWS
   :status: approved
   :verifies: REQ_ACTOR_WORKTREES_CREW

   Process and Setup docs list ``Crew1``+ at ``<repo>.worktrees/<crew>`` with
   the six ``Role@<crew>`` Actors sharing the eight public role cards.

.. req:: Resource Mutex Coordination For Shared Resources
   :id: REQ_ACTOR_WORKTREES_MUTEX
   :status: approved
   :implements: US_ACTOR_MODEL

   Syspilot shall coordinate shared mutable resources (``Crew1``+,
   ``{integration branch}``, ``{release branch}``, ``release-slot``) via the
   Jarvis Resource Mutex with ``Project Manager`` holding each assigned crew
   lock for the full Contract and crew Actors never acquiring their own crew
   lock.

.. vc:: Crew Resource Mutex holds follow single-owner discipline
   :id: VC_ACTOR_WORKTREES_MUTEX_CREW_RESOURCE
   :status: approved
   :verifies: REQ_ACTOR_WORKTREES_MUTEX

   Checking Contract and Setup rules confirms shared resources use the Jarvis
   Resource Mutex, ``Project Manager`` holds each crew lock for the full
   Contract, and crew Actors never acquire their own crew lock.

.. req:: Crew Resource Description Contents
   :id: REQ_ACTOR_WORKTREES_MUTEX_DESC
   :status: approved
   :implements: US_ACTOR_MODEL

   Each declared crew resource description shall state the crew worktree path,
   that ``Project Manager`` holds the lock for the full Contract, and that
   ``<crew>`` members never acquire their own crew lock.

   Jarvis propagates each declared resource description into every worktree's
   generated resource catalog instruction.

.. vc:: Declared crew resource descriptions include all three required elements
   :id: VC_ACTOR_WORKTREES_MUTEX_DESC_DECLARED_CREW
   :status: approved
   :verifies: REQ_ACTOR_WORKTREES_MUTEX_DESC

   Inspecting each declared crew resource description confirms worktree path,
   ``Project Manager``'s full-Contract hold, and that crew members never
   acquire their own crew lock.

.. req:: Single Main VS Code Window
   :id: REQ_ACTOR_WORKTREES_WINDOW
   :status: approved
   :implements: US_ACTOR_MODEL

   Process and user documentation shall require running all Actors from one
   main VS Code window, keeping worktrees closed as separate windows for shared
   messaging or locking.

.. vc:: Single-main-window rule is documented
   :id: VC_ACTOR_WORKTREES_SINGLE_MAIN
   :status: approved
   :verifies: REQ_ACTOR_WORKTREES_WINDOW

   Inspecting process and user documentation confirms the rule to run all
   Actors from one main VS Code window (not separate worktree windows for
   shared messaging/locking).

.. req:: Stale Editor Buffer Caution
   :id: REQ_ACTOR_WORKTREES_STALE_BUFFER
   :status: approved
   :implements: US_ACTOR_MODEL

   User documentation shall caution users about stale editor buffers when
   Actors edit files across worktrees.

.. vc:: Stale-editor-buffer caution is documented
   :id: VC_ACTOR_WORKTREES_STALE_BUFFER_EDITOR_CAUTION
   :status: approved
   :verifies: REQ_ACTOR_WORKTREES_STALE_BUFFER

   Inspecting user documentation confirms an explicit caution about stale
   editor buffers across worktrees.
