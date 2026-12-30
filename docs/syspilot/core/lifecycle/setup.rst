Setup (Stage 1: Bootstrap)
===========================

User Story
----------

.. story:: Pristine Syspilot Setup
   :id: US_SETUP
   :status: approved
   :priority: mandatory
   :tags: setup, bootstrap, installation
   :tracked_by: AREA_CORE

   As a project lead adopting Syspilot, I want a minimal bootstrap prompt to
   run the Setup Contract of a selected release, so that the project receives a
   reproducible, verified, and pinned baseline without installing a persistent
   Setup actor.

.. ac:: A pristine project receives a verified pinned baseline
   :id: AC_SETUP_1
   :status: approved
   :validates: US_SETUP

   Given a supported project without a confirmed Syspilot installation, when
   Bootstrap establishes Jarvis, the User selects a Flight Profile, and Admin
   executes the committed Stage 2 Contract with confirmed plan, then Setup
   verifies the pinned release, preserves existing work, integrates into
   ``{integration branch}``, and hands off to ``Project Manager`` (or blocks
   with actionable evidence without claiming success).

.. ac:: Bootstrap commits the Setup records and supplies Admin continuation
   :id: AC_SETUP_2
   :status: approved
   :validates: US_SETUP

   Given an initiating Copilot session running Pristine Setup, when Bootstrap
   completes, then Jarvis Core and Flow are ready in the hosting profile,
   Setup records are committed on the Setup branch, and continuation is
   delivered to a newly created root Admin (Terra or Sonnet model requested)
   or provided to the User for an approved existing Admin.

.. ac:: Setup creates usable Actors and a building documentation
   :id: AC_SETUP_3
   :status: approved
   :validates: US_TD_PROFILE_TOOL_DEV

   Given a pristine project (possibly with pre-existing Actors), when Setup
   completes, then root Actors (``Project Manager``, ``Research@Lab``,
   ``Admin``) and ``Crew1`` (six ``Role@Crew1`` Actors) are created via Jarvis
   with Resource Mutex declarations, pre-existing Actors stay unchanged, Actor
   directories have worktree-aware ignore handling, starter ``context.md``
   links resolve, and docs build with zero warnings and zero source-project
   assets.

.. ac:: Setup claims only what its Goal evidence shows
   :id: AC_SETUP_4
   :status: approved
   :validates: US_TD_PROFILE_TOOL_DEV

   Given incomplete Actor discovery or a warning in the Tool Development docs
   build, when Admin checks baseline readiness, then the baseline remains
   unverified, the Contract blocks with a named blocker, and no handoff to
   ``Project Manager`` occurs.

.. ac:: Setup finds Jarvis Core where the session runs
   :id: AC_SETUP_5
   :status: approved
   :validates: US_SETUP

   Given a VS Code instance and profile lacking Jarvis Core (even when another
   installation has it), when Setup checks prerequisites, then it detects the
   missing extension in the host, installs only with User consent, verifies
   callable tools (requesting reload only if absent), and blocks with a manual
   path on refusal or failure.

.. ac:: Installed folders carry the project's name
   :id: AC_SETUP_6
   :status: approved
   :validates: US_SETUP

   Given a project whose name differs from Syspilot, when Setup installs role
   cards and Contract processes, then both folders carry the User-confirmed
   project name, all references resolve, copies stay unchanged, and no folder
   carries Syspilot's name.

Requirements
------------

.. req:: Two-Stage Pristine Setup Split
   :id: REQ_SETUP
   :status: approved
   :implements: US_SETUP
   :specializes: REQ_CONTRACT_DOCUMENTS
   :realized_by: profiles/bootstrap.md

   Pristine Setup shall split into Core Bootstrap (``.syspilot/bootstrap.md``
   from the pinned Core commit) and Stage 2 Admin Setup
   (``.syspilot/setup-admin-contract.md`` from the validated recorded Flight
   Profile source), with one executor acting on its Contract at a time.

   ``profiles/bootstrap.md`` and each profile's ``setup-admin.md`` own the
   exact Goal tables and sections (see
   :doc:`Tool Development Setup <../../tool-dev/setup>` and
   :doc:`Generic Flight Profile <../../generic/profile>`).

