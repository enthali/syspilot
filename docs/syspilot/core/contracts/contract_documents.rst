Contract Documents
==================

Contract Documents preserve the valid agreement, responsibility, and evidence
of a process instance; version control preserves history.

User Story
----------

.. story:: Contract Documents
   :id: US_CONTRACT_DOCUMENTS
   :status: approved
   :priority: mandatory
   :tags: process, contract, collaboration
   :tracked_by: AREA_CORE

   As a process participant, I want one durable Contract Document per process
   instance, so that collaboration stays inspectable and closable without
   reconstructing prior conversations.

.. ac:: Participants can determine the valid process state
   :id: AC_CONTRACT_DOCUMENTS_PARTICIPANTS_DETERMINE
   :status: approved
   :validates: US_CONTRACT_DOCUMENTS

   Given a participant inspects a Contract Document, when they check what is
   valid, who acts next, and whether closure is allowed, then the document and
   its referenced evidence answer those questions directly.

Contract Structure & Two-Part Rules
-----------------------------------

.. req:: Goal-Driven Contract Structure
   :id: REQ_CONTRACT_DOCUMENTS
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Each Contract Document shall record **Definitions**, **Intent**, **Goals**,
   and **Records** (never a procedural runbook), sharing one responsibility,
   release, validation, and integration boundary without method-level operation
   modes.

.. vc:: Contract method distinguishes shared Intent from accountable Goals
   :id: VC_CONTRACT_DOCUMENTS_METHOD_DISTINGUISHES
   :status: approved
   :verifies: REQ_CONTRACT_DOCUMENTS

   Inspecting ``contract-documents.md`` confirms Contracts organize around
   Definitions, Intent, Goals, and Records without runbook prose or
   method-level operation modes.

.. req:: Single Shared Rules Source And Compactness Reference
   :id: REQ_CONTRACT_DOCUMENTS_SINGLE_SOURCE
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Each profile's ``contracts/contract-documents.md`` shall state shared
   Contract rules once, citing ``model-considerations.md`` as compactness
   reference.

.. vc:: Shared rules live once in contract-documents.md
   :id: VC_CONTRACT_DOCUMENTS_SINGLE_SOURCE_SHARED_RULES
   :status: approved
   :verifies: REQ_CONTRACT_DOCUMENTS_SINGLE_SOURCE

   Inspecting ``contract-documents.md`` confirms shared rules live there once
   and cite ``model-considerations.md`` as compactness reference.

.. req:: Individual Contracts Link Shared Rules On Line One
   :id: REQ_CONTRACT_DOCUMENTS_OPENING_LINK
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Each individual Contract template shall link ``contract-documents.md`` in
   its opening line rather than repeating shared rules.

.. vc:: Individual Contract templates open by linking contract-documents.md
   :id: VC_CONTRACT_DOCUMENTS_OPENING_LINK_INDIVIDUAL_TEMPLATES
   :status: approved
   :verifies: REQ_CONTRACT_DOCUMENTS_OPENING_LINK

   Inspecting every individual Contract template confirms line 1 links
   ``contract-documents.md`` without repeating shared rules.

.. req:: Intent Section Placement And Fields
   :id: REQ_CONTRACT_DOCUMENTS_INTENT
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Each Contract Document shall place ``## Intent`` immediately before
   ``## Goals``, containing only ``**Intent:**`` and ``**Oracle:**``.

.. vc:: Intent appears immediately before Goals with Intent and Oracle only
   :id: VC_CONTRACT_DOCUMENTS_INTENT_APPEARS_IMMEDIATELY
   :status: approved
   :verifies: REQ_CONTRACT_DOCUMENTS_INTENT

   Inspecting every consolidated Contract template confirms ``## Intent`` sits
   immediately before ``## Goals`` with only ``**Intent:**`` and
   ``**Oracle:**``.

