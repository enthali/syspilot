Generic Profile (``generic``)
=============================

User Story
----------

.. story:: Generic Ontology-Free Flight Profile
   :id: SYSP_US_PROFILE_GENERIC
   :status: approved
   :tracked_by: AREA_GENERIC

   As a project adopter running Contract-Driven Development without
   Sphinx-Needs (for example audits, reports, migrations, or general
   repositories), I want a ``generic`` Flight Profile that installs
   ontology-free Role Cards, Contracts (including an optional Migration
   Contract), starter memory seeds, and Actor-scoped helper skills without
   requiring a Python, ``uv``, Sphinx-Needs, or ontology Setup gate.

.. ac:: Generic profile supplies a complete ontology-free CDD package
   :id: SYSP_AC_PROFILE_GENERIC_1
   :status: approved
   :validates: SYSP_US_PROFILE_GENERIC

   Given ``profiles/generic/``, when inspected or installed by Setup, then it
   supplies the complete ontology-free package defined by
   ``SYSP_REQ_PROFILE_GENERIC_PACKAGE`` — including the optional Migration
   Contract (``SYSP_REQ_PROFILE_GENERIC_MIGRATION``) and Actor-scoped
   ``syspilot.contract-statistics``, ``syspilot.migration-map``
   (``SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP``), and ``syspilot.retro``
   (``SYSP_REQ_PROFILE_GENERIC_RETRO``) skills — with no ``ontology/``, no
   Sphinx-Needs build files, and no Sphinx-Needs skills.

.. ac:: Generic Setup completes without Python, uv, Sphinx-Needs, or ontology gates
   :id: SYSP_AC_PROFILE_GENERIC_2
   :status: approved
   :validates: SYSP_US_PROFILE_GENERIC

   Given a target repository selecting ``generic`` during Bootstrap, when
   ``Admin`` runs ``profiles/generic/setup-admin.md``, then Setup requires no
   Python, ``uv``, ``.venv``, ``docs/conf.py``, or ontology check/installation,
   writes ``flight_profile = "generic"`` in ``.syspilot/project.toml``, and
   hands off to ``Project Manager`` without an ontology-fit prompt.

.. ac:: Generic Role Cards and Contracts contain no Sphinx-Needs obligations
   :id: SYSP_AC_PROFILE_GENERIC_3
   :status: approved
   :validates: SYSP_US_PROFILE_GENERIC

   Given installed ``generic`` Role Cards and Contracts, when reviewed, then
   they require Contract-Driven Development (explicit scope, affected
   artifacts, verification, quality review, and handover commits) without
   referencing Sphinx-Needs, ``doc`` Needs, ``ontology.toml``, or
   ``impact-python`` / ``mece`` / ``trace`` skills.

.. ac:: Generic Migration Contract and migration-map skill guide behavioral-oracle ports
   :id: SYSP_AC_PROFILE_GENERIC_4
   :status: approved
   :validates: SYSP_US_PROFILE_GENERIC

   Given a repository adopting ``generic`` with ``migration.md`` installed,
   when a crew executes ``docs/changes/migration-<name>.md``, then ``Architect``
   assesses feasibility (consulting ``Research`` read-only when needed),
   ``Tester`` establishes and later runs a mechanical
   behavioral oracle against the original system, ``Architect`` and
   ``Developer`` plan and port units in dependency-wave order via
   ``syspilot.migration-map``, ``Quality`` reviews parity and evidence, and
   ``User`` checks ``Intent & Release`` and ``User Validation`` and controls
   scope/divergence decisions.

Requirements
------------