.. req:: External Profile Setup Keeps Core Pin
   :id: REQ_SETUP_CORE_PIN
   :status: approved
   :implements: US_SETUP
   :realized_by: profiles/bootstrap.md

   While using an external Flight Profile source, Stage 2 shall keep Core
   release identity, ``.syspilot/LICENSE``, and ``.syspilot/NOTICE`` pinned to
   the Core commit.

.. req:: Stage 2 Admin Setup Contract Shape
   :id: REQ_SETUP_STAGE2_CONTRACT
   :status: approved
   :implements: US_SETUP
   :realized_by: profiles/bootstrap.md

   Stage 2 Admin Setup shall run as a single-part standard Contract owned by
   root ``Admin`` (with ``Setup Plan`` checked by ``User`` and
   ``Handoff Readiness`` checked by ``Project Manager``), recording the
   selected profile and verified baseline in ``.syspilot/project.toml``.

.. vc:: Setup has one authoritative record and executor
   :id: VC_SETUP_1
   :status: approved
   :verifies: REQ_SETUP

   Bootstrap uses Oracles as the only Goal criteria with Flight Profile
   selection as its sole planned User choice, and hands off to one Stage 2
   executor via ``.syspilot/setup-admin-contract.md``.

.. vc:: External profile Setup preserves Core release identity and notices
   :id: VC_SETUP_CORE_PIN_1
   :status: approved
   :verifies: REQ_SETUP_CORE_PIN

   Walkthrough with an external Flight Profile confirms ``.syspilot/LICENSE``,
   ``.syspilot/NOTICE``, and Core release identity remain pinned to the Core
   commit.

.. vc:: Stage 2 Admin Setup uses single-part Contract and records baseline
   :id: VC_SETUP_STAGE2_CONTRACT_1
   :status: approved
   :verifies: REQ_SETUP_STAGE2_CONTRACT

   Inspecting Stage 2 confirms single-part Contract structure, root ``Admin``
   ownership, ``User`` check on ``Setup Plan``, ``Project Manager`` check on
   ``Handoff Readiness``, and profile/baseline persisted in
   ``.syspilot/project.toml``.

.. req:: Setup Workspace Initialization Confirmation
   :id: REQ_SETUP_SOURCE
   :status: approved
   :implements: US_SETUP
   :specializes: REQ_SETUP
   :realized_by: profiles/bootstrap.md

   Before committing Setup records, Bootstrap shall ensure the workspace is a
   Git repository (new repos start on ``main``; initializing non-empty
   workspaces or proceeding with an existing ``.syspilot/project.toml`` requires
   User confirmation while preserving Stage 2 collision and preservation
   checks).

.. req:: Clean Pre-Setup Commit
   :id: REQ_SETUP_SOURCE_PRE_COMMIT
   :status: approved
   :implements: US_SETUP
   :realized_by: profiles/bootstrap.md

   Before committing Setup records, Bootstrap shall commit pending project
   changes (respecting ``.gitignore``) in a separate pre-Setup commit so Stage
   2 starts on a clean tree.

.. vc:: Setup establishes a clean pre-Setup workspace
   :id: VC_SETUP_SOURCE_2
   :status: approved
   :verifies: REQ_SETUP_SOURCE_PRE_COMMIT

   Any uncommitted project changes (respecting ``.gitignore``) land in a
   separate pre-Setup commit so Setup commits hold only Setup records and
   Stage 2 begins on a clean tree.

.. vc:: Setup distinguishes baselines from possible artifacts
   :id: VC_SETUP_SOURCE_4
   :status: approved
   :verifies: REQ_SETUP_SOURCE

   A new repository starts on ``main``; with an existing
   ``.syspilot/project.toml``, User refusal halts before any commit and
   approval keeps Stage 2 preservation and collision checks enforced.

.. req:: Setup Pinned Release Identity
   :id: REQ_SETUP_SOURCE_IDENTITY
   :status: approved
   :implements: US_SETUP
   :realized_by: profiles/bootstrap.md

   Bootstrap shall verify that the supplied SemVer tag (or latest published
   SemVer tag per ``REQ_SETUP_BOOTSTRAP``) in the source repository resolves to
   one full Core commit tree and record source repo, Core tag, full SHA, and
   validated profile source in ``.syspilot/bootstrap.md`` for reuse without
   re-resolution by Admin Setup.

