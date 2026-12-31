Technical Writer
================

User Story
----------

.. story:: Technical Writer
   :id: US_GEN_TECHNICAL_WRITER
   :status: approved
   :priority: mandatory
   :tags: actor, documentation, users
   :tracked_by: AREA_GENERIC

   As a user operating Syspilot, I want a Technical Writer turning
   authoritative artifacts into user-focused docs, so that I can understand the
   product without reading specs or actor internals.

.. ac:: User-facing documentation is coherent and authoritative
   :id: AC_GEN_TECHNICAL_WRITER_USER_FACING
   :status: approved
   :validates: US_GEN_TECHNICAL_WRITER

   Given authoritative artifacts and a target audience, when Technical Writer
   finishes docs, then explanations are coherent and factual claims are
   reviewed by their source artifact owners.

Requirements
------------

.. req:: Technical Writer Role
   :id: REQ_GEN_TECHNICAL_WRITER
   :status: approved
   :implements: US_GEN_TECHNICAL_WRITER
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Technical Writer.md

   The Technical Writer shall own assigned user-facing docs and release notes
   (user-facing Changes only), maintain a documentation ownership map linking
   each surface to its realization and sources, and consult factual owners for
   review without transferring responsibility or ownership.

.. vc:: Technical Writer maintains complete documentation traceability
   :id: VC_GEN_TECHNICAL_WRITER_DOCS_TRACEABILITY
   :status: approved
   :verifies: REQ_GEN_TECHNICAL_WRITER

   The ownership map names each independently maintained surface, its realized
   document, and its governing source artifacts.

.. vc:: Documentation preserves factual authority
   :id: VC_GEN_TECHNICAL_WRITER_FACTUAL_AUTHORITY
   :status: approved
   :verifies: REQ_GEN_TECHNICAL_WRITER

   Documentation evidence records direct factual-owner review of accuracy and
   understandability with consultation leaving ownership unchanged.
