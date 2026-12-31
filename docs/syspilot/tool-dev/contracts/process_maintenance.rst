Process Maintenance
===================

User Story
----------

.. story:: Process Change Example
   :id: US_TD_PROCESS_MAINTENANCE
   :status: approved
   :priority: mandatory
   :tags: contract, process, example, adoption
   :tracked_by: AREA_TOOL_DEV

   **As** a project that adopts syspilot and keeps its own process documents
   as Markdown Contracts and role cards,
   **I want** a worked Process Change Contract in which an Admin changes
   those documents and Quality compares the affected Contracts against their
   peers,
   **so that** I can change my own process in a checkable way and know what a
   manual comparison can and cannot show.

.. ac:: Adopter can follow a process-document change from its Contract
   :id: AC_TD_PROCESS_MAINTENANCE_ADOPTER_FOLLOW
   :status: approved
   :validates: US_TD_PROCESS_MAINTENANCE

   Given a project changes its own process documents,
   When it follows the Process Change example,
   Then one Contract shows the Admin's changed documents, the affected
   Contracts that Quality compared, the limits of that manual comparison, and
   the User's validation.

Requirements
------------

.. req:: Process Change Contract Example
   :id: REQ_TD_PROCESS_MAINTENANCE
   :status: approved
   :implements: US_TD_PROCESS_MAINTENANCE
   :specializes: REQ_TD_CONTRACT_DOCUMENTS
   :realized_by: profiles/tool-dev/contracts/process-change.md

   The ``tool-dev`` profile shall ship an optional two-part
   ``profiles/tool-dev/contracts/process-change.md`` (per
   ``REQ_TD_CONTRACT_TWO_PART``, instances at
   ``docs/changes/process-change-{name}.md`` unless overridden) assigning
   ``Intent & Release``, ``Changed process documents`` (``Admin`` / ``Quality``),
   ``User Validation`` (``Project Manager`` / ``User``), and
   ``Integration & Closure`` (``Project Manager`` / ``—``).

   ``profiles/tool-dev/contracts/process-change.md`` is the single source for
   the template wording; Syspilot itself continues to use Change.

.. vc:: Process Change is an optional adopter Contract
   :id: VC_TD_PROCESS_MAINTENANCE_OPTIONAL_CONTRACT
   :status: approved
   :verifies: REQ_TD_PROCESS_MAINTENANCE

   ``profiles/tool-dev/contracts/process-change.md`` uses Definitions, Intent,
   Goals and Records, with the required Goal authority, separate evidence, and
   instance pattern ``docs/changes/process-change-{name}.md``; links target
   only Contract Documents and Change. Adopter registries list it only when
   installed, while Syspilot still uses Change.

.. vc:: Process Change has evidenced integration
   :id: VC_TD_PROCESS_MAINTENANCE_CHANGE_EVIDENCED
   :status: approved
   :verifies: REQ_TD_PROCESS_MAINTENANCE

   Closure evidence includes the agreed integration target and actual
   integration commit.

.. vc:: Process Change presents Quality's direct result
   :id: VC_TD_PROCESS_MAINTENANCE_CHANGE_PRESENTS
   :status: approved
   :verifies: REQ_TD_PROCESS_MAINTENANCE

   Quality communicates proceed and evidence directly to Project Manager before
   that actor presents the verified outcome to the User.

.. req:: Process Change Consultations Preserve Ownership
   :id: REQ_TD_PROCESS_MAINTENANCE_EXECUTION
   :status: approved
   :implements: US_TD_PROCESS_MAINTENANCE
   :realized_by: profiles/tool-dev/contracts/process-change.md

   When a Process Change Contract is used, ``Admin`` shall record consultations
   with affected process owners without transferring responsibility.

.. vc:: Process Change consultations preserve factual authority
   :id: VC_TD_PROCESS_MAINTENANCE_CHANGE_CONSULTATIONS
   :status: approved
   :verifies: REQ_TD_PROCESS_MAINTENANCE_EXECUTION

   Admin's evidence enumerates affected paths and records responses and
   dispositions from each process owner and described actor, without transfer.

.. req:: Process Change Manual Peer Review States Limits
   :id: REQ_TD_PROCESS_MAINTENANCE_REVIEW
   :status: approved
   :implements: US_TD_PROCESS_MAINTENANCE
   :realized_by: profiles/tool-dev/contracts/process-change.md

   When a Process Change Contract is used, ``Quality`` shall compare same-kind
   peers manually, explicitly stating the four manual-comparison limits and
   recording automated checks separately.

.. vc:: Process Change review states its semantic limits
   :id: VC_TD_PROCESS_MAINTENANCE_CHANGE_REVIEW
   :status: approved
   :verifies: REQ_TD_PROCESS_MAINTENANCE_REVIEW

   Quality records same-kind peers and semantic findings with all four manual
   limits; automated supporting checks are separate and claim no Markdown
   consistency guarantee from the Needs graph.
