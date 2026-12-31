Admin
=====

User Story
----------

.. story:: Admin
   :id: US_TD_ADMIN
   :status: approved
   :priority: mandatory
   :tags: actor, admin, tools
   :tracked_by: AREA_TOOL_DEV

   **As** a project team using syspilot,
   **I want** an Admin actor to own the project's tools, repository
   infrastructure, and assigned process documents,
   **so that** tool failures, repository conflicts, and infrastructure claims
   have one accountable owner instead of surfacing as unowned blockers inside
   other actors' work.

.. ac:: Tool and infrastructure trouble has an accountable owner
   :id: AC_TD_ADMIN_INFRASTRUCTURE_OWNERSHIP
   :status: approved
   :validates: US_TD_ADMIN

   Given a tool failure, repository conflict, or claim about workflow, CI, or
   packaging infrastructure,
   When Admin completes the work assigned by the applicable process,
   Then the infrastructure state, the confirmation evidence, and any assigned
   process document are current and inspectable.

Requirements
------------

.. req:: Admin Role
   :id: REQ_TD_ADMIN
   :status: approved
   :implements: US_TD_ADMIN
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/tool-dev/actors/Admin.md

   The ``Admin`` actor shall own assigned tools, repository infrastructure
   (root ``Admin`` repo-wide + crew worktrees + mutex pool; ``Admin@<crew>``
   worktree-scoped), troubleshooting, and assigned process documents, confirming
   infrastructure/CI/workflow claims directly rather than from Needs-only
   inference.

.. vc:: Admin owns tool and infrastructure state with evidence
   :id: VC_TD_ADMIN_INFRASTRUCTURE_EVIDENCE
   :status: approved
   :verifies: REQ_TD_ADMIN

   Infrastructure evidence identifies affected tooling, actions and confirming
   observations from the infrastructure, not Needs-only inference.

.. vc:: Admin provides remote workflow evidence
   :id: VC_TD_ADMIN_REMOTE_WORKFLOW
   :status: approved
   :verifies: REQ_TD_ADMIN

   A release relying on remote runs has Admin's workflow/preflight comparison,
   successful-run evidence and stale-evidence conditions.

.. req:: Admin Contract-Specific Duties And Boundaries
   :id: REQ_TD_ADMIN_CONTRACT_DUTIES
   :status: approved
   :implements: US_TD_ADMIN
   :realized_by: profiles/tool-dev/actors/Admin.md

   Where assigned a Release, Setup, or Model Considerations Contract,
   ``Admin`` shall execute its assigned duties (Release: inventory, version,
   archiving, infrastructure/revalidation assessment, preflight, publication,
   workflow wiring with ``Project Manager`` as mandatory consultee; Setup:
   context/role/Bootstrap refresh and committed acknowledgement before Stage 2;
   Model Considerations: ``Decision`` and ``Agent files`` after User check)
   while leaving release notes/docs with ``Technical Writer``, review with
   ``Quality``, Release scope/gate/closure with ``Project Manager``, and code
   with ``Developer``.

.. vc:: Admin acknowledges Setup in the transferred record
   :id: VC_TD_ADMIN_SETUP_ACKNOWLEDGEMENT
   :status: approved
   :verifies: REQ_TD_ADMIN_CONTRACT_DUTIES

   The role card requires context, role and Bootstrap record refresh, checks
   of the committed Handover entry, Setup Decision Records and Admin Setup
   record, and committed
   acknowledgement in the Stage 2 record before execution.

.. vc:: Admin executes release preflight, archiving, and publication while preserving gate authority
   :id: VC_TD_ADMIN_EXECUTES_RELEASE
   :status: approved
   :verifies: REQ_TD_ADMIN_CONTRACT_DUTIES

   Release Contract evidence assigns inventory preparation, version, archiving,
   infrastructure/revalidation assessment, preflight, publication, and workflow
   wiring to Admin, while Project Manager retains scope and open-Change
   inclusion authority, owns release-gate content, and decides as mandatory consultee
   whether workflow-gate changes are acceptable, Quality independently reviews
   release readiness and workflow-gate changes, Technical Writer owns release
   notes, and the User checks ``Release start`` and ``Release notes``.
