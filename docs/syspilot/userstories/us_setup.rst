Pristine Syspilot Setup
=======================

.. story:: Pristine Syspilot Setup
   :id: SYSP_US_SETUP
   :status: approved
   :priority: mandatory
   :tags: setup, bootstrap, installation
   :tracked_by: ROOT_SYSPILOT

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
   When Bootstrap runs from the initiating Copilot session on an automatically
   created dedicated Setup branch to establish Jarvis and Admin, select a
   Flight Profile, and queue the Admin Setup Contract, and Admin continues from
   the recorded profile source (that same pinned Core revision for shipped
   profiles, or the validated external profile source while keeping Core
   release identity pinned to that revision) to run preflight and ``--dry-run``
   before one consolidated Stage 2 plan confirmation, then verify or provision
   tools, install and verify the project, root Actors, default ``Crew1``
   worktree crew and Resource Mutex declarations,
   Then the installed project records and verifies the supplied release and
   commit, preserves existing project work and documentation infrastructure,
   and completes the pre-approved commit and merge into the confirmed
   ``{integration branch}`` before the Project Manager receives the successful
   handoff; or the active Contract remains blocked with actionable evidence and
   does not claim installation success.

.. ac:: Bootstrap queues Admin continuation without waiting
   :id: SYSP_AC_SETUP_2
   :status: approved
   :validates: SYSP_US_SETUP

   Given an initiating Copilot session starting Pristine Setup,
   When Bootstrap completes,
   Then it has established Jarvis Core (and optional Jarvis Flow with User
   consent, defaulting to ``install`` when absent) and Admin, created a newly
   created Admin directly via ``jarvis_createActor`` (Chat tool-picker
   ``#jarvis_core_createActor``) with a recommended Terra or Sonnet model
   selected from ``jarvis_listModels`` (Chat tool-picker
   ``#jarvis_core_listModels``; blocking if no suitable model is available
   instead of starting on the host default, while keeping an existing Admin's
   model unchanged) and verified registration (via ``{ created: true, path }``
   plus disk readback of ``<jarvis-actors-folder>/Admin/{actor.yaml,context.md}``
   and ``.github/agents/Admin.agent.md`` in ordinary Bootstrap chats where
   ``jarvis_listActors`` is not offered, or up to 3 ``jarvis_listActors``
   checks after a short wait with a User window-reload recovery loop when
   ``jarvis_listActors`` is offered), recorded the target, pinned Core source
   revision, selected Flight Profile, recorded profile source, and concrete
   next Contract, and queued Admin's continuation request without provisioning
   the project or remaining crew and without waiting for Admin's reply (or
   recorded a queueing blocker with a manual prompt in the User's language
   without claiming delivery); and when the User switches to Admin and enables
   the required tools, Admin continues from the queued request without
   recreating the prompt, surfaces any missing tool as a concrete blocker, and
   records actual continuation separately from the queued request.

.. ac:: Setup creates usable Actors and a building documentation
   :id: SYSP_AC_SETUP_3
   :status: approved
   :validates: SYSP_US_SETUP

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

.. ac:: Setup claims only what its gates show
   :id: SYSP_AC_SETUP_4
   :status: approved
   :validates: SYSP_US_SETUP

   Given a Setup run in which Actor discovery is still pending or the
   documentation build reports a warning,
   When Setup evaluates its mandatory gates,
   Then the baseline is not verified, the Contract stays blocked with the gate
   named, and no successful handoff to the Project Manager is made.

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