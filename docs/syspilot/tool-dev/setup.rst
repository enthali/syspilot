Setup (Stage 2: Tool Development)
=================================

These requirements specify Stage 2 of the Tool Development Flight Profile.
Core Bootstrap selects and transfers the profile without performing these
installation steps.

.. req:: Setup Installation Inventory
   :id: REQ_TD_SETUP_INSTALLATION
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   During Stage 2, ``Admin`` shall install the declared ``tool-dev`` inventory
   (8 role cards, selected Contracts defaulting to all with
   ``contract-documents.md`` and ``change.md`` mandatory, instructions in
   ``.github/instructions/``, profile skills in
   ``<jarvis-actors-folder>/skills/`` leaving ``.github/skills/`` empty of
   profile skills, ``docs/coding-guidelines.md`` preserved or seeded, pinned
   ``LICENSE`` and conditional ``NOTICE`` under ``.syspilot/`` never touching
   target root license files, and ``.syspilot/project.toml`` baseline) while
   retaining ``.syspilot/bootstrap.md`` and ``.syspilot/setup-admin-contract.md``
   and installing no ``seeds/``.

   ``profiles/tool-dev/setup-admin.md`` is the single source for the detailed
   disposition, collision, and plan-confirmation prose.

.. vc:: Setup installs the declared source inventory
   :id: VC_TD_SETUP_INSTALLATION_INSTALLS_DECLARED
   :status: approved
   :verifies: REQ_TD_SETUP_INSTALLATION

   Inventory and integrity evidence cover release-owned files, identical seeded
   copies, generated instances and retained User configuration with their
   declared ownership classes.

.. vc:: Setup Contract selection has complete dependencies
   :id: VC_TD_SETUP_INSTALLATION_CONTRACT_SELECTION
   :status: approved
   :verifies: REQ_TD_SETUP_INSTALLATION

   The final User selection precedes script generation; required additions are
   disclosed and the generated registry lists exactly installed Contracts.
   All eight role cards are installed regardless of Contract selection.

.. vc:: Setup preserves unrelated occupied destinations
   :id: VC_TD_SETUP_INSTALLATION_PRESERVES_UNRELATED
   :status: approved
   :verifies: REQ_TD_SETUP_INSTALLATION

   Existing unrelated instruction/skill files survive additive installation;
   no occupied directory is required to be empty.

.. vc:: Setup baseline records the approved installation identity
   :id: VC_TD_SETUP_INSTALLATION_BASELINE_IDENTITY
   :status: approved
   :verifies: REQ_TD_SETUP_INSTALLATION

   Version-controlled baseline readback matches the supplied tag, full source
   commit and approved project state.

.. vc:: Setup resolves the coding guidelines path before the summaries
   :id: VC_TD_SETUP_INSTALLATION_RESOLVES_CODING
   :status: approved
   :verifies: REQ_TD_SETUP_INSTALLATION

   With confirmed existing guidelines, the recorded path is that file, which
   stays byte-identical. Without them, ``docs/coding-guidelines.md`` exists and
   equals its release source, and the navigation lists ``coding-guidelines``.
   In both cases the path resolves before any summary is composed, and no seed
   file is installed.

.. req:: Setup Blocks On Ignored Generated Destinations
   :id: REQ_TD_SETUP_INSTALLATION_IGNORE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/setup-admin.md

   If a generated destination is ignored (except ``.syspilot/stats/`` and the
   ignored Actor folder) or ``git check-ignore`` matches ``.syspilot/LICENSE``
   / conditional ``NOTICE``, then Setup shall block pending explicit User
   approval.

.. vc:: Ignored Setup outputs block installation
   :id: VC_TD_SETUP_INSTALLATION_IGNORED_OUTPUTS
   :status: approved
   :verifies: REQ_TD_SETUP_INSTALLATION_IGNORE

   An ignore rule excluding a generated destination produces a recorded blocker.

.. req:: Setup Verifies Persisted License Artifacts
   :id: REQ_TD_SETUP_INSTALLATION_PERSISTENCE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/setup-admin.md

   After integration, Setup shall verify committed persistence of
   ``.syspilot/LICENSE`` (and conditional ``NOTICE``).

