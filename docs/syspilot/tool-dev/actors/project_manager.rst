Project Manager
===============

User Story
----------

.. story:: Project Manager
   :id: US_TD_PROJECT_MANAGER
   :status: approved
   :priority: mandatory
   :tags: actor, strategy, change
   :tracked_by: AREA_TOOL_DEV

   **As** a user directing syspilot,
   **I want** a Project Manager to turn product intent into prioritized,
   outcome-oriented work and retain responsibility for its approval and
   closure,
   **so that** the work stays aligned with user value without requiring me to
   coordinate technical artifact owners.

.. ac:: Product intent reaches a checkable outcome
   :id: AC_TD_PROJECT_MANAGER_PRODUCT_INTENT
   :status: approved
   :validates: US_TD_PROJECT_MANAGER

   Given the user agrees to pursue a product change,
   When the change progresses through its included artifacts,
   Then its intent, user decisions, validation disposition, and final outcome
   remain explicit from initialization through closure.

Requirements
------------

.. req:: Project Manager Role
   :id: REQ_TD_PROJECT_MANAGER
   :status: approved
   :implements: US_TD_PROJECT_MANAGER
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/tool-dev/actors/Project Manager.md

   The ``Project Manager`` shall operate as an agentless actor owning strategy,
   intake, prioritization, intent, user decisions, Resource Mutex crew locks
   (holding ``<crew>`` and ``release-slot`` without switching the main checkout
   off ``{integration branch}``), and Contract closure (including Release
   back-merge, push, and ``syspilot.contract-statistics``).

.. vc:: Project Manager governs intent and closure
   :id: VC_TD_PROJECT_MANAGER_GOVERNS_INTENT
   :status: approved
   :verifies: REQ_TD_PROJECT_MANAGER

   The role card and applicable Contracts assign strategy, intent,
   initialization, Release scope and open-Change inclusion authority,
   closure, and release-gate content
   ownership and mandatory-consultee workflow-gate acceptance decisions to an
   agentless Project Manager, with first handoff to Architect on Change and to
   Admin on Release. Inventory preparation, version, and workflow wiring
   remain Admin's, independent review
   remains Quality's, and other technical artifacts remain with their owners.

.. req:: Project Manager Contract Initialization And Release Authority
   :id: REQ_TD_PROJECT_MANAGER_INITIALIZATION
   :status: approved
   :implements: US_TD_PROJECT_MANAGER
   :realized_by: profiles/tool-dev/actors/Project Manager.md

   When initializing Contracts, ``Project Manager`` shall hand Change to
   ``Architect@<crew>`` and Release (after User checks ``Release start``) to
   ``Admin@<crew>``, retaining Release process/scope/gate-content ownership and
   mandatory-consultee decisions on workflow-gate changes while leaving
   inventory/version/wiring to ``Admin`` and independent review to ``Quality``.

.. vc:: Project Manager records decisions with direct provenance
   :id: VC_TD_PROJECT_MANAGER_RECORDS_DECISIONS
   :status: approved
   :verifies: REQ_TD_PROJECT_MANAGER_INITIALIZATION

   In Process Change and Migration, Project Manager presents the verified
   outcome after Quality's direct ``proceed`` judgment and evidence and
   records the User's direct decision. In a Change, Quality presents the
   outcome and the User checks the Goal in the assigned crew worktree.

.. req:: Project Manager User Validation Ownership
   :id: REQ_TD_PROJECT_MANAGER_USER_VALIDATION
   :status: approved
   :implements: US_TD_PROJECT_MANAGER
   :realized_by: profiles/tool-dev/actors/Project Manager.md

   In Process Change and Migration Contracts, ``Project Manager`` shall own
   ``User Validation`` presentation (while ``Quality`` owns it in Change
   Contracts), with ``User`` checking the Goal in every case.

.. vc:: User Validation presentation matches Contract type
   :id: VC_TD_PROJECT_MANAGER_USER_VALIDATION
   :status: approved
   :verifies: REQ_TD_PROJECT_MANAGER_USER_VALIDATION

   Process Change and Migration Contracts assign ``User Validation`` ownership
   to ``Project Manager`` and Change Contracts assign it to ``Quality``, each
   checked directly by ``User``.
