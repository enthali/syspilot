Pristine Syspilot Setup
=======================

.. req:: Pristine Setup Contract
   :id: SYSP_REQ_SETUP
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS
   :realized_by: bootstrap/setup.md

   Pristine Setup shall split into two Contracts — Core Bootstrap fetched from
   the pinned Syspilot release commit and Stage 2 Admin Setup fetched from the
   validated, recorded Flight Profile source (that same pinned Syspilot commit
   for shipped profiles, or the validated external profile source for external
   profiles):

   - the Core Bootstrap Contract (``bootstrap/setup.md``, materialized
     as ``.syspilot/setup-contract.md``), executed by the initiating session,
     which establishes target/Core-source identity, automatically creates the
     dedicated Setup branch (``setup/syspilot-<tag>``, ``exception-only`` on
     collision or failure), establishes Jarvis Core (``>= 0.42.0``, explicit
     User consent when missing or older) and optional Jarvis Flow (default
     ``install`` in the Bootstrap confirmation when absent, refusal never
     blocking), discovers available Flight Profiles from
     ``profiles/*/profile.toml`` of the pinned commit (or validates an
     external local directory or repository profile source against the same
     manifest, Card, and entry interface), presents each profile's
     ``profile.md`` Flight Profile Card so the User selects exactly one Flight
     Profile (defaulting to ``tool-dev``), creates a new Admin directly via
     ``jarvis_createActor(..., model=...)`` (Chat tool-picker
     ``#jarvis_core_createActor``) using a recommended Terra or Sonnet model
     from ``jarvis_listModels`` (Chat tool-picker ``#jarvis_core_listModels``;
     blocking if no suitable model is available, while preserving an existing
     Admin unchanged) and verifies registration (via ``{ created: true, path }``
     plus disk readback in ordinary chats where ``jarvis_listActors`` is not
     offered, or up to 3 ``jarvis_listActors`` checks after a short wait with
     a User window-reload recovery loop when ``jarvis_listActors`` is offered),
     records the pinned Core revision, selected ``flight_profile``, recorded
     profile source (the pinned Core commit for shipped profiles or the
     validated external profile source identity), and concrete next Contract
     (``profiles/<id>/setup-admin.md`` or external profile entry path), queues
     Admin's continuation request and ends without provisioning the project or
     remaining crew and without waiting for Admin's reply; and
   - the selected Flight Profile's Admin Setup Contract
     (``profiles/<id>/setup-admin.md`` or external profile entry, materialized
     as ``.syspilot/setup-admin-contract.md`` from the recorded profile source
     while keeping Core release identity and ``.syspilot/LICENSE`` /
     ``.syspilot/NOTICE`` pinned to the Core commit), executed by root Admin,
     which verifies its tools, records continuation receipt, runs profile
     preflight and ``--dry-run`` before presenting **one consolidated Stage 2
     plan confirmation** (requiring User confirmation of the project name and,
     for ``tool-dev``, required Python 3.13+, ``uv``, and Sphinx-Needs 4.1.0+
     tooling/environments, while proposing opinionated defaults for branch
     topology, all profile Contracts, coding guidelines, any ``--dry-run``
     additive integrations or collisions, and up-front authorization for
     commit, merge into ``{integration branch}``, ``Crew1`` sync, and Project
     Manager handoff), then executes uninterrupted (``exception-only`` on
     failures or conflicts) to provision profile-required tooling (for
     ``tool-dev``: Python, ``uv``, Sphinx-Needs, and the ``Crew1`` environment
     per ``SYSP_REQ_SETUP_ONTOLOGY``; for ``generic``: lean ontology-free
     setup per ``SYSP_REQ_PROFILE_GENERIC_SETUP``), install and verify the
     project, root Actors, default ``Crew1`` worktree crew (detached at the
     integrated ``{integration branch}`` commit) and Jarvis Resource Mutex
     declarations, seal the baseline (recording ``flight_profile`` in
     ``.syspilot/project.toml``) and hand off to the Project Manager.

   The concrete next Contract named in the Bootstrap record and queued request
   is the Flight Profile boundary enabling shipped and external profiles to
   supply their own Stage 2 Admin Setup without modifying Core Bootstrap. One
   executor shall act on its Contract at a time.

   The two records shall carry the shared rules in executor-appropriate form:
   transfers to Admin and Project Manager in the header-changing commit's
   Handover log, notes stating completed work and the next owner's situation,
   scope reassessment of passed gates, installed ownership once in the
   inventory, and verification-gate ownership naming Admin as sole owner.
   Bootstrap shall open ``.syspilot/setup-contract.md`` in the User's editor
   when presenting the Bootstrap confirmation; the receiving Project Manager
   shall refresh and verify authority before ACK.

.. vc:: Setup has one authoritative record and executor
   :id: SYSP_VC_SETUP_1
   :status: approved
   :verifies: SYSP_REQ_SETUP

   Bootstrap (``.syspilot/setup-contract.md``) from the pinned Core commit and
   Admin Setup (``.syspilot/setup-admin-contract.md``) from the recorded
   profile source (that same pinned commit for shipped profiles, or the
   validated external profile source for external profiles) govern their stages
   with one executor each and the shared rules, including committed transfers,
   sole gate ownership, automatic Setup-branch creation, editor presentation
   of ``.syspilot/setup-contract.md`` at Bootstrap confirmation, and one
   ``--dry-run``-backed consolidated Stage 2 plan confirmation.

.. req:: Setup Source And Target Identity
   :id: SYSP_REQ_SETUP_SOURCE
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: bootstrap/setup.md

   Bootstrap shall verify that the exact supplied SemVer tag (or the latest
   published SemVer tag resolved automatically under
   ``SYSP_REQ_SETUP_BOOTSTRAP`` when none was supplied) identifies one full
   Syspilot Git commit tree without silently selecting another version, and
   shall record both that pinned Core commit and the validated profile source
   (that same pinned commit tree for a shipped profile, or the validated
   external local directory or repository revision for an external profile) in
   ``.syspilot/setup-contract.md``. Admin Setup shall reuse the recorded Setup
   branch, pinned Core commit (for Core release identity and
   ``.syspilot/LICENSE`` / ``.syspilot/NOTICE``), and recorded profile source
   (for Stage 2 materialization and profile package assets) from
   ``.syspilot/setup-contract.md`` without independently resolving another
   version or source.
   Before creating its dedicated branch, the target shall be version
   controlled with the materialized ``.syspilot/setup-contract.md`` as its
   only working-tree change; Bootstrap shall then create the dedicated Setup
   branch (``setup/syspilot-<tag>``) automatically from current ``HEAD``
   without a separate branch-approval prompt, stopping ``exception-only`` on
   branch collision or creation failure.
   A confirmed existing Syspilot baseline shall stop pristine Setup; other
   possible Syspilot artifacts shall receive User disposition, not deletion
   or automatic classification as an installation.
   Unavailable mandatory prerequisites (VS Code with GitHub Copilot and Git in
   Bootstrap; target tools in Admin Setup under ``SYSP_REQ_SETUP_TOOLS``) shall
   be explicit blockers, not success.

.. vc:: Setup uses the supplied release identity
   :id: SYSP_VC_SETUP_SOURCE_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_SOURCE

   The record and inventory identify the supplied (or automatically resolved
   latest) Core SemVer tag, verified full Core commit, and recorded profile
   source (the pinned Core commit for shipped profiles or the validated
   external profile source); no independently resolved version or source
   replaces them.

.. vc:: Setup starts from the materialized-record-only Git state
   :id: SYSP_VC_SETUP_SOURCE_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_SOURCE

   Initial Git evidence shows a version-controlled target with only the
   materialized Setup record changed.

.. vc:: Setup creates its dedicated branch automatically from the verified state
   :id: SYSP_VC_SETUP_SOURCE_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_SOURCE

   After verifying the clean target state, Bootstrap creates the dedicated
   Setup branch (``setup/syspilot-<tag>``) automatically from ``HEAD`` without
   a separate branch-approval prompt, stopping only on branch collision or
   creation failure.

.. vc:: Setup distinguishes baselines from possible artifacts
   :id: SYSP_VC_SETUP_SOURCE_4
   :status: approved
   :verifies: SYSP_REQ_SETUP_SOURCE

   A confirmed baseline stops pristine Setup; other possible Syspilot artifacts
   receive User disposition without unrelated deletion.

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
   cannot be queried), and fetch ``bootstrap/setup.md`` from that exact tag;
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

   The two prompts are identical and fetch ``bootstrap/setup.md`` from the
   resolved exact SemVer tag.

.. req:: Setup Installation Inventory
   :id: SYSP_REQ_SETUP_INSTALLATION
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Setup shall distinguish immutable release-owned artifacts, seeded copies,
   generated project instances and protected User-owned configuration.
   Seeded copies shall match the selected Flight Profile's sources at
   verification — except that seeded ``change.md`` and ``release.md``
   substitute ``{integration branch}`` and ``{release branch}`` under
   ``SYSP_REQ_SETUP_BRANCHES`` with no other change — and belong to the project
   after handoff; subsequent project adaptation shall not be a release
   deviation.

   All eight role cards shall be installed from ``profiles/tool-dev/actors/``
   and selected Contracts from ``profiles/tool-dev/contracts/`` in
   project-named folders.
   Neither source index nor Setup Contracts (``bootstrap/setup.md``,
   ``setup-admin.md``) shall be copied as installed Contracts; both
   materialized Setup records (``.syspilot/setup-contract.md`` and
   ``.syspilot/setup-admin-contract.md``) shall remain available.
   ``profiles/tool-dev/seeds/`` is a release-owned input read at
   summary composition; Setup installs none of it.
   In the consolidated Stage 2 plan confirmation (before writes), Setup shall
   default to installing all profile Contracts (``contract-documents.md`` and
   ``change.md`` mandatory; optional profile Contracts included by default and
   deselectable in the plan), disclosing and recording all dependencies.
   The generated process registry shall reuse the profile contract index's
   pre-``Processes`` preamble and list exactly the installed Contracts.

   Instructions shall be copied additively into ``.github/instructions/`` and
   profile skills shall be copied additively into
   ``<jarvis-actors-folder>/skills/`` (per ``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``,
   leaving ``.github/skills/`` free of profile skills), preserving unrelated
   content. Ignored generated destinations shall block,
   except the ignored ``.syspilot/stats/`` folder that Setup itself prepares
   and the ignored Actor folder holding ``<jarvis-actors-folder>/skills/``.
   Setup shall copy the pinned commit's root ``LICENSE`` to
   ``.syspilot/LICENSE`` as an immutable ``release-owned`` file so the MIT
   copyright and permission notice accompanies copied Syspilot artifacts, and
   shall copy the pinned commit's root ``NOTICE`` to ``.syspilot/NOTICE`` as
   ``release-owned`` when present in that commit (omitting ``.syspilot/NOTICE``
   cleanly without error when absent). Setup shall never create, modify or
   overwrite any ``LICENSE`` or ``NOTICE`` at the target project root; an
   existing ``.syspilot/LICENSE`` or ``.syspilot/NOTICE`` follows the
   retain-identical/block-on-differing release-owned collision rule.
   Setup's pre-write ``git check-ignore`` check shall also inspect
   ``.syspilot/LICENSE`` and (when the pinned commit contains root ``NOTICE``)
   ``.syspilot/NOTICE``: any existing ignore rule that would exclude them shall
   block installation and require explicit User approval for an additive
   ignore-policy adjustment, never silently overriding ``.gitignore`` or
   force-adding ignored files. After Phase 6 commit and integration on
   ``{integration branch}``, Setup shall verify committed persistence of
   ``.syspilot/LICENSE`` (and ``.syspilot/NOTICE`` when present in the pinned
   commit) in the committed tree rather than relying on disk readback alone.
   The version-controlled ``.syspilot/project.toml`` shall record supplied tag,
   full source commit, selected ``flight_profile``, confirmed
   ``release_branch`` and ``integration_branch``
   (``SYSP_REQ_SETUP_BRANCHES``), and approved project baseline.

   In the consolidated Stage 2 plan confirmation (before composing Actor
   summaries), Setup shall present the coding-guidelines default: when
   ``docs/coding-guidelines.md`` already exists it is preserved unchanged as
   the guidelines path, otherwise Setup seeds
   ``profiles/tool-dev/scaffold/coding-guidelines.md``
   (``SYSP_REQ_CODING_GUIDELINES``) at ``docs/coding-guidelines.md`` (which
   the project owns and adapts after handoff); the User may override the path
   in the plan with another existing project-root-relative file, which is then
   used and recorded unchanged with no edit. A User decline is not an outcome,
   because the Actor summaries of Developer, Tester and Quality name a path
   that shall resolve; an occupied differing ``docs/coding-guidelines.md`` or
   invalid override follows the collision rule of ``SYSP_REQ_SETUP_NAMING``
   (``exception-only``), and without a resolving path the Actor gate is
   blocked until the User names one. Setup shall offer
   ``model-considerations.md`` (``SYSP_REQ_MODEL_CONSIDERATIONS``) solely in
   the consolidated Stage 2 Contract selection alongside the profile's other
   Contracts (selected by default, deselectable in the plan, and copied without
   branch-placeholder substitution into
   ``docs/<Project name> Contracts/model-considerations.md`` when kept),
   without a separate Model Considerations prompt, standalone
   ``docs/model-considerations.md`` scaffold copy, or actor ``model:`` writes
   during Setup.

.. vc:: Setup installs the declared source inventory
   :id: SYSP_VC_SETUP_INSTALLATION_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_INSTALLATION

   Inventory and integrity evidence cover release-owned files, identical seeded
   copies, generated instances and retained User configuration with their
   declared ownership classes.

.. vc:: Setup Contract selection has complete dependencies
   :id: SYSP_VC_SETUP_INSTALLATION_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_INSTALLATION

   The final User selection precedes script generation; required additions are
   disclosed and the generated registry lists exactly installed Contracts.
   All eight role cards are installed regardless of Contract selection.

.. vc:: Setup preserves unrelated occupied destinations
   :id: SYSP_VC_SETUP_INSTALLATION_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_INSTALLATION

   Existing unrelated instruction/skill files survive additive installation;
   no occupied directory is required to be empty.

.. vc:: Ignored Setup outputs block installation
   :id: SYSP_VC_SETUP_INSTALLATION_4
   :status: approved
   :verifies: SYSP_REQ_SETUP_INSTALLATION

   An ignore rule excluding a generated destination produces a recorded blocker.

.. vc:: Setup baseline records the approved installation identity
   :id: SYSP_VC_SETUP_INSTALLATION_5
   :status: approved
   :verifies: SYSP_REQ_SETUP_INSTALLATION

   Version-controlled baseline readback matches the supplied tag, full source
   commit and approved project state.

.. vc:: Setup resolves the coding guidelines path before the summaries
   :id: SYSP_VC_SETUP_INSTALLATION_6
   :status: approved
   :verifies: SYSP_REQ_SETUP_INSTALLATION

   With confirmed existing guidelines, the recorded path is that file, which
   stays byte-identical. Without them, ``docs/coding-guidelines.md`` exists and
   equals its release source, and the navigation lists ``coding-guidelines``.
   In both cases the path resolves before any summary is composed, and no seed
   file is installed.

.. vc:: Setup installs Syspilot LICENSE and conditional NOTICE under .syspilot/
   :id: SYSP_VC_SETUP_INSTALLATION_7
   :status: approved
   :verifies: SYSP_REQ_SETUP_INSTALLATION

   Setup copies the pinned commit's root ``LICENSE`` to ``.syspilot/LICENSE``
   as a ``release-owned`` file identical to its source, copies root ``NOTICE``
   to ``.syspilot/NOTICE`` as ``release-owned`` identical to its source when
   present in the pinned commit and omits it cleanly without error when absent,
   follows the retain-identical/block-on-differing collision rule for
   ``.syspilot/LICENSE`` and ``.syspilot/NOTICE``, and never creates, modifies
   or overwrites any ``LICENSE`` or ``NOTICE`` at the target project root.
   Pre-write ``git check-ignore`` inspects ``.syspilot/LICENSE`` and (when
   present in the pinned commit) ``.syspilot/NOTICE`` and blocks on any
   excluding ignore rule without silently overriding ``.gitignore`` or
   force-adding; after Phase 6 integration, committed-tree verification
   confirms ``.syspilot/LICENSE`` (and ``.syspilot/NOTICE`` when present) exist
   in the integrated commit on ``{integration branch}``.

.. req:: Setup Script Integrity
   :id: SYSP_REQ_SETUP_SCRIPT
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Setup shall generate and audit one platform-appropriate installation script.
   Dry run and execution shall share the declared operation path; ``--dry-run``
   shall execute before the consolidated Stage 2 plan confirmation so any
   collisions or required additive integrations are approved in that single
   confirmation without a separate post-dry-run pause on the normal path.
   Identical destinations shall be retained; differing release-owned or seeded
   destinations shall block unless the User approved integration.
   Verification shall cover inventory, content integrity and installed structure.

.. vc:: Setup execution follows the audited plan
   :id: SYSP_VC_SETUP_SCRIPT_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_SCRIPT

   Dry-run and execution evidence identify the same operations, retained
   identical files and only approved differing integrations; inventory and
   integrity checks agree with installed outputs.

.. req:: Setup Preserves Project Ontology And Environment
   :id: SYSP_REQ_SETUP_ONTOLOGY
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Setup shall preserve existing ontology configuration in ``conf.py``,
   ``ubproject.toml`` or another TOML source; when none exists it shall copy
   ``profiles/tool-dev/ontology/`` to ``docs/<Project name> Ontology/`` and
   bind its ``ontology.toml``, and it shall copy no Syspilot-owned ontology.
   Independently, it shall preserve an existing Sphinx-Needs environment or
   install a supported project-local one when absent, recording the version
   used. For the ``Crew1`` worktree (``<repo>.worktrees/Crew1``):

   - when no project Sphinx-Needs environment exists (pristine target), Setup
     provisions ``<repo>.worktrees/Crew1/.venv`` from the pinned release's
     ``profiles/tool-dev/scaffold/requirements.txt`` (matching ``uv run`` /
     ``docs/docs-build.py`` default resolution because ignored virtual
     environments do not propagate via Git);
   - when the target preserves an existing documentation build and environment,
     Setup leaves that existing environment untouched: if the preserved
     environment is shared/external and directly usable from
     ``<repo>.worktrees/Crew1``, ``Crew1`` reuses it unchanged; if the
     preserved environment is checkout-local (such as main-checkout ``.venv/``),
     Setup provisions ``<repo>.worktrees/Crew1/.venv`` from the target
     project's own declared dependency source (e.g. ``pyproject.toml`` /
     ``uv.lock`` or ``requirements.txt`` / ``docs/requirements.txt``, plus any
     User-approved additive Syspilot requirements), and stops with a concrete
     blocker for User guidance if no reproducible dependency source exists or
     provisioning fails.

   In Phase 4 (before Phase 5 gates, while generated target documentation is
   still uncommitted in the main checkout), Setup shall verify the crew
   environment directly (recording its exact Python executable path and
   Sphinx-Needs version without requiring uncommitted target docs in
   ``Crew1``); the Phase 5 ``Documentation`` gate verifies the strict
   zero-warning build in the main checkout; and in Phase 6, after advancing
   ``Crew1``'s detached HEAD to the integrated ``{integration branch}`` commit
   (and before Phase 7 handoff), Setup shall run the actual recorded target
   documentation build command inside ``<repo>.worktrees/Crew1`` and require
   zero warnings.
   A Setup-created ``needs_from_toml`` binding shall require Sphinx-Needs 4.1.0
   or newer; an older version shall block with User guidance before binding.
   Existing configured ontology/environment shall remain untouched regardless
   of version. Dependency/documentation integration shall be additive and
   User-guided, not replacement or evaluation of project-owned configuration.

.. vc:: Setup preserves ontology and environment independently
   :id: SYSP_VC_SETUP_ONTOLOGY_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_ONTOLOGY

   Existing ontology/environment cases remain unchanged; absent components
   alone are installed, without overwriting project dependency or documentation files.
   Without an existing ontology the installed folder equals
   ``profiles/tool-dev/ontology/`` under the project-named folder and the
   generated binding names it.

.. vc:: Setup does not create an unsupported ontology binding
   :id: SYSP_VC_SETUP_ONTOLOGY_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_ONTOLOGY

   Recorded versions below 4.1.0 block a new TOML binding with guidance, while
   already configured projects remain untouched.

.. req:: Setup Establishes Jarvis In The Hosting Instance
   :id: SYSP_REQ_SETUP_JARVIS
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: bootstrap/setup.md

   Setup shall establish ``enthali.jarvis-core`` 0.42.0 or newer in the hosting
   VS Code instance/profile before Jarvis-dependent work, using no Jarvis tool
   to establish identity or obtain installation consent. Jarvis Core 0.42.0 is
   the first release carrying shared ``<jarvis-actors-folder>/skills/``
   two-level Actor-Skills support, ``skills`` Actor-name reservation, and
   ``context.md``-relative ``../skills/`` / ``../../skills/`` links alongside
   worktree Actors and native Resource Mutex.
   Instance evidence shall identify the shell-host process ancestry,
   installation, profile and command-line ``--user-data-dir``/``--extensions-dir``
   or their platform defaults. Extension versions shall be read only through
   that installation's tool and recorded directories, never an arbitrary PATH command.

   A missing/older extension shall require consent naming its purpose
   (persistent Actors and messaging), extension ID, Marketplace source and
   receiving instance/profile. Only that extension shall
   be installed; no User/project settings shall be edited.
   Refusal, unidentified host or failed installation shall stop with recorded
   blockers and the window's Extensions-view manual path. An unidentified host
   shall yield no claimed version; failed commands shall retain exit/output evidence.

   After installation, Setup shall re-read the version with the same tool and
   establish offered session tools. It shall request reload only for an
   extension installed in this run whose needed tools remain unavailable,
   otherwise continuing without reload or using the continuation alternatives.
   Reload evidence shall include a language-appropriate prompt to read and
   resume ``.syspilot/setup-contract.md``; resumed execution shall recheck version
   and tools and retain the recorded before scan.
   Instance, before/after versions, consent/refusal and command exit statuses
   shall be recorded.

   In the same identified hosting instance and profile, Bootstrap shall also
   handle optional Jarvis Flow (``enthali.jarvis-flow``): if already installed,
   reuse and record its version silently; if absent, include it in the
   Bootstrap confirmation with default ``install``, stating its optional
   purpose (visualizing inter-Actor message traffic), extension ID
   ``enthali.jarvis-flow``, Marketplace source and receiving instance/profile.
   Install ``enthali.jarvis-flow`` only after consent using the same host tool
   and directories, editing no User or project settings. Declining or a failed
   installation shall record the choice or exit/output evidence and manual path
   without blocking Bootstrap.

.. vc:: Jarvis detection addresses the actual host
   :id: SYSP_VC_SETUP_JARVIS_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_JARVIS

   In an isolated host missing Jarvis while another installation has it,
   evidence identifies the host directories/profile and detects the local
   absence, without claiming the other installation's version. An unidentified
   host blocks with the manual path, no installation and no version claim.

.. vc:: Jarvis installation has informed User consent
   :id: SYSP_VC_SETUP_JARVIS_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_JARVIS

   Consent precedes installation and names purpose, extension ID, source,
   instance and profile. Refusal blocks with the manual path and no installation.

.. vc:: Jarvis activation resumes only from observed state
   :id: SYSP_VC_SETUP_JARVIS_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_JARVIS

   Post-installation evidence rechecks the same instance and session tools;
   reload occurs only under the stated condition with a resume prompt.
   Resumed version/tool checks retain the before scan.

.. vc:: Jarvis runtime evidence is an uninstructed flow
   :id: SYSP_VC_SETUP_JARVIS_4
   :status: approved
   :verifies: SYSP_REQ_SETUP_JARVIS

   A recorded Setup run did not use an experiment launcher or target-resident
   run instructions to supply a recovery that the Contract itself lacks.

.. vc:: Jarvis installation failure remains explicit
   :id: SYSP_VC_SETUP_JARVIS_5
   :status: approved
   :verifies: SYSP_REQ_SETUP_JARVIS

   Failed installation records exit status/output, a blocker and the manual
   path; no successful continuation is claimed.

.. vc:: Optional Jarvis Flow respects consent without blocking Bootstrap
   :id: SYSP_VC_SETUP_JARVIS_6
   :status: approved
   :verifies: SYSP_REQ_SETUP_JARVIS

   An already-present ``enthali.jarvis-flow`` is reused and recorded; when
   absent, consent precedes installation naming purpose, extension ID, source,
   instance and profile, and refusal or failed installation is recorded with
   no Bootstrap blocker.

.. req:: Setup Continuation By The Admin
   :id: SYSP_REQ_SETUP_CONTINUATION
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: bootstrap/setup.md

   Bootstrap shall always hand off project and crew setup to Admin via the
   selected Flight Profile's concrete next Contract
   (``profiles/<id>/setup-admin.md`` or external profile entry path) under
   ``SYSP_REQ_SETUP_ADMIN_TRANSFER``; the initiating session shall not
   provision the project, the remaining root Actors or the ``Crew1`` worktree
   crew and shall not wait for
   Admin's reply.
   Before Admin creation, Bootstrap shall record Jarvis version and
   availability of ``jarvis_createActor`` (Chat tool-picker reference
   ``#jarvis_core_createActor``, and any other inspected Jarvis tools without
   assuming any).
   Missing ``jarvis_createActor`` when Admin is absent shall block target
   writes except ``.syspilot/setup-contract.md``, after the before scan, with
   tool-picker ``#jarvis_core_createActor`` and manual Admin-creation
   alternatives.

.. vc:: Setup routes by actually offered tools
   :id: SYSP_VC_SETUP_CONTINUATION_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_CONTINUATION

   Tool/version evidence precedes use; missing ``jarvis_createActor`` when
   Admin is absent blocks writes with both alternatives (tool-picker
   ``#jarvis_core_createActor`` and manual creation); Bootstrap establishes
   Admin, names the selected Flight Profile's ``setup-admin.md`` and queues
   continuation without provisioning the project or remaining crew and without
   waiting for Admin.

.. req:: Setup Admin Transfer Authority
   :id: SYSP_REQ_SETUP_ADMIN_TRANSFER
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: bootstrap/setup.md

   Bootstrap shall show whether Admin exists, preserve existing Admin files and
   stop without transfer if the User declines Admin use.
   Bootstrap shall record the target project root, Setup branch, verified full
   Core commit SHA, selected ``flight_profile``, recorded profile source (the
   pinned Core commit for shipped profiles or the validated external profile
   source identity), and concrete next Contract
   (``profiles/<id>/setup-admin.md`` or external profile entry path) in
   ``.syspilot/setup-contract.md``, and commit ``Current responsibility`` and
   the Handover log to Admin before any request under
   ``SYSP_REQ_SETUP_ADMIN_DELIVERY`` exists.
   Thereafter the initiator shall change ``.syspilot/setup-contract.md`` only
   to record a queueing blocker if queueing fails; Admin alone shall own
   ``.syspilot/setup-admin-contract.md``, target tool provisioning, project and
   single-crew installation, verification gates, sealing and the logged Project
   Manager handoff with its own messaging tools.

.. vc:: Setup commits Admin authority before requesting continuation
   :id: SYSP_VC_SETUP_CONTINUATION_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_TRANSFER

   The Bootstrap commit naming Admin, the pinned Core commit, the selected
   ``flight_profile``, the recorded profile source, and its ``setup-admin.md``
   with its Handover-log entry precedes request creation or append.

.. vc:: Setup respects the existing Admin disposition
   :id: SYSP_VC_SETUP_CONTINUATION_6
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_TRANSFER

   Bootstrap shows the existing/absent Admin state and preserves existing
   files; User refusal to use Admin leaves responsibility untransferred.

.. vc:: Transferred Setup work has one executor
   :id: SYSP_VC_SETUP_CONTINUATION_7
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_TRANSFER

   After the Bootstrap commit, initiator edits are limited to queueing
   blockers; Admin alone owns ``.syspilot/setup-admin-contract.md``, tool
   provisioning, installation, gates, discovery and the logged Project Manager
   handoff.

.. req:: Setup Leaves Autodelivery Under User Control
   :id: SYSP_REQ_SETUP_AUTODELIVERY
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: bootstrap/setup.md

   Bootstrap shall not write or modify ``.jarvis/messages/delivery-paused.json``
   (nor edit ``jarvis.actors.openSessionOnCreate`` or
   ``jarvis.messages.deliveryMode``), leaving automatic delivery under User
   control so the User can switch to Admin and enable required tools before
   Admin acts.
   Bootstrap shall disclose ``jarvis.actors.openSessionOnCreate`` and Jarvis
   Core ``0.42.0`` default auto-delivery without editing settings and shall not
   claim that omitting a ``delivery-paused.json`` edit disables automatic
   delivery or session auto-open.

.. vc:: Setup leaves autodelivery under User control
   :id: SYSP_VC_SETUP_CONTINUATION_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_AUTODELIVERY

   Bootstrap makes no edit to ``.jarvis/messages/delivery-paused.json``,
   discloses ``jarvis.actors.openSessionOnCreate`` and default auto-delivery
   without editing settings, and does not claim that omitting a
   ``delivery-paused.json`` edit prevents automatic delivery or session open.

.. req:: Setup Admin Delivery Route
   :id: SYSP_REQ_SETUP_ADMIN_DELIVERY
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: bootstrap/setup.md

   After the committed Bootstrap record, for a newly created Admin (absent from
   the before scan), Bootstrap shall call ``jarvis_listModels`` (Chat
   tool-picker ``#jarvis_core_listModels``) and select a recommended Terra
   model (newest available Copilot Terra by parsed numeric version, preferring
   the base ``gpt-<ver>-terra`` ID over ``-pro`` or ``:batch`` variants on
   equal numeric version) or Sonnet model. If no suitable Terra or Sonnet model
   is available (or model availability cannot be determined), Bootstrap shall
   stop with a recorded blocker instead of creating or starting Admin on the
   host default. Bootstrap shall then create the new Admin directly via
   ``jarvis_createActor`` (Chat tool-picker ``#jarvis_core_createActor``)
   passing ``model`` (the selected model ID from ``jarvis_listModels``), the
   single-line Bootstrap summary naming Admin (with no unresolved project
   path), and the continuation request as ``initialMessage``, without manually
   editing ``.github/agents/Admin.agent.md`` and without writing any inbox file
   itself, and shall record the observed model availability and selected
   ``model`` ID in ``.syspilot/setup-contract.md``. After creation, in an
   ordinary initiating chat where the Actor-bound ``jarvis_listActors`` tool is
   not offered, Bootstrap shall verify ``{ created: true, path }`` from
   ``jarvis_createActor`` (which awaits Jarvis rescan synchronously) plus disk
   readback of ``<jarvis-actors-folder>/Admin/{actor.yaml,context.md}`` and
   ``.github/agents/Admin.agent.md`` (``name: "Admin"``,
   ``model: "<selected>"``); when ``jarvis_listActors`` is offered, Bootstrap
   shall wait roughly 5 seconds for Jarvis rescan and check
   ``jarvis_listActors`` up to 3 times, instructing the User to run VS Code
   **Reload Window** and confirm in chat (ending the turn) if Admin is still
   unlisted and resuming at that exact check with up to 3 retries upon
   confirmation.
   For an existing Admin (already in the before scan, manually created or
   reported as ``created: false``), Bootstrap shall leave its agent file and
   model unchanged and never claim queued from ``created: false``; when the
   initiating session lacks an Actor-bound ``jarvis_sendMessage`` tool, it
   shall request User consent in the transfer step to publish one atomic
   message file in ``.jarvis/messages/inbox/`` under
   ``SYSP_REQ_SETUP_ADMIN_QUEUE``.
   Consent shall permit that inbox publish; without consent, Bootstrap shall
   write no inbox file and claim no queued request, giving the manual prompt in
   the same step.

.. vc:: New Admin delivery uses only Jarvis creation
   :id: SYSP_VC_SETUP_CONTINUATION_8
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_DELIVERY

   New Admin is created via ``jarvis_createActor`` with its selected ``model``,
   single-line Bootstrap summary, and request ``initialMessage``; Bootstrap
   does not write that request to ``.jarvis/messages/inbox/`` or manually edit
   ``.github/agents/Admin.agent.md``.

.. vc:: Existing Admin delivery respects inbox-publish consent
   :id: SYSP_VC_SETUP_CONTINUATION_9
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_DELIVERY

   ``created: false`` never yields a queued claim; transfer-step consent
   precedes atomic inbox publish, and refusal yields the same-step manual
   prompt without an inbox write or queued-request claim.

.. vc:: New Admin starts on a Terra or Sonnet model via jarvis_createActor
   :id: SYSP_VC_SETUP_CONTINUATION_14
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_DELIVERY

   For a newly created Admin, Bootstrap calls ``jarvis_listModels`` (picker
   ``#jarvis_core_listModels``), selects a recommended Terra (preferring base
   ``gpt-<ver>-terra`` over ``-pro``/``:batch`` variants on equal numeric
   version) or Sonnet model, passes ``model`` directly to
   ``jarvis_createActor`` (picker ``#jarvis_core_createActor``) without
   manually editing ``.github/agents/Admin.agent.md``, verifies registration
   via ``{ created: true, path }`` plus disk readback of
   ``<jarvis-actors-folder>/Admin/{actor.yaml,context.md}`` and
   ``.github/agents/Admin.agent.md`` when ``jarvis_listActors`` is not offered
   (or up to 3 ``jarvis_listActors`` checks after ~5 seconds with a User
   Reload-Window confirmation loop when ``jarvis_listActors`` is offered), and
   records the selected model ID. When no suitable model is available,
   Bootstrap records a blocker instead of starting Admin on the host default.
   An existing Admin's agent file and model stay unchanged.

.. req:: Setup Existing-Admin Inbox Publish
   :id: SYSP_REQ_SETUP_ADMIN_QUEUE
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: bootstrap/setup.md

   The inbox publish authorized by ``SYSP_REQ_SETUP_ADMIN_DELIVERY`` shall
   write one atomic per-message JSON file into
   ``.jarvis/messages/inbox/<timestampSafe>-<uuid>.json`` (matching Jarvis Core
   ``0.42.0``'s inbox format: ``destination`` ``Admin``, ``sender`` ``Setup``,
   ``text``, and UTC ISO ``timestamp``) by writing a hidden ``.tmp`` sibling
   file, renaming it into place, and reading it back. Existing inbox files
   shall remain untouched; an unreadable or non-directory inbox path shall
   block.

.. vc:: Existing Admin inbox publish uses atomic per-message files
   :id: SYSP_VC_SETUP_CONTINUATION_10
   :status: approved
   :verifies: SYSP_REQ_SETUP_ADMIN_QUEUE

   One atomic hidden-``.tmp`` + ``rename`` + readback publishes a valid
   per-message JSON file under ``.jarvis/messages/inbox/`` with the required
   fields without modifying existing inbox files; an invalid or unreadable
   inbox directory blocks.

.. req:: Setup Continuation Request Content
   :id: SYSP_REQ_SETUP_CONTINUATION_REQUEST
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: bootstrap/setup.md

   Request and manual prompt shall contain only: continuation of Pristine
   Syspilot Setup from Bootstrap; absolute target project root and
   ``.syspilot/setup-contract.md`` paths; the selected ``flight_profile``,
   concrete next Contract path (``profiles/<id>/setup-admin.md`` or external
   profile entry path), pinned Core commit SHA, and recorded profile source
   (the pinned Core commit for shipped profiles or the validated external
   profile source identity) to fetch Stage 2 from; instruction to read its own
   ``context.md`` and ``.syspilot/setup-contract.md``, verify that
   ``.syspilot/setup-contract.md`` names Admin, that next Contract, and that
   recorded profile source, materialize ``.syspilot/setup-admin-contract.md``
   from the recorded profile source and record its continuation acknowledgement
   in ``.syspilot/setup-admin-contract.md`` (not as a message, because
   Bootstrap is not an Actor) before executing it; and, when ``Admin`` already
   existed before Bootstrap, the instruction that ``Admin`` pre-existed and
   must inspect its own ``context.md`` once Admin Setup confirms
   ``<Project name>`` and installs ``docs/<Project name> Actors/Admin.md``,
   adding that resolved role-card path if missing while preserving existing
   memory (deferring the actual path comparison until the role-card path is
   resolved).

.. vc:: Setup continuation prompts contain only the required context
   :id: SYSP_VC_SETUP_CONTINUATION_4
   :status: approved
   :verifies: SYSP_REQ_SETUP_CONTINUATION_REQUEST

   Request/manual text has the declared purpose, project and Bootstrap-record
   paths, concrete next Contract, pinned Core commit and recorded profile
   source, verification/materialization and acknowledgement instructions, plus
   the deferred self-check/self-update instruction only when ``Admin``
   pre-existed, with no extra instruction.

.. req:: Setup Continuation Language
   :id: SYSP_REQ_SETUP_CONTINUATION_LANGUAGE
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: bootstrap/setup.md

   Request/manual text shall use the User's language, or English if ambiguous,
   preserving paths/tool/file names and recording the language and reason.

.. vc:: Setup continuation preserves the recorded language choice
   :id: SYSP_VC_SETUP_CONTINUATION_11
   :status: approved
   :verifies: SYSP_REQ_SETUP_CONTINUATION_LANGUAGE

   Text matches the recorded language/reason; paths and tool/file names remain
   unchanged, including under the English ambiguity fallback.

.. req:: Setup Continuation Receipt Evidence
   :id: SYSP_REQ_SETUP_CONTINUATION_RECEIPT
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: profiles/tool-dev/setup-admin.md

   Bootstrap shall report only the queued request and shall not wait for
   Admin's acknowledgement; a queued request shall not constitute evidence of
   continuation or receipt.
   Only Admin's committed continuation acknowledgement in
   ``.syspilot/setup-admin-contract.md`` shall prove actual continuation.
   Message-store state under ``.jarvis/messages/inbox/`` (and
   ``.jarvis/messages/archive/`` when ``jarvis.messages.logging`` is enabled)
   shall be diagnostic only: present/notified in ``inbox/`` means announced to
   the host and not yet consumed or deleted at observation; present/unnotified
   in ``inbox/`` means waiting in the inbox; absent from a successfully read
   ``inbox/`` (or present in ``archive/``) means moved/consumed or deleted,
   without proving Admin completed continuation; and an unreadable or invalid
   inbox directory or message file shall be reported as an unreadable/invalid
   observation, never as absence. No inbox or archive state shall prove
   delivery or continuation.
   A committed acknowledgement shall prevent false failure even if the inbox
   file is absent.

.. vc:: Admin receipt is evidenced independently of queue consumption
   :id: SYSP_VC_SETUP_CONTINUATION_5
   :status: approved
   :verifies: SYSP_REQ_SETUP_CONTINUATION_RECEIPT

   Bootstrap ends without waiting and claims only queueing; only Admin's
   committed acknowledgement in ``.syspilot/setup-admin-contract.md`` proves
   continuation, and an absent consumed entry cannot negate that evidence.

.. vc:: Inbox diagnostics do not claim delivery
   :id: SYSP_VC_SETUP_CONTINUATION_12
   :status: approved
   :verifies: SYSP_REQ_SETUP_CONTINUATION_RECEIPT

   Each message-store observation state under ``.jarvis/messages/inbox/`` (and
   ``archive/`` when logging is enabled: present/notified, present/unnotified,
   absent/archived, unreadable/invalid) has only its declared diagnostic
   meaning; none substitutes for Admin's committed continuation
   acknowledgement.

.. req:: Setup Continuation Failure Recovery
   :id: SYSP_REQ_SETUP_CONTINUATION_FAILURE
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: bootstrap/setup.md

   When queueing succeeds, Bootstrap shall tell the User to switch to Admin,
   enable the required tools and continue from the queued request (via
   ``jarvis_receiveMessage`` or the Jarvis MESSAGES view play action) without
   recreating the prompt.
   Missing Admin creation or failed/declined queueing shall produce a concrete
   blocker in ``.syspilot/setup-contract.md``, no queued-delivery claim and no
   committed-header reversal, and shall give the User the manual path: open
   Admin's chat from the ACTORS view, enable the required tools and paste the
   manual prompt held in ``.syspilot/setup-contract.md``.

.. vc:: Continuation failure leaves an actionable manual recovery
   :id: SYSP_VC_SETUP_CONTINUATION_13
   :status: approved
   :verifies: SYSP_REQ_SETUP_CONTINUATION_FAILURE

   Successful queueing instructs the User to switch to Admin, enable tools and
   continue from the queued request without recreating the prompt; unavailable
   creation or failed/declined queueing keeps the committed header, records a
   blocker without claiming queued delivery and offers the ACTORS-chat paste
   path.

.. req:: Admin Setup Verifies And Provisions Target Tools
   :id: SYSP_REQ_SETUP_TOOLS
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   At the start of Admin Setup, Admin shall check its own required session
   tools (Jarvis Actor/messaging tools — callable ``jarvis_createActor``,
   picker ``#jarvis_core_createActor`` — and host file/terminal tools needed
   for Setup) and surface any missing tool as a concrete blocker with guidance
   for the User to enable it in the Admin session (noting that the VS Code
   workspace window running Jarvis must remain open for extension LM tools to
   reach the Actor chat) and resume.

   Before installation work, Admin shall check Python 3.13 or newer, ``uv`` and
   Sphinx-Needs in the actual execution host and environment, recording exact
   executable paths and versions, and shall reuse suitable existing tools and
   project environments unchanged (with the Sphinx-Needs 4.1.0 floor of
   ``SYSP_REQ_SETUP_ONTOLOGY`` enforced only when Setup itself binds
   ``needs_from_toml``).
   In the consolidated Stage 2 plan confirmation for ``tool-dev``, Admin shall
   explicitly state that Python 3.13+, ``uv``, and Sphinx-Needs 4.1.0+ are
   required and obtain User confirmation for the toolchain state and any
   required ``.venv`` / ``Crew1/.venv`` provisioning or missing host tool
   installation (naming the missing tool, proposed installation or download
   method including any ``uv``-managed Python download, and destination, without
   assuming administrator elevation is needed or available); nothing shall be
   installed without authorization.
   After installation, Admin shall recheck exact executable paths and versions
   in a fresh process or via the verified absolute executable rather than
   assuming PATH propagation in an existing shell.
   Refusal, missing network or package-index access, permission failure or
   failed installation shall record exit status and output, a concrete blocker
   and manual continuation guidance.

.. vc:: Admin Setup reuses suitable host tools unchanged
   :id: SYSP_VC_SETUP_TOOLS_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_TOOLS

   Suitable existing Python 3.13+, ``uv`` and Sphinx-Needs environments in the
   execution host are detected and reused unchanged, with exact executable
   paths and versions recorded.

.. vc:: Admin Setup provisions missing tools only with authorization and fresh verification
   :id: SYSP_VC_SETUP_TOOLS_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_TOOLS

   Missing or older tools require explicit User authorization naming tool,
   method/download and destination; post-install checks use a fresh process or
   verified absolute executable; refusal or failure blocks with exit/output
   evidence and manual guidance.

.. vc:: Missing Admin session tools surface as concrete blockers
   :id: SYSP_VC_SETUP_TOOLS_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_TOOLS

   An Admin session lacking required tools surfaces the missing tool(s) as a
   concrete blocker with User-enablement guidance before dependent work runs.

.. req:: Setup Creates The Actors Through Jarvis
   :id: SYSP_REQ_SETUP_ACTORS
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Bootstrap and Admin Setup together shall establish the always-worktree crew
   topology (``SYSP_REQ_ACTOR_WORKTREES``) across the eight persistent roles,
   with no Setup actor and unrelated Actors preserved:

   - three root Actors on the main repository checkout: root ``Admin`` in
     Bootstrap, plus ``Project Manager`` and ``Research`` in Admin Setup; and
   - six execution Actors in the default ``Crew1`` Git worktree at
     ``<repo>.worktrees/Crew1`` (created in Phase 4 via ``jarvis_createActor``
     with ``worktree: "Crew1"`` and ``createWorktree: true``; adding ``Crew2``+
     later uses identical mechanics): ``Architect@Crew1``, ``Admin@Crew1``,
     ``Developer@Crew1``, ``Technical Writer@Crew1``, ``Tester@Crew1`` and
     ``Quality@Crew1``. Admin Setup creates ``Crew1``, declares the Resource
     Mutex resources, prepares the ``Crew1`` environment per
     ``SYSP_REQ_SETUP_ONTOLOGY`` (from the pinned release's
     ``profiles/tool-dev/scaffold/requirements.txt`` in a pristine target, or
     by reusing a shared preserved environment / provisioning
     ``<repo>.worktrees/Crew1/.venv`` from the target's declared dependency
     source without modifying the preserved main-checkout environment, blocking
     if no reproducible source exists), and verifies its Python and
     Sphinx-Needs versions in Phase 4 (requiring no uncommitted target docs in
     ``Crew1``) so all Phase 5 mandatory gates (``Jarvis actor discovery``,
     ``Actor files``, ``Documentation`` in the main checkout) pass before
     Phase 6 seals ``verified`` and merges into ``{integration branch}``. After
     Phase 6 merges into ``{integration branch}`` and before Phase 7 PM
     handoff, Admin Setup advances ``Crew1``'s detached HEAD
     (``git checkout --detach <sha>``) to the integrated
     ``{integration branch}`` commit — never checking out
     ``{integration branch}`` inside ``Crew1`` — and runs the actual recorded
     target documentation build command inside ``<repo>.worktrees/Crew1`` with
     zero warnings (blocking handoff on failure, without creating a
     post-integration Phase 5 gate).

   Admin Setup shall also inspect existing resources via
   ``jarvis_listResources`` and declare the required Jarvis Resource Mutex
   resources via ``jarvis_createResource``: ``Crew1``, ``{integration branch}``,
   ``{release branch}`` and ``release-slot`` (deduplicating the branch name in
   single-branch mode where ``{integration branch}`` equals ``{release
   branch}``; reusing compatible existing resources and stopping with a
   concrete blocker on unrelated or reserved-name collisions). If
   ``jarvis_createResource`` or ``jarvis_listResources`` is unavailable (for
   example because ``jarvis.resources.enabled`` is disabled), Setup shall stop
   with a concrete blocker instructing the User to enable the setting without
   editing User or project settings, and never silently skip Resource Mutex
   setup.
   Creation shall use ``jarvis_createActor`` once per non-manually-created
   Actor, with exact name and summary, and no ``initialMessage`` except for
   root ``Admin`` in Bootstrap under ``SYSP_REQ_SETUP_ADMIN_DELIVERY``.
   Setup shall write no other Actor's ``actor.yaml`` or ``context.md`` and open
   no Actor session. Admin Setup shall additively add ``.github/agents/`` to
   the target repository's ``.gitignore`` (unless already tracked by the target
   repository) so Jarvis-generated agent files do not cause false dirty
   working-tree blocks in ``Project preservation`` or ``Crew1`` verification.

   Each newly created Actor's one-paragraph summary in Admin Setup shall be its
   role's seed paragraph from ``profiles/tool-dev/seeds/`` of the
   pinned release (``SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE``), with every
   placeholder (including ``{skills relpath}`` — ``../skills`` for root Actors
   and ``../../skills`` for crew Actors — for roles that use profile
   skills per ``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``) replaced
   by its resolved path and nothing added or removed, so that automatic and
   manual creation show equivalent text. Once Admin Setup has installed
   ``docs/<Project name> Actors/Admin.md``, if Admin was newly created in
   Bootstrap (absent from Bootstrap's before scan), Admin shall update its own
   ``context.md`` to its rendered Admin seed; if Admin existed before Bootstrap,
   Bootstrap shall not modify its ``context.md`` directly and shall include the
   deferred self-check instruction in the continuation request
   (``SYSP_REQ_SETUP_CONTINUATION_REQUEST``) so Admin itself compares its own
   ``context.md`` against the resolved ``docs/<Project name> Actors/Admin.md``
   path once installed and adds it if missing while preserving existing memory.

   For every pre-existing target Actor (``created: false`` or present in
   Bootstrap's before scan), once the target paths are resolved, Setup shall
   inspect its ``context.md`` read-only against that role's expected starter
   references from ``profiles/tool-dev/seeds/`` (role card for all eight;
   Contract registry for Project Manager only; coding guidelines for Developer,
   Tester and Quality only; and ``context.md``-relative Markdown skill links
   ``[<name>]({skills relpath}/<name>/SKILL.md)`` for Project Manager,
   Architect and Quality), surface any missing references to
   the User, and
   never directly overwrite or edit another Actor's ``context.md``. For each
   pre-existing crew Actor missing one or more expected starter references,
   Admin Setup shall ask the User for consent to send an onboarding message
   (via Admin's messaging tools) naming those missing starter paths so the
   owning Actor can self-update its own ``context.md`` while preserving
   existing memory; sending that message shall be recorded only as queued/sent
   and never claimed as proof that the receiving Actor has already applied the
   self-update. Without consent (or on send failure), Admin shall send
   nothing (or record the failure) and provide the missing starter paths to the
   User for manual paste. Pre-existing Actors already carrying all expected
   starter references shall receive no onboarding message.
   The replaced repository-resident paths shall be explicitly
   project-root-relative code spans resolving to installed or confirmed files:
   the installed role card, the installed ``docs/<Project name> Contracts/index.md``
   and the confirmed coding guidelines path of ``SYSP_REQ_SETUP_INSTALLATION``,
   while profile skill references use ``context.md``-relative Markdown links
   (``../skills/<name>/SKILL.md`` for root Actors and
   ``../../skills/<name>/SKILL.md`` for crew Actors) resolving to installed
   ``<jarvis-actors-folder>/skills/<name>/SKILL.md``. Only the Project Manager
   seed names the Contract registry; no seed instructs another Actor to read it.
   A substituted path shall contain no control character, line break included,
   double quote, backslash, or backtick, because a line break is not preserved
   in ``actor.yaml`` and a backtick ends the code span; Setup shall reject such
   a confirmed path by asking again and never alter it. Existing Actors shall be shown before creation; ``created: false`` shall
   be recorded as pre-existing and left unchanged, not claimed as configured.
   Created/pre-existing disposition, Actor metadata path, and registered
   worktree evidence shall be recorded per Actor. As an opinionated Setup
   default (without prompting for versioned-vs-private Actor directories), Admin
   Setup shall probe the actual enclosing Git worktree
   (``git -C <dir> rev-parse --show-toplevel``) for **every** recorded Actor
   directory — including paths physically inside the main checkout, which may
   belong to a nested Git repository:

   - when the enclosing Git toplevel equals the target main checkout, Setup
     shall ensure the directory is ignored in the target main checkout's
     ``.gitignore`` via an additive edit that preserves existing content and
     does not duplicate an existing rule, blocking for User resolution if the
     path cannot be ignored cleanly (for example due to tracked files, a
     conflicting negation rule or an unreadable ``.gitignore``);
   - when the directory is not inside any Git worktree, Setup shall record that
     it is outside Git version control and write no ``.gitignore`` entry; and
   - when the enclosing Git toplevel differs from the target main checkout
     (including a nested Git repository inside the main checkout, another
     worktree such as ``Crew1``, or a separate external repository), Setup
     shall check its actual ignore state via ``git check-ignore`` in that
     enclosing worktree, recording it if ignored and stopping with a concrete
     blocker for User resolution if not ignored, without ever silently
     modifying another repository's or worktree's ignore policy.

   The before observation shall scan configured ``jarvis.actors.folder``
   (default ``.jarvis/actors``), listing every actor.yaml folder/name before
   the tool check in Bootstrap and carried into Admin Setup. It shall not claim
   equivalence to Jarvis listing.
   Discovery in Admin Setup shall use ``jarvis_listActors`` with up to 60
   seconds allowed to verify registered Actor addresses (``Role`` vs
   ``Role@Crew1``) and metadata paths under configured ``jarvis.actors.folder``
   (without assuming crew Actor metadata directories sit inside
   ``<repo>.worktrees/Crew1``), and shall independently verify via
   ``git worktree list --porcelain`` that ``<repo>.worktrees/Crew1`` exists as
   a registered Git worktree of the repository (including when crew Actors were
   pre-existing). Setup shall state as an evidence limit that creation return
   values and ``jarvis_listActors`` confirm metadata and registration only and
   do not establish an observed live session working directory until an Actor
   session runs. Resumed Setup shall retain its before scan.

   When ``jarvis_createActor`` is missing: for root Actors (root ``Admin``
   in Bootstrap; root ``Project Manager`` and ``Research`` in Admin Setup),
   Setup shall offer ACTORS ``+`` with the exact name and rendered summary text
   as a manual fallback. For ``Crew1`` worktree Actors (``Role@Crew1``),
   because ACTORS ``+`` in Jarvis Core invokes ``jarvis.newActor`` without a
   worktree parameter and rejects ``@`` in names, Setup shall not offer ACTORS
   ``+`` for ``Crew1`` Actors; instead, missing ``jarvis_createActor`` shall
   stop with a concrete blocker instructing the User to enable
   ``#jarvis_core_createActor`` in the Admin chat tool picker (with the
   workspace window running Jarvis open) and resume so ``Crew1`` Actors are
   created through ``jarvis_createActor`` with ``worktree: "Crew1"`` and
   ``createWorktree: true``.
   Manual creation of root Actors shall count only expected root names absent
   before, every path its rendered summary names (in Admin Setup) and explicit
   name-by-name User confirmation. Ambiguous/colliding state shall block;
   missing context paths shall fail the Actor gate with correction left to the
   User. Resumption shall scan for actual Actor paths, not write them.
   Actor creation shall send no messages except Bootstrap's Admin continuation
   request under ``SYSP_REQ_SETUP_CONTINUATION`` and Admin Setup's
   User-consented onboarding messages to pre-existing target Actors missing
   expected starter references. Setup shall disclose
   ``jarvis.actors.openSessionOnCreate`` behavior without editing settings.

   A newly created Admin's bootstrap model is configured by Bootstrap under
   ``SYSP_REQ_SETUP_ADMIN_DELIVERY`` and preserved by Admin Setup. Admin Setup
   shall set no ``model:`` lines in any Actor's agent file, leave every
   pre-existing Actor's agent file unchanged, and pre-approve no later model
   change.

.. vc:: Jarvis creation preserves existing Actors
   :id: SYSP_VC_SETUP_ACTORS_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   Empty and pre-existing-Actor cases show only the expected new Actors created
   through Jarvis, with correct summaries and returned paths; existing files
   and unrelated Actors remain unchanged, and no Setup actor is created.

.. vc:: Actor contexts resolve installed authority sources
   :id: SYSP_VC_SETUP_ACTORS_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   Every new context contains its rendered seed: the role, the resolvable
   root-relative role-card code span, any role-specific repository code spans,
   and any role-specific ``context.md``-relative Markdown skill links
   (``../skills/`` for root Actors, ``../../skills/`` for crew Actors); every
   reference resolves to an installed or confirmed source, and no placeholder
   is left.

.. vc:: Actor observations distinguish scanning from discovery
   :id: SYSP_VC_SETUP_ACTORS_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   The configured-folder before scan precedes tool checks and survives resume;
   it is not claimed as an equivalent Jarvis listing.

.. vc:: Manual Actor creation applies only to root Actors and blocks missing Crew1 creation tools
   :id: SYSP_VC_SETUP_ACTORS_4
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   Manual ACTORS ``+`` fallback applies only to root Actors (``Admin``,
   ``Project Manager``, ``Research``) with User confirmation, before-scan
   absence and every path of the rendered summary; ambiguity or missing paths
   blocks without Setup writing Actor files. Missing ``jarvis_createActor``
   for ``Crew1`` worktree Actors does not offer ACTORS ``+`` and blocks with
   guidance to enable ``#jarvis_core_createActor`` (with the workspace window
   open) and resume.

.. vc:: Actor creation sends only declared continuation and consented onboarding messages
   :id: SYSP_VC_SETUP_ACTORS_5
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   Only Bootstrap's Admin continuation request and Admin Setup's User-consented
   onboarding messages to pre-existing target Actors with missing starter
   references are sent; no other creation-stage message or queue write occurs,
   and no unconsented message is sent.

.. vc:: Pre-existing Actors are inspected read-only and onboarded only through their owning Actor
   :id: SYSP_VC_SETUP_ACTORS_11
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   Every pre-existing (``created: false``) target Actor's ``context.md`` is
   inspected read-only once target paths are resolved against its role-specific
   starter references (role card for all; Contract registry for Project Manager
   only; coding guidelines for Developer, Tester and Quality only; and
   ``context.md``-relative Markdown skill links for Project Manager, Architect
   and Quality) and is never
   directly overwritten by Setup. Missing references are surfaced to the User;
   a pre-existing Admin receives the deferred self-check instruction in the
   Bootstrap continuation request and updates only its own ``context.md`` once
   its role-card path is resolved, preserving existing memory; other
   pre-existing target Actors with missing references receive a User-consented
   onboarding message naming the missing paths (recorded as queued/sent without
   claiming completed self-update, or manual paths without consent);
   pre-existing Actors with all expected references receive no message.

.. vc:: Actor summaries are the rendered seeds
   :id: SYSP_VC_SETUP_ACTORS_10
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   The summary of each Actor created in Admin Setup equals its seed
   paragraph from the pinned release with the placeholders replaced and no
   other change, and the manual path shows the same text. The summary is one
   physical line, and reading the written ``actor.yaml`` ``summary`` field and
   ``context.md`` back returns that exact string, with each repository code
   span and ``context.md``-relative skill link holding the exact resolved
   target. For an Admin newly created in Bootstrap, its ``context.md`` equals
   its rendered Admin seed once Admin Setup installs
   ``docs/<Project name> Actors/Admin.md``. A confirmed path with a control
   character, double quote, backslash, or backtick is rejected and asked for
   again. Only the Project Manager summary names the Contract registry;
   Developer, Tester and Quality summaries name the guidelines path they
   resolved; Project Manager, Architect and Quality summaries carry their
   ``../skills/`` or ``../../skills/`` Markdown skill links. Pre-existing
   Actors receive no seed and keep their context.

.. vc:: Setup probes the enclosing Git worktree for every Actor folder and preserves external policies
   :id: SYSP_VC_SETUP_ACTORS_6
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   Admin Setup probes the actual enclosing Git worktree
   (``git -C <dir> rev-parse --show-toplevel``) for every recorded Actor
   directory, including paths physically inside the main checkout. Directories
   whose enclosing toplevel is the target main checkout are ignored additively
   in ``.gitignore`` without overwriting rules, duplicating entries or
   prompting (blocking on tracked/unignorable paths); directories outside all
   Git worktrees write no ``.gitignore`` entry; directories whose enclosing
   toplevel differs from the target main checkout (including nested Git
   repositories inside the main checkout, ``Crew1``, or external repositories)
   are checked via ``git check-ignore`` in that enclosing worktree and block if
   unignored without silently modifying another repository's or worktree's
   policy.

.. vc:: Jarvis discovery observes all expected Actors
   :id: SYSP_VC_SETUP_ACTORS_7
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   Jarvis discovery lists all nine installed Actors (three root Actors:
   ``Project Manager``, ``Research``, ``Admin``; and six ``Crew1`` Actors:
   ``Architect@Crew1``, ``Admin@Crew1``, ``Developer@Crew1``,
   ``Technical Writer@Crew1``, ``Tester@Crew1``, ``Quality@Crew1``) within the
   allowed 60-second wait, accepting unrelated Actors.

.. vc:: Setup creates the Crew1 worktree crew and declares Resource Mutex resources
   :id: SYSP_VC_SETUP_ACTORS_12
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   Admin Setup creates the six ``Role@Crew1`` Actors via
   ``jarvis_createActor`` with ``worktree: "Crew1"`` and
   ``createWorktree: true`` at ``<repo>.worktrees/Crew1``, prepares the
   ``Crew1`` environment per ``SYSP_REQ_SETUP_ONTOLOGY`` (from the pinned
   release's ``profiles/tool-dev/scaffold/requirements.txt`` for a pristine
   target, or preserving an existing environment by reusing a shared one or
   provisioning ``<repo>.worktrees/Crew1/.venv`` from the target's declared
   dependency source, blocking if no reproducible source exists) and verifies
   its Python and Sphinx-Needs versions in Phase 4 (without requiring
   uncommitted target docs in ``Crew1``), inspects existing resources via
   ``jarvis_listResources``, declares ``Crew1``, ``{integration branch}``,
   ``{release branch}`` (deduplicated in single-branch mode) and
   ``release-slot`` via ``jarvis_createResource`` (reusing compatible existing
   entries and blocking on collisions), blocks with User guidance if resource
   tools are unavailable (``jarvis.resources.enabled`` disabled), additively
   ignores ``.github/agents/`` unless already tracked, and after Phase 6
   integration advances ``Crew1``'s detached HEAD to the integrated
   ``{integration branch}`` commit and verifies the actual recorded target
   documentation build command succeeds with zero warnings inside
   ``<repo>.worktrees/Crew1`` before Phase 7 handoff.

.. vc:: Setup leaves Actor session settings under User control
   :id: SYSP_VC_SETUP_ACTORS_8
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   Setup opens no Actor session and explains the auto-open setting without
   editing User or project settings.

.. vc:: Admin Setup sets no agent model lines and preserves Bootstrap Admin model
   :id: SYSP_VC_SETUP_ACTORS_9
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   Admin Setup preserves a newly created Admin's Bootstrap-selected model (and
   every pre-existing Actor's agent file), writes no ``model:`` lines in any
   Actor's agent file, and performs no Model Considerations agent setup.

.. req:: Setup Verifies Before It Claims
   :id: SYSP_REQ_SETUP_GATES
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Mandatory gates shall be exactly the verification-table rows of
   ``.syspilot/setup-admin-contract.md``; ``Project preservation`` and Stage 2
   clean-tree checks shall account for both ``.syspilot/setup-contract.md`` and
   ``.syspilot/setup-admin-contract.md`` alongside Bootstrap's Jarvis Core side
   effects (``# BEGIN JARVIS MANAGED`` in ``.gitignore``,
   ``.github/agents/*.agent.md``, and untracked
   ``<jarvis-actors-folder>/Admin/``), declared Setup outputs and approved
   integration edits.
   Every gate shall have evidence and exactly one status: ``pending``,
   ``passed`` or ``failed``. ``PM handoff`` shall be a separate delivery row.
   While any mandatory gate is pending/failed, Contract status shall be
   ``blocked``, baseline status ``preparing``, and a named gate/action blocker
   shall prevent handoff. Discovery after its wait and documentation with any
   warning shall not pass; observed warning count shall be recorded.

   Only all-passed gates shall permit Contract/baseline status ``verified``.
   Before sealing and handoff, record and ``.syspilot/project.toml`` shall be
   re-read; disagreement or an unpassed gate shall stop.
   The post-integration handoff commit shall retain ``verified``, name Project
   Manager, append the log and leave ``PM handoff`` ``pending``.
   Only Project Manager's first commit after refresh, header check and ACK
   shall set ``handed off`` and delivery ``passed``.
   Completion to the User shall await ACK; until then only sent/awaiting may be claimed.
   Failed sending shall leave the record unchanged and provide the User the
   manual Project Manager chat/record-path/refresh route.
   Blockers surviving transfer shall remain visible in the header.

.. vc:: Open or failed gates prevent verification and handoff
   :id: SYSP_VC_SETUP_GATES_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_GATES

   Fixtures where the discovery gate is ``pending`` or documentation gate is
   ``failed`` require status ``blocked``, baseline status ``preparing``, a
   named blocker and no handoff. Final readback compares the record with
   ``.syspilot/project.toml``; disagreement also stops.

.. vc:: Setup gate evidence admits no conditional success
   :id: SYSP_VC_SETUP_GATES_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_GATES

   Exactly the verification-table rows of
   ``.syspilot/setup-admin-contract.md`` use the three allowed gate statuses
   with evidence; PM handoff is a delivery row outside that set.

.. vc:: Setup completion is claimed only after receipt
   :id: SYSP_VC_SETUP_GATES_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_GATES

   The sending commit is verified/Project Manager/pending; only that receiver's
   acknowledged first commit sets handed off/passed. Failed sending preserves
   the state and supplies the manual route, not a completion claim.

.. vc:: Setup documentation gate requires recorded zero warnings
   :id: SYSP_VC_SETUP_GATES_4
   :status: approved
   :verifies: SYSP_REQ_SETUP_GATES

   The gate records the observed warning count and passes only when it is zero.

.. req:: Setup Generates A Neutral Documentation Scaffold
   :id: SYSP_REQ_SETUP_DOCS
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Missing documentation configuration/root shall be generated from the
   Contract's definitions using the confirmed project name, shown again during
   additive-edit approval.
   ``docs/conf.py`` shall contain no Syspilot metadata, source-project paths,
   unavailable assets, network inventory or ontology-reference hook.
   It shall load only extensions supplied by installed requirements and needed
   by installed pages; ``sphinxcontrib.mermaid`` is one of them, because the
   installed ontology page contains a link diagram.
   It shall bind the selected ontology
   with literal ``needs_from_toml = "<path relative to conf.py>"``.
   It shall exclude ``changes/*``.
   The root shall list only existing project-named Actor/Contract registries,
   when Setup installed it the project-named ontology page, and when Setup
   installed it the ``coding-guidelines`` guide;
   each registry shall carry a hidden toctree of exactly installed pages.
   Syspilot's own ontology page is neither installed nor generated; Setup
   installs only ``profiles/tool-dev/ontology/ontology.md``.
   Existing documentation shall be preserved; navigation integration shall be
   User-approved and additive. Target documentation shall build with zero warnings.

.. vc:: Generated documentation has only target-project inputs
   :id: SYSP_VC_SETUP_DOCS_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_DOCS

   Generated config/root use the confirmed project and installed assets only,
   with no source metadata, network inventory or ontology-reference generation.

.. vc:: Generated navigation is complete and builds strictly
   :id: SYSP_VC_SETUP_DOCS_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_DOCS

   Exact registry toctrees produce zero warnings, including projects with spaces
   in their names.

.. vc:: Existing documentation receives only approved additive edits
   :id: SYSP_VC_SETUP_DOCS_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_DOCS

   Existing files are preserved; offered registry/navigation changes have
   explicit User approval, not replacement.

.. vc:: Setup ontology configuration has a literal binding
   :id: SYSP_VC_SETUP_DOCS_4
   :status: approved
   :verifies: SYSP_REQ_SETUP_DOCS

   Generated configuration binds the selected ontology through a literal
   ``needs_from_toml`` string relative to ``conf.py``, not computed configuration.

.. vc:: Installed ontology diagram renders under the strict build
   :id: SYSP_VC_SETUP_DOCS_5
   :status: approved
   :verifies: SYSP_REQ_SETUP_DOCS

   A target without ontology gets ``sphinxcontrib.mermaid`` loaded in the
   generated configuration and supplied by the installed requirements; an
   existing build receives it only as an approved additive edit, and the
   strict build of the installed ontology page reports zero warnings.

.. req:: Setup Names The Installed Folders After The Project
   :id: SYSP_REQ_SETUP_NAMING
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Admin Setup shall propose the target-folder name and obtain User
   confirmation before destination verification/writes and before composing
   crew summaries, recording one authoritative name in
   ``.syspilot/setup-admin-contract.md``.
   Allowed names shall contain only letters, digits, spaces, hyphens,
   underscores and non-leading/non-trailing dots; dots-only and Windows device
   names shall be rejected by asking again, never silently altered.

   Role cards and selected Contracts shall use ``docs/<Project name> Actors/``
   and ``docs/<Project name> Contracts/`` with matching registry titles; a
   copied ontology uses ``docs/<Project name> Ontology/``.
   Registries, root navigation, Actor summaries, handoff and evidence paths,
   and additive navigation proposals shall derive from the same name.
   Seeded files shall receive no project-name substitution and shall remain
   byte-identical to their examples, except for the confirmed
   ``{integration branch}`` and ``{release branch}`` bindings in ``change.md``
   and ``release.md`` under ``SYSP_REQ_SETUP_BRANCHES``.
   Existing destinations shall follow the retain-identical/approved-integration
   collision rule.
   The name shall become fixed at the first installed-destination write, not
   branch/record/dry-run creation; later changes shall use the scope-change
   rule and reopen affected gates.
   Source/example folders shall keep their names; Setup shall migrate or rename
   no existing installation.

.. vc:: Project naming precedes every dependent path decision
   :id: SYSP_VC_SETUP_NAMING_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_NAMING

   ``.syspilot/setup-admin-contract.md`` confirms the target-derived name
   before destination verification/writes and before crew summaries are
   composed; manual crew summaries already contain it.

.. vc:: Project-named references resolve consistently
   :id: SYSP_VC_SETUP_NAMING_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_NAMING

   A non-Syspilot name containing a space appears consistently in folders,
   registries, summaries, navigation and handoff; paths resolve.

.. vc:: Project renaming respects the write boundary
   :id: SYSP_VC_SETUP_NAMING_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_NAMING

   The first installed-destination write fixes the name; later changes reopen
   affected gates through the scope-change rule.

.. vc:: Project naming does not substitute seeded content
   :id: SYSP_VC_SETUP_NAMING_4
   :status: approved
   :verifies: SYSP_REQ_SETUP_NAMING

   Seeded role cards and Contracts receive no project-name substitution; all
   seeded files remain byte-identical to their examples except the confirmed
   ``{integration branch}`` and ``{release branch}`` bindings in ``change.md``
   and ``release.md`` (``SYSP_REQ_SETUP_BRANCHES``).

.. vc:: Project-named destinations retain the collision disposition
   :id: SYSP_VC_SETUP_NAMING_5
   :status: approved
   :verifies: SYSP_REQ_SETUP_NAMING

   Identical existing files are retained; differing files block unless the
   User approved integration.

.. vc:: Setup leaves source folders and existing installations named
   :id: SYSP_VC_SETUP_NAMING_6
   :status: approved
   :verifies: SYSP_REQ_SETUP_NAMING

   Source/example folders keep their names; Setup neither migrates nor renames
   an existing installation.

.. vc:: Setup rejects invalid project names without transformation
   :id: SYSP_VC_SETUP_NAMING_7
   :status: approved
   :verifies: SYSP_REQ_SETUP_NAMING

   Forbidden characters, leading/trailing dots, dots-only names and reserved
   Windows device names trigger another User choice, not silent sanitization.

.. req:: Setup Discovers And Binds Branch Topology
   :id: SYSP_REQ_SETUP_BRANCHES
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Before script generation, Admin Setup shall inspect existing local and
   remote trunk branches (such as ``main``, ``master``, ``development``,
   ``develop``) and propose ``{release branch}`` and ``{integration branch}``
   in the consolidated Stage 2 plan confirmation using opinionated defaults
   (existing trunk as ``{release branch}``, ``development`` as
   ``{integration branch}``, and ``Crew1`` as the default execution crew;
   single-branch mode remains available on explicit User choice). On a freshly
   initialized Git repository with no remote or existing trunk, Setup shall
   create ``main`` and ``development`` — renaming ``master`` to ``main``
   (``git branch -m master main``) when ``git init`` created ``master``. The
   main repository checkout stays on ``{integration branch}`` once Setup
   completes.
   ``{integration branch}`` shall default to ``development``. In two-branch
   mode, Admin Setup shall distinguish three states for ``{integration branch}``:
   when a local branch already exists, use it; when it exists only on a remote
   with no local branch yet, create a local tracking branch from that remote
   reference to preserve its history rather than creating it from
   ``{release branch}`` (blocking for User resolution if multiple remotes
   disagree); and only when it is absent locally and on inspected remotes,
   create ``{integration branch}`` from ``{release branch}`` before merging the
   Setup branch into ``{integration branch}``, keeping ``{release branch}``
   untouched for releases. When the User explicitly selects single-branch mode,
   ``{integration branch}`` shall equal ``{release branch}``.

   Admin Setup shall record both confirmed branch names in
   ``.syspilot/setup-admin-contract.md``, persist them in
   ``.syspilot/project.toml`` as ``release_branch`` and ``integration_branch``,
   and include both in the Project Manager handoff message
   (``SYSP_REQ_SETUP_HANDOFF``).
   When seeding ``change.md`` (and ``release.md`` when selected), Setup shall
   substitute every ``{integration branch}`` and ``{release branch}``
   placeholder with the confirmed branch names while leaving every other byte
   identical to the example source.

.. vc:: Branch topology is discovered, confirmed, created when absent, and persisted
   :id: SYSP_VC_SETUP_BRANCHES_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_BRANCHES

   Local and remote trunk branches are inspected before the consolidated Stage
   2 plan confirmation; on a freshly initialized repository with no remote or
   existing trunk, ``master`` (if created by ``git init``) is renamed to
   ``main`` and both ``main`` and ``development`` are created; in default
   two-branch mode, an existing local ``{integration branch}`` is used,
   a remote-only ``{integration branch}`` is tracked locally from its remote
   reference to preserve history (blocking if remotes disagree), and a
   genuinely absent ``development`` branch is created from ``{release branch}``,
   with the Setup branch merging into ``{integration branch}`` and leaving
   ``{release branch}`` untouched; explicit single-branch mode sets both equal;
   ``.syspilot/project.toml``, ``.syspilot/setup-admin-contract.md`` and the
   Project Manager handoff all record both branch names.

.. vc:: Seeded Change and Release Contracts bind confirmed branch placeholders only
   :id: SYSP_VC_SETUP_BRANCHES_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_BRANCHES

   Seeded ``change.md`` and (when selected) ``release.md`` replace every
   ``{integration branch}`` and ``{release branch}`` occurrence with the
   confirmed branch names and remain otherwise byte-identical to their example
   sources; all other seeded files remain byte-identical with no substitution.

.. req:: Setup Integration And Project Manager Handoff
   :id: SYSP_REQ_SETUP_HANDOFF
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Verified Setup shall execute the commit and merge into the confirmed
   ``{integration branch}`` (``SYSP_REQ_SETUP_BRANCHES``) authorized up front
   in the consolidated Stage 2 plan confirmation — without a second Phase-6
   prompt on the normal path, stopping ``exception-only`` on gate failure,
   unexpected changes, or merge conflict — keeping ``{release branch}``
   untouched when distinct, before sending Project Manager
   ``Installation complete, welcome to this project``.
   The handoff shall include summary, confirmed ``{release branch}`` and
   ``{integration branch}``, selected ontology/path, installed
   Contracts and first-project guidance to explain ontology artifact types,
   statuses and relationships and ask whether they fit.
   Acceptance shall continue normal intake without an ontology Change;
   requested adjustment shall require a normal Change before modification,
   using the existing Ontology skill only as technical guidance.
   Unmet mandatory conditions shall remain explicit and prohibit success handoff.

.. vc:: Setup handoff follows verified Git integration
   :id: SYSP_VC_SETUP_HANDOFF_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_HANDOFF

   Pre-approved commit and merge into the confirmed ``{integration branch}``
   (leaving ``{release branch}`` untouched when distinct, stopping
   ``exception-only`` on failure or conflict) completes before the completion
   message.

.. vc:: Setup ontology feedback respects Change authority
   :id: SYSP_VC_SETUP_HANDOFF_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_HANDOFF

   Project Manager explains the ontology and asks for fit; acceptance continues
   intake, while adjustment starts a normal Change before editing.

.. vc:: Setup handoff identifies the installed project state
   :id: SYSP_VC_SETUP_HANDOFF_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_HANDOFF

   The completion message carries the installation summary, confirmed
   ``{release branch}`` and ``{integration branch}``, selected ontology
   and path, installed Contracts and first-project guidance.

.. req:: Later Setup Baseline Updates
   :id: SYSP_REQ_SETUP_UPDATES
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   A later technical update shall require a separate project-specific Change
   recording old/proposed baselines, impact, revalidation scope, authorization
   and assigned technical executor.

.. vc:: Baseline updates have separate project authorization
   :id: SYSP_VC_SETUP_UPDATES_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_UPDATES

   Update guidance assigns the six required decisions/evidence items to a
   separate Change, not continued pristine Setup.
