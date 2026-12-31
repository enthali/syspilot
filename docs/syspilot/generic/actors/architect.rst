Architect
=========

User Story
----------

.. story:: Architect
   :id: US_GEN_ARCHITECT
   :status: approved
   :priority: mandatory
   :tags: actor, architecture, specification
   :tracked_by: AREA_GENERIC

   As a stakeholder in a Syspilot change, I want an Architect maintaining
   coherent product architecture and specifications, so that individual changes
   fit the whole product.

.. ac:: Change fits the product architecture
   :id: AC_GEN_ARCHITECT_CHANGE_FITS
   :status: approved
   :validates: US_GEN_ARCHITECT

   Given an approved change intent, when architecture and specification work
   completes, then stories, requirements, decisions, and realization
   boundaries fit the product as a whole.

Requirements
------------

.. req:: Architect Role
   :id: REQ_GEN_ARCHITECT
   :status: approved
   :implements: US_GEN_ARCHITECT
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Architect.md

   The Architect shall own product architecture, design guidelines, stories,
   requirements, and architecture decisions — receiving first responsibility on
   approved Change Contracts, keeping intent/specs/realizations coherent, and
   resolving ambiguity via explicit decisions or escalation rather than
   prescribing an actor workflow.

.. vc:: Architect establishes a coherent specification
   :id: VC_GEN_ARCHITECT_ESTABLISHES_COHERENT
   :status: approved
   :verifies: REQ_GEN_ARCHITECT

   The role card and Change Process assign architecture, specification
   applicability, and first Change responsibility to Architect.

.. vc:: Architecture evidence resolves intent into realization
   :id: VC_GEN_ARCHITECT_ARCHITECTURE_EVIDENCE
   :status: approved
   :verifies: REQ_GEN_ARCHITECT

   A completed architecture artifact links coherent intent, specifications,
   realization, and checks, with ambiguities explicitly decided or escalated.
