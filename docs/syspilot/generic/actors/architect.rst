Architect
=========

User Story
----------

.. story:: Architect
   :id: SYSP_US_GEN_ARCHITECT
   :status: approved
   :priority: mandatory
   :tags: actor, architecture, specification
   :tracked_by: AREA_GENERIC

   **As** a stakeholder in a syspilot change,
   **I want** an Architect to maintain coherent product architecture and
   specifications,
   **so that** individual changes fit the whole product rather than being only
   locally correct.

.. ac:: Change fits the product architecture
   :id: SYSP_AC_GEN_ARCHITECT_1
   :status: approved
   :validates: SYSP_US_GEN_ARCHITECT

   Given an approved change intent,
   When architecture and specification work is completed,
   Then the applicable stories, requirements, architecture decisions, and
   realization boundaries are coherent with the product as a whole.

Requirements
------------

.. req:: Architect Role
   :id: SYSP_REQ_GEN_ARCHITECT
   :status: approved
   :implements: SYSP_US_GEN_ARCHITECT
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Architect.md

   The Architect shall:

   - own product architecture, design guidelines, stories, requirements, and
     architecture decisions assigned by the applicable process;
   - receive first responsibility for an approved Change Contract and
     determine the applicable architecture and specification work;
   - maintain consistency between intent, specifications, realized artifacts,
     and the wider product architecture; and
   - resolve ambiguity through explicit decisions or escalation rather than
     embedding a prescribed actor workflow.

.. vc:: Architect establishes a coherent specification
   :id: SYSP_VC_GEN_ARCHITECT_1
   :status: approved
   :verifies: SYSP_REQ_GEN_ARCHITECT

   The role card and Change Process assign architecture, specification
   applicability and first responsibility to Architect.

.. vc:: Architecture evidence resolves intent into realization
   :id: SYSP_VC_GEN_ARCHITECT_2
   :status: approved
   :verifies: SYSP_REQ_GEN_ARCHITECT

   A completed architecture artifact links coherent intent, specifications,
   realization and checks; ambiguities have explicit decisions or escalations.