.. vc:: Setup uses the supplied release identity
   :id: VC_SETUP_SOURCE_1
   :status: approved
   :verifies: REQ_SETUP_SOURCE_IDENTITY

   Bootstrap records source repo, exact Core SemVer tag, full Core commit SHA,
   and recorded profile source; Stage 2 reuses those exact values with no
   independent version or source resolution.

.. req:: Setup Branch Selection
   :id: REQ_SETUP_SOURCE_BRANCH
   :status: approved
   :implements: US_SETUP
   :realized_by: profiles/bootstrap.md

   Before committing Setup records, Bootstrap shall place the workspace on
   branch ``setup/syspilot-<tag>``, blocking if that branch cannot be selected.

.. vc:: Setup selects the required branch before Setup commits
   :id: VC_SETUP_SOURCE_3
   :status: approved
   :verifies: REQ_SETUP_SOURCE_BRANCH

   The current branch is ``setup/syspilot-<tag>`` before the first Setup
   commit; inability to select it blocks Setup with no Setup commits created.

.. req:: Setup Mandatory Prerequisite Blocking
   :id: REQ_SETUP_SOURCE_PREREQS
   :status: approved
   :implements: US_SETUP
   :realized_by: profiles/bootstrap.md

   If mandatory prerequisites (VS Code with GitHub Copilot and Git in
   Bootstrap; target tools in Admin Setup under ``REQ_TD_SETUP_TOOLS``) are
   unavailable, then Setup shall record an explicit blocker rather than
   reporting success.

.. vc:: Missing mandatory prerequisites block Setup explicitly
   :id: VC_SETUP_SOURCE_PREREQS_1
   :status: approved
   :verifies: REQ_SETUP_SOURCE_PREREQS

   Simulating a missing mandatory prerequisite in Bootstrap or Stage 2 leaves
   an explicit blocker recorded and prevents claiming Setup completion.

.. req:: Setup Bootstrap Version Selection
   :id: REQ_SETUP_BOOTSTRAP
   :status: approved
   :implements: US_SETUP
   :specializes: REQ_SETUP_SOURCE
   :realized_by: README.md

   When the User supplies no SemVer tag, the identical README and Getting
   Started Setup prompts shall instruct the session to query published SemVer
   tags (without requiring a Release page), select the latest tag automatically
   (blocking if tags cannot be queried), and fetch ``profiles/bootstrap.md``
   from that exact tag (or the User-supplied tag when given).

.. vc:: Setup bootstrap looks up and selects the latest version tag automatically
   :id: VC_SETUP_BOOTSTRAP_1
   :status: approved
   :verifies: REQ_SETUP_BOOTSTRAP

   Each prompt directs the session to look up published SemVer tags without
   requiring a Release page, pick the latest automatically, and block only if
   tags cannot be queried.

.. vc:: Setup bootstrap prompts use the same resolved tag
   :id: VC_SETUP_BOOTSTRAP_2
   :status: approved
   :verifies: REQ_SETUP_BOOTSTRAP

   Comparing README and Getting Started confirms byte-identical Setup prompts
   fetching ``profiles/bootstrap.md`` from the resolved exact SemVer tag.

.. req:: Setup Establishes Jarvis Core In Host
   :id: REQ_SETUP_JARVIS
   :status: approved
   :implements: US_SETUP
   :specializes: REQ_SETUP
   :realized_by: profiles/bootstrap.md

   Bootstrap shall ensure ``enthali.jarvis-core`` ``>= 0.42.0`` is installed
   in the hosting VS Code instance and profile with Actor creation and model
   listing tools callable in the initiating session, reporting an actionable
   blocker if the host cannot be identified or Core is not ready.

.. req:: Setup Ensures Jarvis Flow In Host
   :id: REQ_SETUP_JARVIS_FLOW
   :status: approved
   :implements: US_SETUP
   :realized_by: profiles/bootstrap.md

   Bootstrap shall ensure ``enthali.jarvis-flow`` is available in the same
   hosting VS Code profile as Jarvis Core.

.. vc:: Jarvis detection addresses the actual host
   :id: VC_SETUP_JARVIS_1
   :status: approved
   :verifies: REQ_SETUP_JARVIS

   With two VS Code installations or profiles, only readiness in the actual
   hosting profile satisfies Bootstrap.

.. vc:: Jarvis installation targets the hosting instance and profile
   :id: VC_SETUP_JARVIS_2
   :status: approved
   :verifies: REQ_SETUP_JARVIS

   Missing or older ``enthali.jarvis-core`` is upgraded to ``>= 0.42.0`` in
   the hosting profile (never only in another installation).

