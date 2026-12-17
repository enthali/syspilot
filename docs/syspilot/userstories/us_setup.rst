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
   When the initiating session establishes Jarvis, the User selects a Flight
   Profile, Bootstrap commits its Admin Setup Contract on the Setup branch,
   and Admin verifies the handoff and runs the committed Contract, including
   preflight and ``--dry-run``
   before one consolidated Stage 2 plan confirmation, then verify or provision
   tools, install and verify the project, root Actors, default ``Crew1``
   worktree crew and Resource Mutex declarations,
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

.. ac:: Setup claims only what its Goal evidence shows
   :id: SYSP_AC_SETUP_4
   :status: approved
   :validates: SYSP_US_SETUP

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