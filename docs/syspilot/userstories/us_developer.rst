Developer
=========

.. story:: Developer
   :id: SYSP_US_DEVELOPER
   :status: approved
   :priority: mandatory
   :tags: actor, implementation, verification
   :tracked_by: ROOT_SYSPILOT

   **As** a stakeholder in a syspilot change,
   **I want** a Developer to realize the specification and prove the
   implementation with focused verification,
   **so that** the delivered artifact works as intended and remains connected
   to its requirements.

.. ac:: Implementation realizes the specification
   :id: SYSP_AC_DEVELOPER_1
   :status: approved
   :validates: SYSP_US_DEVELOPER

   Given an applicable approved specification,
   When implementation work is completed,
   Then the changed artifacts realize that specification, with targeted
   automated verification for changed executable or machine-checkable behavior
   or a reasoned non-applicability record when only explanatory or process
   prose changed.