.. req:: Single Goals Table And Ownership
   :id: REQ_CONTRACT_GOALS
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS
   :specializes: REQ_CONTRACT_DOCUMENTS

   Every Contract shall declare deliverables and gates once in a single
   ``## Goals`` table (``Goal | Owner | Oracle | Checked by | Status``), with
   each Goal producing its own result (artifact, changed state, or decision).

.. vc:: Goals table enforces single ownership and one result per row
   :id: VC_CONTRACT_GOALS_SINGLE_OWNERSHIP
   :status: approved
   :verifies: REQ_CONTRACT_GOALS

   Inspecting ``## Goals`` confirms the five required columns as sole owner
   declaration and one produced result per row (no check-only rows).

.. req:: Goal State Definitions And Write Authority
   :id: REQ_CONTRACT_GOALS_STATES
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Column and five-state definitions (``open``, ``done @ <sha>``,
   ``checked @ <sha>``, ``reopened``, ``n/a``) with asymmetric write authority
   shall live only in ``contract-documents.md`` and the compact handling
   instruction.

.. vc:: Goal state definitions and asymmetric authority have one home
   :id: VC_CONTRACT_GOALS_STATES_GOAL_STATE
   :status: approved
   :verifies: REQ_CONTRACT_GOALS_STATES

   State definitions appear only in ``contract-documents.md`` and the handling
   instruction, enforcing ``Owner``-only ``done``, ``Checked by``-only
   ``checked``, and reasoned ``reopened``.

.. req:: Contract Closure Gate
   :id: REQ_CONTRACT_GOALS_CLOSURE
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   A Contract shall close only when every non-``n/a`` Goal with an assigned
   checker is ``checked @ <sha>`` and any terminal administrative closure Goal
   (``Checked by: —``) is ``done @ <sha>``.

.. vc:: Closure requires every non-n/a Goal with an assigned checker checked
   :id: VC_CONTRACT_GOALS_CLOSURE_GATE
   :status: approved
   :verifies: REQ_CONTRACT_GOALS_CLOSURE

   A Contract with any non-``n/a`` Goal that has an assigned checker still
   ``open``, ``reopened``, or ``done @ <sha>`` (not yet ``checked @ <sha>``)
   cannot close; closure passes only once all such Goals are ``checked @ <sha>``
   and any ``Checked by: —`` administrative closure Goal is ``done @ <sha>``.

.. req:: Terminal Administrative Closure Completion
   :id: REQ_CONTRACT_GOALS_ADMIN_CLOSURE
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   When all prior active Goals are ``checked @ <sha>``, the ``Owner`` shall
   mark a terminal administrative closure Goal (``Checked by: —``)
   ``done @ <sha>`` with traceable closure evidence in ``## Records``.

.. vc:: Terminal administrative closure requires prior checks and recorded evidence
   :id: VC_CONTRACT_GOALS_ADMIN_CLOSURE_TERMINAL_ADMINISTRATIVE
   :status: approved
   :verifies: REQ_CONTRACT_GOALS_ADMIN_CLOSURE

   Marking a ``Checked by: —`` Goal ``done @ <sha>`` before every prior active
   Goal is ``checked @ <sha>`` or without traceable closure evidence in
   ``## Records`` fails verification, even if final Goal statuses later match.

.. req:: Direct Checker Handoff On Goal Completion
   :id: REQ_CONTRACT_GOALS_HANDOFF
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   When a Goal becomes ``done @ <sha>``, its ``Owner`` shall hand off directly
   to its ``Checked by`` (whether or not ``Checked by`` owns a Goal),
   requesting any ``User``-checked Goal in chat with the Contract presented in
   the same step.

.. vc:: Goal completion hands off directly to Checked by with User-gate presentation
   :id: VC_CONTRACT_GOALS_HANDOFF_GOAL_COMPLETION
   :status: approved
   :verifies: REQ_CONTRACT_GOALS_HANDOFF

   After setting ``done @ <sha>``, the ``Owner`` hands off directly to
   ``Checked by`` (even when ``Checked by`` owns no Goal); requesting a
   ``User``-checked Goal asks in chat and presents the Contract in the same
   step.

