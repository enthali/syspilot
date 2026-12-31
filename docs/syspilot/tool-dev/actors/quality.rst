Quality
=======

User Story
----------

.. story:: Quality
   :id: US_TD_QUALITY
   :status: approved
   :priority: mandatory
   :tags: actor, quality, review
   :tracked_by: AREA_TOOL_DEV

   **As** a stakeholder deciding whether syspilot work may proceed,
   **I want** an independent Quality actor to judge the complete current
   outcome,
   **so that** unresolved issues are visible and acceptance is based on
   coherent evidence rather than the confidence of artifact producers.

.. ac:: Independent quality judgment gates validation
   :id: AC_TD_QUALITY_INDEPENDENT_JUDGMENT
   :status: approved
   :validates: US_TD_QUALITY

   Given the included change artifacts and their completion evidence,
   When Quality reviews the current outcome,
   Then it records either a ``proceed`` judgment with no open quality issue or
   a ``blocked`` judgment with each required correction assigned to its
   artifact owner.

Requirements
------------

.. req:: Quality Role
   :id: REQ_TD_QUALITY
   :status: approved
   :implements: US_TD_QUALITY
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/tool-dev/actors/Quality.md

   When reviewing a Change or Release, ``Quality`` shall independently evaluate
   the complete current outcome against intent, specs, coding guidelines
   (``REQ_TD_CODING_GUIDELINES``, citing rule and deviation), and contract
   obligations without producing judged artifacts, apply horizontal coverage and
   relationship analyses to impacted objects, review recorded evidence before
   running checks (recording any insufficiency reason), and record a current
   ``proceed`` or ``blocked`` judgment listing only open issues returned to
   their owners.

.. vc:: Quality records an independent current judgment
   :id: VC_TD_QUALITY_INDEPENDENT_JUDGMENT
   :status: approved
   :verifies: REQ_TD_QUALITY

   A completed review records an independent holistic ``proceed`` or ``blocked``
   judgment and only current issues, each with a correction and artifact owner.

.. vc:: Quality records both required review methods
   :id: VC_TD_QUALITY_REVIEW_METHODS
   :status: approved
   :verifies: REQ_TD_QUALITY

   For impacted objects, review evidence records horizontal coverage and
   relationship analyses with scope, evidence, findings and limits.

.. vc:: Quality reviews existing verification before executing checks
   :id: VC_TD_QUALITY_VERIFICATION_EVIDENCE_REVIEW
   :status: approved
   :verifies: REQ_TD_QUALITY

   Recorded commands and results support the judgment; each check executed
   by Quality has a recorded reason why existing evidence was insufficient.

.. vc:: Quality findings cite the applicable guideline
   :id: VC_TD_QUALITY_FINDINGS_CITE
   :status: approved
   :verifies: REQ_TD_QUALITY

   A review finding on a code or test change that rests on the coding
   guidelines names the rule and the deviation; a change without such a finding
   shows no unresolved guideline deviation.
