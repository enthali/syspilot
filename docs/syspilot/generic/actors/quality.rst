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
   :id: AC_GEN_QUALITY_1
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