.. req:: Generic Flight Profile Package
   :id: SYSP_REQ_PROFILE_GENERIC_PACKAGE
   :status: approved
   :implements: SYSP_US_PROFILE_GENERIC
   :realized_by: profiles/generic/profile.toml

   ``profiles/generic/`` shall be a self-contained Flight Profile for
   ontology-free Contract-Driven Development. It shall contain:

   - ``profile.toml`` (``id = "generic"``, ``title = "Generic"``,
     ``entry = "setup-admin.md"``, ``card = "profile.md"``, and ``contracts``
     listing its installable Contracts) and ``profile.md``
     (Flight Profile Card stating intended use, prime examples, ontology-free
     CDD method, roles, Contracts including optional ``migration.md`` and
     ``model-considerations.md``,
     Actor-scoped skills ``syspilot.contract-statistics``,
     ``syspilot.migration-map``, and Markdown-only ``syspilot.retro``,
     prerequisites, and boundaries, noting that Setup requires no Python or SDD
     toolchain while Actor-scoped helper scripts use standard-library Python 3
     when invoked);
   - ``setup-admin.md`` realizing the lean Stage 2 Admin Setup
     (``SYSP_REQ_PROFILE_GENERIC_SETUP``);
   - ``actors/`` with ``index.md`` and 8 neutral, ontology-free Role Cards
     (``Project Manager``, ``Architect``, ``Developer``, ``Tester``,
     ``Technical Writer``, ``Quality``, ``Research``, ``Admin``) that omit
     Sphinx-Needs, ``ontology.toml``, ``doc`` Needs, and Needs-graph skills
     while preserving Syspilot's Contract ownership, worktree crew execution,
     and coding-guidelines discipline;
   - ``seeds/`` with one single-line starter memory seed per Role Card plus
     ``index.md``, binding project-root-relative code spans
     ``{role card path}``, ``{contract registry path}`` (``Project Manager``),
     and ``{coding guidelines path}`` (``Developer``, ``Tester``, ``Quality``)
     for repository files, plus ``context.md``-relative Markdown links into
     shared ``<jarvis-actors-folder>/skills/`` via ``{skills relpath}``
     (``../skills`` for root Actors, ``../../skills`` for crew Actors):
     ``[syspilot.contract-statistics]({skills relpath}/syspilot.contract-statistics/SKILL.md)``
     and ``[syspilot.retro]({skills relpath}/syspilot.retro/SKILL.md)`` in
     ``Project Manager``, and
     ``[syspilot.migration-map]({skills relpath}/syspilot.migration-map/SKILL.md)``
     in ``Architect``, ``Developer``, and ``Quality``;
   - ``contracts/`` with ``index.md`` preamble and flat ontology-free
     Contracts (``contract-documents.md``, ``change.md``, ``release.md``,
     ``process-change.md``, ``migration.md`` per
     ``SYSP_REQ_PROFILE_GENERIC_MIGRATION``, ``model-considerations.md``
     per ``SYSP_REQ_MODEL_CONSIDERATIONS``, and ``update.md`` per
     ``SYSP_REQ_PROFILE_GENERIC_UPDATE``), with ``{integration branch}`` in
     ``change.md``, ``release.md``, and ``migration.md``, and
     ``{release branch}`` in ``release.md``;
   - ``instructions/syspilot.contract-handling.instructions.md``;
   - ``scaffold/`` containing ``coding-guidelines.md`` (no ``docs-build.py``,
     ``requirements.txt``, or ``model-considerations.md``);
   - ``skills/`` containing Python-script skills
     ``syspilot.contract-statistics/`` and ``syspilot.migration-map/``
     (``SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP``) with working-directory root
     resolution (``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``), plus Markdown-only
     ``syspilot.retro/`` (``SYSP_REQ_PROFILE_GENERIC_RETRO``), and no
     ``ontology/`` directory.

.. vc:: Generic package layout is self-contained and free of Sphinx-Needs assets
   :id: SYSP_VC_PROFILE_GENERIC_PACKAGE_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_PACKAGE

   ``profiles/generic/`` satisfies the complete file inventory and single-line
   seed placeholder and skill-link bindings defined by
   ``SYSP_REQ_PROFILE_GENERIC_PACKAGE`` (including its listed Contracts + ``index.md``,
   matching ``profile.toml`` ``contracts``, ``scaffold/coding-guidelines.md``,
   and ``skills/{syspilot.contract-statistics,syspilot.migration-map,syspilot.retro}/``),
   and ``ontology/``, ``docs-build.py``, ``requirements.txt``,
   ``scaffold/model-considerations.md``, and Sphinx-Needs skills are absent.