.. vc:: Jarvis readiness is established in the initiating session
   :id: VC_SETUP_JARVIS_3
   :status: approved
   :verifies: REQ_SETUP_JARVIS

   Extension presence alone fails; the initiating session must be able to call
   the Actor creation and model listing tools.

.. vc:: Jarvis installation failure remains explicit
   :id: VC_SETUP_JARVIS_5
   :status: approved
   :verifies: REQ_SETUP_JARVIS

   An unidentified host or unavailable Core readiness records an actionable
   blocker and leaves the Jarvis Goal incomplete.

.. vc:: Jarvis Flow is available in the hosting profile
   :id: VC_SETUP_JARVIS_6
   :status: approved
   :verifies: REQ_SETUP_JARVIS_FLOW

   The Jarvis Goal passes only when ``enthali.jarvis-flow`` is also confirmed
   available in the same hosting profile alongside ready Core.

.. req:: Setup Continuation By The Admin
   :id: REQ_SETUP_CONTINUATION
   :status: approved
   :implements: US_SETUP
   :specializes: REQ_SETUP
   :realized_by: profiles/bootstrap.md

   Bootstrap shall commit the selected Flight Profile's entry
   (``profile.toml`` ``entry``) as ``.syspilot/setup-admin-contract.md`` on the
   Setup branch before offering continuation to ``Admin``, and end at that
   handoff so ``Admin`` executes Stage 2 after verifying the committed record.

.. vc:: Setup routes by actually offered tools
   :id: VC_SETUP_CONTINUATION_1
   :status: approved
   :verifies: REQ_SETUP_CONTINUATION

   The selected profile entry is committed on ``setup/syspilot-<tag>`` before
   continuation is offered, letting Admin resume without rematerializing it.

.. req:: Setup Admin Transfer Commit
   :id: REQ_SETUP_ADMIN_TRANSFER
   :status: approved
   :implements: US_SETUP
   :specializes: REQ_SETUP_CONTINUATION
   :realized_by: profiles/bootstrap.md

   Before creating ``Admin`` or publishing a continuation request, Bootstrap
   shall commit ``.syspilot/bootstrap.md`` on ``setup/syspilot-<tag>`` with
   source repo, Core tag and full SHA, Setup branch, ``flight_profile``,
   profile source, next Contract, pre-existing actors, and the single
   ``Initiator -> Admin`` ``Handover log`` entry (containing no self-SHA or
   post-transfer creation output).

.. req:: Setup Existing Admin Preservation
   :id: REQ_SETUP_ADMIN_TRANSFER_EXISTING
   :status: approved
   :implements: US_SETUP
   :realized_by: profiles/bootstrap.md

   When an ``Admin`` Actor already exists, Bootstrap shall leave its files
   unchanged and request User confirmation before reuse, stopping without
   transfer on refusal.

.. req:: Setup Admin Single Stage 2 Executor
   :id: REQ_SETUP_ADMIN_TRANSFER_EXECUTOR
   :status: approved
   :implements: US_SETUP
   :realized_by: profiles/bootstrap.md

   After verifying the committed transfer and Setup Decision Records against
   the selected profile, pinned source, and committed Admin Setup record,
   root ``Admin`` alone shall execute Stage 2 installation, verification,
   baseline sealing, and the logged ``Project Manager`` handoff.

.. vc:: Setup commits Admin authority before requesting continuation
   :id: VC_SETUP_CONTINUATION_2
   :status: approved
   :verifies: REQ_SETUP_ADMIN_TRANSFER

   Git history confirms the ``.syspilot/bootstrap.md`` transfer commit (with
   required fields, ``Initiator -> Admin`` log line, and no self-SHA or
   creation placeholders) precedes Admin creation or continuation delivery.

.. vc:: Setup respects the existing Admin disposition
   :id: VC_SETUP_CONTINUATION_6
   :status: approved
   :verifies: REQ_SETUP_ADMIN_TRANSFER_EXISTING

   Existing ``Admin`` files stay byte-unchanged; User refusal stops Bootstrap
   with no handover committed.

