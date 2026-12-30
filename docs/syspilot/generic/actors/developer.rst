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

   **As** a stakeholder in a syspilot change,
   **I want** a Developer to realize the specification and prove the
   implementation with focused verification,
   **so that** the delivered artifact works as intended and remains connected
   to its requirements.

.. ac:: Implementation realizes the specification
   :id: AC_GEN_DEVELOPER_1
   :status: approved
   :validates: US_GEN_DEVELOPER

   Given an applicable approved specification,
   When implementation work is completed,
   Then the changed artifacts realize that specification, with targeted
   automated verification for changed executable or machine-checkable behavior
   or a reasoned non-applicability record when only explanatory or process
   prose changed.

Requirements
------------

.. req:: Developer Role
   :id: REQ_GEN_DEVELOPER
   :status: approved
   :implements: US_GEN_DEVELOPER
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Developer.md

   The Developer shall:

   - own implementation and unit verification assigned by the applicable
     process;
   - realize the approved specification in maintainable product artifacts;
   - write and run targeted automated unit checks for changed executable or
     machine-checkable behavior while iterating, recording their commands and
     results, or record why automated unit checks are not applicable when only
     explanatory or process prose changed;
   - follow the project's coding guidelines when changing code or tests; and
   - surface simpler approaches, specification conflicts, and material
     implementation improvements to the responsible owner.

.. vc:: Developer provides a verified realization
   :id: VC_GEN_DEVELOPER_1
   :status: approved
   :verifies: REQ_GEN_DEVELOPER

   Completed implementation evidence identifies changed files and realization
   decisions, and records targeted unit-check commands and results or a
   reasoned non-applicability statement when no executable or
   machine-checkable surface changed.

.. vc:: Developer surfaces decisions outside implementation authority
   :id: VC_GEN_DEVELOPER_2
   :status: approved
   :verifies: REQ_GEN_DEVELOPER

   The role card and implementation evidence leave specification conflicts,
   simpler alternatives and material improvements with the responsible owner.

.. vc:: Developer follows the coding guidelines
   :id: VC_GEN_DEVELOPER_3
   :status: approved
   :verifies: REQ_GEN_DEVELOPER

   The role card states the duty to follow the project's coding guidelines when
   changing code or tests, without naming a project path.
