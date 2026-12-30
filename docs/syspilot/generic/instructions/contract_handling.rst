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

.. req:: Concise Factual Contract Messages
   :id: REQ_GEN_CONTRACT_HANDLING_STYLE
   :status: approved
   :implements: US_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/contracts/contract-documents.md

   Contract handover notes and messages shall remain short and factual, leaving
   outcome in the last log line and remaining work in open Goals.

.. req:: Receiver Refresh And ACK Verification
   :id: REQ_GEN_CONTRACT_HANDLING_ACK
   :status: approved
   :implements: US_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/contracts/contract-documents.md

   Before starting received work, the receiving actor shall refresh its
   ``context.md``, role card, Contract instance, and named ``Definitions``
   (or legacy ``Process``) file, verify the named commit's header assigns it
   as ``Current responsibility``, and send ``ACK`` via Kernel ``RESPOND``
   (escalating instead on mismatch).

.. req:: Consultation Without State Transfer
   :id: REQ_GEN_CONTRACT_HANDLING_CONSULT
   :status: approved
   :implements: US_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/contracts/contract-documents.md

   While collaborating without transferring responsibility or writing Contract
   or versioned artifacts, actors shall use ``CONSULT`` / ``CONSULTRESPOND``
   via Kernel ``SEND`` / ``RESPOND``.

.. req:: Actionable Blocker Escalation
   :id: REQ_GEN_CONTRACT_HANDLING_BLOCKER
   :status: approved
   :implements: US_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/contracts/contract-documents.md

   When no included owner can progress a Contract, actors shall record an
   actionable blocker and escalate without transferring responsibility.

.. vc:: Handoff refers to an already committed consistent state
   :id: VC_GEN_CONTRACT_HANDLING_1
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING

   A completed ``HANDOFF`` message names only the Contract path and commit,
   and that commit already holds status, evidence, owned work, and next
   ``Current responsibility`` as one consistent state.

.. vc:: Acknowledgement verifies the receiver's current authority
   :id: VC_GEN_CONTRACT_HANDLING_2
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING_ACK

   Receiver evidence confirms context, role, Contract, and Definitions refresh
   before header check; matching header sends ``ACK`` and mismatch escalates.

.. vc:: Consultation returns advice without state transfer
   :id: VC_GEN_CONTRACT_HANDLING_3
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING_CONSULT

   A consultation returns advice via Kernel ``SEND``/``RESPOND`` without
   modifying ``Current responsibility``, Contract files, or versioned artifacts.

.. vc:: An unprogressable Contract escalates an actionable blocker
   :id: VC_GEN_CONTRACT_HANDLING_4
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING_BLOCKER

   A blocked Contract states the needed action and escalation; questions and
   escalations leave ``Current responsibility`` unchanged.

.. vc:: Handoff communication leaves detail in the Contract
   :id: VC_GEN_CONTRACT_HANDLING_5
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING_STYLE

   Notes and messages stay short and factual without repeating evidence or
   owner instructions; outcome sits in the last log line and work in open rows.

.. vc:: Handoff policy accepts the notification gap
   :id: VC_GEN_CONTRACT_HANDLING_6
   :status: approved
   :verifies: REQ_GEN_CONTRACT_HANDLING

   The instruction states explicitly that committed single-writer consistency
   outranks uninterrupted notification without permitting a second writer.
