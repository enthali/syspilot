Contract Responsibility Handling
================================

.. req:: Contract Responsibility Handling
   :id: REQ_TD_CONTRACT_HANDLING
   :status: approved
   :implements: US_TD_CONTRACT_DOCUMENTS
   :specializes: REQ_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/contract-documents.md

   The ``tool-dev`` profile shall ship one concise workspace-shared instruction
   (``profiles/tool-dev/instructions/syspilot.contract-handling.instructions.md``)
   defining temporary ``Current responsibility``, the five Goal states, direct
   ``Checked by`` handoff after ``done @ <sha>``, commit-before-notify
   single-writer consistency, bounded ``HANDOFF`` / ``ACK`` / ``CONSULT`` /
   ``CONSULTRESPOND`` / blocker-escalation rules using Kernel transport.

   The instruction file is the single source for the full wording; this
   requirement does not duplicate its bullets inline.

   Committed single-writer consistency takes priority over uninterrupted
   communication; the brief notification gap is accepted.

.. vc:: Handoff refers to an already committed consistent state
   :id: VC_TD_CONTRACT_HANDLING_1
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING

   A completed handoff names only the Contract path and commit; that commit
   contains the status, evidence, owned work and next responsibility. After
   ``done @ <sha>``, next responsibility is ``Checked by`` directly (even
   when it owns no Goal), with a ``User`` check requested in chat.

.. vc:: Acknowledgement verifies the receiver's current authority
   :id: VC_TD_CONTRACT_HANDLING_2
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING

   Receiver evidence shows context, role and Contract refresh before header
   verification. A matching committed header permits ACK; a mismatch escalates.

.. vc:: Consultation returns advice without state transfer
   :id: VC_TD_CONTRACT_HANDLING_3
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING

   A consultation returns advice/findings without changing responsibility or
   versioned artifacts, using Kernel SEND/RESPOND rather than a new transport.

.. vc:: An unprogressable Contract escalates an actionable blocker
   :id: VC_TD_CONTRACT_HANDLING_4
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING

   A blocked Contract names the needed action and escalation; questions and
   escalation transfer no responsibility.

.. vc:: Handoff communication leaves detail in the Contract
   :id: VC_TD_CONTRACT_HANDLING_5
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING

   Notes and messages contain short facts and decisions, not repeated evidence
   or owner instructions; the last log line and open rows carry outcome and work.

.. vc:: Handoff policy accepts the notification gap
   :id: VC_TD_CONTRACT_HANDLING_6
   :status: approved
   :verifies: REQ_TD_CONTRACT_HANDLING

   The instruction explicitly prioritizes committed single-writer consistency
   over uninterrupted notification, rather than authorizing a second writer.
