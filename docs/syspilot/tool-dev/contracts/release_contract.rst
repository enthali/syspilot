Release Contract
================

User Story
----------

.. story:: Release Contract
   :id: US_TD_RELEASE_CONTRACT
   :status: approved
   :priority: mandatory
   :tags: release, contract, publication
   :tracked_by: AREA_TOOL_DEV

   **As** a stakeholder of a project adopting Syspilot,
   **I want** every publication to run through a Release Contract that connects
   the included Changes, the version, the preflight evidence, the quality
   judgment, and the publication outcome,
   **so that** I can trust that what became public was verified before the
   irreversible step.

.. ac:: Stakeholder can assess a publication from its Contract
   :id: AC_TD_RELEASE_CONTRACT_STAKEHOLDER_ASSESS
   :status: approved
   :validates: US_TD_RELEASE_CONTRACT

   Given a release has been published,
   When a stakeholder inspects its Release Contract,
   Then the stakeholder can relate the included Changes, the version, the
   recorded preflight commands and results, Quality's judgment, and the
   publication evidence to the objective of the release.

.. ac:: A release completes on local evidence with its limits stated
   :id: AC_TD_RELEASE_CONTRACT_LOCAL_EVIDENCE_LIMITS
   :status: approved
   :validates: US_TD_RELEASE_CONTRACT

   Given a release whose workflow inputs are unchanged since the last
   successful tag-triggered run,
   When Admin runs the release preflight,
   Then the applicable local checks suffice without a separate remote run, the
   limits of local evidence and the accepted trade-off are stated and
   acknowledged in the User's authorization to push, and a changed input
   requires a recorded revalidation before the tag.

.. ac:: Release, notes, and documentation state one version
   :id: AC_TD_RELEASE_CONTRACT_NOTES_DOCUMENTATION
   :status: approved
   :validates: US_TD_RELEASE_CONTRACT

   Given a release whose tag, newest release-notes heading, and built
   version metadata are compared,
   When the project's version check runs,
   Then it passes only when the three agree, and a recorded preflight result
   does not force a new preflight while any change to other paths does.

.. ac:: A published release leaves a clean tree
   :id: AC_TD_RELEASE_CONTRACT_CLEAN_PUBLISHED_TREE
   :status: approved
   :validates: US_TD_RELEASE_CONTRACT

   Given a release has been published,
   When a stakeholder looks for the Contracts of that release in the
   repository,
   Then the Release Contract is at the project's release record path, the Change
   Contracts it shipped are in ``docs/changes/v{version}/``, and none of them
   remains directly in ``docs/changes/``.

Release Contract Rules
----------------------

.. req:: Release Contract Initialization And Mode
   :id: REQ_TD_RELEASE_CONTRACT
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :specializes: REQ_TD_CONTRACT_HANDLING
   :realized_by: profiles/tool-dev/contracts/release.md

   Every publication shall use the registered two-part
   ``profiles/tool-dev/contracts/release.md`` Contract
   (``REQ_CONTRACT_TWO_PART``), initialized by ``Project Manager`` on
   ``release/v{version}`` inside ``<repo>.worktrees/<crew>`` under
   ``release-slot`` and crew locks, offering only ``autonomous | user-guided``
   (reachable ``User`` required for publication) and starting release work only
   after ``User`` checks ``Release start``.

   ``profiles/tool-dev/contracts/release.md`` is the single source for full
   template wording and table layouts.

.. vc:: Release initialization establishes an authorized Contract
   :id: VC_TD_RELEASE_CONTRACT_INITIALIZATION_ESTABLISHES
   :status: approved
   :verifies: REQ_TD_RELEASE_CONTRACT

   The registered Contract initializes the record at the stated path with
   ``**Assigned crew:**``, ``## Resources``, ``Admin@<crew>`` as first receiver
   after the User checks ``Release start``, and Project Manager as Contract and
   closure owner.

.. vc:: Release mode requires a reachable User
   :id: VC_TD_RELEASE_CONTRACT_REACHABLE_USER
   :status: approved
   :verifies: REQ_TD_RELEASE_CONTRACT

   The template offers complete autonomous/user-guided rules and no unattended
   mode; publication evidence shows the User reachable.

.. vc:: Release start request opens the governing Contract
   :id: VC_TD_RELEASE_CONTRACT_START_REQUEST
   :status: approved
   :verifies: REQ_TD_RELEASE_CONTRACT

   Project Manager opens the Contract in the User's editor in the same step
   that requests the User's Release start check.

