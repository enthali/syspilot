Technical Writer
================

.. req:: Technical Writer Role
   :id: SYSP_REQ_TECHNICAL_WRITER
   :status: approved
   :implements: SYSP_US_TECHNICAL_WRITER
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: docs/Syspilot Actors/Technical Writer.md

   The Technical Writer shall:

   - own user-facing documentation assigned by the applicable process,
     including user-facing ``Release notes`` in ``docs/releasenotes.md``
     (covering ``user-facing`` Changes only) under the Release Contract;
   - own one ``doc`` Need for each independently maintained user-facing
     documentation surface, with ``:realized_by:`` pointing to the rendered
     source and ``:includes:`` linking every requirement it contains in
     user-oriented form;
   - maintain the collection of ``doc`` Needs as the documentation ownership
     map, while keeping the realized user documentation free of Needs markup;
   - derive user-oriented explanations from authoritative product artifacts
     while preserving each source artifact owner's factual authority;
   - consult factual artifact owners directly for clarification and for review
     of accuracy and understandability; and
   - keep consultation distinct from Contract handoff so that messaging alone
     transfers neither current responsibility nor artifact ownership;
   - own the model considerations guide ``docs/model-considerations.md``,
     which carries its date, gives the reasoning for choosing a Copilot model and a starting model per Syspilot actor
     with the reasons, and holds the refresh steps; refresh it monthly, agree
     with the User every refresh that changes a recommendation, and only then
     leave the change of the ``model:`` lines of the agent files to the Admin;
   - maintain shipped Flight Profiles under ``profiles/``
     (``profiles/tool-dev/`` and ``profiles/generic/``) in every Syspilot
     Change through its ``Example sync`` row, deciding for each changed role
     card, Contract process, or ontology surface whether the change also holds
     for one or more shipped Flight Profiles under their clone-and-own boundary
     (``SYSP_REQ_FLIGHT_PROFILE_PACKAGE``).

.. vc:: Technical Writer maintains complete documentation traceability
   :id: SYSP_VC_TECHNICAL_WRITER_1
   :status: approved
   :verifies: SYSP_REQ_TECHNICAL_WRITER

   Each independently maintained user-facing surface has a ``doc`` Need with
   a valid realization path and complete ``includes`` links; changed
   requirements expose it through ``included_in``.

.. vc:: Documentation preserves factual authority
   :id: SYSP_VC_TECHNICAL_WRITER_2
   :status: approved
   :verifies: SYSP_REQ_TECHNICAL_WRITER

   Documentation evidence records direct factual-owner review of accuracy and
   understandability; consultation transfers neither ownership nor responsibility.

.. vc:: Documentation maintenance includes shipped Flight Profiles
   :id: SYSP_VC_TECHNICAL_WRITER_3
   :status: approved
   :verifies: SYSP_REQ_TECHNICAL_WRITER

   Syspilot's role card assigns Flight Profile sync maintenance across
   ``profiles/`` while shipped profile role cards stay project-neutral; a
   closed Change's ``Example sync`` row records its profile disposition.

.. vc:: Realized user documentation remains markup-free
   :id: SYSP_VC_TECHNICAL_WRITER_4
   :status: approved
   :verifies: SYSP_REQ_TECHNICAL_WRITER

   Realized user-facing documents contain no Needs markup.