.. req:: Generic Update Contract
   :id: SYSP_REQ_PROFILE_GENERIC_UPDATE
   :status: approved
   :implements: SYSP_US_PROFILE_GENERIC
   :specializes: SYSP_REQ_UPDATE_CONTRACT
   :realized_by: profiles/generic/contracts/update.md

   Generic shall supply its own ontology-free ``contracts/update.md`` with
   the shared Update structure, listed in ``profile.toml`` and the Contract
   registry. Its delta and revalidation use the project's affected artifacts
   and checks without requiring a specification graph or an SDD toolchain.

.. vc:: Generic registers its reviewed Update Contract
   :id: SYSP_VC_PROFILE_GENERIC_UPDATE_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_UPDATE

   The manifest and registry reference the shipped two-part template, a
   project can open an instance from it, and its Goals and Records expose
   the shared method without ontology obligations.

.. vc:: Generic Role Cards, seeds, and Contracts omit Sphinx-Needs obligations
   :id: SYSP_VC_PROFILE_GENERIC_PACKAGE_2
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_PACKAGE

   Automated inspection of ``profiles/generic/actors/``, ``seeds/``, and
   ``contracts/`` confirms zero references to ``sphinx-needs``,
   ``ontology.toml``, ``needs_from_toml``, ``syspilot.impact-python``,
   ``syspilot.ontology``, ``syspilot.mece``, or ``syspilot.trace``, while
   preserving Contract-Driven Development, worktree crew execution, and
   ``{integration branch}`` / ``{release branch}`` placeholders.

