Process Maintenance
===================

User Story
----------

.. story:: Process Change Example
   :id: SYSP_US_GEN_PROCESS_MAINTENANCE
   :status: approved
   :priority: mandatory
   :tags: contract, process, example, adoption
   :tracked_by: AREA_GENERIC

   **As** a project that adopts syspilot and keeps its own process documents
   as Markdown Contracts and role cards,
   **I want** a worked Process Change Contract in which an Admin changes
   those documents and Quality compares the affected Contracts against their
   peers,
   **so that** I can change my own process in a checkable way and know what a
   manual comparison can and cannot show.

.. ac:: Adopter can follow a process-document change from its Contract
   :id: SYSP_AC_GEN_PROCESS_MAINTENANCE_1
   :status: approved
   :validates: SYSP_US_GEN_PROCESS_MAINTENANCE

   Given a project changes its own process documents,
   When it follows the Process Change example,
   Then one Contract shows the Admin's changed documents, the affected
   Contracts that Quality compared, the limits of that manual comparison, and
   the User's validation.

Requirements
------------

.. req:: Process Change Contract Example
   :id: SYSP_REQ_GEN_PROCESS_MAINTENANCE
   :status: approved
   :implements: SYSP_US_GEN_PROCESS_MAINTENANCE
   :specializes: SYSP_REQ_GEN_CONTRACT_DOCUMENTS
   :realized_by: profiles/generic/contracts/process-change.md

   Syspilot shall provide an optional Process Change example that:

   - uses ``SYSP_REQ_GEN_CONTRACT_TWO_PART``, with shared Intent stating the
     process-document outcome and scope, and Operation Mode defined by the
     adopting project;
   - assigns ``Intent & Release`` to Project Manager / User, ``Changed
     process documents`` to Admin / Quality, ``User Validation`` to Project
     Manager / User, and ``Integration & Closure`` to Project Manager / ``—``
     (administrative completion at ``done @ <sha>``); artifact work requires a
     checked start Goal;
   - enumerates included templates, registry, role cards, governing instructions
     and skills, assigning changed process documents to Admin;
   - requires Admin's recorded consultation and disposition with every affected
     process owner and, for changed role cards, the described actor, without
     transferring responsibility;
   - records the User-agreed integration target and requires integration
     commit evidence in Records at closure;
   - requires Quality's same-kind peer comparison for duplication, overlap,
     contradiction, missing coverage and responsibility collision, recording
     peer set, evidence, findings and limits;
   - states that the reviewer enumerates peers manually, unlisted peers are
     unexamined, reading-based judgments may differ, and a clean result applies
     only to listed peers;
   - records build, link, schema and mechanical inventories separately as
     supporting checks, not proof of semantic consistency;
   - gains adopter authority only when installed, requires Change and Contract
     Documents, and appears in an adopting registry only after installation; and
   - names the Project Manager as the actor that presents the verified outcome
     after Quality's direct ``proceed`` judgment and evidence.

   The template shall live at ``profiles/generic/contracts/process-change.md``;
   its concrete instances
   shall use ``docs/changes/process-change-{name}.md`` unless the adopting
   project explicitly selects another location, and Setup shall list it in the
   adopting project's contract registry when selected. Syspilot's own
   process changes shall continue through Change; its Needs graph covers
   specification and realization links, while Quality's review verifies
   Markdown content.

.. vc:: Process Change is an optional adopter Contract
   :id: SYSP_VC_GEN_PROCESS_MAINTENANCE_1
   :status: approved
   :verifies: SYSP_REQ_GEN_PROCESS_MAINTENANCE

   Both profile templates use Definitions, Intent, Goals and Records, with
   the required Goal authority and separate evidence, and the
   instance pattern ``docs/changes/process-change-{name}.md``; links target
   only Contract Documents and Change. Adopter registries list it only when
   installed, while Syspilot still uses Change.

.. vc:: Process Change consultations preserve factual authority
   :id: SYSP_VC_GEN_PROCESS_MAINTENANCE_2
   :status: approved
   :verifies: SYSP_REQ_GEN_PROCESS_MAINTENANCE

   Admin's evidence enumerates affected paths and records responses and
   dispositions from each process owner and described actor, without transfer.

.. vc:: Process Change review states its semantic limits
   :id: SYSP_VC_GEN_PROCESS_MAINTENANCE_3
   :status: approved
   :verifies: SYSP_REQ_GEN_PROCESS_MAINTENANCE

   Quality records same-kind peers and semantic findings with all four manual
   limits; automated supporting checks are separate and claim no Markdown
   consistency guarantee from the Needs graph.

.. vc:: Process Change has evidenced integration
   :id: SYSP_VC_GEN_PROCESS_MAINTENANCE_4
   :status: approved
   :verifies: SYSP_REQ_GEN_PROCESS_MAINTENANCE

   Closure evidence includes the agreed integration target and actual
   integration commit.

.. vc:: Process Change presents Quality's direct result
   :id: SYSP_VC_GEN_PROCESS_MAINTENANCE_5
   :status: approved
   :verifies: SYSP_REQ_GEN_PROCESS_MAINTENANCE

   Quality communicates proceed and evidence directly to Project Manager before
   that actor presents the verified outcome to the User.
