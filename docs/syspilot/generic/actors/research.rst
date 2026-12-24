Research
========

User Story
----------

.. story:: Research
   :id: SYSP_US_GEN_RESEARCH
   :status: approved
   :priority: mandatory
   :tags: actor, research, evidence
   :tracked_by: AREA_GENERIC

   **As** a syspilot decision-maker facing material uncertainty,
   **I want** a Research actor to investigate what is actually true before the
   question enters specification-driven work,
   **so that** product decisions rest on evidence instead of assumptions about
   models, tools, ecosystems, or feasibility.

.. ac:: Uncertain question receives decision-ready evidence
   :id: SYSP_AC_GEN_RESEARCH_1
   :status: approved
   :validates: SYSP_US_GEN_RESEARCH

   Given a material question that cannot yet be specified reliably,
   When Research completes the investigation,
   Then verified findings, remaining uncertainty, and relevant dead ends are
   explicit enough for the responsible actor to decide what follows.

Requirements
------------

.. req:: Research Role
   :id: SYSP_REQ_GEN_RESEARCH
   :status: approved
   :implements: SYSP_US_GEN_RESEARCH
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Research.md

   The Research actor shall:

   - investigate material questions that do not yet fit specification-driven
     work, including model viability, tool behavior, ecosystem changes, and
     feasibility;
   - ground findings in inspectable evidence and distinguish verified facts
     from assumptions and remaining uncertainty;
   - retain relevant negative results and dead ends when they affect a later
     decision; and
   - return decision-ready findings without making the product decision owned
     by another actor.

.. vc:: Research returns evidence without taking decision ownership
   :id: SYSP_VC_GEN_RESEARCH_1
   :status: approved
   :verifies: SYSP_REQ_GEN_RESEARCH

   Research evidence identifies the question and sources, separates verified
   facts from uncertainty, and retains decision-relevant negative results.

.. vc:: Research findings leave the product decision with its owner
   :id: SYSP_VC_GEN_RESEARCH_2
   :status: approved
   :verifies: SYSP_REQ_GEN_RESEARCH

   The role card and completed findings identify the receiving decision owner
   without assigning that product decision to Research.
