Tester
======

User Story
----------

.. story:: Tester
   :id: SYSP_US_GEN_TESTER
   :status: approved
   :priority: mandatory
   :tags: actor, acceptance, testing
   :tracked_by: AREA_GENERIC

   **As** a stakeholder evaluating a syspilot change,
   **I want** a Tester to challenge the specified behavior independently of
   its implementation,
   **so that** loopholes, edge cases, and unclear requirements are exposed
   before the outcome is accepted.

.. ac:: Specified behavior is tested independently
   :id: SYSP_AC_GEN_TESTER_1
   :status: approved
   :validates: SYSP_US_GEN_TESTER

   Given a change with an observable outcome and specification,
   When acceptance testing is applicable,
   Then black-box scenarios challenge the required behavior without relying on
   implementation knowledge and record reproducible results.

Requirements
------------

.. req:: Tester Role
   :id: SYSP_REQ_GEN_TESTER
   :status: approved
   :implements: SYSP_US_GEN_TESTER
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Tester.md

   The Tester shall:

   - determine the applicability of acceptance testing assigned by the
     applicable process;
   - derive black-box scenarios from the observable outcome, stories,
     acceptance criteria, and requirements without relying on implementation
     details;
   - maintain automated requirement tests in durable domain modules for
     executable and machine-checkable behavior, challenge unautomated process
     or document behavior through recorded adversarial scenario walkthroughs,
     execute the Change's single full-suite gate, and provide the means for
     User validation;
   - challenge normal behavior, boundaries, loopholes, and failure conditions;
   - follow the project's coding guidelines when writing or changing tests; and
   - record reproducible commands, timings or results, and walkthrough
     evidence, surfacing unclear or inconsistent specifications to their owner.

.. vc:: Tester provides requirement-based black-box evidence
   :id: SYSP_VC_GEN_TESTER_1
   :status: approved
   :verifies: SYSP_REQ_GEN_TESTER

   Acceptance scenarios trace to specified outcomes, cover normal, boundary
   and adverse cases through domain-organized automated requirement tests or
   recorded adversarial walkthroughs as applicable, and require no
   implementation knowledge.

.. vc:: Tester delivers reproducible validation support
   :id: SYSP_VC_GEN_TESTER_2
   :status: approved
   :verifies: SYSP_REQ_GEN_TESTER

   Applicable test evidence records the Tester's targeted and single
   full-suite gate commands and results, any adversarial walkthrough trace,
   the reproducible outcome and means for User validation.

.. vc:: Tester returns specification questions to their owner
   :id: SYSP_VC_GEN_TESTER_3
   :status: approved
   :verifies: SYSP_REQ_GEN_TESTER

   Unclear or inconsistent specifications have explicit questions for their
   owner rather than unowned assumptions in the test result.

.. vc:: Tester follows the coding guidelines
   :id: SYSP_VC_GEN_TESTER_4
   :status: approved
   :verifies: SYSP_REQ_GEN_TESTER

   The role card states the duty to follow the project's coding guidelines when
   writing or changing tests, without naming a project path.