.. req:: Scope-Widening Goal Reopening
   :id: REQ_CONTRACT_GOALS_REOPEN
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   When scope widens, affected Goals shall become ``reopened`` with the reason
   recorded in ``## Records`` identifying the ``Owner`` who must act again.

.. vc:: Scope widening reopens affected Goals to their Owners
   :id: VC_CONTRACT_GOALS_REOPEN_SCOPE_WIDENING
   :status: approved
   :verifies: REQ_CONTRACT_GOALS_REOPEN

   A scope-widening walkthrough marks every affected Goal ``reopened`` with a
   reason in ``## Records`` identifying the ``Owner`` who must act again.

.. req:: Current State Records And Append-Only Handover Log
   :id: REQ_CONTRACT_STATE
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS
   :specializes: REQ_CONTRACT_DOCUMENTS

   A Contract shall replace stale facts and resolved blockers in place in
   ``## Records``, keep ``## Handover log``
   (``Date-Time | From Actor | To Actor | Note``) as its sole append-only
   table, and treat header ``Current responsibility`` as authoritative over the
   log.

.. vc:: Contract state replaces stale fields and keeps Handover log append-only
   :id: VC_CONTRACT_STATE_REPLACES_STALE
   :status: approved
   :verifies: REQ_CONTRACT_STATE

   Blockers and stale facts are replaced in place, ``## Handover log`` is the
   sole append-only table (``Date-Time | From Actor | To Actor | Note``), and
   header ``Current responsibility`` overrides the log.

.. req:: Uniform Quality Findings Retention
   :id: REQ_CONTRACT_STATE_FINDINGS
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Every Quality-checked Contract shall record findings and approval in
   ``### Findings & Final Approval``
   (``Round | Severity | Goal | Owner | Finding or approval | Commit``),
   retaining resolved findings marked ``resolved @ <sha>`` (the resolving
   working-branch commit, not the re-check commit).

   Retaining ``resolved @ <sha>`` preserves finding history across squash
   integration without adding columns.

.. vc:: Findings table retains resolved findings in place
   :id: VC_CONTRACT_STATE_FINDINGS_RETAINED_IN_PLACE
   :status: approved
   :verifies: REQ_CONTRACT_STATE_FINDINGS

   ``### Findings & Final Approval`` uses the six-column schema (``blocker |
   major | minor | —``), keeps resolved rows marked ``resolved @ <sha>`` citing
   the resolving working-branch commit (not the re-check commit; no extra
   column), and preserves discovery round on open rows.

.. req:: Max-5 Quality Review Rounds Escalation
   :id: REQ_CONTRACT_STATE_MAX_ROUNDS
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   If open Quality findings remain after Round 5, then ``Quality`` shall stop
   the loop, set ``Current blocker``, and escalate to ``Project Manager`` and
   ``User``.

.. vc:: Quality review escalates after Round 5
   :id: VC_CONTRACT_STATE_MAX_ROUNDS_QUALITY_REVIEW
   :status: approved
   :verifies: REQ_CONTRACT_STATE_MAX_ROUNDS

   Walkthrough with open findings after Round 5 confirms ``Quality`` halts,
   sets ``Current blocker``, and escalates to ``Project Manager`` and ``User``.

.. req:: Two-Part Multi-Instance Contracts
   :id: REQ_CONTRACT_TWO_PART
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS
   :specializes: REQ_CONTRACT_DOCUMENTS

   Every multi-instance Contract template shall separate Part 1 definitions
   from a slim Part 2 instance template without duplicating Part 1 prose
   (single-run Setup Contracts stay single-document).

   The shipped templates are the authoritative source for exact header fields
   and section layout; this requirement does not duplicate them inline.

