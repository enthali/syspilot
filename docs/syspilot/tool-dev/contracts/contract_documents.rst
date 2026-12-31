Contract Documents
==================

User Story
----------

.. story:: Contract Documents
   :id: US_TD_CONTRACT_DOCUMENTS
   :status: approved
   :priority: mandatory
   :tags: process, contract, collaboration
   :tracked_by: AREA_TOOL_DEV

   **As** a participant in a syspilot process,
   **I want** one durable Contract Document to express the currently valid
   agreement, responsibility, evidence, and outcome of a process instance,
   **so that** participants can collaborate autonomously while the work remains
   understandable, inspectable, and closable without reconstructing its history
   from conversations or an actor's internal reasoning.

   **Context:**

   Contract Documents provide a common method for process-specific agreements.
   They preserve the state and evidence that remain relevant to the outcome;
   version control preserves how that state evolved.

.. ac:: Participants can determine the valid process state
   :id: AC_TD_CONTRACT_DOCUMENTS_PARTICIPANTS_DETERMINE
   :status: approved
   :validates: US_TD_CONTRACT_DOCUMENTS

   Given participants inspect a Contract Document during or after a process,
   When they determine what is valid, who must act, and whether the process can
   close,
   Then they can do so from the current document and its referenced evidence
   without reconstructing prior conversations or internal reasoning.

Contract Structure & Two-Part Rules
-----------------------------------

.. req:: Contract Document Structure And Single Rule Source
   :id: REQ_TD_CONTRACT_DOCUMENTS
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/contract-documents.md

   Every ``tool-dev`` Contract Document shall organize durable shared state
   around **Definitions**, **Intent** (only ``**Intent:**`` and
   ``**Oracle:**``), **Goals**, and **Records**, referencing
   ``contract-documents.md`` in its opening line instead of repeating shared
   rules or procedural workflow prose.

   ``profiles/tool-dev/contracts/contract-documents.md`` is the single source
   for the shared Contract method rules and cites ``model-considerations.md``
   as the compactness reference.

.. vc:: Contract method distinguishes shared Intent from accountable Goals
   :id: VC_TD_CONTRACT_DOCUMENTS_METHOD_DISTINGUISHES
   :status: approved
   :verifies: REQ_TD_CONTRACT_DOCUMENTS

   ``contract-documents.md`` defines the shared method rules once, places
   ``## Intent`` (only ``**Intent:**`` and ``**Oracle:**``) immediately before
   ``## Goals``, does not duplicate Intent
   as a Goal row or under Records, preserves the composition boundary
   without method-level operation modes, and
   cites ``model-considerations.md`` as the compactness reference; individual
   Contract kinds reference ``contract-documents.md`` in their opening line
   without duplicating shared rules or procedural workflow prose.

.. req:: Contract Goals Table And Status States
   :id: REQ_TD_CONTRACT_GOALS
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :specializes: REQ_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/contract-documents.md

   Every Contract shall declare ownership solely in one ``## Goals`` table
   (``Goal | Owner | Oracle | Checked by | Status``), using the five asymmetric
   states (``open``, ``done @ <sha>``, ``checked @ <sha>``, ``reopened``,
   ``n/a``) defined once in ``contract-documents.md``.

.. vc:: Goals table enforces single ownership and asymmetric status authority
   :id: VC_TD_CONTRACT_GOALS_SINGLE_OWNERSHIP
   :status: approved
   :verifies: REQ_TD_CONTRACT_GOALS

   The ``## Goals`` table uses ``Goal | Owner | Oracle | Checked by | Status``
   as the sole ownership declaration; each Goal produces its own result (an
   artifact, a changed state, or a decision) with checking kept in its
   ``Oracle`` and ``Checked by`` rather than a separate Goal row; the column
   and five-state definitions appear only in ``contract-documents.md`` (and
   the compact handling instruction), never repeated in individual Contracts;
   only ``Owner`` sets ``done @ <sha>``, only ``Checked by`` sets
   ``checked @ <sha>``, and ``Checked by`` or a blocked downstream actor may
   set ``reopened`` with a recorded reason.

.. req:: Contract Closure Requires Checked Active Goals
   :id: REQ_TD_CONTRACT_HANDOFF_AND_CLOSURE
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/contract-documents.md

   A Contract shall close only once all active checker Goals are
   ``checked @ <sha>`` and any terminal administrative closure Goal
   (``Checked by: —``) is ``done @ <sha>``.

.. vc:: Closure requires all active Goals checked and closure evidence
   :id: VC_TD_CONTRACT_GOALS_CLOSURE_GATE
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDOFF_AND_CLOSURE

   Closure requires every non-``n/a`` Goal with an assigned checker to be
   ``checked @ <sha>`` and any terminal administrative closure Goal
   (``Checked by: —``) to be ``done @ <sha>`` with recorded closure evidence.

.. req:: Contract Goals Reopen On Scope Widening
   :id: REQ_TD_CONTRACT_SCOPE_REOPEN
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/contract-documents.md

   When Contract scope widens, affected Goals shall be set to ``reopened``
   before further work proceeds on those Goals.

.. vc:: Scope widening reopens affected Goals
   :id: VC_TD_CONTRACT_GOALS_SCOPE_WIDENING
   :status: approved
   :verifies: REQ_TD_CONTRACT_SCOPE_REOPEN

   When a Contract's scope widens, each affected previously completed or
   checked Goal transitions to ``reopened`` with its reason recorded.

.. req:: Contract Owner Hands Off Directly To Checker
   :id: REQ_TD_CONTRACT_CHECKER_HANDOFF
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/contract-documents.md

   After setting a Goal to ``done @ <sha>``, the ``Owner`` shall hand off
   directly to ``Checked by`` (and request ``User`` checks in chat with the
   Contract open).

