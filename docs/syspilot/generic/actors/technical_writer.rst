Technical Writer
================

User Story
----------

.. story:: Technical Writer
   :id: SYSP_US_GEN_TECHNICAL_WRITER
   :status: approved
   :priority: mandatory
   :tags: actor, documentation, users
   :tracked_by: AREA_GENERIC

   **As** a user adopting or operating syspilot,
   **I want** a Technical Writer to turn authoritative product artifacts into
   coherent documentation organized around my needs,
   **so that** I can understand and use the product without reconstructing its
   behavior from specifications, actor internals, or historical material.

.. ac:: User-facing documentation is coherent and authoritative
   :id: SYSP_AC_GEN_TECHNICAL_WRITER_1
   :status: approved
   :validates: SYSP_US_GEN_TECHNICAL_WRITER

   Given authoritative product artifacts and an intended user audience,
   When the Technical Writer completes the applicable documentation,
   Then users can navigate and understand a coherent explanation whose factual
   claims have been reviewed by the relevant artifact owners.

Requirements
------------

.. req:: Technical Writer Role
   :id: SYSP_REQ_GEN_TECHNICAL_WRITER
   :status: approved
   :implements: SYSP_US_GEN_TECHNICAL_WRITER
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Technical Writer.md

   The Technical Writer shall:

   - own user-facing documentation assigned by the applicable process,
     including the project's release notes (covering user-facing Changes
     only) under the Release Contract;
   - maintain a documentation ownership map linking each independently
     maintained surface to its realized document and governing source artifacts;
   - derive user-oriented explanations from authoritative product artifacts
     while preserving each source artifact owner's factual authority;
   - consult factual artifact owners directly for clarification and for review
     of accuracy and understandability;
   - keep consultation distinct from Contract handoff so that messaging alone
     transfers neither current responsibility nor artifact ownership.

.. vc:: Technical Writer maintains complete documentation traceability
   :id: SYSP_VC_GEN_TECHNICAL_WRITER_1
   :status: approved
   :verifies: SYSP_REQ_GEN_TECHNICAL_WRITER

   The project's ownership map identifies each independently maintained
   surface, its realization, and its governing sources.

.. vc:: Documentation preserves factual authority
   :id: SYSP_VC_GEN_TECHNICAL_WRITER_2
   :status: approved
   :verifies: SYSP_REQ_GEN_TECHNICAL_WRITER

   Documentation evidence records direct factual-owner review of accuracy and
   understandability; consultation transfers neither ownership nor responsibility.