.. req:: Generic Profile Lean Stage 2 Admin Setup
   :id: SYSP_REQ_PROFILE_GENERIC_SETUP
   :status: approved
   :implements: SYSP_US_PROFILE_GENERIC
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
     ``{release branch}``, ``release-slot``), writing each created Actor's
     rendered single-line seed per ``SYSP_REQ_PROFILE_GENERIC_PACKAGE`` into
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
   :id: SYSP_VC_PROFILE_GENERIC_SETUP_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_SETUP

   ``profiles/generic/setup-admin.md`` uses the single-part standard Contract
   format (header, inline ``## Definitions``, ``## Handover log``,
   ``## Intent``, ``## Goals``, ``## Records``), contains no Python, ``uv``,
   ``sphinx-build``, ``docs-build.py``, ``.venv``, ``docs/conf.py``, or
   ontology check/installation step, and its ``## Goals`` table omits any
   Sphinx-Needs Documentation build Oracle.

.. vc:: Generic Setup persists profile metadata and Actor-scoped skills
   :id: SYSP_VC_PROFILE_GENERIC_SETUP_2
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_SETUP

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
   integration, additively ignores ``.github/agents/`` unless pre-tracked, and
   creates the 2 root Actors, ``Research@Lab`` in ``<repo>.worktrees/Lab``
   (without a ``Lab`` Resource Mutex lock), and 6 ``Role@Crew1`` Actors via
   ``jarvis_core_createActor`` (legacy alias ``jarvis_createActor``; checking
   deferred tools before blocking, with root-only manual fallback and
   ``exception-only`` onboarding consent for pre-existing Actors) with
   rendered seeds matching ``SYSP_REQ_PROFILE_GENERIC_PACKAGE``.

.. vc:: Generic Setup handoff matches ontology-free completion
   :id: SYSP_VC_PROFILE_GENERIC_SETUP_3
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_SETUP

   ``profiles/generic/setup-admin.md`` integrates into ``{integration branch}``
   before sending ``Installation complete, welcome to this project`` to
   ``Project Manager`` with ``flight_profile = "generic"``, confirmed
   branches, and installed Contracts, without an ontology-fit prompt, and
   (when installed) with the optional one-sentence ``model-considerations``
   note.

.. req:: Generic Optional Migration Contract
   :id: SYSP_REQ_PROFILE_GENERIC_MIGRATION
   :status: approved
   :implements: SYSP_US_PROFILE_GENERIC
   :realized_by: profiles/generic/contracts/migration.md

   ``profiles/generic/contracts/migration.md`` shall define an optional,
   ontology-free two-part Migration Contract (``SYSP_REQ_CONTRACT_TWO_PART``)
   for porting an existing program, library, or service to a target stack using
   the original system as behavioral oracle:

   - **Part 1** shall define applicability, ``Project Manager`` Contract
     ownership, default concrete instance path
     ``docs/changes/migration-<name>.md``, feature-branch execution from
     ``{integration branch}`` inside ``<repo>.worktrees/<crew>`` under a
     ``Project Manager``-held crew lock (with root ``Project Manager`` reading
     and committing the Contract in the assigned crew worktree while leaving
     the main checkout on ``{integration branch}``),
     squash integration into ``{integration branch}`` at closure, and shared
     Contract rules from ``contract-documents.md``;
   - **Gates and escalations** shall require the User to check ``Intent &
     Release`` before artifact work starts and ``User Validation`` before
     closure, and require immediate blocker escalation to
     ``Project Manager`` for a ``User`` decision whenever ``Architect``'s
     feasibility verdict is not ``migrate``, source capabilities would be
     dropped outside approved ``Intent``, or unapproved behavioral
     divergences from the original system arise;
   - **Part 2** shall use the shared headers and ``## Intent`` (source
     baseline, target stack, external interface boundary, approved intentional
     drops, observable parity outcome). ``## Goals`` shall assign ``Intent &
     Release`` and ``User Validation`` to Project Manager / User and
     ``Integration & Closure`` to Project Manager / ``—`` (administrative
     completion at ``done @ <sha>``), with
     integration, remote disposition and statistics at closure. Quality shall
     check the following delivery Goals and record independent review and
     findings in the uniform ``### Findings & Final Approval`` table before
     Project Manager presents the outcome:
     tailorable ``Infrastructure impact`` (``Admin``);
     ``Feasibility assessment`` with source census, portable-test inventory,
     rough effort band, drop check, and verdict ``migrate`` / ``build oracle
     first`` / ``do not migrate`` (``Architect``, consulting ``Research``
     read-only when needed); ``Behavioral oracle`` with a
     byte-capable differential harness proven to pass on the original and fail
     on at least one intentional defect, plus approved divergences (``Tester``);
     ``Target architecture and migration map`` with target layout, library and
     construct translation policy, and ``syspilot.migration-map`` batch waves
     (``Architect``); ``Incremental port and parity verification`` in wave
     order with clean build, oracle runs, zero unresolved stub/deferred
     markers, and all units ``done`` in ``syspilot.migration-map``
     (``Developer``); tailorable ``User-facing documentation`` (``Technical
     Writer``); ``Acceptance verification`` running black-box differential,
     edge-case, and full-suite checks (``Tester``). ``## Records`` shall
     preserve the decisions, baseline, check results and dispositions
     without duplicating Goal ownership, and shall include a concise
     pre-implementation ``### Evidence Matrix`` distinguishing original-side
     oracle, target-side interface, and acceptance scopes, comparison methods
     (``exact``, ``shape-only``, ``error-only``) and limits, nondeterministic
     fields and approved normalization, test environments, approved
     divergences, and a named decision owner for unresolved cases, without
     mandating one test framework.

.. vc:: Generic Migration Contract obeys two-part structure and behavioral-oracle flow
   :id: SYSP_VC_PROFILE_GENERIC_MIGRATION_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_MIGRATION

   Automated structural checks verify that
   ``profiles/generic/contracts/migration.md`` is ontology-free, contains Part
   1 rules and a Part 2 ``# Migration Contract: {NAME}`` template with
   ``**Definitions:**``, ``**Assigned crew:**``, ``## Handover log``,
   ``## Resources``, ``{integration branch}``, ``## Intent`` before
   ``## Goals``, User checks for the start and validation Goals, ``## Records``
   (including ``### Evidence Matrix`` distinguishing ``exact``/``shape-only``/
   ``error-only``, original-side/target-side/acceptance scopes, normalization,
   environments, approved divergences, and decision owner),
   ``syspilot.contract-statistics``, and zero
   role names in Part 2 section headings; and a recorded adversarial scenario
   walkthrough verifies handoff and blocker behavior for happy-path parity,
   non-``migrate`` feasibility or unapproved drops, defective-port oracle
   rejection, cyclic dependency batches, and unapproved behavioral divergence.

