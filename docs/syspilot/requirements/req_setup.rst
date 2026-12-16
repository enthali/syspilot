Pristine Syspilot Setup
=======================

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
     ``## Records``) and executed by root Admin,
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
     declarations, seal the baseline (recording ``flight_profile`` and
     ``baseline_status = "verified"`` in ``.syspilot/project.toml``), and hand
     off to the Project Manager.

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
   sole ownership and verification table, and one ``--dry-run``-backed
   consolidated Stage 2 plan confirmation checked by the User.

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
   Bootstrap; target tools in Admin Setup under ``SYSP_REQ_SETUP_TOOLS``) shall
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
   Neither source index nor Setup Contracts (``profiles/bootstrap.md``,
   ``setup-admin.md``) shall be copied as installed Contracts; both
   materialized Setup records (``.syspilot/bootstrap.md`` and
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
   force-adding ignored files. After committing and integrating into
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
   (``exception-only``), and without a resolving path Actor setup is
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
   force-adding; after integration, committed-tree verification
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

   Before baseline verification, Setup shall verify the crew environment
   directly and record its exact Python executable path and Sphinx-Needs
   version without requiring uncommitted target docs in ``Crew1``.
   ``Verification & Baseline`` requires a strict zero-warning build in the
   main checkout. For ``Integration & Crew1 Sync``, after advancing
   ``Crew1``'s detached HEAD to the integrated ``{integration branch}``
   commit, Setup shall run the recorded target documentation build command
   inside ``<repo>.worktrees/Crew1`` and require zero warnings before handoff.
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

.. req:: Setup Continuation Receipt Evidence
   :id: SYSP_REQ_SETUP_CONTINUATION_RECEIPT
   :status: approved
   :implements: SYSP_US_SETUP
   :specializes: SYSP_REQ_SETUP_CONTINUATION
   :realized_by: profiles/tool-dev/setup-admin.md

   Admin's committed continuation acknowledgement in Stage 2 proves
   continuation. Bootstrap reports the handoff outcome and ends independently
   of that acknowledgement.

.. vc:: Admin receipt is evidenced by the Stage 2 record
   :id: SYSP_VC_SETUP_CONTINUATION_5
   :status: approved
   :verifies: SYSP_REQ_SETUP_CONTINUATION_RECEIPT

   Bootstrap can finish before Admin runs; the Stage 2 commit is required to
   show that Admin acted.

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
     ``<repo>.worktrees/Crew1`` (created via ``jarvis_createActor``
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
     Sphinx-Needs versions as part of ``Actors, Crew & Resources`` without
     requiring uncommitted target docs in ``Crew1``. Actor discovery and file
     verification complete before baseline verification and integration
     under ``SYSP_REQ_SETUP_GATES``. After integration and before Project
     Manager handoff, Admin Setup advances ``Crew1``'s detached HEAD
     (``git checkout --detach <sha>``) to the integrated
     ``{integration branch}`` commit — never checking out
     ``{integration branch}`` inside ``Crew1`` — and runs the actual recorded
     target documentation build command inside ``<repo>.worktrees/Crew1`` with
     zero warnings as part of ``Integration & Crew1 Sync``.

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
   Setup shall write no other Actor's ``actor.yaml`` or ``context.md``.
   Setup does not explicitly open Actor chats. Jarvis may open a chat
   according to its effective ``jarvis.actors.openSessionOnCreate`` setting,
   and automatic delivery of the new root Admin's Bootstrap continuation
   may start that Admin's session. Admin Setup shall additively add
   ``.github/agents/`` to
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
   ``context.md`` to its rendered Admin seed. If Admin existed before Bootstrap,
   Admin shall check its own ``context.md`` during Stage 2 after installing
   ``docs/<Project name> Actors/Admin.md`` and add the resolved role-card
   reference if missing, preserving existing memory.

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
   missing context paths shall block ``Actors, Crew & Resources`` until the
   User corrects them. Resumption shall scan for actual Actor paths, not write them.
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
   a pre-existing Admin updates only its own ``context.md`` during Stage 2 once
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
   its Python and Sphinx-Needs versions before baseline verification (without
   requiring uncommitted target docs in ``Crew1``), inspects existing resources via
   ``jarvis_listResources``, declares ``Crew1``, ``{integration branch}``,
   ``{release branch}`` (deduplicated in single-branch mode) and
   ``release-slot`` via ``jarvis_createResource`` (reusing compatible existing
   entries and blocking on collisions), blocks with User guidance if resource
   tools are unavailable (``jarvis.resources.enabled`` disabled), additively
   ignores ``.github/agents/`` unless already tracked, and after
   integration advances ``Crew1``'s detached HEAD to the integrated
   ``{integration branch}`` commit and verifies the actual recorded target
   documentation build command succeeds with zero warnings inside
   ``<repo>.worktrees/Crew1`` before Project Manager handoff.

.. vc:: Setup leaves Actor session settings under User control
   :id: SYSP_VC_SETUP_ACTORS_8
   :status: approved
   :verifies: SYSP_REQ_SETUP_ACTORS

   Setup leaves the effective auto-open setting unchanged and discloses its
   effect. Stage 2 creates Actors without an initial message or an explicit
   chat-open action; a chat opened by Jarvis under the effective setting does
   not block Setup. Bootstrap supplies the new root Admin's initial
   continuation, which may start its session through automatic delivery.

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

   The ``## Goals`` table of ``.syspilot/setup-admin-contract.md`` shall be the
   sole ownership and verification table, using standard Contract Goal statuses
   (``open``, ``done @ <sha>``, ``checked @ <sha>``, ``reopened``, ``n/a``) and
   Contract header statuses (``active``, ``blocked``, ``closed``).
   Clean-tree and preservation checks shall account for both
   ``.syspilot/bootstrap.md`` and ``.syspilot/setup-admin-contract.md``
   alongside Bootstrap's Jarvis Core side effects (``# BEGIN JARVIS MANAGED``
   in ``.gitignore``, ``.github/agents/*.agent.md``, and untracked
   ``<jarvis-actors-folder>/Admin/``), declared Setup outputs, and approved
   integration edits.
   While a Goal remains open or reopened, Contract status shall remain
   ``active`` or ``blocked`` (with a named ``Current blocker`` on failure).
   Documentation verification with any warning shall not pass; the observed
   warning count shall be recorded in ``## Records``.

   ``.syspilot/project.toml`` shall retain ``baseline_status = "preparing"``
   until ``Continuation``, ``Project Installation`` and ``Actors, Crew &
   Resources`` are ``done @ <sha>``, ``Setup Plan`` is ``checked @ <sha>`` by
   the User, and the verification evidence is satisfied. ``Setup Plan`` is
   done when its preflight, same-path dry run, dispositions and authorization
   scope are committed and reviewable; the User's ``checked @ <plan-sha>`` is
   the single normal-path confirmation of that plan. A material change requires
   approval of the revised committed plan. ``Verification &
   Baseline`` then records ``baseline_status = "verified"``. Integration
   requires that Goal to be done and the Contract and baseline to agree.
   Handoff requires ``Integration & Crew1 Sync`` to be done. An integration
   failure blocks handoff without reverting a verified baseline. ``Handoff
   Readiness`` requires the integrated state, Crew1 synchronization and
   handoff summary to be recorded in a prior evidence commit. The transfer
   commit marks it ``done @ <evidence-sha>``, retains Contract status
   ``active``, sets ``Current responsibility`` to ``Project Manager``, and
   appends ``## Handover log``.
   Only Project Manager's first commit after refresh, header check, and ACK
   shall mark ``Handoff Readiness`` ``checked @ <sha>`` and set Contract status
   ``closed``. Notification follows the transfer; it is not the readiness
   Oracle.
   Completion to the User shall await ACK; until then only sent/awaiting may be
   claimed. Failed sending shall leave the handoff commit unchanged and provide
   the User the manual Project Manager chat, record path, and refresh route.
   Blockers surviving transfer shall remain visible in the header.

.. vc:: Setup verifies the baseline before integration and integrates before handoff
   :id: SYSP_VC_SETUP_GATES_1
   :status: approved
   :verifies: SYSP_REQ_SETUP_GATES

   An open or reopened pre-verification Goal, an unchecked ``Setup Plan`` or
   unsatisfied verification evidence keeps ``baseline_status = "preparing"``.
   Integration starts only after ``Verification & Baseline`` is done and the
   Contract agrees with ``.syspilot/project.toml``; handoff starts only after
   ``Integration & Crew1 Sync`` is done. Failure records a named blocker.
   Integration failure does not revert a verified baseline.

.. vc:: Setup Goals table is the sole verification table
   :id: SYSP_VC_SETUP_GATES_2
   :status: approved
   :verifies: SYSP_REQ_SETUP_GATES

   ``.syspilot/setup-admin-contract.md`` uses one ``## Goals`` table with
   standard Contract Goal statuses and recorded Oracle evidence instead of a
   separate legacy gate or delivery table.

.. vc:: Setup completion is claimed only after receipt
   :id: SYSP_VC_SETUP_GATES_3
   :status: approved
   :verifies: SYSP_REQ_SETUP_GATES

   The transfer commit leaves Contract status ``active``, assigns
   ``Current responsibility`` to ``Project Manager``, and marks ``Handoff
   Readiness`` ``done @ <evidence-sha>`` using a prior commit containing the
   integrated state, Crew1 sync evidence and handoff summary. Only Project
   Manager's acknowledged first commit marks it ``checked @ <sha>`` and closes
   the Contract. Failed notification preserves the state and supplies the
   manual route, not a completion claim.

.. vc:: Setup documentation verification requires recorded zero warnings
   :id: SYSP_VC_SETUP_GATES_4
   :status: approved
   :verifies: SYSP_REQ_SETUP_GATES

   ``## Records`` records the observed warning count and the
   ``Verification & Baseline`` Goal passes only when it is zero.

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
   rule and reopen affected Goals.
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
   affected Goals through the scope-change rule.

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
   in the consolidated Stage 2 plan confirmation — without a second integration
   prompt on the normal path, stopping ``exception-only`` on Goal failure,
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
