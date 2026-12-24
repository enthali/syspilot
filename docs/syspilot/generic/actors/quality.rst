Quality
=======

User Story
----------

.. story:: Quality
   :id: SYSP_US_GEN_QUALITY
   :status: approved
   :priority: mandatory
   :tags: actor, quality, review
   :tracked_by: AREA_GENERIC

   **As** a stakeholder deciding whether syspilot work may proceed,
   **I want** an independent Quality actor to judge the complete current
   outcome,
   **so that** unresolved issues are visible and acceptance is based on
   coherent evidence rather than the confidence of artifact producers.

.. ac:: Independent quality judgment gates validation
   :id: SYSP_AC_GEN_QUALITY_1
   :status: approved
   :validates: SYSP_US_GEN_QUALITY

   Given the included change artifacts and their completion evidence,
   When Quality reviews the current outcome,
   Then it records either a ``proceed`` judgment with no open quality issue or
   a ``blocked`` judgment with each required correction assigned to its
   artifact owner.

Requirements
------------

.. req:: Quality Role
   :id: SYSP_REQ_GEN_QUALITY
   :status: approved
   :implements: SYSP_US_GEN_QUALITY
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Quality.md

   The Quality actor shall:

   - independently review all applicable artifacts and evidence without
     producing the artifacts it judges;
   - evaluate the current outcome holistically against its intent,
     specifications, verification, and process contract;
   - apply horizontal coverage analysis and relationship analysis to the
     objects the applicable Contract records as impacted, and record the
     selected scope, evidence, findings, and limits of both methods;
   - record a current ``proceed`` or ``blocked`` judgment;
   - review the commands and results that artifact owners recorded, executing
     a check itself only when a recorded result cannot support its judgment,
     and record the reason;
   - review code and test changes against the project's coding guidelines
     (``SYSP_REQ_GEN_CODING_GUIDELINES``) and name the applicable rule and the
     deviation in each finding that rests on it; and
   - keep only currently open quality issues, with each required correction
     returned to the owner of the affected artifact.