.. vc:: Transferred Setup work has one executor
   :id: VC_SETUP_CONTINUATION_7
   :status: approved
   :verifies: REQ_SETUP_ADMIN_TRANSFER_EXECUTOR

   Records show root ``Admin`` alone verifies the transfer and owns Stage 2
   installation, tool checks, verification, discovery, and the logged
   ``Project Manager`` handoff.

.. req:: Setup Admin Delivery Route
   :id: REQ_SETUP_ADMIN_DELIVERY
   :status: approved
   :implements: US_SETUP
   :specializes: REQ_SETUP_CONTINUATION
   :realized_by: profiles/bootstrap.md

   After the transfer commit, Bootstrap shall create a new root ``Admin`` via
   Jarvis with a listed Terra or Sonnet model requested and the continuation
   as its initial message (blocking if no suitable model is listed), or give
   the User a manual continuation prompt for an approved reused ``Admin``.

   The initiating session reports observed Admin path and requested model
   separately from the transfer commit.

.. vc:: New Admin delivery uses only Jarvis creation
   :id: VC_SETUP_CONTINUATION_8
   :status: approved
   :verifies: REQ_SETUP_ADMIN_DELIVERY

   Jarvis reports successful new Admin creation with the continuation as the
   initial message; Bootstrap does not inspect Admin's chat or await receipt.

.. vc:: Existing Admin receives a manual continuation prompt
   :id: VC_SETUP_CONTINUATION_9
   :status: approved
   :verifies: REQ_SETUP_ADMIN_DELIVERY

   When reuse is approved, Bootstrap outputs the manual prompt to the User and
   reports manual continuation pending.

.. vc:: New Admin creation requests a listed Terra or Sonnet model
   :id: VC_SETUP_CONTINUATION_14
   :status: approved
   :verifies: REQ_SETUP_ADMIN_DELIVERY

   The initiating session reports observed Admin path and requested Terra or
   Sonnet model, or blocks when none is listed; reused Admins keep their model
   and files.

.. req:: Setup Continuation Request Content
   :id: REQ_SETUP_CONTINUATION_REQUEST
   :status: approved
   :implements: US_SETUP
   :specializes: REQ_SETUP_CONTINUATION
   :realized_by: profiles/bootstrap.md

   The continuation initial message or manual prompt shall identify the target
   project root, ``.syspilot/bootstrap.md``, and handover commit, and direct
   ``Admin`` to verify that handover and execute the committed
   ``.syspilot/setup-admin-contract.md``.

   Setup Decision Records supply source, version, and selected entry identity.

.. vc:: Setup continuation identifies where Admin resumes
   :id: VC_SETUP_CONTINUATION_4
   :status: approved
   :verifies: REQ_SETUP_CONTINUATION_REQUEST

   From the continuation text alone, Admin can locate the target root,
   committed handover, and committed Admin Setup record and verify their
   identity against Setup Decision Records.

.. req:: Setup Continuation Language
   :id: REQ_SETUP_CONTINUATION_LANGUAGE
   :status: approved
   :implements: US_SETUP
   :specializes: REQ_SETUP_CONTINUATION
   :realized_by: profiles/bootstrap.md

   Bootstrap shall write continuation and manual recovery text in the User's
   language (or English when ambiguous) while preserving paths, tool names, and
   file names verbatim.

.. vc:: Setup continuation preserves the recorded language choice
   :id: VC_SETUP_CONTINUATION_11
   :status: approved
   :verifies: REQ_SETUP_CONTINUATION_LANGUAGE

   Inspecting continuation text confirms User language (English if ambiguous)
   with all paths, tool names, and file names unchanged.

.. req:: Setup Continuation Failure Recovery
   :id: REQ_SETUP_CONTINUATION_FAILURE
   :status: approved
   :implements: US_SETUP
   :specializes: REQ_SETUP_CONTINUATION
   :realized_by: profiles/bootstrap.md

   If Admin creation fails or manual continuation is needed, then Bootstrap
   shall tell the User how to proceed in Admin's chat, reporting the blocker,
   next step, and manual continuation prompt once a transfer is committed.

.. vc:: Continuation failure leaves an actionable manual recovery
   :id: VC_SETUP_CONTINUATION_13
   :status: approved
   :verifies: REQ_SETUP_CONTINUATION_FAILURE

   Output distinguishes a created Admin ready to open, a manual continuation
   prompt for a reused Admin, and an unresolved creation blocker with recovery
   steps.
