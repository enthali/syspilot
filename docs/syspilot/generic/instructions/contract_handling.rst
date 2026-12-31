Contract Responsibility Handling
================================

.. req:: Atomic Committed Handoff Protocol
   :id: REQ_GEN_CONTRACT_HANDLING
   :status: approved
   :implements: US_GEN_CONTRACT_DOCUMENTS
   :specializes: REQ_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/contracts/contract-documents.md

   When transferring Contract responsibility (target selection per
   ``REQ_GEN_CONTRACT_GOALS_HANDOFF``), actors shall commit status, records,
   owned artifacts, and next ``Current responsibility`` as one state before
   sending ``HANDOFF`` naming only the Contract path and commit via Kernel
   ``SEND``.

   Single-writer consistency outranks uninterrupted notification.

.. vc:: Handoff refers to an already committed consistent state
   :id: VC_GEN_CONTRACT_HANDLING_COMMITTED_STATE
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING

   A completed ``HANDOFF`` message names only the Contract path and commit,
   and that commit already holds status, evidence, owned work, and next
   ``Current responsibility`` as one consistent state.

.. vc:: Handoff policy accepts the notification gap
   :id: VC_GEN_CONTRACT_HANDLING_HANDOFF_POLICY
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING

   The instruction states explicitly that committed single-writer consistency
   outranks uninterrupted notification without permitting a second writer.

.. req:: Concise Factual Contract Messages
   :id: REQ_GEN_CONTRACT_HANDLING_STYLE
   :status: approved
   :implements: US_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/contracts/contract-documents.md

   Contract handover notes and messages shall remain short and factual, leaving
   outcome in the last log line and remaining work in open Goals.

.. vc:: Handoff communication leaves detail in the Contract
   :id: VC_GEN_CONTRACT_HANDLING_HANDOFF_COMMUNICATION
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING_STYLE

   Notes and messages stay short and factual without repeating evidence or
   owner instructions; outcome sits in the last log line and work in open rows.

.. req:: Receiver Refresh And Handoff Verification Gate
   :id: REQ_GEN_CONTRACT_HANDLING_ACK
   :status: approved
   :implements: US_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/instructions/syspilot.contract-handling.instructions.md

   Before starting received work, the receiving actor shall refresh its
   ``context.md``, role card, Contract instance, and named ``Definitions``
   (or legacy ``Process``) file, and verify the named commit's header assigns it
   as ``Current responsibility``.

.. vc:: Receiver refreshes context and verifies committed authority
   :id: VC_GEN_CONTRACT_HANDLING_RECEIVER_REFRESHES
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING_ACK

   Walkthrough of a received ``HANDOFF`` confirms the receiver refreshes
   context, role card, Contract, and Definitions and checks the named commit's
   ``Current responsibility`` header before acting.

.. req:: Silent Start On Verified Handoff
   :id: REQ_GEN_CONTRACT_HANDLING_SILENT
   :status: approved
   :implements: US_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/instructions/syspilot.contract-handling.instructions.md

   When ``HANDOFF`` verification succeeds and the receiver can proceed, the
   receiving actor shall begin work without sending a standalone ``ACK``.

.. vc:: Verified handoff begins work without a standalone ACK
   :id: VC_GEN_CONTRACT_HANDLING_SILENT
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING_SILENT

   Walkthrough of a verified ``HANDOFF`` where the receiver can proceed
   confirms it begins work without sending a standalone ``ACK``.

.. req:: Unverified Handoff Rejection And Escalation
   :id: REQ_GEN_CONTRACT_HANDLING_REJECT
   :status: approved
   :implements: US_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/instructions/syspilot.contract-handling.instructions.md

   If ``HANDOFF`` verification fails (such as a wrong assignee or unavailable
   commit), then the receiving actor shall report the concrete mismatch through
   the existing escalation path without acting on the unverified handoff or
   transferring responsibility.

.. vc:: Unverified handoff reports mismatch without acting
   :id: VC_GEN_CONTRACT_HANDLING_REJECT
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING_REJECT

   Walkthroughs with a wrong assignee and with an unavailable commit confirm
   the receiver reports the concrete mismatch without acting on the unverified
   handoff or transferring responsibility.

.. req:: Verified Receiver Escalation When Unable To Proceed
   :id: REQ_GEN_CONTRACT_HANDLING_UNABLE
   :status: approved
   :implements: US_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/instructions/syspilot.contract-handling.instructions.md

   If a verified receiver cannot proceed (even when another owner could still
   progress), then the receiving actor shall report the concrete blocker
   through the existing Kernel escalation path without treating it as failed
   verification, broadening when the Contract is marked blocked, or
   transferring responsibility.

.. vc:: Verified receiver unable to proceed reports concrete blocker
   :id: VC_GEN_CONTRACT_HANDLING_UNABLE
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING_UNABLE

   Walkthrough of a valid ``HANDOFF`` where the verified receiver lacks a
   prerequisite confirms it reports the concrete blocker without treating it as
   failed verification, marking the Contract blocked beyond the existing
   blocker rule, or transferring responsibility.

.. req:: Consultation Without State Transfer
   :id: REQ_GEN_CONTRACT_HANDLING_CONSULT
   :status: approved
   :implements: US_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/contracts/contract-documents.md

   While collaborating without transferring responsibility or writing Contract
   or versioned artifacts, actors shall use ``CONSULT`` / ``CONSULTRESPOND``
   via Kernel ``SEND`` / ``RESPOND``.

.. vc:: Consultation returns advice without state transfer
   :id: VC_GEN_CONTRACT_HANDLING_CONSULT_NO_TRANSFER
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING_CONSULT

   A consultation returns advice via Kernel ``SEND``/``RESPOND`` without
   modifying ``Current responsibility``, Contract files, or versioned artifacts.

.. req:: Actionable Blocker Escalation
   :id: REQ_GEN_CONTRACT_HANDLING_BLOCKER
   :status: approved
   :implements: US_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/contracts/contract-documents.md

   When no included owner can progress a Contract, actors shall record an
   actionable blocker and escalate without transferring responsibility.

.. vc:: An unprogressable Contract escalates an actionable blocker
   :id: VC_GEN_CONTRACT_HANDLING_UNPROGRESSABLE_ESCALATES
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING_BLOCKER

   A blocked Contract states the needed action and escalation; questions and
   escalations leave ``Current responsibility`` unchanged.
