Architect
=========

.. req:: Architect Role
   :id: SYSP_REQ_ARCHITECT
   :status: approved
   :implements: SYSP_US_ARCHITECT
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: profiles/tool-dev/actors/Architect.md, profiles/generic/actors/Architect.md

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
   :id: SYSP_VC_ARCHITECT_1
   :status: approved
   :verifies: SYSP_REQ_ARCHITECT

   The role card and Change Process assign architecture, specification
   applicability and first responsibility to Architect.

.. vc:: Architecture evidence resolves intent into realization
   :id: SYSP_VC_ARCHITECT_2
   :status: approved
   :verifies: SYSP_REQ_ARCHITECT

   A completed architecture artifact links coherent intent, specifications,
   realization and checks; ambiguities have explicit decisions or escalations.