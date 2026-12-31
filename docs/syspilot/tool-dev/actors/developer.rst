Developer
=========

User Story
----------

.. story:: Developer
   :id: US_TD_DEVELOPER
   :status: approved
   :priority: mandatory
   :tags: actor, implementation, verification
   :tracked_by: AREA_TOOL_DEV

   **As** a stakeholder in a syspilot change,
   **I want** a Developer to realize the specification and prove the
   implementation with focused verification,
   **so that** the delivered artifact works as intended and remains connected
   to its requirements.

.. ac:: Implementation realizes the specification
   :id: AC_TD_DEVELOPER_IMPLEMENTATION_REALIZES
   :status: approved
   :validates: US_TD_DEVELOPER

   Given an applicable approved specification,
   When implementation work is completed,
   Then the changed artifacts realize that specification, with targeted
   automated verification for changed executable or machine-checkable behavior
   or a reasoned non-applicability record when only explanatory or process
   prose changed.

Requirements
------------

.. req:: Developer Role
   :id: REQ_TD_DEVELOPER
   :status: approved
   :implements: US_TD_DEVELOPER
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/tool-dev/actors/Developer.md

   When implementing an approved specification, ``Developer`` shall realize it
   in maintainable artifacts, follow the project's coding guidelines, run
   targeted automated unit checks (or record reasoned non-applicability for
   prose-only changes), and surface simpler approaches, conflicts, and material
   improvements to the responsible owner.

.. vc:: Developer provides a verified realization
   :id: VC_TD_DEVELOPER_VERIFIED_REALIZATION
   :status: approved
   :verifies: REQ_TD_DEVELOPER

   Completed implementation evidence identifies changed files and realization
   decisions, and records targeted unit-check commands and results or a
   reasoned non-applicability statement when no executable or
   machine-checkable surface changed.

.. vc:: Developer surfaces decisions outside implementation authority
   :id: VC_TD_DEVELOPER_SURFACES_DECISIONS
   :status: approved
   :verifies: REQ_TD_DEVELOPER

   The role card and implementation evidence leave specification conflicts,
   simpler alternatives and material improvements with the responsible owner.

.. vc:: Developer follows the coding guidelines
   :id: VC_TD_DEVELOPER_FOLLOWS_CODING
   :status: approved
   :verifies: REQ_TD_DEVELOPER

   The role card states the duty to follow the project's coding guidelines when
   changing code or tests, without naming a project path.