.. req:: Generic Actor-Scoped Migration Map Skill
   :id: SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP
   :status: approved
   :implements: SYSP_US_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.migration-map/SKILL.md

   ``profiles/generic/skills/syspilot.migration-map/`` shall provide an
   Actor-scoped dependency-wave, target-completion, and Migration Contract
   handoff-check skill consisting of ``SKILL.md`` (YAML frontmatter ``name:
   syspilot.migration-map``, ``description``, and ``requirements``) and pure
   Python 3 standard-library scripts ``scripts/migration_map.py`` and
   ``scripts/check_migration_contract.py``:

   - **CLI and root resolution:**
     ``python "$skill/scripts/migration_map.py" <map-json> [--project-root
     <path>] [--format {markdown,json}] [--require-done]``, defaulting project
     root to ``Path.cwd()`` (``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``);
   - **Input validation:** ``<map-json>`` shall be a JSON object with a
     non-empty ``"units"`` list where each unit defines a unique non-empty
     string ``"id"``, a string or non-empty string list ``"source"``, a string
     or non-empty string list ``"target"``, an optional string list ``"deps"``
     (default ``[]``), and an optional string or string list ``"allow_empty"``
     (default ``[]``) naming target files intentionally kept empty (such as
     ``__init__.py``, ``py.typed``, or placeholders). Every ``source``,
     ``target``, and ``allow_empty`` path shall be project-root-relative
     without escaping ``--project-root``; every ``allow_empty`` path shall
     match a declared ``target`` path of that same unit (no duplicates or
     out-of-unit paths); every ``source`` file shall exist; and duplicate
     ``id`` values, self-referential ``deps``, or unknown ``deps`` targets
     shall exit non-zero with a diagnostic on ``stderr``;
   - **Deterministic waves and disk status:** ``migration_map.py`` shall
     compute Tarjan strongly connected components (marking components of ``>=
     2`` units ``cyclic: true`` with lexically sorted member IDs), assign
     topological ``wave`` numbers (``0`` for components with no external
     dependencies, ``1 + max(dep wave)`` otherwise) ordered lexically within
     each wave, classify each unit's ``status`` across its ``target`` files in
     a byte-safe manner (``"missing"`` if any target regular file is absent,
     even when listed in ``"allow_empty"``; ``"empty"`` if all exist and at
     least one target file not listed in ``"allow_empty"`` has zero
     non-whitespace bytes; ``"done"`` if all exist and every target file
     either has non-whitespace bytes or is explicitly listed in that unit's
     ``"allow_empty"``), set ``ready: true`` iff ``status != "done"`` and
     every external dependency has ``status == "done"``, emit deterministic
     ``markdown`` or ``json`` output (``project_root``, ``summary``,
     ``batches``, ``manifest`` including sorted ``allow_empty``), and exit
     non-zero under ``--require-done`` unless every unit is ``"done"``. This
     structural status check shall be documented as distinct from behavioral
     verification;
   - **Mechanical handoff and Goal-transition check:**
     ``scripts/check_migration_contract.py`` shall run as
     ``python "$skill/scripts/check_migration_contract.py" <contract-md>
     [--project-root <path>] [--recipient <actor>]
     [--kind {handoff,consult}] [--previous <prev-contract-md> |
     --base <git-ref>]`` (stdlib-only, defaulting project root to
     ``Path.cwd()``). ``--kind handoff`` (default, covering both ``HANDOFF``
     and ``ACK``) shall verify ``**Current responsibility:**`` matches
     ``--recipient`` (when supplied) and the last ``## Handover log`` row's
     ``To Actor`` (when rows exist); ``consult`` performs no
     responsibility-transfer check. For ``## Goals``, it shall validate status
     syntax (``open``, ``reopened``, ``n/a`` with optional parenthesized
     reason, ``done @ <sha>``, ``checked @ <sha>`` where ``<sha>`` is a 7–40
     hex commit reference serving as the required evidence pointer and
     ``checked @ <sha>`` requires a non-``—`` checker). It shall not parse
     ``## Records`` tables for per-Goal evidence links. When ``--previous`` or
     ``--base`` is supplied, transitioning a Goal to ``checked @ <sha>`` shall
     require a preceding ``done @ <sha>`` (or prior ``checked @ <sha>``) state
     in the previous snapshot, never ``open`` or ``reopened``. Reopened Goals
     remain valid. Exit codes: ``0`` pass, ``1`` rule violation (diagnostics
     naming conflicting fields and corrective action), ``2`` unreadable or
     malformed input.

