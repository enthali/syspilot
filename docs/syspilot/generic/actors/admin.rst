Admin
=====

User Story
----------

.. story:: Admin
   :id: US_GEN_ADMIN
   :status: approved
   :priority: mandatory
   :tags: actor, admin, tools
   :tracked_by: AREA_GENERIC

   As a project team using Syspilot, I want an Admin actor owning tools,
   repository infrastructure, and assigned process documents, so that tool
   failures and infrastructure claims have one accountable owner.

.. ac:: Tool and infrastructure trouble has an accountable owner
   :id: AC_GEN_ADMIN_INFRASTRUCTURE_OWNERSHIP
   :status: approved
   :validates: US_GEN_ADMIN

   Given a tool failure, repository conflict, or infrastructure claim, when
   Admin completes the assigned work, then infrastructure state, confirming
   evidence, and any assigned process document are current and inspectable.

Requirements
------------

.. req:: Admin Infrastructure And Tooling Ownership
   :id: REQ_GEN_ADMIN
   :status: approved
   :implements: US_GEN_ADMIN
   :specializes: REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Admin.md

   The Admin actor shall own assigned tools, repository infrastructure, CI/
   workflow definitions, troubleshooting, repository conflicts, and assigned
   process documents — confirming infrastructure claims directly against that
   infrastructure (root ``Admin`` owns repo-wide infrastructure, crews, and
   Resource Mutex pool; ``Admin@<crew>`` owns worktree-scoped tooling).

.. vc:: Admin owns tool and infrastructure state with evidence
   :id: VC_GEN_ADMIN_INFRASTRUCTURE_EVIDENCE
   :status: approved
   :verifies: REQ_GEN_ADMIN

   Infrastructure evidence identifies affected tooling, actions, and direct
   observations from that infrastructure rather than indirect inference.

.. req:: Admin Release Workflow And Gate Execution
   :id: REQ_GEN_ADMIN_RELEASE
   :status: approved
   :implements: US_GEN_ADMIN
   :realized_by: profiles/generic/actors/Admin.md

   During a Release Contract, ``Admin`` shall own workflow wiring (with
   ``Project Manager`` as mandatory consultee and independent ``Quality``
   review) and execute ``Change inventory``, ``Version``, archiving,
   ``Infrastructure impact``/revalidation (including remote workflow
   evidence), ``Preflight``, and ``Publication``, leaving notes/docs with
   ``Technical Writer``, verification with ``Quality``, gate content/scope/
   closure with ``Project Manager``, and code checks with ``Developer``.

.. vc:: Admin provides remote workflow evidence
   :id: VC_GEN_ADMIN_REMOTE_WORKFLOW
   :status: approved
   :verifies: REQ_GEN_ADMIN_RELEASE

   A release relying on remote runs records Admin's workflow/preflight
   comparison, last successful run, and stale-evidence conditions.

.. vc:: Admin executes release preflight, archiving, and publication while preserving gate authority
   :id: VC_GEN_ADMIN_EXECUTES_RELEASE
   :status: approved
   :verifies: REQ_GEN_ADMIN_RELEASE

   Release evidence assigns inventory, version, archiving, revalidation,
   preflight, publication, and workflow wiring to Admin while preserving PM
   scope/gate/closure, Quality review, Technical Writer notes, and User checks.

.. req:: Admin Model Considerations And Setup Continuation
   :id: REQ_GEN_ADMIN_SETUP_MODELS
   :status: approved
   :implements: US_GEN_ADMIN
   :realized_by: profiles/generic/actors/Admin.md

   When assigned Model Considerations (``REQ_GEN_MODEL_CONSIDERATIONS``) or
   Stage 2 Setup (``REQ_SETUP_ADMIN_TRANSFER``), ``Admin`` shall apply
   model changes only after ``User`` checks ``Decision`` and execute Stage 2
   solely after refreshing context/role/Bootstrap records, verifying the
   committed handover, and committing its acknowledgement.

.. vc:: Admin acknowledges Setup in the transferred record
   :id: VC_GEN_ADMIN_SETUP_ACKNOWLEDGEMENT
   :status: approved
   :verifies: REQ_GEN_ADMIN_SETUP_MODELS

   The role card requires refreshing context, role, and Bootstrap record,
   verifying the committed handover, Decision Records, and Admin Setup record,
   and committing acknowledgement before Stage 2 execution.