.. vc:: Setup installs Syspilot LICENSE and conditional NOTICE under .syspilot/
   :id: VC_TD_SETUP_INSTALLATION_INSTALLS_SYSPILOT
   :status: approved
   :verifies: REQ_TD_SETUP_INSTALLATION_PERSISTENCE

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
   :id: REQ_TD_SETUP_SCRIPT
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_SETUP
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
   :id: VC_TD_SETUP_SCRIPT_AUDITED_PLAN
   :status: approved
   :verifies: REQ_TD_SETUP_SCRIPT

   Dry-run and execution evidence identify the same operations, retained
   identical files and only approved differing integrations; inventory and
   integrity checks agree with installed outputs.

.. req:: Setup Preserves Or Installs Project Ontology
   :id: REQ_TD_SETUP_ONTOLOGY
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Setup shall preserve any existing ontology configuration (``conf.py``,
   ``pyproject.toml``, or other TOML) independently of the Sphinx-Needs
   environment; when absent, Setup shall install
   ``profiles/tool-dev/ontology/`` under ``docs/<Project name> Ontology/``
   (requiring Sphinx-Needs ``>= 7.0.0`` for the shipped ``fields``/``links``
   ontology and its new ``needs_from_toml`` binding).

.. vc:: Setup preserves ontology and environment independently
   :id: VC_TD_SETUP_ONTOLOGY_PRESERVES_ENVIRONMENT
   :status: approved
   :verifies: REQ_TD_SETUP_ONTOLOGY

   Existing ontology/environment cases remain unchanged; absent components
   alone are installed, without overwriting project dependency or documentation files.
   Without an existing ontology the installed folder equals
   ``profiles/tool-dev/ontology/`` under the project-named folder and the
   generated binding names it.

.. vc:: Setup does not create an unsupported ontology binding
   :id: VC_TD_SETUP_ONTOLOGY_CREATE_UNSUPPORTED
   :status: approved
   :verifies: REQ_TD_SETUP_ONTOLOGY

   Recorded Sphinx-Needs versions below ``7.0.0`` (including ``4.x``–``6.x``)
   block installing the shipped ``profiles/tool-dev/ontology/`` and creating
   its new TOML binding with upgrade guidance, while already-configured legacy
   projects remain untouched without forced migration.