.. vc:: Release work starts only with the User release gate
   :id: VC_TD_RELEASE_CONTRACT_USER_RELEASE_GATE
   :status: approved
   :verifies: REQ_TD_RELEASE_CONTRACT

   Every release start path requires the User's ``checked @ <sha>`` on
   ``Release start``; this does not authorize push or publication.

.. req:: Release Contract Intent, Goals And Escalation
   :id: REQ_TD_RELEASE_GOALS
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   Part 2 ``## Intent`` shall hold only ``**Intent:**`` and ``**Oracle:**``
   (scope and limitations live under ``## Records`` → ``### Change Inventory``).
   The eleven Goals assign ``Release start`` and ``Release notes`` to ``User``
   checks, ``Change inventory``/``Version``/``Archive``/``Infrastructure``/
   ``Preflight`` to ``Admin`` / ``Quality``, ``Documentation`` to
   ``Technical Writer`` / ``Quality``, ``Release verification`` to ``Quality``
   / ``Admin``, ``Publication`` to publishing ``Admin`` / ``Project Manager``,
   and ``Closure`` to ``Project Manager`` / ``—``; product defects outside
   Release-Contract scope immediately block and escalate to abort for a Change
   Contract.

.. vc:: Release artifact ownership has a single statement
   :id: VC_TD_RELEASE_CONTRACT_ARTIFACT_OWNERSHIP
   :status: approved
   :verifies: REQ_TD_RELEASE_GOALS

   All declared Goals have one Owner and one checker (or ``—`` on
   administrative ``Closure``) in Part 2, with Intent immediately before Goals
   and evidence in Records. The User alone checks the two distinct
   authorization Goals (``Release start`` for preparation and
   ``Release notes`` for release-notes review and publication authorization).

.. req:: Release Change Inventory And Archive
   :id: REQ_TD_RELEASE_INVENTORY
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :specializes: REQ_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   When preparing a release, ``Admin@<crew>`` shall classify every included
   Change in ``Change Inventory`` (user-facing vs. Process Change vs. internal;
   verifying each existing ``Example Sync`` Goal as checked or reasoned
   ``n/a``) and commit content-unchanged moves of all included Change Contracts
   to ``docs/changes/v{version}/`` before preflight.

   Release notes cover only user-facing Changes in integration order; ``Project
   Manager`` retains scope and open-Change inclusion authority.

.. vc:: Release inventory has a disposition for every included Change
   :id: VC_TD_RELEASE_INVENTORY_DISPOSITION_INCLUDED
   :status: approved
   :verifies: REQ_TD_RELEASE_INVENTORY

   Each included Change is closed or explicitly User-approved while open;
   its existing Example Sync Goal is checked or reasoned n/a, or its legacy
   Example sync row is complete or reasoned not applicable.

.. vc:: Release archives Change records before verification
   :id: VC_TD_RELEASE_INVENTORY_ARCHIVES_CHANGE
   :status: approved
   :verifies: REQ_TD_RELEASE_INVENTORY

   Git history shows content-unchanged moves into the version archive before P;
   no included record remains flat, and a move after P fails the record rule.

.. vc:: Release notes cover only user-facing Changes while inventory archives all
   :id: VC_TD_RELEASE_INVENTORY_NOTES_COVER
   :status: approved
   :verifies: REQ_TD_RELEASE_INVENTORY

   The Flight Profile Release templates distinguish user-facing
   Changes from Process Change and purely internal Changes in ``Change Inventory``,
   archive every included Change under ``docs/changes/v{version}/``, require
   release-notes entries only for user-facing Changes, and instruct Quality to
   check release-notes coverage only for user-facing entries.

.. req:: Release Local Preflight
   :id: REQ_TD_RELEASE_PREFLIGHT
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :specializes: REQ_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   After notes, version heading, docs, and archived Changes are committed at
   candidate ``P`` on ``release/v{version}``, ``Admin@<crew>`` shall run the
   protected local checks (docs tests, strict clean build, release QA, and
   ``REQ_TD_RELEASE_VERSION`` check) and record commands, ``P``, results, and
   platform/publication limits.

.. vc:: Preflight evidence covers the exact committed candidate
   :id: VC_TD_RELEASE_PREFLIGHT_EVIDENCE_COVERS
   :status: approved
   :verifies: REQ_TD_RELEASE_PREFLIGHT

   The applicable local check records identify P, commands and results after all release
   content and archive moves are final.

.. vc:: Preflight evidence states its platform and publication limits
   :id: VC_TD_RELEASE_PREFLIGHT_EVIDENCE_STATES
   :status: approved
   :verifies: REQ_TD_RELEASE_PREFLIGHT

   The Contract distinguishes network/build failure, untested runner behavior,
   and partial publication where applicable. It identifies the prerequisites
   whose failure prevents any configured target from being published.

.. req:: Release Revalidation Triggers
   :id: REQ_TD_RELEASE_REVALIDATION
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :specializes: REQ_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   If a workflow input path differs from the last successful tag run, an
   environment change occurred, or no prior successful tag run exists, then
   ``Admin`` shall record the fired triggers and run a User-authorized
   validation-only workflow run on a pushed branch of ``P`` (reviewed by
   ``Quality``).

   Every successful tag run records run, commit, runner image, and resolved
   build-tool versions as the next comparison baseline.

.. vc:: Revalidation is conditional on observable staleness
   :id: VC_TD_RELEASE_REVALIDATION_CONDITIONAL_OBSERVABLE
   :status: approved
   :verifies: REQ_TD_RELEASE_REVALIDATION

   Trigger dispositions reference the last successful run and the explicit
   path and environment conditions; when no successful tag run exists, both
   are recorded as fired; no unconditional extra run is required.

.. vc:: Revalidation paths cover project workflow inputs
   :id: VC_TD_RELEASE_REVALIDATION_PATHS_COVER
   :status: approved
   :verifies: REQ_TD_RELEASE_REVALIDATION

   The recorded list identifies the project's workflow and protected input
   paths used to assess whether previous evidence is still applicable.

.. vc:: Revalidation evidence is recorded by Admin and reviewed by Quality
   :id: VC_TD_RELEASE_REVALIDATION_EVIDENCE_RECORDED
   :status: approved
   :verifies: REQ_TD_RELEASE_REVALIDATION

   Admin records workflow facts, path list, environment-change statement and
   fired triggers, and Quality reviews their sufficiency in Release
   verification.

.. vc:: Revalidation branch push has explicit User authorization
   :id: VC_TD_RELEASE_REVALIDATION_BRANCH_PUSH
   :status: approved
   :verifies: REQ_TD_RELEASE_REVALIDATION

   Before a validation-only branch push, the record contains the User's explicit
   authorization naming that run.

.. vc:: Successful tag runs establish the next comparison baseline
   :id: VC_TD_RELEASE_REVALIDATION_NEXT_BASELINE
   :status: approved
   :verifies: REQ_TD_RELEASE_REVALIDATION

   Each successful tag run records run, commit, runner image and resolved
   build-tool versions for the next release's environment comparison.

.. req:: Release Record Review And Isolation
   :id: REQ_TD_RELEASE_RECORD_REVIEW
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :specializes: REQ_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   Before either publication push, ``Quality`` and ``Admin`` shall each review
   the complete ``git diff P R`` (comparing tree states directly; in two-branch
   mode, squash commit ``R`` has a single parent on ``{release branch}`` and
   does not descend from ``P``) and reject any
   non-evidence change or path outside the release record, confirming ``R``
   records ``P``'s full SHA and the User's publication authorization
   (``REQ_TD_RELEASE_AUTHORIZATION``).

.. vc:: Manual record review gates publication on evidence-only changes
   :id: VC_TD_RELEASE_RECORD_REVIEW_MANUAL_GATES
   :status: approved
   :verifies: REQ_TD_RELEASE_RECORD_REVIEW

   Quality and Admin's dispositions for the exact P and R occur after local
   ``R`` exists and before either publication push, confirming the
   evidence-only diff and the recorded P and User authorization. Non-evidence
   edits or a second changed path block reuse of preflight.

.. vc:: Record isolation supports reuse of preflight evidence
   :id: VC_TD_RELEASE_RECORD_REVIEW_ISOLATION_SUPPORTS
   :status: approved
   :verifies: REQ_TD_RELEASE_RECORD_REVIEW

   Evidence shows the changed record is independent of the project's
   protected release inputs; a change to any such input requires new evidence.

.. req:: Release Notes Review And Publication Authorization
   :id: REQ_TD_RELEASE_AUTHORIZATION
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :specializes: REQ_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   Before merging to ``R``, ``Technical Writer`` shall present the release
   notes and Contract so the ``User`` checks ``Release notes`` (distinct from
   ``Release start``), explicitly authorizing branch/tag push and acknowledging
   local-only checks, runner-first execution, and no-tag-move remediation.

.. vc:: Tagged state already contains the reviewed publication authorization
   :id: VC_TD_RELEASE_AUTHORIZATION_TAGGED_STATE
   :status: approved
   :verifies: REQ_TD_RELEASE_AUTHORIZATION

   ``release/v{version}`` carries the record-only User-checked
   ``Release notes`` authorization commit before forming ``R``, and the exact
   local ``R`` contains that matching authorization with all required
   acknowledgements (in two-branch squash mode, provenance is verified on
   ``release/v{version}`` because ``R`` does not descend from it).

.. req:: Release Publication Sequence
   :id: REQ_TD_RELEASE_PUBLICATION
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :specializes: REQ_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   When all pre-``R`` gates, ``Quality`` ``proceed`` / ``No findings``, and
   ``Release notes`` authorization pass, the publishing ``Admin`` shall form
   local ``R`` (``Admin@<crew>`` in the crew worktree in two-branch mode; root
   ``Admin`` on a clean main checkout in single-branch mode), complete both
   ``git diff P R`` reviews before either push, push ``{release branch}``
   before the tag on ``R``, and commit post-tag hash/evidence entries
   (typically 1–2 commits) without moving the tag.

.. vc:: Publication follows verification on the authorized release commit
   :id: VC_TD_RELEASE_PUBLICATION_FOLLOWS_VERIFICATION
   :status: approved
   :verifies: REQ_TD_RELEASE_PUBLICATION

   In both branch topologies, failed or missing preflight, a failed or missing
   required validation-only run, an unchecked ``Release notes`` publication
   authorization, or missing or adverse Admin or Quality full-diff
   approval blocks both publication pushes. A validation-only branch push
   requires separate prior User permission naming the run. Direct Quality
   proceed and ``No findings`` are required independently of the diff review.

.. vc:: Post-tag evidence does not retroactively change the tagged state
   :id: VC_TD_RELEASE_PUBLICATION_POST_TAG_EVIDENCE
   :status: approved
   :verifies: REQ_TD_RELEASE_PUBLICATION

   A later record-only commit contains R, tag, run, outcome, and evidence
   for the configured publication targets;
   it does not move the tag.

.. vc:: Publication pushes the release branch before the release tag
   :id: VC_TD_RELEASE_PUBLICATION_PUSHES_BRANCH
   :status: approved
   :verifies: REQ_TD_RELEASE_PUBLICATION

   ``{release branch}`` is pushed first; the conforming tag sits only on
   release commit ``R`` and is pushed afterwards.

.. vc:: Publication confirms the configured target
   :id: VC_TD_RELEASE_PUBLICATION_CONFIRMS_CONFIGURED
   :status: approved
   :verifies: REQ_TD_RELEASE_PUBLICATION

   The publication evidence corresponds to the project's recorded target and
   authorized tag. Validation-only runs are not evidence of publication.

.. req:: Two-Branch Release Squash-Merges Candidate Into Release Branch
   :id: REQ_TD_RELEASE_PUBLICATION_SQUASH
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   In two-branch mode, ``Admin@<crew>`` shall squash-merge
   ``release/v{version}`` into ``{release branch}`` so ``R`` has exactly one
   parent equal to the prior ``{release branch}`` tip (single-branch mode
   retains a normal merge on the shared branch).

.. vc:: Two-branch release commit has sole parent equal to prior release tip
   :id: VC_TD_RELEASE_PUBLICATION_SQUASH
   :status: approved
   :verifies: REQ_TD_RELEASE_PUBLICATION_SQUASH

   In two-branch mode, ``R`` has exactly one parent and that parent equals the
   prior ``{release branch}`` tip; in single-branch mode, ``release/v{version}``
   is merged onto the shared branch without squashing.

.. req:: Release Publication Preserves Existing Tags And History
   :id: REQ_TD_RELEASE_HISTORY_PRESERVED
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   Release publication shall not rewrite, move, or delete existing published
   tags or prior commits on ``{release branch}``.

.. vc:: Existing published tags and release history remain unchanged
   :id: VC_TD_RELEASE_HISTORY_PRESERVED
   :status: approved
   :verifies: REQ_TD_RELEASE_HISTORY_PRESERVED

   The prior ``{release branch}`` tip remains an ancestor of the final
   published ``{release branch}`` tip, and comparing pre- and post-publication
   published tag refs and targets shows no moved, rewritten, or deleted tag.

.. req:: Release Post-Tag Failure Handling
   :id: REQ_TD_RELEASE_PUBLICATION_FAILURE
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   If any post-tag workflow fails (including partial publication), then
   publication shall stop with a blocker escalated to the ``User`` without
   moving or deleting the tag.

.. vc:: Post-tag workflow failure requires escalation
   :id: VC_TD_RELEASE_PUBLICATION_POST_TAG_WORKFLOW
   :status: approved
   :verifies: REQ_TD_RELEASE_PUBLICATION_FAILURE

   Failed post-tag runs, including partial publication where applicable, have
   a blocker/escalation disposition and an unmoved tag absent a User decision.

.. req:: Release Closure
   :id: REQ_TD_RELEASE_CLOSURE
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :specializes: REQ_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   When all other active Goals are ``checked @ <sha>`` and publication
   evidence is recorded, ``Project Manager`` shall complete administrative
   ``Closure`` (``Checked by: —``, ``done @ <sha>``), running contract
   statistics and releasing held crew and ``release-slot`` locks.

.. vc:: Release closure has complete terminal evidence
   :id: VC_TD_RELEASE_CLOSURE_COMPLETE_TERMINAL
   :status: approved
   :verifies: REQ_TD_RELEASE_CLOSURE

   The Closure Goal and Records establish terminal Goal evidence, publication
   outcome, checkout statistics, and lock release, with Project Manager
   responsible for closure.

.. req:: Release Two-Branch Back-Merge
   :id: REQ_TD_RELEASE_CLOSURE_BACKMERGE
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   Where ``{release branch}`` differs from ``{integration branch}``,
   ``Project Manager`` shall perform a normal merge (not squash or rebase) of
   the final post-tag evidence tip of ``{release branch}`` back into
   ``{integration branch}`` and push both branches at closure so ``R`` and its
   post-tag evidence commits are anchored in ``{integration branch}``'s
   history.

.. vc:: Two-branch release back-merges release branch into integration branch
   :id: VC_TD_RELEASE_CLOSURE_BACKMERGE_FINAL_TIP
   :status: approved
   :verifies: REQ_TD_RELEASE_CLOSURE_BACKMERGE

   In two-branch mode, Git history shows the final post-tag evidence tip of
   ``{release branch}`` back-merged into ``{integration branch}`` with a
   normal (two-parent) merge commit and both branches pushed; single-branch
   mode skips back-merge.

.. req:: Single-Branch Release Pushes Final Post-Tag Evidence
   :id: REQ_TD_RELEASE_CLOSURE_SINGLE_BRANCH_PUSH
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   Where ``{release branch}`` equals ``{integration branch}``,
   ``Project Manager`` shall push the shared branch's final post-tag evidence
   tip at closure without moving the release tag from ``R``.

.. vc:: Single-branch release publishes post-tag evidence while tag stays on R
   :id: VC_TD_RELEASE_CLOSURE_SINGLE_BRANCH_PUSH
   :status: approved
   :verifies: REQ_TD_RELEASE_CLOSURE_SINGLE_BRANCH_PUSH

   In single-branch mode, the published shared branch contains the final
   post-tag evidence tip while the release tag still points to exact ``R``.

Release Version Consistency
---------------------------

.. req:: Release Version Is Consistent
   :id: REQ_TD_RELEASE_VERSION
   :status: approved
   :implements: US_TD_RELEASE_CONTRACT
   :specializes: REQ_TD_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md

   The Release Contract shall record agreement between the tag, the newest
   release-notes heading, and the adopting project's release version
   metadata. Preflight shall run the project's version check on P; Quality
   reviews the evidence. The tag form, metadata source, and implementation
   of the check are project choices.

.. vc:: Release version agrees in tag, notes, and documentation
   :id: VC_TD_RELEASE_VERSION_TAG_NOTES_DOCS
   :status: approved
   :verifies: REQ_TD_RELEASE_VERSION

   The release record identifies matching tag, newest release-notes heading,
   and version metadata. A mismatch prevents a successful Version Goal.

.. vc:: The project identifies its release version evidence
   :id: VC_TD_RELEASE_VERSION_PROJECT_IDENTIFIES
   :status: approved
   :verifies: REQ_TD_RELEASE_VERSION

   The Version Goal identifies the project's release version metadata,
   independently of the installed Syspilot baseline and ontology schema.

.. vc:: Preflight records the project's version check on P
   :id: VC_TD_RELEASE_VERSION_PREFLIGHT_CHECK
   :status: approved
   :verifies: REQ_TD_RELEASE_VERSION

   Preflight names the version check and its result on the recorded P.

.. vc:: Release notes identify the reviewed version
   :id: VC_TD_RELEASE_VERSION_NOTES_IDENTIFY
   :status: approved
   :verifies: REQ_TD_RELEASE_VERSION

   The newest heading in the notes presented for review identifies the
   same version recorded in the Version Goal.

.. vc:: Version evidence has independent review
   :id: VC_TD_RELEASE_VERSION_INDEPENDENT_REVIEW
   :status: approved
   :verifies: REQ_TD_RELEASE_VERSION

   Admin records the evidence and Quality checks the Version Goal.
