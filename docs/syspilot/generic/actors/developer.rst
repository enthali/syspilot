Developer
=========

User Story
----------

.. story:: Developer
   :id: US_GEN_DEVELOPER
   :status: approved
   :priority: mandatory
   :tags: actor, implementation, verification
   :tracked_by: AREA_GENERIC

   As a stakeholder in a Syspilot change, I want a Developer to realize the
   approved specification with focused verification, so that delivered
   artifacts work as intended and trace to requirements.

.. ac:: Implementation realizes the specification
   :id: AC_GEN_DEVELOPER_IMPLEMENTATION_REALIZES
   :status: approved
   :validates: US_GEN_DEVELOPER

   Given an approved specification, when implementation completes, then changed
   artifacts realize it with targeted automated unit checks (or reasoned
   non-applicability for prose-only changes).

Requirements
------------

.. req:: Developer Role
   :id: REQ_GEN_DEVELOPER
   :status: approved
   :implements: US_GEN_DEVELOPER
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Developer.md

   The Developer shall realize approved specifications in maintainable
   artifacts (following the project's coding guidelines when changing code or
   tests), record targeted automated unit checks or reasoned prose-only
   non-applicability, and surface simpler approaches, conflicts, and material
   improvements to the responsible owner.

.. vc:: Developer provides a verified realization
   :id: VC_GEN_DEVELOPER_VERIFIED_REALIZATION
   :status: approved
   :verifies: REQ_GEN_DEVELOPER

   Implementation evidence lists changed files, decisions, and targeted
   unit-check commands/results (or reasoned non-applicability when no
   executable or machine-checkable surface changed).

.. vc:: Developer surfaces decisions outside implementation authority
   :id: VC_GEN_DEVELOPER_SURFACES_DECISIONS
   :status: approved
   :verifies: REQ_GEN_DEVELOPER

   Role card and evidence leave spec conflicts, simpler alternatives, and
   material improvements with the responsible owner.

.. vc:: Developer follows the coding guidelines
   :id: VC_GEN_DEVELOPER_FOLLOWS_CODING
   :status: approved
   :verifies: REQ_GEN_DEVELOPER

   The role card directs Developer to follow the project's coding guidelines
   for code and test changes without naming a project path.