.. vc:: Goal completion hands off directly to Checked by
   :id: VC_TD_CONTRACT_GOALS_GOAL_COMPLETION
   :status: approved
   :verifies: REQ_TD_CONTRACT_CHECKER_HANDOFF

   After marking a Goal ``done @ <sha>``, the ``Owner`` hands off directly to
   the Goal's ``Checked by`` Actor (even when ``Checked by`` owns no Goal),
   requesting ``User`` checks in chat with the Contract open when
   ``Checked by`` is ``User``.

.. req:: Contract Current State, Records And Handover Log
   :id: REQ_TD_CONTRACT_STATE
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :specializes: REQ_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/contract-documents.md

   Every Contract shall replace stale facts and resolved blockers in place
   (keeping only ``## Handover log`` append-only, with ``Current
   responsibility`` authoritative), and record Quality review in one uniform
   ``### Findings & Final Approval`` table (retaining resolved findings as
   ``resolved @ <sha>`` citing the resolving working-branch commit, capped at
   five rounds before escalating to ``Project Manager`` and ``User``).

.. vc:: Contract state replaces stale fields, retains resolved findings, and bounds append-only history
   :id: VC_TD_CONTRACT_STATE_REPLACES_STALE
   :status: approved
   :verifies: REQ_TD_CONTRACT_STATE

   Blockers and stale facts are replaced in place, ``## Records`` holds only
   durable facts/outcomes, ``### Findings & Final Approval`` uses the uniform
   ``Round | Severity | Goal | Owner | Finding or approval | Commit`` schema,
   retains resolved findings marked ``resolved @ <sha>`` in their row (citing
   the resolving working-branch commit, not the re-check commit, with no new
   column), and enforces the max-5 Quality review rounds escalation to Project
   Manager and User, ``## Handover log`` uses
   ``Date-Time | From Actor | To Actor | Note`` as the sole append-only table,
   and ``Current responsibility`` remains authoritative.

.. req:: Two-Part Multi-Instance Contracts And Compactness Boundary
   :id: REQ_TD_CONTRACT_TWO_PART
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :specializes: REQ_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/contract-documents.md

   Every multi-instance ``tool-dev`` Contract kind shall separate Part 1
   (``## Definitions``, opening with ``contract-documents.md``) from a slim
   Part 2 runtime template (``Definitions`` pointer, header, ``## Handover
   log``, ``## Intent``, ``## Goals``, ``## Records``), omitting
   ``**Contract owner:**`` and workflow prose while leaving single-run Setup
   Contracts single-document and Jarvis instructions untouched.

.. vc:: Multi-instance Contract templates link Part 1 and omit duplicated prose
   :id: VC_TD_CONTRACT_TWO_PART_MULTI_INSTANCE
   :status: approved
   :verifies: REQ_TD_CONTRACT_TWO_PART

   Each consolidated multi-instance canonical and Flight Profile Contract opens
   with a reference to ``contract-documents.md``, keeps Part 1 ``## Definitions``
   separate from a slim Part 2 template with ``**Definitions:**`` read-first
   pointer, ``## Handover log``, ``## Intent``
   immediately before ``## Goals``, and
   ``## Records`` (omitting ``**Contract owner:**`` and any workflow/process-definition prose), includes
   ``**Assigned crew:**`` and ``## Resources`` in execution Contracts.

.. vc:: Compacted instruction and Contracts preserve invariants and leave Jarvis files untouched
   :id: VC_TD_CONTRACT_TWO_PART_COMPACTED_INSTRUCTION
   :status: approved
   :verifies: REQ_TD_CONTRACT_TWO_PART

   ``.github/instructions/syspilot.contract-handling.instructions.md`` retains
   ``applyTo: "**"`` and every binding handoff, ACK, consultation, blocker, and
   Goal-state invariant in compact form; Jarvis-managed
   ``jarvis-*.instructions.md`` are unchanged; all Contract filenames remain
   stable.

Model Considerations Contract
-----------------------------

.. req:: Model Considerations Contract
   :id: REQ_TD_MODEL_CONSIDERATIONS
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS, US_FLIGHT_PROFILES
   :specializes: REQ_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/model-considerations.md

   ``profiles/tool-dev/contracts/model-considerations.md`` (specializing
   ``REQ_MODEL_CONSIDERATIONS``) shall provide the two-part compactness
   reference Contract registered in ``contracts/index.md`` and ``profile.toml``
   (with no ``scaffold/model-considerations.md``), defining the ``Decision``
   and ``Agent files`` Goals (``Admin`` / ``User``) and ``### Decision`` /
   ``### Applied`` records.

   ``profiles/tool-dev/contracts/model-considerations.md`` is the single source
   for the domain terms and exact template wording.

.. vc:: Model Considerations separates refresh Intent from Decision and Agent files
   :id: VC_TD_MODEL_CONSIDERATIONS_SEPARATES_REFRESH
   :status: approved
   :verifies: REQ_TD_MODEL_CONSIDERATIONS

   ``profiles/tool-dev/contracts/model-considerations.md`` is listed in
   ``profiles/tool-dev/contracts/index.md`` and ``profiles/tool-dev/profile.toml`` ``contracts``
   array, open by referencing ``contract-documents.md``, define ``## Definitions``
   and ``## Template (Part 2)`` with ``## Handover log``, the shared refresh
   outcome in ``## Intent`` immediately before the two
   ``Admin``-owned / ``User``-checked ``## Goals`` rows (``Decision`` and
   ``Agent files`` with ``Status``), and ``## Records`` (``### Decision``,
   ``### Applied``) without repeating shared method rules or procedural
   workflow prose, and keep ``profiles/tool-dev/`` free of ``scaffold/model-considerations.md``.