.. vc:: Multi-instance Contract templates link Part 1 and omit duplicated prose
   :id: VC_CONTRACT_TWO_PART_MULTI_INSTANCE
   :status: approved
   :verifies: REQ_CONTRACT_TWO_PART

   Every consolidated multi-instance template links ``contract-documents.md``,
   separates Part 1 ``## Definitions`` from slim Part 2 (omitting
   ``**Contract owner:**`` and workflow prose), and includes
   ``**Assigned crew:**`` and ``## Resources`` in execution Contracts.

.. req:: Compactness And Jarvis Instruction Preservation
   :id: REQ_CONTRACT_TWO_PART_COMPACT
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Syspilot shall keep Contract documents and
   ``.github/instructions/syspilot.contract-handling.instructions.md`` compact
   while preserving binding invariants and filenames.

.. vc:: Compacted instruction and Contracts preserve invariants and filenames
   :id: VC_CONTRACT_TWO_PART_COMPACTED_INSTRUCTION
   :status: approved
   :verifies: REQ_CONTRACT_TWO_PART_COMPACT

   ``syspilot.contract-handling.instructions.md`` retains ``applyTo: "**"``
   and all binding invariants concisely, and Contract filenames stay stable.

.. req:: Leave Jarvis-Managed Instructions Untouched
   :id: REQ_CONTRACT_TWO_PART_JARVIS_FILES
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Syspilot shall leave Jarvis-managed
   ``.github/instructions/jarvis-*.instructions.md`` files untouched.

.. vc:: Jarvis-managed instruction files remain unchanged
   :id: VC_CONTRACT_TWO_PART_JARVIS_FILES_MANAGED_INSTRUCTION
   :status: approved
   :verifies: REQ_CONTRACT_TWO_PART_JARVIS_FILES

   ``git diff`` confirms zero modifications to any
   ``.github/instructions/jarvis-*.instructions.md`` file.

Contract Responsibility Handling
--------------------------------

.. req:: Atomic Committed Handoff Protocol
   :id: REQ_CONTRACT_HANDLING
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS
   :specializes: REQ_CONTRACT_DOCUMENTS

   When transferring Contract responsibility (target selection per
   ``REQ_CONTRACT_GOALS_HANDOFF``), actors shall commit status, records, owned
   artifacts, and next ``Current responsibility`` as one state before sending
   ``HANDOFF`` naming only the Contract path and commit via Kernel ``SEND``.

   Single-writer consistency outranks uninterrupted notification.

.. vc:: Handoff refers to an already committed consistent state
   :id: VC_CONTRACT_HANDLING_COMMITTED_STATE
   :status: approved
   :verifies: REQ_CONTRACT_HANDLING

   A completed ``HANDOFF`` message names only the Contract path and commit,
   and that commit already holds status, evidence, owned work, and next
   ``Current responsibility`` as one consistent state.

.. vc:: Handoff policy accepts the notification gap
   :id: VC_CONTRACT_HANDLING_HANDOFF_POLICY
   :status: approved
   :verifies: REQ_CONTRACT_HANDLING

   The instruction states explicitly that committed single-writer consistency
   outranks uninterrupted notification without permitting a second writer.

.. req:: Concise Factual Contract Messages
   :id: REQ_CONTRACT_HANDLING_STYLE
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Contract handover notes and messages shall remain short and factual, leaving
   outcome in the last log line and remaining work in open Goals.

.. vc:: Handoff communication leaves detail in the Contract
   :id: VC_CONTRACT_HANDLING_HANDOFF_COMMUNICATION
   :status: approved
   :verifies: REQ_CONTRACT_HANDLING_STYLE

   Notes and messages stay short and factual without repeating evidence or
   owner instructions; outcome sits in the last log line and work in open rows.

.. req:: Receiver Refresh And Handoff Verification Gate
   :id: REQ_CONTRACT_HANDLING_ACK
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS
   :realized_by: .github/instructions/syspilot.contract-handling.instructions.md

   Before starting received work, the receiving actor shall refresh its
   ``context.md``, role card, Contract instance, and named ``Definitions``
   (or legacy ``Process``) file, and verify the named commit's header assigns it
   as ``Current responsibility``.

