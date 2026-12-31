Setup (Stage 2: Generic)
========================

Stage 2 executes the Generic Flight Profile after Core Bootstrap selects and
transfers the profile.

.. req:: Generic Setup Single-Part Contract And Ontology-Free Gate
   :id: REQ_GEN_PROFILE_GENERIC_SETUP
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/setup-admin.md

   ``profiles/generic/setup-admin.md`` shall run as a single-part standard
   Contract continuing from ``.syspilot/bootstrap.md`` (pinned commit,
   ``flight_profile = "generic"``, tolerating Bootstrap's Jarvis Core side
   effects) with ``## Goals`` as its sole ownership table and zero Python,
   ``uv``, Sphinx-Needs, ``.venv``, ``docs/conf.py``, ontology, or docs-build
   gates.

.. vc:: Generic Setup omits Python, uv, Sphinx-Needs, and ontology steps
   :id: VC_GEN_PROFILE_GENERIC_SETUP_OMITS_PYTHON
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_SETUP

   ``profiles/generic/setup-admin.md`` uses single-part standard Contract
   format, tolerates Bootstrap's Jarvis side effects, and omits all Python,
   ``uv``, ``sphinx-build``, ``docs-build.py``, ``.venv``, ``docs/conf.py``,
   and ontology/docs-build gates.

.. req:: Generic Setup Preflight And Consolidated Plan Confirmation
   :id: REQ_GEN_PROFILE_GENERIC_SETUP_PLAN
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/setup-admin.md

   Before writing installed artifacts, ``setup-admin.md`` shall run preflight
   (including ``git check-ignore`` on ``.github/instructions/`` and
   ``.syspilot/LICENSE`` / conditional ``NOTICE``) and ``--dry-run``, then
   present one consolidated Stage 2 plan confirmation (project name, branch
   topology defaults, coding-guidelines source, manifest-listed Contracts with
   branch substitution and no separate Model Considerations prompt, dry-run
   dispositions, and up-front commit/merge/sync/handoff approval).

.. vc:: Generic Setup runs preflight and one consolidated plan confirmation
   :id: VC_GEN_PROFILE_GENERIC_SETUP_PLAN_PREFLIGHT_CONSOLIDATED
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_SETUP_PLAN

   Walkthrough confirms ``git check-ignore`` preflight and ``--dry-run``
   precede one plan confirmation covering project name, branches (including
   fresh-repo ``master`` -> ``main``), coding guidelines, all manifest-listed
   Contracts with branch substitution, and up-front integration approval.

.. req:: Generic Setup Installation And Metadata
   :id: REQ_GEN_PROFILE_GENERIC_SETUP_INSTALL
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/setup-admin.md

   ``setup-admin.md`` shall install the ``generic`` profile files and skills
   under ``<jarvis-actors-folder>/skills/`` (zero in ``.github/skills/``) and
   write ``.syspilot/project.toml`` with profile, branches, project name,
   source pin, and ``installed_contracts``.

   ``profiles/generic/setup-admin.md`` is the authoritative source for the
   exact destination paths and additive ``.gitignore`` entries; this
   requirement does not duplicate them inline.

.. vc:: Generic Setup persists profile metadata and Actor-scoped skills
   :id: VC_GEN_PROFILE_GENERIC_SETUP_PERSISTS_METADATA
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_SETUP_INSTALL

   Checking ``setup-admin.md`` confirms ``flight_profile = "generic"``,
   required ``project.toml`` keys, profile skills under
   ``<jarvis-actors-folder>/skills/`` (zero in ``.github/skills/``),
   ``LICENSE``/conditional ``NOTICE``, and additive ``.github/agents/`` ignore.

.. req:: Generic Setup Actors And Worktrees
   :id: REQ_GEN_PROFILE_GENERIC_SETUP_ACTORS
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/setup-admin.md

   ``setup-admin.md`` shall create or reuse 2 root Actors (``Project Manager``,
   root ``Admin``), ``Research@Lab`` (no ``Lab`` lock), and 6 ``Role@Crew1``
   Actors via ``jarvis_core_createActor`` (legacy alias
   ``jarvis_createActor``; deferred-tool check first; root-only manual ``+``
   fallback), rendering single-line seeds while preserving pre-existing Actors.

.. vc:: Generic Setup creates Actors with deferred check and root-only fallback
   :id: VC_GEN_PROFILE_GENERIC_SETUP_ACTORS_CREATES_DEFERRED
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_SETUP_ACTORS

   Checking ``setup-admin.md`` confirms 2 root Actors, ``Research@Lab`` (no
   lock), 6 ``Role@Crew1`` via ``jarvis_core_createActor`` (deferred check,
   root-only fallback, ``exception-only`` onboarding), and seed rendering.

.. req:: Generic Setup Crew1 Resource Description Check
   :id: REQ_GEN_PROFILE_GENERIC_SETUP_RESOURCES
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/setup-admin.md

   ``setup-admin.md`` shall declare or reuse ``Crew1`` only when its resource
   description states worktree path, ``Project Manager``'s full-Contract hold,
   and that ``Crew1`` members never acquire ``Crew1``, blocking without editing
   held resources otherwise.

.. vc:: Generic Setup validates all three Crew1 resource description elements
   :id: VC_GEN_PROFILE_GENERIC_SETUP_RESOURCES_VALIDATES_THREE
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_SETUP_RESOURCES

   Walkthrough confirms reusing ``Crew1`` requires worktree path, PM
   full-Contract hold, and crew never locking ``Crew1``; missing elements block
   without mutating held resources.

.. req:: Generic Setup Verification, Integration, And Handoff
   :id: REQ_GEN_PROFILE_GENERIC_SETUP_HANDOFF
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/setup-admin.md

   After recording ``baseline_status = "verified"`` in
   ``.syspilot/project.toml``, ``setup-admin.md`` shall integrate into
   ``{integration branch}``, verify committed ``.syspilot/LICENSE`` (and
   conditional ``NOTICE``), sync ``Crew1``, and hand off to
   ``Project Manager`` naming ``generic``, branches, and installed Contracts
   (with optional one-sentence ``model-considerations`` hint; no ontology
   prompt).

.. vc:: Generic Setup handoff matches ontology-free completion
   :id: VC_GEN_PROFILE_GENERIC_SETUP_HANDOFF_COMPLETION
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_SETUP_HANDOFF

   ``setup-admin.md`` verifies ``baseline_status = "verified"``, committed
   ``LICENSE``/``NOTICE``, integration, and ``Crew1`` sync before sending
   ``Installation complete, welcome to this project`` with ``generic``,
   branches, installed Contracts, optional model hint, and no ontology prompt.