.. vc:: Migration map script computes deterministic waves, SCCs, status, and errors
   :id: SYSP_VC_PROFILE_GENERIC_MIGRATION_MAP_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP

   Automated tests in ``tests/test_flight_profiles.py`` verify
   ``migration_map.py`` across multi-wave DAGs, mutual-dependency cycle SCCs,
   lexical tie-breaking, ``missing`` / ``empty`` / ``done`` (including non-UTF-8
   binary target bytes), explicit per-unit ``allow_empty`` declarations (declared
   empty target allows ``done`` and ``--require-done`` exit ``0``; missing or
   undeclared empty target still blocks; out-of-unit or duplicate
   ``allow_empty`` fails with exit ``2``), ``ready`` state transitions,
   ``markdown`` and ``json`` output schemas, ``--require-done`` exit codes,
   ``Path.cwd()`` and ``--project-root`` resolution, and non-zero ``stderr``
   failures on malformed JSON, empty ``units``, duplicate/unknown/
   self-referential IDs, missing source files, and absolute or ``..``-escaping
   paths; and verify ``check_migration_contract.py`` for recipient mismatch,
   ``checked @ <sha>`` without preceding ``done @ <sha>`` (via ``--previous``
   and ``--base``), missing/invalid SHA, valid handoffs, ``reopened`` Goals,
   ``consult`` mode without transfer, exit codes ``0``/``1``/``2``, and
   diagnostics naming conflicting fields and corrective action.

