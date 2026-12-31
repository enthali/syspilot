Quality
=======

User Story
----------

.. story:: Quality
   :id: US_GEN_QUALITY
   :status: approved
   :priority: mandatory
   :tags: actor, quality, review
   :tracked_by: AREA_GENERIC

   As a stakeholder deciding whether work may proceed, I want an independent
   Quality actor judging the complete outcome, so that acceptance rests on
   coherent evidence rather than producer confidence.

.. ac:: Independent quality judgment gates validation
   :id: AC_GEN_QUALITY_INDEPENDENT_JUDGMENT
   :status: approved
   :validates: US_GEN_QUALITY

   Given included artifacts and completion evidence, when Quality reviews the
   outcome, then it records ``proceed`` with no open issues or ``blocked``
   with each correction assigned to its artifact owner.

Requirements
------------

.. req:: Quality Role
   :id: REQ_GEN_QUALITY
   :status: approved
   :implements: US_GEN_QUALITY
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Quality.md

   The Quality actor shall independently evaluate impacted artifacts and
   evidence (without producing artifacts it judges) using horizontal coverage
   and relationship analyses, reviewing recorded checks before running any with
   a recorded reason, citing coding-guideline rule numbers
   (``REQ_GEN_CODING_GUIDELINES``), and recording ``proceed`` or ``blocked``
   with only currently open issues assigned to owners.

.. vc:: Quality records an independent current judgment
   :id: VC_GEN_QUALITY_INDEPENDENT_JUDGMENT
   :status: approved
   :verifies: REQ_GEN_QUALITY

   A completed review records an independent ``proceed`` or ``blocked``
   judgment with only currently open issues, each naming correction and owner.

.. vc:: Quality records both required review methods
   :id: VC_GEN_QUALITY_REVIEW_METHODS
   :status: approved
   :verifies: REQ_GEN_QUALITY

   For impacted objects, review records horizontal coverage and relationship
   analyses with scope, evidence, findings, and limits.

.. vc:: Quality reviews existing verification before executing checks
   :id: VC_GEN_QUALITY_VERIFICATION_EVIDENCE_REVIEW
   :status: approved
   :verifies: REQ_GEN_QUALITY

   Recorded commands/results back the judgment; any check Quality runs itself
   states why existing evidence was insufficient.

.. vc:: Quality findings cite the applicable guideline
   :id: VC_GEN_QUALITY_FINDINGS_CITE
   :status: approved
   :verifies: REQ_GEN_QUALITY

   Findings resting on coding guidelines name the rule number and deviation;
   clean reviews show zero unresolved guideline deviations.
