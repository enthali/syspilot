Contract Responsibility Handling
================================

.. req:: Contract Responsibility Handling
   :id: REQ_TD_CONTRACT_HANDLING
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :specializes: REQ_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/instructions/syspilot.contract-handling.instructions.md

   The ``tool-dev`` profile shall ship one concise workspace-shared instruction
   (``profiles/tool-dev/instructions/syspilot.contract-handling.instructions.md``)
   defining temporary ``Current responsibility``, the five Goal states, direct
   ``Checked by`` handoff after ``done @ <sha>``, commit-before-notify
   single-writer consistency, bounded ``HANDOFF`` / ``CONSULT`` /
   ``CONSULTRESPOND`` / blocker-escalation rules using Kernel transport.

   The instruction file is the single source for the full wording; this
   requirement does not duplicate its bullets inline.

   Committed single-writer consistency takes priority over uninterrupted
   communication; the brief notification gap is accepted.

.. vc:: Handoff refers to an already committed consistent state
   :id: VC_TD_CONTRACT_HANDLING_COMMITTED_STATE
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING

   A completed handoff names only the Contract path and commit; that commit
   contains the status, evidence, owned work and next responsibility. After
   ``done @ <sha>``, next responsibility is ``Checked by`` directly (even
   when it owns no Goal), with a ``User`` check requested in chat.

.. vc:: Consultation returns advice without state transfer
   :id: VC_TD_CONTRACT_HANDLING_CONSULT_NO_TRANSFER
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING

   A consultation returns advice/findings without changing responsibility or
   versioned artifacts, using Kernel SEND/RESPOND rather than a new transport.

.. vc:: An unprogressable Contract escalates an actionable blocker
   :id: VC_TD_CONTRACT_HANDLING_UNPROGRESSABLE_ESCALATES
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING

   A blocked Contract names the needed action and escalation; questions and
   escalation transfer no responsibility.

.. vc:: Handoff communication leaves detail in the Contract
   :id: VC_TD_CONTRACT_HANDLING_HANDOFF_COMMUNICATION
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING

   Notes and messages contain short facts and decisions, not repeated evidence
   or owner instructions; the last log line and open rows carry outcome and work.

.. vc:: Handoff policy accepts the notification gap
   :id: VC_TD_CONTRACT_HANDLING_HANDOFF_POLICY
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING

   The instruction explicitly prioritizes committed single-writer consistency
   over uninterrupted notification, rather than authorizing a second writer.

.. req:: Receiver Refresh And Handoff Verification Gate
   :id: REQ_TD_CONTRACT_HANDLING_ACK
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/instructions/syspilot.contract-handling.instructions.md

   Before starting received work, the receiving actor shall refresh its
   ``context.md``, role card, Contract instance, and named ``Definitions``
   (or legacy ``Process``) file, and verify the named commit's header assigns it
   as ``Current responsibility``.

.. vc:: Receiver refreshes context and verifies committed authority
   :id: VC_TD_CONTRACT_HANDLING_RECEIVER_REFRESHES
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING_ACK

   Walkthrough of a received ``HANDOFF`` confirms the receiver refreshes
   context, role card, Contract, and Definitions and checks the named commit's
   ``Current responsibility`` header before acting.

.. req:: Silent Start On Verified Handoff
   :id: REQ_TD_CONTRACT_HANDLING_SILENT
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/instructions/syspilot.contract-handling.instructions.md

   When ``HANDOFF`` verification succeeds and the receiver can proceed, the
   receiving actor shall begin work without sending a standalone ``ACK``.

.. vc:: Verified handoff begins work without a standalone ACK
   :id: VC_TD_CONTRACT_HANDLING_SILENT
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING_SILENT

   Walkthrough of a verified ``HANDOFF`` where the receiver can proceed
   confirms it begins work without sending a standalone ``ACK``.

.. req:: Unverified Handoff Rejection And Escalation
   :id: REQ_TD_CONTRACT_HANDLING_REJECT
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/instructions/syspilot.contract-handling.instructions.md

   If ``HANDOFF`` verification fails (such as a wrong assignee or unavailable
   commit), then the receiving actor shall report the concrete mismatch through
   the existing escalation path without acting on the unverified handoff or
   transferring responsibility.

.. vc:: Unverified handoff reports mismatch without acting
   :id: VC_TD_CONTRACT_HANDLING_REJECT
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING_REJECT

   Walkthroughs with a wrong assignee and with an unavailable commit confirm
   the receiver reports the concrete mismatch without acting on the unverified
   handoff or transferring responsibility.

.. req:: Verified Receiver Escalation When Unable To Proceed
   :id: REQ_TD_CONTRACT_HANDLING_UNABLE
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/instructions/syspilot.contract-handling.instructions.md

   If a verified receiver cannot proceed (even when another owner could still
   progress), then the receiving actor shall report the concrete blocker
   through the existing Kernel escalation path without treating it as failed
   verification, broadening when the Contract is marked blocked, or
   transferring responsibility.

.. vc:: Verified receiver unable to proceed reports concrete blocker
   :id: VC_TD_CONTRACT_HANDLING_UNABLE
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING_UNABLE

   Walkthrough of a valid ``HANDOFF`` where the verified receiver lacks a
   prerequisite confirms it reports the concrete blocker without treating it as
   failed verification, marking the Contract blocked beyond the existing
   blocker rule, or transferring responsibility.
