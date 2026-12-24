Admin
=====

User Story
----------

.. story:: Admin
   :id: SYSP_US_GEN_ADMIN
   :status: approved
   :priority: mandatory
   :tags: actor, admin, tools
   :tracked_by: AREA_GENERIC

   **As** a project team using syspilot,
   **I want** an Admin actor to own the project's tools, repository
   infrastructure, and assigned process documents,
   **so that** tool failures, repository conflicts, and infrastructure claims
   have one accountable owner instead of surfacing as unowned blockers inside
   other actors' work.

.. ac:: Tool and infrastructure trouble has an accountable owner
   :id: SYSP_AC_GEN_ADMIN_1
   :status: approved
   :validates: SYSP_US_GEN_ADMIN

   Given a tool failure, repository conflict, or claim about workflow, CI, or
   packaging infrastructure,
   When Admin completes the work assigned by the applicable process,
   Then the infrastructure state, the confirmation evidence, and any assigned
   process document are current and inspectable.

Requirements
------------

.. req:: Admin Role
   :id: SYSP_REQ_GEN_ADMIN
   :status: approved
   :implements: SYSP_US_GEN_ADMIN
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: profiles/generic/actors/Admin.md

   The Admin actor shall:

   - own the tools and repository infrastructure assigned by the applicable
     process, including build, test, and documentation tooling, workflow and
     CI definitions, and repository conflicts, with root ``Admin`` owning
     repo-wide infrastructure, crew worktree creation/decommissioning and the
     Jarvis Resource Mutex pool, and crew ``Admin@<crew>`` owning
     worktree-scoped tools, environment and execution infrastructure;
   - troubleshoot tool and repository problems that arise outside the
     development flow and return the project to a working state;
   - own process documents when an applicable process assigns them;
   - confirm claims about workflow, CI, and packaging infrastructure against
     that infrastructure rather than inferring them from Needs-only impact
     results;
   - own release workflow definitions as tooling, meaning job and step wiring,
     runners, and dependencies, treat Project Manager (as Release process
     owner) as mandatory consultee on every change to them, and preserve
     independent Quality review of workflow and gate changes;
   - act as first receiver as ``Admin@<crew>`` after the User checks
     ``Release start``, owning ``Change inventory``, ``Version``, and Change
     archiving (``git mv`` to
     ``docs/changes/v{version}/`` before preflight), ``Infrastructure impact``
     and revalidation trigger assessment, ``Preflight``, and ``Publication``
     (form R, review the full P-to-R diff with Quality, tag and push,
     workflow monitoring, post-tag evidence and next-release environment
     baseline);
   - supply workflow/preflight comparison, last successful run evidence and
     stale-evidence paths and environment changes when a release relies on
     workflow runs from a different platform;
   - own the ``Decision`` and ``Agent files`` Goals when assigned the Model
     Considerations Contract (``SYSP_REQ_GEN_MODEL_CONSIDERATIONS``); apply the
     chosen model assignments only after the User checks the Decision;
   - continue pristine Setup after refreshing its context, role card and
     Bootstrap record, verifying the committed Handover entry, Setup Decision
     Records and Admin Setup record under ``SYSP_REQ_GEN_SETUP_ADMIN_TRANSFER``, and committing its
     acknowledgement in the Stage 2 record before executing Stage 2 as its
     sole executor; and
   - leave release notes and user-facing documentation with the Technical
     Writer, release verification and independent review with Quality, release
     process ownership, release-gate content, workflow-gate acceptance
     decisions, scope and open-Change inclusion authority, and closure with
     the Project Manager, and
     code and unit verification with the Developer.

.. vc:: Admin owns tool and infrastructure state with evidence
   :id: SYSP_VC_GEN_ADMIN_1
   :status: approved
   :verifies: SYSP_REQ_GEN_ADMIN

   Infrastructure evidence identifies affected tooling, actions and confirming
   observations from the infrastructure, not Needs-only inference.

.. vc:: Admin provides remote workflow evidence
   :id: SYSP_VC_GEN_ADMIN_2
   :status: approved
   :verifies: SYSP_REQ_GEN_ADMIN

   A release relying on remote runs has Admin's workflow/preflight comparison,
   successful-run evidence and stale-evidence conditions.

.. vc:: Admin acknowledges Setup in the transferred record
   :id: SYSP_VC_GEN_ADMIN_3
   :status: approved
   :verifies: SYSP_REQ_GEN_ADMIN

   The role card requires context, role and Bootstrap record refresh, checks
   of the committed Handover entry, Setup Decision Records and Admin Setup
   record, and committed
   acknowledgement in the Stage 2 record before execution.

.. vc:: Admin executes release preflight, archiving, and publication while preserving gate authority
   :id: SYSP_VC_GEN_ADMIN_4
   :status: approved
   :verifies: SYSP_REQ_GEN_ADMIN

   Release Contract evidence assigns inventory preparation, version, archiving,
   infrastructure/revalidation assessment, preflight, publication, and workflow
   wiring to Admin, while Project Manager retains scope and open-Change
   inclusion authority, owns release-gate content, and decides as mandatory consultee
   whether workflow-gate changes are acceptable, Quality independently reviews
   release readiness and workflow-gate changes, Technical Writer owns release
   notes, and the User checks ``Release start`` and ``Release notes``.