.. vc:: Receiver refreshes context and verifies committed authority
   :id: VC_CONTRACT_HANDLING_RECEIVER_REFRESHES
   :status: approved
   :verifies: REQ_CONTRACT_HANDLING_ACK

   Walkthrough of a received ``HANDOFF`` confirms the receiver refreshes
   context, role card, Contract, and Definitions and checks the named commit's
   ``Current responsibility`` header before acting.

.. req:: Silent Start On Verified Handoff
   :id: REQ_CONTRACT_HANDLING_SILENT
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS
   :realized_by: .github/instructions/syspilot.contract-handling.instructions.md

   When ``HANDOFF`` verification succeeds and the receiver can proceed, the
   receiving actor shall begin work without sending a standalone ``ACK``.

.. vc:: Verified handoff begins work without a standalone ACK
   :id: VC_CONTRACT_HANDLING_SILENT
   :status: approved
   :verifies: REQ_CONTRACT_HANDLING_SILENT

   Walkthrough of a verified ``HANDOFF`` where the receiver can proceed
   confirms it begins work without sending a standalone ``ACK``.

.. req:: Unverified Handoff Rejection And Escalation
   :id: REQ_CONTRACT_HANDLING_REJECT
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS
   :realized_by: .github/instructions/syspilot.contract-handling.instructions.md

   If ``HANDOFF`` verification fails (such as a wrong assignee or unavailable
   commit), then the receiving actor shall report the concrete mismatch through
   the existing escalation path without acting on the unverified handoff or
   transferring responsibility.

.. vc:: Unverified handoff reports mismatch without acting
   :id: VC_CONTRACT_HANDLING_REJECT
   :status: approved
   :verifies: REQ_CONTRACT_HANDLING_REJECT

   Walkthroughs with a wrong assignee and with an unavailable commit confirm
   the receiver reports the concrete mismatch without acting on the unverified
   handoff or transferring responsibility.

.. req:: Verified Receiver Escalation When Unable To Proceed
   :id: REQ_CONTRACT_HANDLING_UNABLE
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS
   :realized_by: .github/instructions/syspilot.contract-handling.instructions.md

   If a verified receiver cannot proceed (even when another owner could still
   progress), then the receiving actor shall report the concrete blocker
   through the existing Kernel escalation path without treating it as failed
   verification, broadening when the Contract is marked blocked, or
   transferring responsibility.

.. vc:: Verified receiver unable to proceed reports concrete blocker
   :id: VC_CONTRACT_HANDLING_UNABLE
   :status: approved
   :verifies: REQ_CONTRACT_HANDLING_UNABLE

   Walkthrough of a valid ``HANDOFF`` where the verified receiver lacks a
   prerequisite confirms it reports the concrete blocker without treating it as
   failed verification, marking the Contract blocked beyond the existing
   blocker rule, or transferring responsibility.

.. req:: Consultation Without State Transfer
   :id: REQ_CONTRACT_HANDLING_CONSULT
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   While collaborating without transferring responsibility or writing Contract
   or versioned artifacts, actors shall use ``CONSULT`` / ``CONSULTRESPOND``
   via Kernel ``SEND`` / ``RESPOND``.

.. vc:: Consultation returns advice without state transfer
   :id: VC_CONTRACT_HANDLING_CONSULT_NO_TRANSFER
   :status: approved
   :verifies: REQ_CONTRACT_HANDLING_CONSULT

   A consultation returns advice via Kernel ``SEND``/``RESPOND`` without
   modifying ``Current responsibility``, Contract files, or versioned artifacts.

.. req:: Actionable Blocker Escalation
   :id: REQ_CONTRACT_HANDLING_BLOCKER
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   When no included owner can progress a Contract, actors shall record an
   actionable blocker and escalate without transferring responsibility.

