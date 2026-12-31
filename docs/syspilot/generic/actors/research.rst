Research
========

User Story
----------

.. story:: Research
   :id: US_GEN_RESEARCH
   :status: approved
   :priority: mandatory
   :tags: actor, research, evidence
   :tracked_by: AREA_GENERIC

   As a decision-maker facing uncertainty, I want a Research actor gathering
   evidence before specification work starts, so that decisions rest on facts
   rather than assumptions.

.. ac:: Uncertain question receives decision-ready evidence
   :id: AC_GEN_RESEARCH_UNCERTAIN_QUESTION
   :status: approved
   :validates: US_GEN_RESEARCH

   Given a material question unsuitable for direct specification, when Research
   completes, then verified facts, remaining uncertainty, and relevant dead
   ends support the owner's decision.

Requirements
------------

.. req:: Research Role
   :id: REQ_GEN_RESEARCH
   :status: approved
   :implements: US_GEN_RESEARCH
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Research.md

   The Research actor shall investigate material uncertainty (models, tools,
   ecosystems, feasibility) using inspectable evidence, separating verified
   facts from uncertainty, retaining decision-relevant negative results, and
   returning decision-ready findings without taking product-decision ownership.

.. vc:: Research returns evidence without taking decision ownership
   :id: VC_GEN_RESEARCH_RETURNS_EVIDENCE
   :status: approved
   :verifies: REQ_GEN_RESEARCH

   Research evidence names question and sources, separates verified facts from
   uncertainty, and records relevant negative results or dead ends.

.. vc:: Research findings leave the product decision with its owner
   :id: VC_GEN_RESEARCH_FINDINGS_LEAVE
   :status: approved
   :verifies: REQ_GEN_RESEARCH

   Role card and findings name the receiving decision owner without assigning
   the product decision to Research.
