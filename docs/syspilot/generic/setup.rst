Setup (Stage 2: Generic)
========================

These requirements specify Stage 2 of the Generic Flight Profile. Core
Bootstrap selects and transfers the profile without performing these
installation steps.

.. req:: Generic Profile Lean Stage 2 Admin Setup
   :id: SYSP_REQ_GEN_PROFILE_GENERIC_SETUP
   :status: approved
   :implements: SYSP_US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/setup-admin.md

   ``profiles/generic/setup-admin.md`` shall continue from the Bootstrap
   record ``.syspilot/bootstrap.md`` as a single-part standard Contract
   (standard Contract header with ``**Status:** active | blocked | closed``,
   inline ``## Definitions``, ``## Handover log``, ``## Intent``, ``## Goals``,
   and ``## Records``, reading the pinned commit and
   ``flight_profile = "generic"``, and allowing Bootstrap's Jarvis Core side
   effects — ``# BEGIN JARVIS MANAGED`` in ``.gitignore``,
   ``.github/agents/*.agent.md``, and untracked
   ``<jarvis-actors-folder>/Admin/`` — in its clean-tree check) and execute a
   lean, ontology-free Stage 2 Setup:

   - it shall require no Python, ``uv``, Sphinx-Needs, ``.venv``,
     ``docs/conf.py``, or ontology check, installation, or documentation build
     gate;
   - it shall run preflight (including pre-write ``git check-ignore`` on
     ``.github/instructions/`` and ``.syspilot/LICENSE`` / conditional
     ``.syspilot/NOTICE``) and ``--dry-run`` before presenting **one
     consolidated Stage 2 plan confirmation** that requires User confirmation
     of the target project name (with the same validation rules as Core Setup,
     asked once) and presents opinionated, overridable defaults for branch
     topology (existing trunk as ``{release branch}`` + ``development`` as
     ``{integration branch}`` + ``Crew1``; on a freshly initialized Git
     repository with no remote or existing trunk, renaming ``master`` to
     ``main`` when present and creating ``main`` and ``development``),
     coding-guidelines source (preserve existing ``docs/coding-guidelines.md``
     or install ``scaffold/coding-guidelines.md``), Contracts (defaulting to
     all manifest-listed profile Contracts — ``contract-documents.md`` + ``change.md``
     mandatory; ``release.md``, ``process-change.md``, ``migration.md``, and
     ``model-considerations.md`` and ``update.md`` included by default and deselectable in the
     plan, substituting ``{integration branch}`` in ``change.md``,
     ``release.md``, and ``migration.md``, and ``{release branch}`` in
     ``release.md``), any ``--dry-run`` additive integration or collision
     dispositions, and up-front authorization for commit, merge into
     ``{integration branch}``, ``Crew1`` sync, and ``Project Manager`` handoff
     (with ``model-considerations.md`` offered in that Contract list rather
     than through a separate prompt, standalone scaffold copy, or actor
     ``model:`` writes during Setup);
   - it shall install ``docs/<Project name> Actors/``, ``docs/<Project name>
     Contracts/``, ``.github/instructions/syspilot.contract-handling.instructions.md``,
     ``.syspilot/LICENSE`` (plus ``.syspilot/NOTICE`` if present),
     ``.syspilot/stats/`` (ignored in ``.gitignore``), additively ignore
     ``.github/agents/`` in ``.gitignore`` unless already tracked by the
     target repository, install all profile skills from ``skills/`` under
     ``<jarvis-actors-folder>/skills/`` (zero profile skills in
     ``.github/skills/``), and write ``.syspilot/project.toml`` recording
     ``flight_profile = "generic"``, ``release_branch``,
     ``integration_branch``, ``project_name``, ``source_repo``,
     ``source_tag``, ``source_commit``, and ``installed_contracts``;
   - it shall create or reuse the 2 root Actors (``Project Manager``,
     root ``Admin``), ``Research@Lab`` in its own isolated Git worktree at
     ``<repo>.worktrees/Lab`` (without a ``Lab`` Resource Mutex lock), the 6
     worktree crew Actors (``Role@Crew1`` via ``jarvis_core_createActor`` —
     legacy alias ``jarvis_createActor`` — checking deferred tools before
     blocking; missing ``jarvis_core_createActor`` offers manual ACTORS ``+``
     only for root Actors and stops with a concrete blocker for worktree
     Actors ``Research@Lab`` and ``Crew1`` instructing the User to enable
     ``#jarvis_core_createActor`` with the workspace window open), and the
     Jarvis Resource Mutex resources (``Crew1``, ``{integration branch}``,
     ``{release branch}``, ``release-slot``, with the ``Crew1`` resource
     description naming its worktree path and stating that Project Manager
     holds the lock for the full Contract and that ``Crew1`` members never
     acquire ``Crew1``; reusing an existing ``Crew1`` resource only when its
     description states all three elements, and otherwise stopping with a
     concrete blocker naming the missing element(s) without editing or
     recreating a held resource), writing each created Actor's
     rendered single-line seed per ``SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE`` into
     its ``context.md`` while preserving pre-existing Actors' memory (replacing
     a Bootstrap-created ``Admin``'s temporary Bootstrap context with the
     rendered ``generic`` ``Admin`` seed once
     ``docs/<Project name> Actors/Admin.md`` is installed, applying the
     deferred role-card self-check for a pre-existing ``Admin``, and requesting
     ``exception-only`` User consent before sending onboarding messages via
     ``jarvis_sendMessage`` to pre-existing target Actors missing expected
     starter references);
   - it shall use ``## Goals`` as its sole ownership and verification table
     (``Continuation``, ``Setup Plan`` checked by User,
     ``Project Installation``, ``Actors, Crew & Resources``,
     ``Verification & Baseline`` without a Sphinx-Needs Documentation Oracle,
     ``Integration & Crew1 Sync``, and ``Handoff Readiness`` checked by
     Project Manager), persist ``baseline_status = "verified"`` in
     ``.syspilot/project.toml`` and verify agreement with this Contract before
     integration and handoff, integrate into ``{integration branch}`` (leaving
     ``{release branch}`` untouched when distinct) without a second integration
     prompt, verify committed persistence of ``.syspilot/LICENSE`` (and
     ``.syspilot/NOTICE`` when present) in the integrated commit tree, sync
     ``Crew1``, and hand off to ``Project Manager`` with
     ``Installation complete, welcome to this project``, naming the profile
     (``generic``), branches, and installed Contracts, with no ontology-fit
     prompt. When ``model-considerations.md`` is installed, it includes one
     optional sentence noting that Project Manager can offer it after Setup
     (best run after the first Change with own statistics, or when model drift
     or offering changes occur).

.. vc:: Generic Setup omits Python, uv, Sphinx-Needs, and ontology steps
   :id: SYSP_VC_GEN_PROFILE_GENERIC_SETUP_1
   :status: approved
   :verifies: SYSP_REQ_GEN_PROFILE_GENERIC_SETUP

   ``profiles/generic/setup-admin.md`` uses the single-part standard Contract
   format (header, inline ``## Definitions``, ``## Handover log``,
   ``## Intent``, ``## Goals``, ``## Records``), contains no Python, ``uv``,
   ``sphinx-build``, ``docs-build.py``, ``.venv``, ``docs/conf.py``, or
   ontology check/installation step, and its ``## Goals`` table omits any
   Sphinx-Needs Documentation build Oracle.

.. vc:: Generic Setup persists profile metadata and Actor-scoped skills
   :id: SYSP_VC_GEN_PROFILE_GENERIC_SETUP_2
   :status: approved
   :verifies: SYSP_REQ_GEN_PROFILE_GENERIC_SETUP

   ``profiles/generic/setup-admin.md`` records ``flight_profile = "generic"``
   in ``.syspilot/project.toml``, runs preflight (including ``git check-ignore``
   on ``.github/instructions/`` and ``.syspilot/LICENSE`` / conditional
   ``NOTICE``) and ``--dry-run`` before one consolidated Stage 2 plan
   confirmation defaulting to all 6 profile Contracts (with
   ``{integration branch}`` / ``{release branch}`` substitution and no separate
   Model Considerations prompt or standalone scaffold copy), installs all
   ``generic`` profile skills under ``<jarvis-actors-folder>/skills/`` (leaving
   ``.github/skills/`` free of profile skills), installs ``.syspilot/LICENSE``
   (plus conditional ``NOTICE``) and verifies committed-tree persistence after
   integration,    additively ignores ``.github/agents/`` unless pre-tracked, declares the
   Resource Mutex resources (with the ``Crew1`` description naming its
   worktree path, the Project Manager's full-Contract hold, and that ``Crew1``
   members never acquire ``Crew1``; reusing an existing ``Crew1`` resource only
   when all three elements are present and otherwise blocking with the missing
   element(s) without editing or recreating a held resource), and creates the
   2 root Actors, ``Research@Lab`` in ``<repo>.worktrees/Lab``
   (without a ``Lab`` Resource Mutex lock), and 6 ``Role@Crew1`` Actors via
   ``jarvis_core_createActor`` (legacy alias ``jarvis_createActor``; checking
   deferred tools before blocking, with root-only manual fallback and
   ``exception-only`` onboarding consent for pre-existing Actors) with
   rendered seeds matching ``SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE``.

.. vc:: Generic Setup handoff matches ontology-free completion
   :id: SYSP_VC_GEN_PROFILE_GENERIC_SETUP_3
   :status: approved
   :verifies: SYSP_REQ_GEN_PROFILE_GENERIC_SETUP

   ``profiles/generic/setup-admin.md`` integrates into ``{integration branch}``
   before sending ``Installation complete, welcome to this project`` to
   ``Project Manager`` with ``flight_profile = "generic"``, confirmed
   branches, and installed Contracts, without an ontology-fit prompt, and
   (when installed) with the optional one-sentence ``model-considerations``
   note.
