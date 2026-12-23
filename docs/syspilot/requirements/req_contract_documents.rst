Contract Documents
==================

.. req:: Contract Document Structure And Single Rule Source
   :id: SYSP_REQ_CONTRACT_DOCUMENTS
   :status: approved
   :implements: SYSP_US_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/contract-documents.md, profiles/generic/contracts/contract-documents.md

   A Contract Document shall be the durable shared state of a goal-driven
   agreement, organized around **Definitions**, **Intent**, **Goals**, and **Records** —
   never a step-by-step workflow or procedural runbook.

   A Contract shall state its shared outcome in a concise ``## Intent``
   immediately before ``## Goals``. The Intent explains what the actors aim to
   achieve together; it is not a Goal row or a second source of ownership or
   status. The Goals are the individually accountable, verifiable deliverables
   and gates that realize the Intent. Records keep evidence, not the Intent.

   Each Flight Profile's ``contracts/contract-documents.md`` shall state the shared Contract method
   rules once and cite ``model-considerations.md`` as the canonical reference
   example for Contract tone, structure, and compactness. Each individual
   Contract kind shall reference ``contract-documents.md`` in its opening line
   instead of repeating shared rules or procedural boilerplate. Quality shall
   guard Contracts against process or workflow prose creep during review.

   Multiple goals in one Contract shall share a single responsibility, release,
   validation, and integration boundary. Collaboration and operation modes
   shall be defined by individual Contracts, not the Contract Document method.

.. vc:: Contract method distinguishes shared Intent from accountable Goals
   :id: SYSP_VC_CONTRACT_DOCUMENTS_1
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_DOCUMENTS

   ``contract-documents.md`` defines the shared method rules once, places
   ``## Intent`` immediately before ``## Goals``, does not duplicate Intent
   as a Goal row or under Records, preserves the composition boundary
   without method-level operation modes, and
   cites ``model-considerations.md`` as the compactness reference; individual
   Contract kinds reference ``contract-documents.md`` in their opening line
   without duplicating shared rules or procedural workflow prose.

.. req:: Contract Goals, Ownership And Status Invalidation
   :id: SYSP_REQ_CONTRACT_GOALS
   :status: approved
   :implements: SYSP_US_CONTRACT_DOCUMENTS
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/contract-documents.md, profiles/generic/contracts/contract-documents.md

   Every Contract shall express its deliverables and gates in one ``## Goals``
   table with columns ``Goal | Owner | Oracle | Checked by | Status``. That
   table shall be the sole statement of goal ownership; section headings and
   prose shall declare no second owner. The meaning of the ``## Goals`` columns
   and the five ``Status`` states shall be defined once in
   ``contract-documents.md`` (and summarized in
   ``.github/instructions/syspilot.contract-handling.instructions.md``), never
   repeated inside individual Contract Part 1 or Part 2 documents.

   Each Goal row shall use five states with asymmetric write authority:

   - ``open`` — not yet delivered (initial state);
   - ``done @ <sha>`` — set only by ``Owner`` once the Goal is delivered at
     commit ``<sha>``;
   - ``checked @ <sha>`` — set only by ``Checked by`` once the ``Oracle``
     passes against commit ``<sha>``;
   - ``reopened`` — may be set by ``Checked by`` or by a blocked downstream
     actor with the reason recorded in ``## Records``, identifying the
     ``Owner`` who must act again;
   - ``n/a`` — reasoned tailoring exclusion recorded directly in the Goal row,
     with no central tailoring list.

   When scope widens, affected Goals shall become ``reopened``. When requesting
   a ``User``-checked Goal, the asking actor shall present the Contract to the
   User in that same step. A terminal administrative closure Goal (such as
   ``Integration & Closure`` or ``Closure``) may use ``Checked by: —`` so the
   ``Contract owner`` does not purport to independently self-check closure; it
   completes at ``done @ <sha>`` with traceable closure evidence in
   ``## Records`` once all prior active Goals are ``checked @ <sha>``. A
   Contract closes when every non-``n/a`` Goal with an assigned checker is
   ``checked @ <sha>`` and any terminal administrative closure Goal
   (``Checked by: —``) is ``done @ <sha>``.

.. vc:: Goals table enforces single ownership and asymmetric status authority
   :id: SYSP_VC_CONTRACT_GOALS_1
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_GOALS

   The ``## Goals`` table uses ``Goal | Owner | Oracle | Checked by | Status``
   as the sole ownership declaration; the column and five-state definitions
   appear only in ``contract-documents.md`` (and the compact handling
   instruction), never repeated in individual Contracts; only ``Owner`` sets
   ``done @ <sha>``, only ``Checked by`` sets ``checked @ <sha>``, and
   ``Checked by`` or a blocked downstream actor may set ``reopened`` with a
   recorded reason.