.. req:: Generic Project Manager Retro Skill
   :id: SYSP_REQ_PROFILE_GENERIC_RETRO
   :status: approved
   :implements: SYSP_US_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.retro/SKILL.md

   ``profiles/generic/skills/syspilot.retro/`` shall provide a Markdown-only,
   ontology-free Actor-Skill for the root ``Project Manager`` consisting solely
   of ``SKILL.md`` (YAML frontmatter ``name: syspilot.retro``, ``description``,
   and ``requirements``, with zero Python scripts or SDD dependencies)
   maintained as a self-contained profile copy whose Retrospective rules match
   ``profiles/tool-dev/skills/syspilot.retro/SKILL.md``:

   - **Trigger and one-round dispatch:** ``Project Manager`` runs a
     Retrospective on ``User`` request or after closing a batch of Changes,
     sending a single ``jarvis_sendMessage`` whose ``session`` list addresses
     the root ``Admin@`` and all participating crew Actors
     (``<Role>@<Crew>``) across the participating ``<Crews>`` at once so no
     second ``Project Manager`` broadcast is needed;
   - **Reference prompt and three Retro steps:** naming
     the reviewed ``<Changes>`` and participating ``<Crews>``, the prompt
     instructs every recipient in that single round to: ``(1)`` record
     durable lessons from ``<Changes>`` in its own ``context.md`` or
     ``memory/`` and commit them (durable items only, one concise line per
     entry, replacing outdated entries rather than appending logs); ``(2)``
     peer-sync with its counterpart set: the root Admin exchanges with every
     participating crew Admin, each crew Admin exchanges with the root Admin
     and every other participating crew Admin, and other crew Actors exchange
     with their same-role counterparts on the other participating crews.
     Actors with an empty set omit step ``(2)``. All others send one
     ``jarvis_sendMessage`` to their entire counterpart set immediately after
     step ``(1)`` (including when step ``(1)`` needed no own-memory edit) with
     its current-Retro lessons/commit (or ``no new lessons``) and any outdated
     or contradictory entries spotted, ending its turn without polling if any
     counterpart's current-Retro peer-sync message has not yet arrived, and —
     once current-Retro messages from all counterparts have arrived — reading
     their post-step-``(1)`` memories read-only (``git pull --no-rebase`` first when
     shared Git is used) and reconciling missing durable peer lessons or
     reported contradictions in only its own ``context.md`` / ``memory/``
     (sending a direct note if a newly arrived peer lesson contains a
     contradiction, since only the owner modifies its own memory); and ``(3)``
     only after step ``(2)`` completes for all counterparts or is omitted,
     reply briefly to ``Project Manager`` (at most 4 sentences) stating
     reconciled durable lessons, open contradictions if any, and proposals for
     cross-role rules (named only, because making them binding requires a
     Process Change), with no Contract handoff and no Contract change;
   - **Post-Retro compaction dispatch:** after receiving all recipients' final
     replies and completing consolidation, ``Project Manager`` shall use
     ``list_sessions`` to identify each participating Actor's unique existing
     session in the expected workspace and working directory, including the
     root Admin but not the dispatching Project Manager. Once the listing shows
     the session is idle, pass its returned ``session`` identifier unchanged
     to native ``send_message`` with the literal message ``/compact`` and
     queued delivery, never steering. Do not look up nested chats or create or
     unarchive sessions for this step. Defer non-idle sessions, report unresolved
     targets and dispatch failures, and describe successful sends as dispatched
     or queued, not as completed compaction;
   - **Memory commit discipline, outcome locations, and consolidation:** when
     Actor memory lives in a shared Git repository, the prompt states the
     concurrent write discipline that includes newly created ``memory/`` files
     while excluding other Actors' modified, staged, or untracked files: run
     ``git pull --no-rebase`` before reading or editing, stage only the
     Actor's own directory (``git add -- "<own Actor directory>"``, never bare
     ``git add -A`` or ``git add .``), commit path-scoped
     (``git commit --only -m "..." -- "<own Actor directory>"``), and
     ``git push`` immediately (retrying ``git pull --no-rebase`` and
     ``git push`` if rejected by a concurrent push); when Actor memory sits in
     an unversioned local folder (such as the default ignored
     ``.jarvis/actors/`` directory), Actors omit Git commands and update only
     their own Actor directory in place. Role-specific lessons and
     peer-reconciled updates are recorded only in each Actor's own
     ``context.md`` or ``memory/`` (never in repository source or Contract
     files), and ``Project Manager`` consolidates the replies by merging
     duplicates and presenting consolidated lessons, any open contradictions,
     and cross-role rule proposals to the ``User``, stating that cross-role
     rules become binding only through a Process Change Contract.

.. vc:: Generic Retro skill defines one-round single-crew and multi-crew Retro rules matching Tool Development
   :id: SYSP_VC_PROFILE_GENERIC_RETRO_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_GENERIC_RETRO

   Automated structural checks verify that
   ``profiles/generic/skills/syspilot.retro/`` contains ``SKILL.md`` with valid
   ``syspilot.retro`` YAML frontmatter, zero Python scripts, and Retro rules
   identical to ``profiles/tool-dev/skills/syspilot.retro/SKILL.md`` covering
   trigger conditions, single-call ``jarvis_sendMessage`` dispatch, the
   three-step reference prompt with post-step-``(1)`` message exchange and
   completion gating for each actor's counterpart set, shared-repository
   ``git add -- "<own Actor directory>"`` plus
   ``git commit --only -- "<own Actor directory>"`` persistence alongside
   unversioned local Actor folders, outcome recording locations, and
   ``Project Manager`` consolidation with the Process Change boundary; and
   recorded adversarial checks verify reciprocal root/crew Admin exchange with
   one and multiple crews, unequal peer completion order, three-or-more-crew
   counterpart coverage, and first-time ``memory/`` file Git commits that
   exclude unrelated Actor files. Compaction dispatch checks verify that after
   consolidation only idle participating sessions are targeted with unchanged
   ``list_sessions`` identifiers and literal ``/compact``, that busy sessions
   are deferred and unresolved targets or send failures are reported, and that
   dispatch is not reported as completed compaction.
