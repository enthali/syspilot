Setup (Stage 1: Bootstrap)
===========================

User Story
----------

.. story:: Pristine Syspilot Setup
   :id: SYSP_US_SETUP
   :status: approved
   :priority: mandatory
   :tags: setup, bootstrap, installation
   :tracked_by: AREA_CORE

   **As** a project lead adopting syspilot in a new project,
   **I want** a minimal bootstrap prompt to load, materialize, and execute the
   Setup Contract of a selected release,
   **so that** the project receives a reproducible, verified, and permanently
   pinned syspilot baseline without installing a persistent Setup actor.

.. ac:: A pristine project receives a verified pinned baseline
   :id: SYSP_AC_SETUP_1
   :status: approved
   :validates: SYSP_US_SETUP

   Given a supported project with no confirmed Syspilot installation and the
   exact release tag supplied by the bootstrap prompt (or automatically
   resolved to the latest published SemVer tag when omitted),
   When the initiating session establishes Jarvis, the User selects a Flight
   Profile, Bootstrap commits its Admin Setup Contract on the Setup branch,
   and Admin verifies the handoff and runs the selected profile's committed
   Contract with its consolidated Stage 2 plan confirmation,
   Then the installed project records and verifies the supplied release and
   commit, preserves existing project work and documentation infrastructure,
   and completes the pre-approved commit and merge into the confirmed
   ``{integration branch}`` before the Project Manager receives the successful
   handoff; or the active Contract remains blocked with actionable evidence and
   does not claim installation success.

.. ac:: Bootstrap commits the Setup records and supplies Admin continuation
   :id: SYSP_AC_SETUP_2
   :status: approved
   :validates: SYSP_US_SETUP

   Given an initiating Copilot session starting Pristine Setup,
   When Bootstrap completes,
   Then Jarvis Core and Flow are available in the hosting VS Code profile,
   and the Bootstrap and selected Admin Setup records are committed on the
   Setup branch. A new root Admin is created with a listed Terra or Sonnet
   model requested and the continuation supplied as its initial message, or
   the User receives the continuation prompt for an approved existing Admin.
   Admin's later committed acknowledgement records continuation.

.. ac:: Setup creates usable Actors and a building documentation
   :id: SYSP_AC_SETUP_3
   :status: approved
   :validates: SYSP_US_TD_PROFILE_TOOL_DEV

   Given a pristine project, possibly with some of the target Actors present,
   When Setup completes,
   Then the root Actors (``Project Manager``, ``Research``, ``Admin``) and the
   default ``Crew1`` worktree crew (six ``Role@Crew1`` Actors with
   ``<repo>.worktrees/Crew1`` registered as a Git worktree) were created
   through Jarvis with Resource Mutex declarations and pre-existing Actors
   unchanged, every recorded Actor directory is probed for its actual enclosing
   Git worktree (main-checkout directories ignored additively in ``.gitignore``;
   nested-repository or other-worktree directories verified for ignore state
   without silently changing another repository's policy; non-Git locations
   recorded with no entry), each created Actor's ``context.md`` carries the
   exact starter references defined for its role in the selected Flight
   Profile's seeds (``SYSP_REQ_FLIGHT_PROFILE_PACKAGE``) — project-root-relative
   code spans resolving to installed or confirmed repository files plus
   ``context.md``-relative Markdown links (``../skills/`` for root Actors and
   ``../../skills/`` for crew Actors) resolving to installed profile skills —
   and the project's documentation builds with zero warnings without any page
   or asset of the source project.

.. ac:: Setup claims only what its Goal evidence shows
   :id: SYSP_AC_SETUP_4
   :status: approved
   :validates: SYSP_US_TD_PROFILE_TOOL_DEV

   Given incomplete Actor discovery or a warning in the pre-integration
   Tool Development documentation build,
   When Admin evaluates readiness to verify the baseline,
   Then the baseline remains unverified, the Contract is blocked with a named blocker,
   and Setup does not hand off to the Project Manager.

.. ac:: Setup finds Jarvis Core where the session runs
   :id: SYSP_AC_SETUP_5
   :status: approved
   :validates: SYSP_US_SETUP

   Given a Copilot session in a VS Code instance and profile that lack
   Jarvis Core, possibly while another VS Code installation on the machine has
   it,
   When Setup checks its prerequisites,
   Then it detects the missing extension in the instance that hosts the
   session, installs it from the Marketplace only after the User's consent
   there, rechecks the version and the tools the session actually offers, asks
   for a reload only when the installed extension's tools are not offered, and
   reports a refusal or a failed installation as a blocker with a manual path.