.. vc:: An unprogressable Contract escalates an actionable blocker
   :id: VC_CONTRACT_HANDLING_UNPROGRESSABLE_ESCALATES
   :status: approved
   :verifies: REQ_CONTRACT_HANDLING_BLOCKER

   A blocked Contract states the needed action and escalation; questions and
   escalations leave ``Current responsibility`` unchanged.

Model Considerations Contract
-----------------------------

.. req:: Model Considerations Contract
   :id: REQ_MODEL_CONSIDERATIONS
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS, US_FLIGHT_PROFILES
   :specializes: REQ_CONTRACT_DOCUMENTS

   Each shipped Flight Profile shall ship a two-part
   ``profiles/<id>/contracts/model-considerations.md`` (listed in
   ``contracts/index.md`` and ``profile.toml`` ``contracts``, installed by
   default with no separate prompt, and shipping no ``scaffold/`` copy) as the
   Contract compactness reference.

   The shipped ``model-considerations.md`` files are the authoritative source
   for Part 1 definitions and Part 2 layout; this requirement does not
   duplicate them inline.

.. vc:: Model Considerations ships as registered two-part compactness reference
   :id: VC_MODEL_CONSIDERATIONS_SHIPS_REGISTERED
   :status: approved
   :verifies: REQ_MODEL_CONSIDERATIONS

   Both shipped ``profiles/<id>/contracts/model-considerations.md`` files are
   listed in ``contracts/index.md`` and ``profile.toml``, ship no
   ``scaffold/`` copy, follow two-part structure, and keep ``generic`` free of
   forbidden SDD/ontology terms.

.. req:: User-Owned Min Index Thresholds
   :id: REQ_MODEL_CONSIDERATIONS_MIN_INDEX
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS, US_FLIGHT_PROFILES

   ``Min Index`` thresholds in Model Considerations shall be set and changed
   solely by ``User``.

.. vc:: Min Index values change only with User authority
   :id: VC_MODEL_CONSIDERATIONS_MIN_INDEX_VALUES_CHANGE
   :status: approved
   :verifies: REQ_MODEL_CONSIDERATIONS_MIN_INDEX

   Inspecting ``model-considerations.md`` confirms ``Min Index`` is declared
   User-owned and cannot be modified by Actors.

.. req:: Model Selection Cost And Diversity Rule
   :id: REQ_MODEL_CONSIDERATIONS_SELECTION
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS, US_FLIGHT_PROFILES

   ``Decision`` recommendations shall select the lowest-cost eligible model
   meeting each actor's ``Min Index`` (higher index on ties), keeping
   ``Quality`` on a different model family than ``Architect``, ``Developer``,
   and ``Tester``.

.. vc:: Decision selects lowest cost eligible model with independent Quality family
   :id: VC_MODEL_CONSIDERATIONS_SELECTION_COST_DIVERSITY
   :status: approved
   :verifies: REQ_MODEL_CONSIDERATIONS_SELECTION

   Inspecting ``Decision`` rules confirms eligibility against ``Min Index``,
   lowest-cost tie-broken by higher index, and ``Quality`` on a distinct model
   family from ``Architect``, ``Developer``, and ``Tester``.

.. req:: Model Considerations Agent File Application
   :id: REQ_MODEL_CONSIDERATIONS_APPLY
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS, US_FLIGHT_PROFILES

   ``Agent files`` shall update each ``<actor>.agent.md`` ``model:`` line to
   match ``Decision`` (recorded in ``Applied``), with Subagents configured via
   ``/subagents``.

.. vc:: Applied agent model lines match Decision
   :id: VC_MODEL_CONSIDERATIONS_APPLY_APPLIED_AGENT
   :status: approved
   :verifies: REQ_MODEL_CONSIDERATIONS_APPLY

   Comparing each ``<actor>.agent.md`` ``model:`` line against ``Applied`` and
   ``Decision`` confirms exact match with Subagents routed via ``/subagents``.
