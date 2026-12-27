Contract Documents
==================

User Story
----------

.. story:: Contract Documents
   :id: SYSP_US_CONTRACT_DOCUMENTS
   :status: approved
   :priority: mandatory
   :tags: process, contract, collaboration
   :tracked_by: AREA_CORE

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
   :id: SYSP_AC_CONTRACT_DOCUMENTS_1
   :status: approved
   :validates: SYSP_US_CONTRACT_DOCUMENTS

   Given participants inspect a Contract Document during or after a process,
   When they determine what is valid, who must act, and whether the process can
   close,
   Then they can do so from the current document and its referenced evidence
   without reconstructing prior conversations or internal reasoning.

Contract Structure & Two-Part Rules
-----------------------------------

.. req:: Contract Document Structure And Single Rule Source
   :id: SYSP_REQ_CONTRACT_DOCUMENTS
   :status: approved
   :implements: SYSP_US_CONTRACT_DOCUMENTS

   A Contract Document shall be the durable shared state of a goal-driven
   agreement, organized around **Definitions**, **Intent**, **Goals**, and **Records** —
   never a step-by-step workflow or procedural runbook.

   A Contract shall state its shared outcome in a concise ``## Intent``
   immediately before ``## Goals``, containing only ``**Intent:**`` and
   ``**Oracle:**`` (leaving the solution space open for better or global
   designs). The Intent explains what the actors aim to achieve together; it is
   not a Goal row or a second source of ownership or status. The Goals are the
   individually accountable, verifiable deliverables and gates that realize the
   Intent. Records keep evidence, not the Intent.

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
   ``## Intent`` (only ``**Intent:**`` and ``**Oracle:**``) immediately before
   ``## Goals``, does not duplicate Intent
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

   Every Contract shall express its deliverables and gates in one ``## Goals``
   table with columns ``Goal | Owner | Oracle | Checked by | Status``. That
   table shall be the sole statement of goal ownership; section headings and
   prose shall declare no second owner. Each Goal shall produce its own result
   — an artifact, a changed state, or a decision; checking that result belongs
   to its ``Oracle`` and ``Checked by``, not a separate Goal row. The meaning
   of the ``## Goals`` columns and the five ``Status`` states shall be defined
   once in ``contract-documents.md`` (and summarized in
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

   When scope widens, affected Goals shall become ``reopened``. After setting
   a Goal to ``done @ <sha>``, the ``Owner`` shall hand off directly to its
   ``Checked by`` (whether or not ``Checked by`` owns a Goal). When requesting
   a ``User``-checked Goal, the asking actor shall request it in chat and
   present the Contract to the User in that same step. A terminal
   administrative closure Goal (such as
   ``Integration & Closure`` or ``Closure``) may use ``Checked by: —`` so its
   ``Owner`` does not purport to independently self-check closure; it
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
   as the sole ownership declaration; each Goal produces its own result (an
   artifact, a changed state, or a decision) with checking kept in its
   ``Oracle`` and ``Checked by`` rather than a separate Goal row; the column
   and five-state definitions appear only in ``contract-documents.md`` (and
   the compact handling instruction), never repeated in individual Contracts;
   only ``Owner`` sets ``done @ <sha>``, only ``Checked by`` sets
   ``checked @ <sha>``, and ``Checked by`` or a blocked downstream actor may
   set ``reopened`` with a recorded reason.

.. vc:: Closure requires all active Goals checked and User-gate presentation
   :id: SYSP_VC_CONTRACT_GOALS_2
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_GOALS

   Scope widening reopens affected Goals, after ``done @ <sha>`` the ``Owner``
   hands off directly to ``Checked by`` (even when ``Checked by`` owns no
   Goal), requesting a ``User``-checked Goal requests it in chat and presents
   the Contract in the same step, and closure requires every non-``n/a`` Goal
   with an assigned checker to be ``checked @ <sha>`` and any terminal
   administrative closure Goal (``Checked by: —``) to be ``done @ <sha>`` with
   recorded closure evidence.

.. req:: Contract Current State, Records And Handover Log
   :id: SYSP_REQ_CONTRACT_STATE
   :status: approved
   :implements: SYSP_US_CONTRACT_DOCUMENTS
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS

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
     ``Current responsibility``, ``Current blocker``,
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
   pointer, ``## Handover log``, ``## Intent``
   immediately before ``## Goals``, and
   ``## Records`` (omitting ``**Contract owner:**`` and any workflow/process-definition prose), includes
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

Contract Responsibility Handling
--------------------------------

.. req:: Contract Responsibility Handling
   :id: SYSP_REQ_CONTRACT_HANDLING
   :status: approved
   :implements: SYSP_US_CONTRACT_DOCUMENTS
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS

   Every actor shall receive one concise workspace-shared instruction that:

   - treats ``Current responsibility`` as temporary Contract authority,
     preserving durable ``Owner`` and ``Checked by`` authority;
   - states the five Goal states concisely (``open``, ``done @ <sha>`` set only
     by ``Owner``, ``checked @ <sha>`` set only by ``Checked by``, ``reopened``
     set by ``Checked by`` or a blocked downstream actor with reason in
     ``Records``, and ``n/a``);
   - after ``done @ <sha>``, hands off directly to the Goal's ``Checked by``
     (whether or not ``Checked by`` owns a Goal; requesting a ``User`` check
     in chat), and otherwise selects the next logical included owner able to
     progress the Contract;
   - commits Contract status, records, responsibility and owned artifacts as
     one consistent state before notification;
   - names the Contract path and the committed state in the ``HANDOFF`` message
     and nothing else, leaving outcome in the last log line and work in open
     Goals;
   - requires, before starting received work, receiver refresh of its own
     ``context.md``, role card, Contract instance and (when named by the
     instance's ``Definitions`` header field, or ``Process`` in not-yet-migrated
     Contracts) governing Part 1 definitions document, then verification that
     the named commit's header names itself, before ``ACK``; mismatch requires
     escalation instead;
   - permits ``CONSULT`` and ``CONSULTRESPOND`` between any actors without
     responsibility transfer or consultation writes to Contract/versioned artifacts;
   - keeps notes and messages short, factual and direct, without recited
     evidence or instructions to the next Goal's owner; and
   - records an actionable blocker and escalates when no included owner can
     progress; questions and escalation transfer no responsibility.

   ``HANDOFF`` and ``CONSULT`` shall use the Kernel's ``SEND``;
   ``ACK`` and ``CONSULTRESPOND`` shall use ``RESPOND``. The instruction shall
   not redefine transport. Committed single-writer consistency takes priority
   over uninterrupted communication; the brief notification gap is accepted.

.. vc:: Handoff refers to an already committed consistent state
   :id: SYSP_VC_CONTRACT_HANDLING_1
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_HANDLING

   A completed handoff names only the Contract path and commit; that commit
   contains the status, evidence, owned work and next responsibility. After
   ``done @ <sha>``, next responsibility is ``Checked by`` directly (even
   when it owns no Goal), with a ``User`` check requested in chat.

.. vc:: Acknowledgement verifies the receiver's current authority
   :id: SYSP_VC_CONTRACT_HANDLING_2
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_HANDLING

   Receiver evidence shows context, role and Contract refresh before header
   verification. A matching committed header permits ACK; a mismatch escalates.

.. vc:: Consultation returns advice without state transfer
   :id: SYSP_VC_CONTRACT_HANDLING_3
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_HANDLING

   A consultation returns advice/findings without changing responsibility or
   versioned artifacts, using Kernel SEND/RESPOND rather than a new transport.

.. vc:: An unprogressable Contract escalates an actionable blocker
   :id: SYSP_VC_CONTRACT_HANDLING_4
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_HANDLING

   A blocked Contract names the needed action and escalation; questions and
   escalation transfer no responsibility.

.. vc:: Handoff communication leaves detail in the Contract
   :id: SYSP_VC_CONTRACT_HANDLING_5
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_HANDLING

   Notes and messages contain short facts and decisions, not repeated evidence
   or owner instructions; the last log line and open rows carry outcome and work.

.. vc:: Handoff policy accepts the notification gap
   :id: SYSP_VC_CONTRACT_HANDLING_6
   :status: approved
   :verifies: SYSP_REQ_CONTRACT_HANDLING

   The instruction explicitly prioritizes committed single-writer consistency
   over uninterrupted notification, rather than authorizing a second writer.

Model Considerations Contract
-----------------------------

.. req:: Model Considerations Contract
   :id: SYSP_REQ_MODEL_CONSIDERATIONS
   :status: approved
   :implements: SYSP_US_CONTRACT_DOCUMENTS, SYSP_US_FLIGHT_PROFILES
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS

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
     (``Definitions`` pointer,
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
     ``SYSP_VC_GEN_PROFILE_GENERIC_PACKAGE_2``, and neither profile ships a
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
