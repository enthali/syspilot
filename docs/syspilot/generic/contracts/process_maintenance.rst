Process Maintenance
===================

User Story
----------

.. story:: Process Change Example
   :id: US_GEN_PROCESS_MAINTENANCE
   :status: approved
   :priority: mandatory
   :tags: contract, process, example, adoption
   :tracked_by: AREA_GENERIC

   As a project adopting Syspilot, I want a worked Process Change Contract for
   editing Markdown Contracts and role cards, so that process changes remain
   checkable with explicit peer-comparison limits.

.. ac:: Adopter can follow a process-document change from its Contract
   :id: AC_GEN_PROCESS_MAINTENANCE_ADOPTER_FOLLOW
   :status: approved
   :validates: US_GEN_PROCESS_MAINTENANCE

   Given a project changes its process documents, when it follows the Process
   Change example, then one Contract shows changed documents, compared peers,
   manual comparison limits, and User validation.

Requirements
------------

.. req:: Process Change Contract Template
   :id: REQ_GEN_PROCESS_MAINTENANCE
   :status: approved
   :implements: US_GEN_PROCESS_MAINTENANCE
   :specializes: REQ_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/contracts/process-change.md

   Syspilot shall ship an optional two-part Process Change template at
   ``profiles/generic/contracts/process-change.md`` following
   ``REQ_GEN_CONTRACT_TWO_PART`` with instances at
   ``docs/changes/process-change-{name}.md`` unless an adopter selects another
   path.

   ``profiles/generic/contracts/process-change.md`` is the authoritative source
   for the Goal table, headers, and artifact enumeration; this requirement does
   not duplicate them inline.

.. vc:: Process Change is an optional adopter Contract
   :id: VC_GEN_PROCESS_MAINTENANCE_OPTIONAL_CONTRACT
   :status: approved
   :verifies: REQ_GEN_PROCESS_MAINTENANCE

   ``profiles/generic/contracts/process-change.md`` follows two-part structure
   with instance path ``docs/changes/process-change-{name}.md`` and links only
   Contract Documents and Change.

.. req:: Process Change Adoption Boundary
   :id: REQ_GEN_PROCESS_MAINTENANCE_AUTHORITY
   :status: approved
   :implements: US_GEN_PROCESS_MAINTENANCE
   :realized_by: profiles/generic/contracts/process-change.md

   Process Change shall gain adopter authority only after installation and
   registry listing (requiring Change and Contract Documents), while Syspilot's
   own process changes continue through Change.

.. vc:: Process Change gains authority only when installed
   :id: VC_GEN_PROCESS_MAINTENANCE_AUTHORITY_CHANGE_GAINS
   :status: approved
   :verifies: REQ_GEN_PROCESS_MAINTENANCE_AUTHORITY

   Adopter registries list ``process-change.md`` only when installed, and
   Syspilot's own process changes remain on Change.

.. req:: Process Change Owner Consultation
   :id: REQ_GEN_PROCESS_MAINTENANCE_CONSULTATION
   :status: approved
   :implements: US_GEN_PROCESS_MAINTENANCE
   :realized_by: profiles/generic/contracts/process-change.md

   When ``Admin`` changes process documents under a Process Change Contract,
   ``Admin`` shall record consultations and dispositions with every affected
   process owner and, for role cards, the described actor without transferring
   responsibility.

.. vc:: Process Change consultations preserve factual authority
   :id: VC_GEN_PROCESS_MAINTENANCE_CHANGE_CONSULTATIONS
   :status: approved
   :verifies: REQ_GEN_PROCESS_MAINTENANCE_CONSULTATION

   Inspecting Admin's evidence confirms affected paths, responses, and
   dispositions from every affected process owner and described actor without
   responsibility transfer.

.. req:: Process Change Peer Comparison And Limits
   :id: REQ_GEN_PROCESS_MAINTENANCE_REVIEW
   :status: approved
   :implements: US_GEN_PROCESS_MAINTENANCE
   :realized_by: profiles/generic/contracts/process-change.md

   When reviewing a Process Change Contract, ``Quality`` shall compare
   same-kind peers for duplication, overlap, contradiction, missing coverage,
   and responsibility collision, recording peer set, findings, limits, and
   separate supporting automated checks.

   Recorded limits state that peers are enumerated manually, unlisted peers are
   unexamined, reading-based judgments may differ, and a clean result covers
   only listed peers; build/link/schema checks do not prove semantic
   consistency.

.. vc:: Process Change review states its semantic limits
   :id: VC_GEN_PROCESS_MAINTENANCE_CHANGE_REVIEW
   :status: approved
   :verifies: REQ_GEN_PROCESS_MAINTENANCE_REVIEW

   Inspecting Quality's review confirms same-kind peers, semantic findings, all
   four manual limits, and separate supporting checks claiming no Markdown
   consistency guarantee from the Needs graph.

.. req:: Process Change Integration Evidence
   :id: REQ_GEN_PROCESS_MAINTENANCE_INTEGRATION
   :status: approved
   :implements: US_GEN_PROCESS_MAINTENANCE
   :realized_by: profiles/generic/contracts/process-change.md

   At Process Change closure, ``Project Manager`` shall record the User-agreed
   integration target and actual integration commit evidence in ``Records``.

.. vc:: Process Change has evidenced integration
   :id: VC_GEN_PROCESS_MAINTENANCE_CHANGE_EVIDENCED
   :status: approved
   :verifies: REQ_GEN_PROCESS_MAINTENANCE_INTEGRATION

   Inspecting closure Records confirms both the User-agreed integration target
   and the actual integration commit hash.

.. req:: Process Change Validation Handoff
   :id: REQ_GEN_PROCESS_MAINTENANCE_VALIDATION
   :status: approved
   :implements: US_GEN_PROCESS_MAINTENANCE
   :realized_by: profiles/generic/contracts/process-change.md

   Before presenting the verified outcome to ``User``, ``Project Manager``
   shall receive ``Quality``'s direct ``proceed`` judgment and evidence.

.. vc:: Process Change presents Quality's direct result
   :id: VC_GEN_PROCESS_MAINTENANCE_CHANGE_PRESENTS
   :status: approved
   :verifies: REQ_GEN_PROCESS_MAINTENANCE_VALIDATION

   Inspecting the handover record confirms Quality communicated ``proceed`` and
   evidence directly to Project Manager before User presentation.
