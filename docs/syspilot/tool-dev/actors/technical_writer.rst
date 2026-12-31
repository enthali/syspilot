Technical Writer
================

User Story
----------

.. story:: Technical Writer
   :id: US_TD_TECHNICAL_WRITER
   :status: approved
   :priority: mandatory
   :tags: actor, documentation, users
   :tracked_by: AREA_TOOL_DEV

   **As** a user adopting or operating syspilot,
   **I want** a Technical Writer to turn authoritative product artifacts into
   coherent documentation organized around my needs,
   **so that** I can understand and use the product without reconstructing its
   behavior from specifications, actor internals, or historical material.

.. ac:: User-facing documentation is coherent and authoritative
   :id: AC_TD_TECHNICAL_WRITER_USER_FACING
   :status: approved
   :validates: US_TD_TECHNICAL_WRITER

   Given authoritative product artifacts and an intended user audience,
   When the Technical Writer completes the applicable documentation,
   Then users can navigate and understand a coherent explanation whose factual
   claims have been reviewed by the relevant artifact owners.

Requirements
------------

.. req:: Technical Writer Role
   :id: REQ_TD_TECHNICAL_WRITER
   :status: approved
   :implements: US_TD_TECHNICAL_WRITER
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/tool-dev/actors/Technical Writer.md

   When documenting product behavior or release notes, ``Technical Writer``
   shall maintain the documentation ownership map, derive user-oriented
   explanations from authoritative artifacts, consult factual owners directly
   for accuracy and understandability without transferring responsibility, and
   keep consultation distinct from Contract handoff.

.. vc:: Technical Writer maintains complete documentation traceability
   :id: VC_TD_TECHNICAL_WRITER_DOCS_TRACEABILITY
   :status: approved
   :verifies: REQ_TD_TECHNICAL_WRITER

   The project's ownership map identifies each independently maintained
   surface, its realization, and its governing sources.

.. vc:: Documentation preserves factual authority
   :id: VC_TD_TECHNICAL_WRITER_FACTUAL_AUTHORITY
   :status: approved
   :verifies: REQ_TD_TECHNICAL_WRITER

   Documentation evidence records direct factual-owner review of accuracy and
   understandability; consultation transfers neither ownership nor responsibility.