.. req:: Setup Preserves Or Provisions Sphinx-Needs Environment
   :id: REQ_TD_SETUP_ENVIRONMENT
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/setup-admin.md

   Setup shall preserve any existing Sphinx-Needs environment independently of
   ontology configuration; when absent (including when an existing ontology has
   no ``Crew1`` environment), Setup shall provision
   ``<repo>.worktrees/Crew1/.venv`` from the pinned requirements (or
   reuse/provision from the target's declared dependency source) without
   modifying a preserved main-checkout environment.

.. vc:: Mixed ontology and environment states are handled independently
   :id: VC_TD_SETUP_ONTOLOGY_MIXED_ENVIRONMENT
   :status: approved
   :verifies: REQ_TD_SETUP_ENVIRONMENT

   When an existing ontology is present with no ``Crew1`` environment, Setup
   preserves the ontology unchanged while provisioning
   ``<repo>.worktrees/Crew1/.venv`` without altering a preserved main-checkout
   environment.

.. req:: Setup Verifies Crew1 Environment And Post-Integration Build
   :id: REQ_TD_SETUP_ONTOLOGY_VERIFY
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/setup-admin.md

   Setup shall verify the ``Crew1`` Python executable and Sphinx-Needs version
   before baseline verification, and run the target documentation build with
   zero warnings in ``Crew1`` after advancing its detached HEAD to the
   integrated ``{integration branch}`` commit.

.. vc:: Crew1 Python environment and post-integration build are verified
   :id: VC_TD_SETUP_ONTOLOGY_CREW1_PYTHON
   :status: approved
   :verifies: REQ_TD_SETUP_ONTOLOGY_VERIFY

   Before baseline verification, Setup records the ``Crew1`` Python executable
   and Sphinx-Needs version; after advancing ``Crew1`` detached HEAD to the
   integrated ``{integration branch}`` commit, the target documentation build
   succeeds with zero warnings.

.. req:: Setup Continuation Receipt Evidence
   :id: REQ_TD_SETUP_CONTINUATION_RECEIPT
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_SETUP_CONTINUATION
   :realized_by: profiles/tool-dev/setup-admin.md

   Admin's committed continuation acknowledgement in Stage 2 proves
   continuation. Bootstrap reports the handoff outcome and ends independently
   of that acknowledgement.

.. vc:: Admin receipt is evidenced by the Stage 2 record
   :id: VC_TD_SETUP_CONTINUATION_ADMIN_RECEIPT
   :status: approved
   :verifies: REQ_TD_SETUP_CONTINUATION_RECEIPT

   Bootstrap can finish before Admin runs; the Stage 2 commit is required to
   show that Admin acted.

.. req:: Admin Setup Verifies And Provisions Target Tools
   :id: REQ_TD_SETUP_TOOLS
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Before Stage 2 writes, ``Admin`` shall check required session tools
   (searching deferred tools first; surfacing missing tools as concrete
   blockers) and verify Python ``3.13+``, ``uv``, and Sphinx-Needs (``>=
   7.0.0`` when Setup installs the shipped ``profiles/tool-dev/ontology/``
   with its new ``needs_from_toml`` binding; preserving existing legacy
   environments untouched when an existing ontology is preserved), reusing
   suitable environments unchanged, obtaining User authorization before any
   installation, and rechecking installed paths/versions in a fresh process.

.. vc:: Admin Setup reuses suitable host tools unchanged
   :id: VC_TD_SETUP_TOOLS_ADMIN_REUSES
   :status: approved
   :verifies: REQ_TD_SETUP_TOOLS

   Suitable existing Python 3.13+, ``uv`` and Sphinx-Needs environments in the
   execution host are detected and reused unchanged, with exact executable
   paths and versions recorded.

.. vc:: Admin Setup provisions missing tools only with authorization and fresh verification
   :id: VC_TD_SETUP_TOOLS_ADMIN_PROVISIONS
   :status: approved
   :verifies: REQ_TD_SETUP_TOOLS

   Missing or older tools require explicit User authorization naming tool,
   method/download and destination; post-install checks use a fresh process or
   verified absolute executable; refusal or failure blocks with exit/output
   evidence and manual guidance.

.. req:: Admin Setup Records Tool Provisioning Failures
   :id: REQ_TD_SETUP_TOOLS_FAILURE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/setup-admin.md

   If authorization is refused or installation fails, then ``Admin`` shall
   record exit output, a concrete blocker, and manual continuation guidance.

.. vc:: Missing Admin session tools surface as concrete blockers
   :id: VC_TD_SETUP_TOOLS_MISSING_ADMIN
   :status: approved
   :verifies: REQ_TD_SETUP_TOOLS_FAILURE

   An Admin session lacking required tools surfaces the missing tool(s) as a
   concrete blocker with User-enablement guidance before dependent work runs.

.. req:: Setup Creates The Actors Through Jarvis
   :id: REQ_TD_SETUP_ACTORS
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Bootstrap and Admin Setup shall establish the always-worktree topology
   (``REQ_ACTOR_WORKTREES``): root ``Admin`` and ``Project Manager``,
   ``Research@Lab`` (``<repo>.worktrees/Lab``), and six ``Crew1`` Actors
   (``<repo>.worktrees/Crew1``) via ``jarvis_core_createActor`` (no
   ``initialMessage`` except Bootstrap's root ``Admin`` delivery; no direct
   edits to other Actors' files or ``model:`` lines; additive
   ``.gitignore`` entry for ``.github/agents/`` unless tracked).

   ``profiles/tool-dev/setup-admin.md`` is the single source for detailed
   fallback and consent wording (root-only manual ACTORS ``+`` fallback;
   missing ``#jarvis_core_createActor`` blocks worktree Actors).

.. vc:: Jarvis creation preserves existing Actors
   :id: VC_TD_SETUP_ACTORS_JARVIS_CREATION
   :status: approved
   :verifies: REQ_TD_SETUP_ACTORS

   Empty and pre-existing-Actor cases show only the expected new Actors created
   through Jarvis, with correct summaries and returned paths; existing files
   and unrelated Actors remain unchanged, and no Setup actor is created.

.. vc:: Actor contexts resolve installed authority sources
   :id: VC_TD_SETUP_ACTORS_ACTOR_CONTEXTS
   :status: approved
   :verifies: REQ_TD_SETUP_ACTORS

   Every new context contains its rendered seed: the role, the resolvable
   root-relative role-card code span, any role-specific repository code spans,
   and any role-specific ``context.md``-relative Markdown skill links
   (``../skills/`` for root Actors, ``../../skills/`` for crew Actors); every
   reference resolves to an installed or confirmed source, and no placeholder
   is left.

.. vc:: Actor observations distinguish scanning from discovery
   :id: VC_TD_SETUP_ACTORS_ACTOR_OBSERVATIONS
   :status: approved
   :verifies: REQ_TD_SETUP_ACTORS

   The configured-folder before scan precedes tool checks and survives resume;
   it is not claimed as an equivalent Jarvis listing.

.. vc:: Manual Actor creation applies only to root Actors and blocks missing worktree creation tools
   :id: VC_TD_SETUP_ACTORS_MANUAL_ROOT_CREATION
   :status: approved
   :verifies: REQ_TD_SETUP_ACTORS

   Manual ACTORS ``+`` fallback applies only to root Actors (``Admin``,
   ``Project Manager``) with User confirmation, before-scan
   absence and every path of the rendered summary; ambiguity or missing paths
   blocks without Setup writing Actor files. Missing ``jarvis_core_createActor``
   (legacy alias ``jarvis_createActor``) after checking deferred tools for
   worktree Actors (``Research@Lab`` and ``Role@Crew1``) does not offer ACTORS
   ``+`` and blocks with guidance to enable ``#jarvis_core_createActor`` (with
   the workspace window open) and resume.

.. vc:: Actor creation sends only declared continuation and consented onboarding messages
   :id: VC_TD_SETUP_ACTORS_ACTOR_CREATION
   :status: approved
   :verifies: REQ_TD_SETUP_ACTORS

   Only Bootstrap's Admin continuation request and Admin Setup's User-consented
   onboarding messages to pre-existing target Actors with missing starter
   references are sent; no other creation-stage message or queue write occurs,
   and no unconsented message is sent.

.. vc:: Setup leaves Actor session settings under User control
   :id: VC_TD_SETUP_ACTORS_SESSION_USER_CONTROL
   :status: approved
   :verifies: REQ_TD_SETUP_ACTORS

   Setup leaves the effective auto-open setting unchanged and discloses its
   effect. Stage 2 creates Actors without an initial message or an explicit
   chat-open action; a chat opened by Jarvis under the effective setting does
   not block Setup. Bootstrap supplies the new root Admin's initial
   continuation, which may start its session through automatic delivery.

.. vc:: Admin Setup sets no agent model lines and preserves Bootstrap Admin model
   :id: VC_TD_SETUP_ACTORS_ADMIN_AGENT
   :status: approved
   :verifies: REQ_TD_SETUP_ACTORS

   Admin Setup preserves a newly created Admin's Bootstrap-selected model (and
   every pre-existing Actor's agent file), writes no ``model:`` lines in any
   Actor's agent file, and performs no Model Considerations agent setup.

.. req:: Setup Declares And Validates Jarvis Resources
   :id: REQ_TD_SETUP_RESOURCES
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/setup-admin.md

   Admin Setup shall declare or reuse compatible Jarvis Resource Mutex
   resources (``Crew1``, ``{integration branch}``, ``{release branch}``,
   ``release-slot``), requiring the crew resource description to state the
   worktree path, PM's full-Contract hold, and that ``<crew>`` members never
   acquire their own crew lock (blocking without mutating held resources on
   nonconforming entries or missing resource tools).

.. vc:: Setup creates the Lab and Crew1 worktrees and declares Resource Mutex resources
   :id: VC_TD_SETUP_ACTORS_WORKTREES_RESOURCES
   :status: approved
   :verifies: REQ_TD_SETUP_RESOURCES

   Admin Setup creates ``Research@Lab`` via ``jarvis_core_createActor`` with
   ``worktree: "Lab"`` and ``createWorktree: true`` at
   ``<repo>.worktrees/Lab`` (without a ``Lab`` Resource Mutex lock or
   dedicated documentation environment), creates the six ``Role@Crew1`` Actors
   via ``jarvis_core_createActor`` (legacy alias ``jarvis_createActor``) with
   ``worktree: "Crew1"`` and ``createWorktree: true`` at
   ``<repo>.worktrees/Crew1``, prepares the
   ``Crew1`` environment per ``REQ_TD_SETUP_ONTOLOGY`` (from the pinned
   release's ``profiles/tool-dev/scaffold/requirements.txt`` for a pristine
   target, or preserving an existing environment by reusing a shared one or
   provisioning ``<repo>.worktrees/Crew1/.venv`` from the target's declared
   dependency source, blocking if no reproducible source exists) and verifies
   its Python and Sphinx-Needs versions before baseline verification (without
   requiring uncommitted target docs in ``Crew1``), inspects existing resources via
   ``jarvis_listResources``, declares ``Crew1``, ``{integration branch}``,
   ``{release branch}`` (deduplicated in single-branch mode) and
   ``release-slot`` via ``jarvis_createResource`` (reusing compatible existing
   entries — where an existing ``Crew1`` resource is compatible only when its
   description states all three elements: the worktree path, that Project
   Manager holds the lock for the full Contract, and that ``Crew1`` members
   never acquire ``Crew1`` — and blocking on collisions or missing description
   element(s) rather than editing or recreating a held resource or completing
   Setup with a nonconforming description), blocks with User guidance if resource
   tools are unavailable (``jarvis.resources.enabled`` disabled), additively
   ignores ``.github/agents/`` unless already tracked, and after
   integration advances ``Crew1``'s detached HEAD to the integrated
   ``{integration branch}`` commit and verifies the actual recorded target
   documentation build command succeeds with zero warnings inside
   ``<repo>.worktrees/Crew1`` before Project Manager handoff.

.. req:: Setup Renders Seed Summaries Safely
   :id: REQ_TD_SETUP_SEEDS_AND_DISCOVERY
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/setup-admin.md

   Setup shall render newly created Actor summaries from
   ``profiles/tool-dev/seeds/``, rejecting control chars, quotes, backslashes,
   or backticks in substituted paths.

.. vc:: Actor summaries are the rendered seeds
   :id: VC_TD_SETUP_ACTORS_ACTOR_SUMMARIES
   :status: approved
   :verifies: REQ_TD_SETUP_SEEDS_AND_DISCOVERY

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

.. req:: Setup Inspects Pre-Existing Actors Read-Only
   :id: REQ_TD_SETUP_PREEXISTING_ACTORS
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/setup-admin.md

   Setup shall inspect pre-existing Actors read-only and send onboarding
   messages only with User consent.

.. vc:: Pre-existing Actors are inspected read-only and onboarded only through their owning Actor
   :id: VC_TD_SETUP_ACTORS_READONLY_ONBOARDING
   :status: approved
   :verifies: REQ_TD_SETUP_PREEXISTING_ACTORS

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

.. req:: Setup Probes Worktrees And Verifies Discovery
   :id: REQ_TD_SETUP_DISCOVERY
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/setup-admin.md

   Setup shall probe the enclosing Git worktree for every Actor directory
   (blocking unignored external/nested repos) and verify addresses via
   ``jarvis_listActors`` plus worktrees via ``git worktree list --porcelain``
   (stating registration-only evidence limits).

.. vc:: Setup probes the enclosing Git worktree for every Actor folder and preserves external policies
   :id: VC_TD_SETUP_ACTORS_PROBES_ENCLOSING
   :status: approved
   :verifies: REQ_TD_SETUP_DISCOVERY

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
   :id: VC_TD_SETUP_ACTORS_JARVIS_DISCOVERY
   :status: approved
   :verifies: REQ_TD_SETUP_DISCOVERY

   Jarvis discovery lists all nine installed Actors (two root Actors:
   ``Project Manager``, ``Admin``; ``Research@Lab`` in
   ``<repo>.worktrees/Lab``; and six ``Crew1`` Actors:
   ``Architect@Crew1``, ``Admin@Crew1``, ``Developer@Crew1``,
   ``Technical Writer@Crew1``, ``Tester@Crew1``, ``Quality@Crew1``) within the
   allowed 60-second wait, accepting unrelated Actors.

.. req:: Setup Verifies Before It Claims
   :id: REQ_TD_SETUP_GATES
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   ``.syspilot/setup-admin-contract.md`` shall use one ``## Goals`` table as
   its sole verification table, keep ``baseline_status = "preparing"`` until
   pre-verification Goals are ``done @ <sha>`` and ``Setup Plan`` is
   ``checked @ <sha>`` by ``User``, require recorded zero warnings for docs
   verification, set ``baseline_status = "verified"`` before integration, and
   mark ``Handoff Readiness`` ``done @ <evidence-sha>`` with status ``active``
   until ``Project Manager``'s ACK commit marks it ``checked @ <sha>`` and
   ``closed``.

.. vc:: Setup verifies the baseline before integration and integrates before handoff
   :id: VC_TD_SETUP_GATES_VERIFIES_BASELINE
   :status: approved
   :verifies: REQ_TD_SETUP_GATES

   An open or reopened pre-verification Goal, an unchecked ``Setup Plan`` or
   unsatisfied verification evidence keeps ``baseline_status = "preparing"``.
   Integration starts only after ``Verification & Baseline`` is done and the
   Contract agrees with ``.syspilot/project.toml``; handoff starts only after
   ``Integration & Crew1 Sync`` is done. Failure records a named blocker.

.. vc:: Setup Goals table is the sole verification table
   :id: VC_TD_SETUP_GATES_GOALS_TABLE
   :status: approved
   :verifies: REQ_TD_SETUP_GATES

   ``.syspilot/setup-admin-contract.md`` uses one ``## Goals`` table with
   standard Contract Goal statuses and recorded Oracle evidence instead of a
   separate legacy gate or delivery table.

.. vc:: Setup completion is claimed only after receipt
   :id: VC_TD_SETUP_GATES_COMPLETION_CLAIMED
   :status: approved
   :verifies: REQ_TD_SETUP_GATES

   The transfer commit leaves Contract status ``active``, assigns
   ``Current responsibility`` to ``Project Manager``, and marks ``Handoff
   Readiness`` ``done @ <evidence-sha>`` using a prior commit containing the
   integrated state, Crew1 sync evidence and handoff summary. Only Project
   Manager's acknowledged first commit marks it ``checked @ <sha>`` and closes
   the Contract.

.. vc:: Setup documentation verification requires recorded zero warnings
   :id: VC_TD_SETUP_GATES_DOCUMENTATION_VERIFICATION
   :status: approved
   :verifies: REQ_TD_SETUP_GATES

   ``## Records`` records the observed warning count and the
   ``Verification & Baseline`` Goal passes only when it is zero.

.. req:: Setup Blocks Handoff On Integration Failure
   :id: REQ_TD_SETUP_INTEGRATION_FAILURE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/setup-admin.md

   If integration fails, then Setup shall block handoff without reverting a
   verified baseline.

.. vc:: Integration failure blocks handoff without reverting a verified baseline
   :id: VC_TD_SETUP_GATES_INTEGRATION_FAILURE
   :status: approved
   :verifies: REQ_TD_SETUP_INTEGRATION_FAILURE

   When integration fails, handoff blocks with a named blocker and the verified
   baseline remains intact without being reverted.

.. req:: Setup Retains Transfer Commit On Notification Failure
   :id: REQ_TD_SETUP_NOTIFICATION_FAILURE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/setup-admin.md

   If notification fails after transfer, then Setup shall retain the transfer
   commit and provide manual recovery guidance.

.. vc:: Notification failure retains transfer commit with manual recovery
   :id: VC_TD_SETUP_GATES_NOTIFICATION_FAILURE
   :status: approved
   :verifies: REQ_TD_SETUP_NOTIFICATION_FAILURE

   When post-transfer notification fails, the transfer commit remains in Git
   history and the Contract records manual recovery guidance for delivering
   the handoff.

.. req:: Setup Generates A Neutral Documentation Scaffold
   :id: REQ_TD_SETUP_DOCS
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Where documentation configuration/root is absent, Setup shall generate a
   neutral ``docs/conf.py`` (no Syspilot metadata, external assets, network
   inventory, or ontology hook; literal ``needs_from_toml``; excluding
   ``changes/*``; installed extensions only with self-contained SVG diagram)
   and root listing only installed project-named registries, ontology page, and
   ``coding-guidelines``, building with zero warnings.

.. vc:: Generated documentation has only target-project inputs
   :id: VC_TD_SETUP_DOCS_GENERATED_DOCUMENTATION
   :status: approved
   :verifies: REQ_TD_SETUP_DOCS

   Generated config/root use the confirmed project and installed assets only,
   with no source metadata, network inventory or ontology-reference generation.

.. vc:: Generated navigation is complete and builds strictly
   :id: VC_TD_SETUP_DOCS_GENERATED_NAVIGATION
   :status: approved
   :verifies: REQ_TD_SETUP_DOCS

   Exact registry toctrees produce zero warnings, including projects with spaces
   in their names.

.. vc:: Setup ontology configuration has a literal binding
   :id: VC_TD_SETUP_DOCS_ONTOLOGY_CONFIGURATION
   :status: approved
   :verifies: REQ_TD_SETUP_DOCS

   Generated configuration binds the selected ontology through a literal
   ``needs_from_toml`` string relative to ``conf.py``, not computed configuration.

.. vc:: Installed ontology diagram renders under the strict build
   :id: VC_TD_SETUP_DOCS_INSTALLED_ONTOLOGY
   :status: approved
   :verifies: REQ_TD_SETUP_DOCS

   A target without ontology receives a self-contained hand-written SVG link
   diagram beside the installed ontology page (requiring no
   ``sphinxcontrib.mermaid`` extension in the generated configuration or
   installed requirements and loading no external resources), and the strict
   build of the installed ontology page reports zero warnings.

.. req:: Setup Preserves Existing Documentation
   :id: REQ_TD_SETUP_DOCS_PRESERVE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/setup-admin.md

   Where documentation already exists, Setup shall preserve it and apply only
   User-approved additive navigation edits.

.. vc:: Existing documentation receives only approved additive edits
   :id: VC_TD_SETUP_DOCS_ADDITIVE_EDITS
   :status: approved
   :verifies: REQ_TD_SETUP_DOCS_PRESERVE

   Existing files are preserved; offered registry/navigation changes have
   explicit User approval, not replacement.

.. req:: Setup Names The Installed Folders After The Project
   :id: REQ_TD_SETUP_NAMING
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Before destination writes or summary composition, ``Admin`` shall confirm
   one valid ``<Project name>`` (rejecting invalid chars, leading/trailing
   dots, dots-only, or Windows device names without silent alteration), naming
   installed folders ``docs/<Project name> {Actors,Contracts,Ontology}/``,
   keeping seeded files free of project-name substitution (only branch
   placeholders in ``change.md``/``release.md``), and fixing the name at the
   first installed-destination write without renaming source or existing
   installations.

.. vc:: Project naming precedes every dependent path decision
   :id: VC_TD_SETUP_NAMING_PROJECT_PRECEDES
   :status: approved
   :verifies: REQ_TD_SETUP_NAMING

   ``.syspilot/setup-admin-contract.md`` confirms the target-derived name
   before destination verification/writes and before crew summaries are
   composed; manual crew summaries already contain it.

.. vc:: Project-named references resolve consistently
   :id: VC_TD_SETUP_NAMING_PROJECT_NAMED_REFERENCES
   :status: approved
   :verifies: REQ_TD_SETUP_NAMING

   A non-Syspilot name containing a space appears consistently in folders,
   registries, summaries, navigation and handoff; paths resolve.

.. vc:: Project renaming respects the write boundary
   :id: VC_TD_SETUP_NAMING_PROJECT_RENAMING
   :status: approved
   :verifies: REQ_TD_SETUP_NAMING

   The first installed-destination write fixes the name; later changes reopen
   affected Goals through the scope-change rule.

.. vc:: Project naming does not substitute seeded content
   :id: VC_TD_SETUP_NAMING_PROJECT_SUBSTITUTE
   :status: approved
   :verifies: REQ_TD_SETUP_NAMING

   Seeded role cards and Contracts receive no project-name substitution; all
   seeded files remain byte-identical to their examples except the confirmed
   ``{integration branch}`` and ``{release branch}`` bindings in ``change.md``
   and ``release.md`` (``REQ_TD_SETUP_BRANCHES``).

.. vc:: Project-named destinations retain the collision disposition
   :id: VC_TD_SETUP_NAMING_PROJECT_NAMED_DESTINATIONS
   :status: approved
   :verifies: REQ_TD_SETUP_NAMING

   Identical existing files are retained; differing files block unless the
   User approved integration.

.. vc:: Setup leaves source folders and existing installations named
   :id: VC_TD_SETUP_NAMING_LEAVES_SOURCE
   :status: approved
   :verifies: REQ_TD_SETUP_NAMING

   Source/example folders keep their names; Setup neither migrates nor renames
   an existing installation.

.. vc:: Setup rejects invalid project names without transformation
   :id: VC_TD_SETUP_NAMING_REJECTS_INVALID
   :status: approved
   :verifies: REQ_TD_SETUP_NAMING

   Forbidden characters, leading/trailing dots, dots-only names and reserved
   Windows device names trigger another User choice, not silent sanitization.

.. req:: Setup Discovers And Binds Branch Topology
   :id: REQ_TD_SETUP_BRANCHES
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   Before script generation, ``Admin`` shall inspect local and remote trunks,
   confirm ``{release branch}`` and ``{integration branch}`` (default
   ``development``; fresh repo renames ``master`` → ``main`` and creates
   ``development``; remote-only integration branch tracked locally, blocking on
   conflicting remotes; single-branch mode only on explicit User choice),
   persist both in ``.syspilot/setup-admin-contract.md``,
   ``.syspilot/project.toml``, and handoff, and substitute only those
   placeholders in seeded ``change.md`` and ``release.md``.

.. vc:: Branch topology is discovered, confirmed, created when absent, and persisted
   :id: VC_TD_SETUP_BRANCHES_BRANCH_TOPOLOGY
   :status: approved
   :verifies: REQ_TD_SETUP_BRANCHES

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
   :id: VC_TD_SETUP_BRANCHES_SEEDED_CHANGE
   :status: approved
   :verifies: REQ_TD_SETUP_BRANCHES

   Seeded ``change.md`` and (when selected) ``release.md`` replace every
   ``{integration branch}`` and ``{release branch}`` occurrence with the
   confirmed branch names and remain otherwise byte-identical to their example
   sources; all other seeded files remain byte-identical with no substitution.

.. req:: Setup Integration And Project Manager Handoff
   :id: REQ_TD_SETUP_HANDOFF
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_SETUP
   :realized_by: profiles/tool-dev/setup-admin.md

   After ``Verification & Baseline`` passes, ``Admin`` shall commit and merge
   into the confirmed ``{integration branch}`` (leaving ``{release branch}``
   untouched when distinct; stopping on failure or conflict) before sending
   ``Project Manager`` ``Installation complete, welcome to this project`` with
   summary, branches, ontology/path, installed Contracts, ontology-fit prompt,
   and (when installed) one optional ``model-considerations`` sentence.

   Requested ontology adjustments require a normal Change Contract before
   modification.

.. vc:: Setup handoff follows verified Git integration
   :id: VC_TD_SETUP_HANDOFF_GIT_INTEGRATION
   :status: approved
   :verifies: REQ_TD_SETUP_HANDOFF

   Pre-approved commit and merge into the confirmed ``{integration branch}``
   (leaving ``{release branch}`` untouched when distinct, stopping
   ``exception-only`` on failure or conflict) completes before the completion
   message.

.. vc:: Setup ontology feedback respects Change authority
   :id: VC_TD_SETUP_HANDOFF_ONTOLOGY_FEEDBACK
   :status: approved
   :verifies: REQ_TD_SETUP_HANDOFF

   Project Manager explains the ontology and asks for fit; acceptance continues
   intake, while adjustment starts a normal Change before editing.

.. vc:: Setup handoff identifies the installed project state
   :id: VC_TD_SETUP_HANDOFF_IDENTIFIES_INSTALLED
   :status: approved
   :verifies: REQ_TD_SETUP_HANDOFF

   The completion message carries the installation summary, confirmed
   ``{release branch}`` and ``{integration branch}``, selected ontology
   and path, installed Contracts, first-project guidance, and (when
   installed) the optional one-sentence ``model-considerations`` note.

.. req:: Later Setup Baseline Updates
   :id: REQ_TD_SETUP_UPDATES
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_SETUP
   :realized_by: profiles/tool-dev/contracts/update.md

   A later profile update is a separate project-specific Change using the
   Tool Development Update Contract (``REQ_TD_PROFILE_TOOL_DEV_UPDATE``),
   not a continuation of Pristine Setup.

.. vc:: Baseline updates have separate project authorization
   :id: VC_TD_SETUP_UPDATES_PROJECT_AUTHORIZATION
   :status: approved
   :verifies: REQ_TD_SETUP_UPDATES

   Tool Development update guidance points to the separate Update Contract;
   Pristine Setup does not reopen or replace an approved baseline.