.. vc:: Closure requires all active Goals checked and User-gate presentation
   :id: SYSP_VC_CONTRACT_GOALS_2
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_GOALS

   Scope widening reopens affected Goals, requesting a ``User``-checked Goal
   presents the Contract in the same step, and closure requires every
   non-``n/a`` Goal with an assigned checker to be ``checked @ <sha>`` and any
   terminal administrative closure Goal (``Checked by: —``) to be
   ``done @ <sha>`` with recorded closure evidence.

.. req:: Contract Current State, Records And Handover Log
   :id: SYSP_REQ_CONTRACT_STATE
   :status: approved
   :implements: SYSP_US_CONTRACT_DOCUMENTS
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/contract-documents.md, profiles/generic/contracts/contract-documents.md

   A Contract shall retain durable current state and ``## Records`` (inspectable
   facts and outcomes needed to verify Oracles or preserve otherwise untracked
   state), replacing resolved blockers and stale facts in place rather than
   accumulating an event log; Git preserves history. Resolved findings are an
   explicit exception below so finding history survives squash integration.

   Only ``## Handover log`` (``Date-Time | From Actor | To Actor | Note``)
   shall be append-only. ``Current responsibility`` in the header remains
   authoritative over the log.

   Every Quality-checked Contract shall record Quality findings and final
   approval in one uniform ``### Findings & Final Approval`` table under
   ``## Records`` with columns
   ``Round | Severity | Goal | Owner | Finding or approval | Commit``
   (``Severity``: ``blocker | major | minor``, or ``—`` on ``No findings`` and
   final approval rows). Resolved findings stay in the table marked
   ``resolved @ <sha>`` in their existing row (no new column), where ``<sha>``
   is the commit on the working branch that resolves the finding (not the
   re-check commit), because squash integration does not reliably preserve
   cited commits. Open findings retain their discovery round. Quality review
   shall run for at most five rounds; if open findings remain after Round 5,
   Quality shall stop the loop, set ``Current blocker``, and escalate with a
   current status report of open and identified issues to ``Project Manager``
   and ``User`` (who may authorize additional rounds, adjust scope, or abort).

.. vc:: Contract state replaces stale fields, retains resolved findings, and bounds append-only history
   :id: SYSP_VC_CONTRACT_STATE_1
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_STATE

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
   :id: SYSP_REQ_CONTRACT_TWO_PART
   :status: approved
   :implements: SYSP_US_CONTRACT_DOCUMENTS
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/contract-documents.md, profiles/generic/contracts/contract-documents.md

   Every multi-instance Contract kind (canonical and Flight Profile templates,
   including ``change.md``, ``model-considerations.md``, ``release.md``,
   ``process-change.md``, ``migration.md``, ``update.md``, and any future multi-instance kind)
   shall follow a two-part structure:

   - **Part 1 (Definitions)** opens by referencing ``contract-documents.md``,
     defines domain terms, sources, and standing constraints under
     ``## Definitions`` without prescribing deliverables, and holds
     ``## Template (Part 2)`` —
     with no ``Process Definition``, ``Contract Rules``, or step-by-step
     workflow sections.
   - **Part 2 (Slim runtime template)** is copied per instance and carries the
     header (``Status``, ``Definitions`` pointer with read-first instruction,
     ``Contract owner``, ``Current responsibility``, ``Current blocker``,
     ``Created``, plus ``Assigned crew`` and ``## Resources`` in execution
     Contracts), ``## Handover log``, ``## Intent``, ``## Goals``, and
     ``## Records``, without
     duplicating Part 1 definitions or shared method rules.

   Single-run materialized Contracts (``setup.md``, ``setup-admin.md``) stay
   single-document. Previously materialized instances may retain their
   legacy structure.
   Contract documents and
   ``.github/instructions/syspilot.contract-handling.instructions.md`` shall
   stay compact without redundant prose while preserving every binding
   invariant and filename; Jarvis-managed
   ``.github/instructions/jarvis-*.instructions.md`` shall remain untouched.

.. vc:: Multi-instance Contract templates link Part 1 and omit duplicated prose
   :id: SYSP_VC_CONTRACT_TWO_PART_1
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_TWO_PART

   Each consolidated multi-instance canonical and Flight Profile Contract opens
   with a reference to ``contract-documents.md``, keeps Part 1 ``## Definitions``
   separate from a slim Part 2 template with ``**Definitions:**`` read-first
   pointer, ``**Contract owner:**``, ``## Handover log``, ``## Intent``
   immediately before ``## Goals``, and
   ``## Records`` (with no workflow/process-definition prose), includes
   ``**Assigned crew:**`` and ``## Resources`` in execution Contracts.

.. vc:: Compacted instruction and Contracts preserve invariants and leave Jarvis files untouched
   :id: SYSP_VC_CONTRACT_TWO_PART_2
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_TWO_PART

   ``.github/instructions/syspilot.contract-handling.instructions.md`` retains
   ``applyTo: "**"`` and every binding handoff, ACK, consultation, blocker, and
   Goal-state invariant in compact form; Jarvis-managed
   ``jarvis-*.instructions.md`` are unchanged; all Contract filenames remain
   stable.