.. ac:: Installed folders carry the project's name
   :id: SYSP_AC_SETUP_6
   :status: approved
   :validates: SYSP_US_SETUP

   Given a project whose name differs from Syspilot,
   When Setup installs the role cards and Contract processes,
   Then they are in two folders named after the project that the User
   confirmed before anything was written, every reference to them resolves, the
   copies are unchanged, and no folder carries Syspilot's name.

Requirements
------------

.. req:: Pristine Setup Contract
   :id: SYSP_REQ_SETUP
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS
   :realized_by: profiles/bootstrap.md

   Pristine Setup shall split into two Contracts — Core Bootstrap fetched from
   the pinned Syspilot release commit and Stage 2 Admin Setup fetched from the
   validated, recorded Flight Profile source (that same pinned Syspilot commit
   for shipped profiles, or the validated external profile source for external
   profiles):

   - the Core Bootstrap Contract (``profiles/bootstrap.md``, materialized
     as ``.syspilot/bootstrap.md``), executed by the initiating session in the
     compact goal-driven format (``Intent``, ``Goals``,
     ``Handover log``, ``Setup Decision Records``). Oracles state observable outcomes
     and essential blockers rather than prescribing a runbook. The
     initiating session owns the Bootstrap Goals. The transfer commit records
     the outcomes of the five pre-handoff Goals and leaves Admin Handoff open.
     The initiating session reports the observed handoff outcome separately
     after the transfer commit, as specified by ``SYSP_REQ_SETUP_ADMIN_DELIVERY``.
     Bootstrap covers
     the following Goals:
     ``Git Workspace`` and ``Setup Branch`` under ``SYSP_REQ_SETUP_SOURCE``,
     ``Jarvis`` (establish Core and Flow readiness under
     ``SYSP_REQ_SETUP_JARVIS``), ``User Selects Flight Profile`` (one
     conforming shipped or explicitly supplied external profile under
     ``SYSP_REQ_FLIGHT_PROFILE_PACKAGE``), and ``Admin Setup Contract`` and
     ``Admin Handoff`` under ``SYSP_REQ_SETUP_CONTINUATION``; and
   - the selected Flight Profile's Admin Setup Contract
     (the profile's entry, committed by Bootstrap as
     ``.syspilot/setup-admin-contract.md`` from the recorded profile source
     while keeping Core release identity and ``.syspilot/LICENSE`` /
     ``.syspilot/NOTICE`` pinned to the Core commit), structured as a single-part
     Contract conforming to ``SYSP_REQ_CONTRACT_DOCUMENTS`` (standard Contract
     header with ``**Status:** active | blocked | closed``, inline
     ``## Definitions``, ``## Handover log``, ``## Intent``, ``## Goals``, and
     ``## Records``) and executed by root Admin. Admin records continuation
     receipt and presents the consolidated Stage 2 plan before executing its
     approved work. Each profile owns its preflight, checks and installation
     choices. Successful Stage 2
     records the selected profile and verified baseline in
     ``.syspilot/project.toml`` before handoff to Project Manager.

   For detailed Stage 2 installation and preservation requirements, see:

   - :doc:`Tool Development Setup <../../tool-dev/setup>`
     (``docs/syspilot/tool-dev/setup.rst``, starting at
     ``SYSP_REQ_TD_SETUP_INSTALLATION``).
   - :doc:`Generic Flight Profile <../../generic/profile>`
     (``docs/syspilot/generic/profile.rst``, starting at
     ``SYSP_REQ_GEN_PROFILE_GENERIC_SETUP``).

   The concrete next Contract named in ``.syspilot/bootstrap.md`` is the
   Flight Profile boundary enabling shipped and external profiles to supply
   their own Stage 2 Admin Setup without modifying Core Bootstrap. One
   executor shall act on its Contract at a time.

   Bootstrap records its single ``Initiator -> Admin`` Handover log entry in
   the committed ``.syspilot/bootstrap.md``; Stage 2 uses ``## Goals`` as its
   sole ownership and verification table (Admin owns all Goals; User checks
   ``Setup Plan``; Project Manager checks ``Handoff Readiness`` after
   refresh and authority verification).

.. vc:: Setup has one authoritative record and executor
   :id: SYSP_VC_SETUP_1
   :status: approved
   :verifies: SYSP_REQ_SETUP

   Bootstrap (``.syspilot/bootstrap.md`` from ``profiles/bootstrap.md`` of the
   pinned Core commit) uses Oracles as the only Goal criteria, without a
   separate Rules section or verifier. Flight Profile selection is its only
   planned User choice;
   Admin Setup (``.syspilot/setup-admin-contract.md``) from the recorded
   profile source is a single-part standard Contract (header, inline
   ``## Definitions``, ``## Handover log``, ``## Intent``, ``## Goals``,
   ``## Records``) with one executor, committed transfers, ``## Goals`` as the
   sole ownership and verification table, and one consolidated Stage 2 plan
   confirmation checked by the User.

.. req:: Setup Source And Target Identity
   :id: SYSP_REQ_SETUP_SOURCE
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/bootstrap.md

   Bootstrap shall establish Git and ensure the workspace is a Git repository.
   A new repository starts on ``main``; initializing a non-Git workspace
   containing project files requires User confirmation. If
   ``.syspilot/project.toml`` already exists, Bootstrap proceeds only after
   User confirmation, including before committing any pre-existing project
   changes. Confirmation does not authorize replacing an existing baseline or
   bypassing Stage 2's collision and preservation checks. Before Bootstrap
   commits Setup records, any uncommitted project changes (respecting
   ``.gitignore``) are committed as a separate pre-Setup commit so Setup starts
   on a clean working tree. The Bootstrap record itself belongs to the Setup
   branch.

   Bootstrap shall verify that the exact supplied SemVer tag (or the latest
   published SemVer tag resolved automatically under
   ``SYSP_REQ_SETUP_BOOTSTRAP`` when none was supplied) from the start prompt's
   source repository identifies one full Syspilot Git commit tree without
   silently selecting another version, record the source repo, pinned Core tag
   and full commit SHA, and validated profile source in
   ``.syspilot/bootstrap.md``. Before committing Setup records, the current
   branch shall be ``setup/syspilot-<tag>``; if it cannot be selected,
   Bootstrap cannot proceed. Setup commits contain only Setup records; the
   Admin Setup record and transfer record may be committed together.
   Admin Setup shall reuse the recorded Setup branch, source repo, pinned Core
   commit, and recorded profile source from ``.syspilot/bootstrap.md`` without
   independently resolving another version or source.
   Unavailable mandatory prerequisites (VS Code with GitHub Copilot and Git in
   Bootstrap; target tools in Admin Setup under ``SYSP_REQ_TD_SETUP_TOOLS``) shall
   be explicit blockers, not success.

.. vc:: Setup uses the supplied release identity
   :id: SYSP_VC_SETUP_SOURCE_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_SOURCE

   The record and inventory identify the source repository, supplied (or
   automatically resolved latest) Core SemVer tag, verified full Core commit,
   and recorded profile source (the pinned Core commit for shipped profiles or
   the validated external profile source); no independently resolved version or
   source replaces them.

.. vc:: Setup establishes a clean pre-Setup workspace
   :id: SYSP_VC_SETUP_SOURCE_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_SOURCE

   A new repository starts on ``main``. Before Bootstrap commits Setup records,
   any uncommitted project changes (respecting ``.gitignore``) are committed in
   a separate pre-Setup commit so Setup commits contain only Setup records and
   Stage 2 begins with a clean working tree.

.. vc:: Setup selects the required branch before Setup commits
   :id: SYSP_VC_SETUP_SOURCE_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_SOURCE

   The current branch is ``setup/syspilot-<tag>`` before Bootstrap commits
   Setup records. If that branch cannot be selected, Bootstrap cannot proceed.

.. vc:: Setup distinguishes baselines from possible artifacts
   :id: SYSP_VC_SETUP_SOURCE_4
   :status: approved
   :verifies: SYSP_REQ_SETUP_SOURCE

   With an existing ``.syspilot/project.toml``, refusal leaves Setup stopped
   before the pre-Setup commit or any Setup-record commit; approval permits
   continuation while Stage 2 still applies preservation and collision checks.

.. req:: Setup Bootstrap Version Selection
   :id: SYSP_REQ_SETUP_BOOTSTRAP
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_SOURCE
   :realized_by: README.md

   The README and Getting Started Setup prompts shall have identical wording.
   When the User supplies no explicit SemVer tag, the prompt shall instruct
   the session to look up the repository's published SemVer version tags
   without requiring a Release page, automatically select the latest published
   SemVer tag (stopping ``exception-only`` with a concrete blocker if tags
   cannot be queried), and fetch ``profiles/bootstrap.md`` from that exact tag;
   when the User names an explicit tag, that exact tag shall be used.

.. vc:: Setup bootstrap looks up and selects the latest version tag automatically
   :id: SYSP_VC_SETUP_BOOTSTRAP_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_BOOTSTRAP

   Each prompt instructs the session to look up the repository's version tags
   without requiring a Release page and automatically select the latest
   published SemVer tag when the User did not supply one (blocking only if
   tags cannot be queried).

.. vc:: Setup bootstrap prompts use the same resolved tag
   :id: SYSP_VC_SETUP_BOOTSTRAP_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_BOOTSTRAP

   The two prompts are identical and fetch ``profiles/bootstrap.md`` from the
   resolved exact SemVer tag.

.. req:: Setup Establishes Jarvis In The Hosting Instance
   :id: SYSP_REQ_SETUP_JARVIS
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/bootstrap.md

   The hosting VS Code instance and profile shall have
   ``enthali.jarvis-core`` 0.42.0 or newer with the Actor creation and model
   listing tools callable in the initiating session. If the host cannot be
   identified or Core is not ready, Bootstrap reports an actionable blocker.
   The same hosting profile shall also have ``enthali.jarvis-flow`` available.

.. vc:: Jarvis detection addresses the actual host
   :id: SYSP_VC_SETUP_JARVIS_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_JARVIS

   With two VS Code installations or profiles, only readiness in the host
   satisfies Bootstrap.

.. vc:: Jarvis installation targets the hosting instance and profile
   :id: SYSP_VC_SETUP_JARVIS_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_JARVIS

   Missing or older Core is upgraded to a supported version in the host.

.. vc:: Jarvis readiness is established in the initiating session
   :id: SYSP_VC_SETUP_JARVIS_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_JARVIS

   An installed extension alone does not satisfy the goal; the initiating
   session can call the Actor creation and model listing tools.

.. vc:: Jarvis installation failure remains explicit
   :id: SYSP_VC_SETUP_JARVIS_5
   :status: approved
   :verifies: SYSP_REQ_SETUP_JARVIS

   An unidentified host or unavailable Core readiness leaves an actionable
   blocker and the Jarvis Goal incomplete.

.. vc:: Jarvis Flow is available in the hosting profile
   :id: SYSP_VC_SETUP_JARVIS_6
   :status: approved
   :verifies: SYSP_REQ_SETUP_JARVIS

   The Jarvis Goal is met when both extensions are available in the hosting
   profile and the Core tools are callable in the initiating session.

.. req:: Setup Continuation By The Admin
   :id: SYSP_REQ_SETUP_CONTINUATION
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/bootstrap.md

   Bootstrap shall always hand off project and crew setup to Admin via the
   selected Flight Profile's concrete next Contract
   (from ``profile.toml`` ``entry``, e.g., ``profiles/<id>/setup-admin.md`` or
   external profile entry path) under ``SYSP_REQ_SETUP_ADMIN_TRANSFER``; the
   initiating session commits that entry as
   ``.syspilot/setup-admin-contract.md`` on the Setup branch before offering
   continuation, then ends at the handoff. Admin verifies and acknowledges
   the committed record before executing Stage 2. Project and crew provisioning
   belong to Stage 2.

.. vc:: Setup routes by actually offered tools
   :id: SYSP_VC_SETUP_CONTINUATION_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_CONTINUATION

   The selected entry from the recorded profile source is present in the
   Setup branch before Bootstrap offers continuation. Admin can resume from
   the committed copy without rematerializing it or waiting for Bootstrap.

.. req:: Setup Admin Transfer Authority
   :id: SYSP_REQ_SETUP_ADMIN_TRANSFER
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: profiles/bootstrap.md

   Bootstrap shall preserve any existing ``Admin`` files unchanged and ask the
   User before reusing a pre-existing ``Admin``; refusal stops without
   transfer.
   Bootstrap shall record the source repository, pinned Core tag and full
   commit SHA, Setup branch, selected ``flight_profile``, recorded profile
   source, concrete next Contract, and pre-existing actors in
   ``.syspilot/bootstrap.md``, append the single ``Initiator -> Admin``
   ``Handover log`` entry, and commit ``.syspilot/bootstrap.md`` on
   ``setup/syspilot-<tag>`` before creating ``Admin`` or publishing any
   continuation request under ``SYSP_REQ_SETUP_ADMIN_DELIVERY``.
   Git history identifies the commit introducing the entry; the entry shall
   not contain that commit's own SHA. Setup Decision Records contain only
   inputs known before transfer, not evidence from Admin creation. Admin
   shall verify the committed entry and match the Setup Decision Records to
   the selected profile, pinned source and revision, and committed Admin
   Setup record before acknowledging Stage 2.
   The transfer commit remains the handover record. Admin alone owns Stage 2
   installation, verification, baseline sealing, and the logged Project Manager
   handoff with its own messaging tools.

.. vc:: Setup commits Admin authority before requesting continuation
   :id: SYSP_VC_SETUP_CONTINUATION_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_TRANSFER

   The Bootstrap commit of ``.syspilot/bootstrap.md`` naming Admin in its
   ``Handover log`` and recording source repo, pinned Core commit, selected
   ``flight_profile``, recorded profile source, and next Contract precedes
   Admin creation or request queueing. Git history identifies that commit
   without a self-reference or creation-result placeholders in the record.

.. vc:: Setup respects the existing Admin disposition
   :id: SYSP_VC_SETUP_CONTINUATION_6
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_TRANSFER

   Bootstrap preserves existing ``Admin`` files and asks before reusing an
   existing ``Admin``; User refusal stops without transfer.

.. vc:: Transferred Setup work has one executor
   :id: SYSP_VC_SETUP_CONTINUATION_7
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_TRANSFER

   Admin alone owns Stage 2 installation, tool provisioning, verification,
   discovery, and the logged Project Manager handoff.

.. req:: Setup Admin Delivery Route
   :id: SYSP_REQ_SETUP_ADMIN_DELIVERY
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: profiles/bootstrap.md

   After the transfer commit, a new root Admin shall be created through
   Jarvis with a listed Terra or Sonnet model requested and the continuation
   supplied as its initial message. If no suitable model is available, report
   a blocker. The initiating session reports the observed Admin path and
   requested model separately from the transfer commit. For an existing Admin
   approved for reuse, provide the continuation as a prompt for the User to
   pass to Admin.

.. vc:: New Admin delivery uses only Jarvis creation
   :id: SYSP_VC_SETUP_CONTINUATION_8
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_DELIVERY

   Jarvis reports successful new Admin creation with the selected model and
   the continuation supplied as the initial message. Bootstrap does not need
   to inspect the Admin chat or wait for a receipt.

.. vc:: Existing Admin receives a manual continuation prompt
   :id: SYSP_VC_SETUP_CONTINUATION_9
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_DELIVERY

   When reuse is approved, Bootstrap supplies the prompt to the User and
   reports that manual continuation is pending.

.. vc:: New Admin creation requests a listed Terra or Sonnet model
   :id: SYSP_VC_SETUP_CONTINUATION_14
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_DELIVERY

   The initiating session reports the observed Admin path and the model
   requested for creation, or the absence of a suitable model as a blocker. An
   existing Admin retains its model and files.

.. req:: Setup Continuation Request Content
   :id: SYSP_REQ_SETUP_CONTINUATION_REQUEST
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: profiles/bootstrap.md

   The initial message or manual prompt identifies the target project root,
   ``.syspilot/bootstrap.md`` and the handover commit. It asks Admin to verify
   that handover and execute the committed ``.syspilot/setup-admin-contract.md``.
   The Setup Decision Records supply source, version and selected entry identity.

.. vc:: Setup continuation identifies where Admin resumes
   :id: SYSP_VC_SETUP_CONTINUATION_4
   :status: approved
   :verifies: SYSP_REQ_SETUP_CONTINUATION_REQUEST

   Admin can locate the target, committed handover and committed Admin Setup
   record from the continuation and verify their identity against the
   Setup Decision Records.

.. req:: Setup Continuation Language
   :id: SYSP_REQ_SETUP_CONTINUATION_LANGUAGE
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: profiles/bootstrap.md

   Request/manual text shall use the User's language, or English if ambiguous,
   preserving paths/tool/file names.

.. vc:: Setup continuation preserves the recorded language choice
   :id: SYSP_VC_SETUP_CONTINUATION_11
   :status: approved
   :verifies: SYSP_REQ_SETUP_CONTINUATION_LANGUAGE

   Text uses the User's language (or English if ambiguous); paths and tool/file
   names remain unchanged.

.. req:: Setup Continuation Failure Recovery
   :id: SYSP_REQ_SETUP_CONTINUATION_FAILURE
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: profiles/bootstrap.md

   Bootstrap shall tell the User how to continue in Admin's chat. If Admin
   creation fails, report the blocker and the next step for establishing
   Admin, with the manual continuation prompt once a transfer is committed.

.. vc:: Continuation failure leaves an actionable manual recovery
   :id: SYSP_VC_SETUP_CONTINUATION_13
   :status: approved
   :verifies: SYSP_REQ_SETUP_CONTINUATION_FAILURE

   The User can distinguish between a created Admin ready to open, manual
   continuation for an existing Admin, and an unresolved creation blocker.
