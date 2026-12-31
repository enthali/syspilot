Project Manager
===============

User Story
----------

.. story:: Project Manager
   :id: US_GEN_PROJECT_MANAGER
   :status: approved
   :priority: mandatory
   :tags: actor, strategy, change
   :tracked_by: AREA_GENERIC

   As a user directing Syspilot, I want a Project Manager turning product
   intent into prioritized, closable work, so that outcomes align with user
   value without me coordinating technical owners.

.. ac:: Product intent reaches a checkable outcome
   :id: AC_GEN_PROJECT_MANAGER_PRODUCT_INTENT
   :status: approved
   :validates: US_GEN_PROJECT_MANAGER

   Given an agreed product change, when it progresses through its included
   artifacts, then intent, user decisions, validation disposition, and closure
   outcome stay explicit end to end.

Requirements
------------

.. req:: Project Manager Role And Contract Governance
   :id: REQ_GEN_PROJECT_MANAGER
   :status: approved
   :implements: US_GEN_PROJECT_MANAGER
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Project Manager.md

   The agentless ``Project Manager`` actor shall own strategy, intake,
   portfolio, intent, user-decision, and closure artifacts — initializing
   Change Contracts to ``Architect@<crew>`` and Release Contracts to
   ``Admin@<crew>`` (holding crew and ``release-slot`` locks for the full
   Contract, keeping main checkout on ``{integration branch}``), running
   ``syspilot.contract-statistics`` at closure, and releasing locks afterward.

.. vc:: Project Manager governs intent and closure
   :id: VC_GEN_PROJECT_MANAGER_GOVERNS_INTENT
   :status: approved
   :verifies: REQ_GEN_PROJECT_MANAGER

   Role card and Contracts assign strategy, intent, initialization, lock
   management, closure, and statistics to an agentless PM handing Change to
   Architect and Release to Admin.

.. req:: Project Manager Release Gate And Validation Ownership
   :id: REQ_GEN_PROJECT_MANAGER_RELEASE
   :status: approved
   :implements: US_GEN_PROJECT_MANAGER
   :realized_by: profiles/generic/actors/Project Manager.md

   ``Project Manager`` shall own Release scope/open-Change inclusion,
   release-gate content, and mandatory-consultee workflow-gate acceptance
   (leaving inventory/version/wiring to ``Admin`` and review to ``Quality``),
   and present verified outcomes to ``User`` for ``User Validation`` in
   Process Change and Migration after ``Quality``'s direct ``proceed``.

.. vc:: Project Manager records decisions with direct provenance
   :id: VC_GEN_PROJECT_MANAGER_RECORDS_DECISIONS
   :status: approved
   :verifies: REQ_GEN_PROJECT_MANAGER_RELEASE

   Process Change and Migration show PM presenting verified outcomes after
   Quality's direct ``proceed`` and recording direct User decisions; Changes
   keep Quality owning ``User Validation`` in the crew worktree; Release keeps
   PM on scope, gate content, and mandatory-consultee acceptance.
