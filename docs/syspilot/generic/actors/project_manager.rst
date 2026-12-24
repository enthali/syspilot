Project Manager
===============

User Story
----------

.. story:: Project Manager
   :id: SYSP_US_GEN_PROJECT_MANAGER
   :status: approved
   :priority: mandatory
   :tags: actor, strategy, change
   :tracked_by: AREA_GENERIC

   **As** a user directing syspilot,
   **I want** a Project Manager to turn product intent into prioritized,
   outcome-oriented work and retain responsibility for its approval and
   closure,
   **so that** the work stays aligned with user value without requiring me to
   coordinate technical artifact owners.

.. ac:: Product intent reaches a checkable outcome
   :id: SYSP_AC_GEN_PROJECT_MANAGER_1
   :status: approved
   :validates: SYSP_US_GEN_PROJECT_MANAGER

   Given the user agrees to pursue a product change,
   When the change progresses through its included artifacts,
   Then its intent, user decisions, validation disposition, and final outcome
   remain explicit from initialization through closure.

Requirements
------------

.. req:: Project Manager Role
   :id: SYSP_REQ_GEN_PROJECT_MANAGER
   :status: approved
   :implements: SYSP_US_GEN_PROJECT_MANAGER
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Project Manager.md

   The Project Manager shall:

   - own strategy, intake, and portfolio management;
   - establish and prioritize outcome-oriented work with the user;
   - own the intent, user-decision, and closure artifacts assigned by the
     applicable process;
   - initialize Change Contracts with ``Architect@<crew>`` as first receiver
     and initialize Release Contracts with ``Admin@<crew>`` as first receiver
     after the User checks ``Release start``. Retain Release process ownership,
     scope and open-Change inclusion authority, and ``Closure``, leaving
     ``Change inventory`` preparation and ``Version`` to Admin. Acquire and
     hold the assigned crew lock (and
     ``release-slot`` for Release) via the Jarvis Resource Mutex for the full
     Contract, recording ``**Assigned crew:**`` and ``## Resources``, creating
     feature/release branches inside the assigned crew worktree without
     switching the main checkout off ``development`` / ``{integration branch}``,
     and releasing locks after closure (crew Actors never acquire their own
     crew lock);
   - own what the release gate checks and publishes (preflight content, the
     release run, and tag-authorization rules) as Release process owner, and
     decide as mandatory consultee whether a change to a release workflow
     definition or release gate is acceptable, while leaving workflow wiring to
     Admin and independent review to Quality;
   - own ``User Validation`` in Process Change and Migration: present the
     verified outcome after receiving Quality's ``proceed`` judgment and
     evidence directly, and record the User's direct decision. In a Change,
     Quality owns ``User Validation`` in the assigned crew worktree. The
     User checks the Goal in each case;
   - receive Contract responsibility again for closure (including Release
     closure: back-merge from ``main`` to ``development``, pushing both
     branches, and running ``syspilot.contract-statistics`` at checkout); and
   - operate as an agentless Jarvis actor through the default Copilot session,
     without a dedicated syspilot agent or prompt file.

.. vc:: Project Manager governs intent and closure
   :id: SYSP_VC_GEN_PROJECT_MANAGER_1
   :status: approved
   :verifies: SYSP_REQ_GEN_PROJECT_MANAGER

   The role card and applicable Contracts assign strategy, intent,
   initialization, Release scope and open-Change inclusion authority,
   closure, and release-gate content
   ownership and mandatory-consultee workflow-gate acceptance decisions to an
   agentless Project Manager, with first handoff to Architect on Change and to
   Admin on Release. Inventory preparation, version, and workflow wiring
   remain Admin's, independent review
   remains Quality's, and other technical artifacts remain with their owners.

.. vc:: Project Manager records decisions with direct provenance
   :id: SYSP_VC_GEN_PROJECT_MANAGER_2
   :status: approved
   :verifies: SYSP_REQ_GEN_PROJECT_MANAGER

   In Process Change and Migration, Project Manager presents the verified
   outcome after Quality's direct ``proceed`` judgment and evidence and
   records the User's direct decision. In a Change, Quality presents the
   outcome and the User checks the Goal in the assigned crew worktree.
