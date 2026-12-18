Technical Writer
================

.. req:: Technical Writer Role
   :id: SYSP_REQ_TECHNICAL_WRITER
   :status: approved
   :implements: SYSP_US_TECHNICAL_WRITER
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: profiles/tool-dev/actors/Technical Writer.md, profiles/generic/actors/Technical Writer.md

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
   :id: SYSP_VC_TECHNICAL_WRITER_1
   :status: approved
   :verifies: SYSP_REQ_TECHNICAL_WRITER

   The project's ownership map identifies each independently maintained
   surface, its realization, and its governing sources.

.. vc:: Documentation preserves factual authority
   :id: SYSP_VC_TECHNICAL_WRITER_2
   :status: approved
   :verifies: SYSP_REQ_TECHNICAL_WRITER

   Documentation evidence records direct factual-owner review of accuracy and
   understandability; consultation transfers neither ownership nor responsibility.

.. req:: Tool Development documentation traces to Needs
   :id: SYSP_REQ_PROFILE_TOOL_DEV_DOCUMENTATION_TRACE
   :status: approved
   :implements: SYSP_US_PROFILE_TOOL_DEV
   :specializes: SYSP_REQ_TECHNICAL_WRITER
   :realized_by: profiles/tool-dev/actors/Technical Writer.md

   The tool-dev Technical Writer maintains one ``doc`` Need per independently
   maintained user-facing surface. ``realized_by`` points to the user document
   and ``includes`` links the requirements that it presents. The documents
   themselves carry user-oriented prose without Needs markup.

.. vc:: Tool Development documentation links the requirements it explains
   :id: SYSP_VC_TECHNICAL_WRITER_3
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_DOCUMENTATION_TRACE

   Each independently maintained surface has a ``doc`` Need with a valid
   path and ``includes`` links; the requirements expose the surface through
   ``included_in``.

.. vc:: Realized user documentation remains markup-free
   :id: SYSP_VC_TECHNICAL_WRITER_4
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_DOCUMENTATION_TRACE

   Realized user-facing documents contain no Needs markup.

.. req:: Model Considerations Contract
   :id: SYSP_REQ_MODEL_CONSIDERATIONS
   :status: approved
   :implements: SYSP_US_CONTRACT_DOCUMENTS, SYSP_US_FLIGHT_PROFILES
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/model-considerations.md, profiles/generic/contracts/model-considerations.md

   Every shipped Flight Profile (``profiles/tool-dev/`` and
   ``profiles/generic/``, each clone-and-own under
   ``SYSP_REQ_FLIGHT_PROFILE_PACKAGE`` and linked to
   ``SYSP_REQ_CONTRACT_DOCUMENTS``) shall provide a two-part
   ``Model Considerations`` Contract at
   ``profiles/<id>/contracts/model-considerations.md``, listed in each
   profile's ``contracts/index.md`` and ``profile.toml`` ``contracts``
   inventory and installed at
   ``docs/<Project name> Contracts/model-considerations.md`` when selected
   during Setup (selected by default alongside the profile's other Contracts
   without a separate prompt). It serves as the reference example for
   Contract compactness and tone:

   - **Part 1 (Definitions):** opens by referencing ``contract-documents.md``,
     defines the domain terms under ``## Definitions``:
     ``Min Index`` (Artificial Analysis
     Intelligence Index table per actor including Subagents, set and changed
     only by the ``User``), ``Offering`` (selectable VS Code GitHub Copilot
     models and AIC prices per million tokens, excluding deprecated/unpriced
     models), ``Cost`` (observed token mix from Contract statistics, or list
     prices when absent), ``Recommendation`` (proposed model), ``Decision``, and
     ``Applied`` (before/after ``model:`` values for git-ignored agent files).
   - **Part 2 (Template):** carries the standard slim header
     (``Definitions`` pointer, ``Contract owner: Project Manager``,
     ``Current responsibility``, ``Current blocker``, ``Created``),
     ``## Handover log`` (``Date-Time | From Actor | To Actor | Note``),
     ``## Intent`` (keep actor model assignments on the most cost-effective
     current GitHub Copilot options meeting their minimum indexes; refresh
     regularly, especially when the offering changes),
     ``## Goals`` (``Goal | Owner | Oracle | Checked by | Status``) with two
     ``Admin``-owned, ``User``-checked Goals — **Decision** (the ``Decision``
     table holds each actor's ``Recommendation`` with index and prices; Oracle
     checks eligibility, lowest cost, higher index on ties, and ``Quality``
     on a different model family than ``Architect``, ``Developer``, and
     ``Tester``) and
     **Agent files** (every ``<actor>.agent.md`` holds its ``Decision`` model,
     recorded in ``Applied``, with Subagents set via ``/subagents``; Oracle
     checks each ``model:`` line against ``Applied`` and ``Decision``) — and
     ``## Records`` with ``### Decision`` and ``### Applied`` tables.
   - **Profile boundary:** ``profiles/generic/contracts/model-considerations.md``
     remains free of SDD/ontology obligations forbidden by
     ``SYSP_VC_PROFILE_GENERIC_PACKAGE_2``, and neither profile ships a
     ``scaffold/model-considerations.md``.

.. vc:: Model Considerations separates refresh Intent from Decision and Agent files
   :id: SYSP_VC_MODEL_CONSIDERATIONS_1
   :status: approved
   :verifies: SYSP_REQ_MODEL_CONSIDERATIONS

   Both shipped ``profiles/<id>/contracts/model-considerations.md`` files are listed in
   each profile's ``contracts/index.md`` and ``profile.toml`` ``contracts``
   array, open by referencing ``contract-documents.md``, define ``## Definitions``
   and ``## Template (Part 2)`` with ``## Handover log``, the shared refresh
   outcome in ``## Intent`` immediately before the two
   ``Admin``-owned / ``User``-checked ``## Goals`` rows (``Decision`` and
   ``Agent files`` with ``Status``), and ``## Records`` (``### Decision``,
   ``### Applied``) without repeating shared method rules or procedural
   workflow prose, and keep ``profiles/generic/contracts/model-considerations.md``
   free of forbidden SDD/ontology terms.
