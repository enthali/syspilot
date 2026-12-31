Tester
======

User Story
----------

.. story:: Tester
   :id: US_GEN_TESTER
   :status: approved
   :priority: mandatory
   :tags: actor, acceptance, testing
   :tracked_by: AREA_GENERIC

   As a stakeholder evaluating a change, I want a Tester challenging specified
   behavior independently of implementation, so that edge cases and unclear
   requirements surface before acceptance.

.. ac:: Specified behavior is tested independently
   :id: AC_GEN_TESTER_SPECIFIED_BEHAVIOR
   :status: approved
   :validates: US_GEN_TESTER

   Given an observable specification, when acceptance testing runs, then
   black-box scenarios challenge required behavior without relying on
   implementation details and record reproducible results.

Requirements
------------

.. req:: Tester Role
   :id: REQ_GEN_TESTER
   :status: approved
   :implements: US_GEN_TESTER
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Tester.md

   The Tester shall derive black-box normal/boundary/failure scenarios
   (automated in durable domain modules or adversarial walkthroughs), execute
   the Change's single full-suite gate (following the project's coding
   guidelines), provide User-validation means, record reproducible evidence,
   and escalate unclear specs to their owner.

.. vc:: Tester provides requirement-based black-box evidence
   :id: VC_GEN_TESTER_REQUIREMENT_BASED
   :status: approved
   :verifies: REQ_GEN_TESTER

   Scenarios trace to specified outcomes covering normal, boundary, and adverse
   cases without requiring implementation knowledge.

.. vc:: Tester delivers reproducible validation support
   :id: VC_GEN_TESTER_DELIVERS_REPRODUCIBLE
   :status: approved
   :verifies: REQ_GEN_TESTER

   Test evidence records targeted and single full-suite commands/results, any
   adversarial walkthrough trace, and User-validation means.

.. vc:: Tester returns specification questions to their owner
   :id: VC_GEN_TESTER_RETURNS_SPECIFICATION
   :status: approved
   :verifies: REQ_GEN_TESTER

   Unclear or inconsistent specifications are recorded as explicit questions to
   their owner rather than assumptions in test results.

.. vc:: Tester follows the coding guidelines
   :id: VC_GEN_TESTER_FOLLOWS_CODING
   :status: approved
   :verifies: REQ_GEN_TESTER

   The role card directs Tester to follow the project's coding guidelines when
   writing or changing tests without naming a project path.
