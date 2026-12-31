Release Contract
================

User Story
----------

.. story:: Release Contract
   :id: US_GEN_RELEASE_CONTRACT
   :status: approved
   :priority: mandatory
   :tags: release, contract, publication
   :tracked_by: AREA_GENERIC

   As a stakeholder of a project adopting Syspilot, I want every publication
   governed by a Release Contract linking Changes, version, preflight, Quality
   judgment, and publication outcome, so that public releases are verified
   before the irreversible step.

.. ac:: Stakeholder can assess a publication from its Contract
   :id: AC_GEN_RELEASE_CONTRACT_STAKEHOLDER_ASSESS
   :status: approved
   :validates: US_GEN_RELEASE_CONTRACT

   Given a release is published, when a stakeholder inspects its Release
   Contract, then included Changes, version, preflight results, Quality
   judgment, and publication evidence trace cleanly to the release objective.

.. ac:: A release completes on local evidence with its limits stated
   :id: AC_GEN_RELEASE_CONTRACT_LOCAL_EVIDENCE_LIMITS
   :status: approved
   :validates: US_GEN_RELEASE_CONTRACT

   Given unchanged workflow inputs since the last successful tag run, when
   Admin runs preflight, then local checks suffice with limits acknowledged in
   User push authorization; any changed input triggers revalidation before
   tagging.

.. ac:: Release, notes, and documentation state one version
   :id: AC_GEN_RELEASE_CONTRACT_NOTES_DOCUMENTATION
   :status: approved
   :validates: US_GEN_RELEASE_CONTRACT

   Given a release tag, newest release-notes heading, and built version
   metadata, when the version check runs, then it passes only when all three
   agree (and record-only preflight edits leave preflight valid).

.. ac:: A published release leaves a clean tree
   :id: AC_GEN_RELEASE_CONTRACT_CLEAN_PUBLISHED_TREE
   :status: approved
   :validates: US_GEN_RELEASE_CONTRACT

   Given a release is published, when a stakeholder inspects ``docs/changes/``,
   then the Release Contract sits at its release record path, shipped Changes
   sit in ``docs/changes/v{version}/``, and none remains flat.

Release Contract Rules
----------------------

.. req:: Release Contract Initialization
   :id: REQ_GEN_RELEASE_CONTRACT
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :specializes: REQ_GEN_CONTRACT_HANDLING
   :realized_by: profiles/generic/contracts/release.md

   Every publication shall use a registered two-part Release Contract
   (``REQ_CONTRACT_TWO_PART``) initialized by ``Project Manager`` (holding
   ``release-slot`` and crew lock) on ``release/v{version}`` inside
   ``<repo>.worktrees/<crew>`` while keeping the main checkout on
   ``{integration branch}``.

   ``profiles/generic/contracts/release.md`` is the authoritative source for
   the header, ``## Intent``, ``## Records``, and 11-Goal table structure; this
   requirement does not duplicate them inline.

.. vc:: Release initialization establishes an authorized Contract
   :id: VC_GEN_RELEASE_CONTRACT_INITIALIZATION_ESTABLISHES
   :status: approved
   :verifies: REQ_GEN_RELEASE_CONTRACT

   The registered Contract initializes on ``release/v{version}`` with
   ``**Assigned crew:**``, ``## Resources``, ``Admin@<crew>`` as first
   receiver after ``Release start``, and ``Project Manager`` owning the
   Contract and closure.

.. req:: Release Scope And Gate Ownership
   :id: REQ_GEN_RELEASE_CONTRACT_OWNERSHIP
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   In every Release Contract, ``Project Manager`` shall own scope, open-Change
   inclusion, and release-gate content.

.. vc:: Release scope and gate content belong to Project Manager
   :id: VC_GEN_RELEASE_CONTRACT_SCOPE_GATE
   :status: approved
   :verifies: REQ_GEN_RELEASE_CONTRACT_OWNERSHIP

   Inspecting Part 2 confirms ``Project Manager`` owns Release scope,
   open-Change inclusion, and release-gate content.

.. req:: Release Notes And User Docs Ownership
   :id: REQ_GEN_RELEASE_CONTRACT_DOCS_OWNER
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   In every Release Contract, ``Technical Writer`` shall own release notes and
   user-facing documentation.

.. vc:: Release notes and user docs belong to Technical Writer
   :id: VC_GEN_RELEASE_CONTRACT_DOCS_OWNER_NOTES_USER
   :status: approved
   :verifies: REQ_GEN_RELEASE_CONTRACT_DOCS_OWNER

   Inspecting Part 2 confirms ``Technical Writer`` owns ``Release notes`` and
   ``Documentation``.

.. req:: Release User Authorization Gates
   :id: REQ_GEN_RELEASE_CONTRACT_USER_GATES
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   In every Release Contract, ``User`` alone shall check ``Release start``
   (preparation only) and ``Release notes`` (publication authorization).

.. vc:: User alone checks Release start and Release notes gates
   :id: VC_GEN_RELEASE_CONTRACT_USER_START_NOTES_GATES
   :status: approved
   :verifies: REQ_GEN_RELEASE_CONTRACT_USER_GATES

   Inspecting Part 2 confirms ``User`` alone checks ``Release start``
   (preparation only) and ``Release notes`` (publication authorization).

.. req:: Release Profile Toolchain Independence
   :id: REQ_GEN_RELEASE_CONTRACT_GENERIC_BOUNDARY
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   Profile release commands and publication targets shall remain
   project-specific, with ``generic`` requiring no ``tool-dev`` toolchain.

.. vc:: Generic Release stays independent of tool-dev toolchain
   :id: VC_GEN_RELEASE_CONTRACT_GENERIC_BOUNDARY_NO_TOOLCHAIN
   :status: approved
   :verifies: REQ_GEN_RELEASE_CONTRACT_GENERIC_BOUNDARY

   Inspecting ``profiles/generic/contracts/release.md`` confirms zero required
   ``tool-dev`` commands or Sphinx-Needs tools.

.. req:: Release Operation Mode And Start Gate
   :id: REQ_GEN_RELEASE_CONTRACT_GATE
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   The Release template shall offer only ``autonomous | user-guided`` (User
   reachable at publication), starting release work only after ``User`` checks
   ``Release start`` as ``checked @ <sha>`` with the Contract opened in the
   User's editor.

.. vc:: Release mode requires a reachable User
   :id: VC_GEN_RELEASE_CONTRACT_REACHABLE_USER
   :status: approved
   :verifies: REQ_GEN_RELEASE_CONTRACT_GATE

   The template defines complete ``autonomous``/``user-guided`` rules with no
   ``unattended`` mode, and publication evidence records the User reachable.

.. vc:: Release start request opens the governing Contract
   :id: VC_GEN_RELEASE_CONTRACT_START_REQUEST
   :status: approved
   :verifies: REQ_GEN_RELEASE_CONTRACT_GATE

   ``Project Manager`` opens the Release Contract in the User's editor in the
   same step requesting ``Release start``.

.. vc:: Release work starts only with the User release gate
   :id: VC_GEN_RELEASE_CONTRACT_USER_RELEASE_GATE
   :status: approved
   :verifies: REQ_GEN_RELEASE_CONTRACT_GATE

   Every release start path requires ``User``'s ``checked @ <sha>`` on
   ``Release start`` without authorizing push or publication.

.. req:: Release Scope And Defect Escalation
   :id: REQ_GEN_RELEASE_CONTRACT_DEFECTS
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   If a product or code defect outside Release-Contract scope is found during a
   Release, then Quality shall immediately block and escalate to
   ``Project Manager`` to abort the release for remediation via a Change
   Contract (applying max-5 rounds only to Release-Contract artifacts).

.. vc:: Out-of-scope product defects abort Release remediation immediately
   :id: VC_GEN_RELEASE_CONTRACT_DEFECTS_OUT_SCOPE
   :status: approved
   :verifies: REQ_GEN_RELEASE_CONTRACT_DEFECTS

   A walkthrough with an out-of-scope product defect blocks immediately for
   Change remediation rather than entering the Release max-5 review loop.

.. req:: Release Change Inventory
   :id: REQ_GEN_RELEASE_INVENTORY
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :specializes: REQ_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   Immediately after ``Release start``, ``Admin@<crew>`` shall build
   ``### Change Inventory`` (under ``Project Manager`` scope authority),
   requiring each included Change closed (or User-approved while open) and
   verifying its ``Example Sync`` Goal (or legacy row) checked or reasoned
   ``n/a``.

.. vc:: Release inventory has a disposition for every included Change
   :id: VC_GEN_RELEASE_INVENTORY_DISPOSITION_INCLUDED
   :status: approved
   :verifies: REQ_GEN_RELEASE_INVENTORY

   Every included Change is closed or User-approved while open, with
   ``Example Sync`` checked or reasoned ``n/a`` (or legacy equivalent).

.. req:: Release Notes Scope To User-Facing Changes
   :id: REQ_GEN_RELEASE_INVENTORY_NOTES_SCOPE
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   ``### Change Inventory`` shall classify each included Change as user-facing,
   Process Change, or internal, with release notes and Quality coverage checks
   covering only user-facing Changes in integration order.

.. vc:: Release notes cover only user-facing Changes while inventory archives all
   :id: VC_GEN_RELEASE_INVENTORY_NOTES_COVER
   :status: approved
   :verifies: REQ_GEN_RELEASE_INVENTORY_NOTES_SCOPE

   Templates classify all three Change kinds in ``Change Inventory``, archive
   all under ``docs/changes/v{version}/``, and scope release notes and Quality
   coverage checks to user-facing entries only.

.. req:: Release Change Archive Move
   :id: REQ_GEN_RELEASE_INVENTORY_ARCHIVE
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   Before preflight commit ``P``, ``Admin@<crew>`` shall commit
   content-unchanged moves of all included Change Contracts to
   ``docs/changes/v{version}/`` on ``release/v{version}`` without rewriting
   internal relative links or leaving shipped Contracts flat in
   ``docs/changes/``.

.. vc:: Release archives Change records before verification
   :id: VC_GEN_RELEASE_INVENTORY_ARCHIVES_CHANGE
   :status: approved
   :verifies: REQ_GEN_RELEASE_INVENTORY_ARCHIVE

   Git history confirms content-unchanged moves into
   ``docs/changes/v{version}/`` prior to ``P`` with none left flat.

.. req:: Release Local Preflight
   :id: REQ_GEN_RELEASE_PREFLIGHT
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :specializes: REQ_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   After notes, version heading, docs, and archived Changes are committed on
   ``release/v{version}``, preflight shall run the project's protected local
   checks (including ``REQ_GEN_RELEASE_VERSION``) on commit ``P`` and record
   commands, ``P``, results, and local-evidence limits.

   Generic uses project-defined checks without requiring tool-dev's toolchain.

.. vc:: Preflight evidence covers the exact committed candidate
   :id: VC_GEN_RELEASE_PREFLIGHT_EVIDENCE_COVERS
   :status: approved
   :verifies: REQ_GEN_RELEASE_PREFLIGHT

   Preflight records identify exact commit ``P``, commands, and results after
   all release content and archive moves are committed.

.. vc:: Preflight evidence states its platform and publication limits
   :id: VC_GEN_RELEASE_PREFLIGHT_EVIDENCE_STATES
   :status: approved
   :verifies: REQ_GEN_RELEASE_PREFLIGHT

   Records distinguish network/build failure, untested runner behavior, and
   partial publication, naming prerequisites blocking any target.

.. req:: Release Conditional Revalidation Trigger
   :id: REQ_GEN_RELEASE_REVALIDATION
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :specializes: REQ_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   If any protected workflow input path differs from the last successful tag
   run, an environment change occurred, or no prior successful tag run exists,
   then a validation-only workflow run on a pushed branch of ``P`` shall be
   required after recording separate prior User authorization naming that run.

.. vc:: Revalidation is conditional on observable staleness
   :id: VC_GEN_RELEASE_REVALIDATION_CONDITIONAL_OBSERVABLE
   :status: approved
   :verifies: REQ_GEN_RELEASE_REVALIDATION

   Trigger rows cite the last successful run plus path/environment checks
   (both fired when no prior tag run exists) with no unconditional extra run.

.. vc:: Revalidation branch push has explicit User authorization
   :id: VC_GEN_RELEASE_REVALIDATION_BRANCH_PUSH
   :status: approved
   :verifies: REQ_GEN_RELEASE_REVALIDATION

   Before pushing a validation-only branch, the record holds User's explicit
   authorization naming that run.

.. req:: Release Revalidation Evidence
   :id: REQ_GEN_RELEASE_REVALIDATION_EVIDENCE
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   When assessing release revalidation, ``Admin`` shall record workflow facts,
   project trigger paths, an environment-change statement, and fired triggers
   for ``Quality`` review in ``Release verification``.

.. vc:: Revalidation paths cover project workflow inputs
   :id: VC_GEN_RELEASE_REVALIDATION_PATHS_COVER
   :status: approved
   :verifies: REQ_GEN_RELEASE_REVALIDATION_EVIDENCE

   Recorded paths cover the adopting project's workflow and protected inputs.

.. vc:: Revalidation evidence is recorded by Admin and reviewed by Quality
   :id: VC_GEN_RELEASE_REVALIDATION_EVIDENCE_RECORDED
   :status: approved
   :verifies: REQ_GEN_RELEASE_REVALIDATION_EVIDENCE

   Admin records facts, path list, environment statement, and fired triggers,
   and Quality reviews sufficiency in ``Release verification``.

.. req:: Release Successful Tag Baseline
   :id: REQ_GEN_RELEASE_REVALIDATION_BASELINE
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   After each successful tag run, ``Admin`` shall record the run ID, commit,
   runner image, and resolved build-tool versions as the next release's
   environment-comparison baseline.

.. vc:: Successful tag runs establish the next comparison baseline
   :id: VC_GEN_RELEASE_REVALIDATION_NEXT_BASELINE
   :status: approved
   :verifies: REQ_GEN_RELEASE_REVALIDATION_BASELINE

   Each successful tag run records run ID, commit, runner image, and resolved
   build-tool versions for subsequent environment comparison.

.. req:: Release Record Review And Isolation
   :id: REQ_GEN_RELEASE_RECORD_REVIEW
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :specializes: REQ_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   Before either publication push, ``Quality`` and ``Admin`` shall each review
   the complete unfiltered ``git diff P R`` (comparing tree states directly;
   in two-branch mode, squash commit ``R`` has a single parent on
   ``{release branch}`` and does not descend from ``P``) and
   reject any change outside evidence lines in the release record, confirming
   ``R`` records ``P``'s full SHA and User-checked ``Release notes``
   authorization (``REQ_GEN_RELEASE_AUTHORIZATION``).

   No rename, deletion, mode change, or protected-input edit qualifies for
   preflight reuse.

.. vc:: Manual record review gates publication on evidence-only changes
   :id: VC_GEN_RELEASE_RECORD_REVIEW_MANUAL_GATES
   :status: approved
   :verifies: REQ_GEN_RELEASE_RECORD_REVIEW

   Both Quality and Admin dispositions for exact ``P`` and ``R`` occur after
   local ``R`` exists and before either publication push, confirming the
   evidence-only diff, recorded ``P``, and User authorization; any other edit
   or second path blocks reuse.

.. vc:: Record isolation supports reuse of preflight evidence
   :id: VC_GEN_RELEASE_RECORD_REVIEW_ISOLATION_SUPPORTS
   :status: approved
   :verifies: REQ_GEN_RELEASE_RECORD_REVIEW

   Evidence confirms the release record is independent of protected release
   inputs; changing any protected input forces new preflight.

.. req:: Release Notes Review And Publication Authorization
   :id: REQ_GEN_RELEASE_AUTHORIZATION
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :specializes: REQ_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   Before pushing ``{release branch}`` or the tag, ``User`` shall review the
   release notes (presented with the Contract by ``Technical Writer``) and
   record explicit publication authorization as ``checked @ <sha>`` on
   ``Release notes`` committed before ``R``, acknowledging local-only tests,
   tag-run runner proof, new-version fix without moving tags, and any
   triggered validation-only run.

.. vc:: Tagged state already contains the reviewed publication authorization
   :id: VC_GEN_RELEASE_AUTHORIZATION_TAGGED_STATE
   :status: approved
   :verifies: REQ_GEN_RELEASE_AUTHORIZATION

   ``release/v{version}`` carries the record-only User-checked
   ``Release notes`` authorization commit before forming ``R``, and the exact
   local ``R`` contains that matching authorization with all required
   acknowledgements (in two-branch squash mode, provenance is verified on
   ``release/v{version}`` because ``R`` does not descend from it).

.. req:: Release Publication Gate
   :id: REQ_GEN_RELEASE_PUBLICATION
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :specializes: REQ_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   Before any publication push, the candidate shall hold passed preflight,
   any required validation-only run (with its own prior User permission),
   Quality's direct ``proceed`` with ``No findings``, both ``git diff P R``
   reviews (``REQ_GEN_RELEASE_RECORD_REVIEW``), and the User-checked
   ``Release notes`` publication authorization.

.. vc:: Publication follows verification on the authorized release commit
   :id: VC_GEN_RELEASE_PUBLICATION_FOLLOWS_VERIFICATION
   :status: approved
   :verifies: REQ_GEN_RELEASE_PUBLICATION

   Missing/failed preflight, required validation-only run, User-checked
   ``Release notes``, direct Quality ``proceed``/``No findings``, or either
   full-diff review blocks both pushes.

.. req:: Release Publication Branch And Tag Topology
   :id: REQ_GEN_RELEASE_PUBLICATION_TOPOLOGY
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   When publishing, the publishing Admin shall acquire the ``{release branch}``
   lock, form ``R`` (``Admin@<crew>`` in the crew worktree in two-branch mode;
   root ``Admin`` on the main checkout in single-branch mode per
   ``REQ_GEN_RELEASE_PUBLICATION_SINGLE_BRANCH``), push ``{release branch}``
   before pushing the ``REQ_GEN_RELEASE_VERSION``-conforming tag on ``R``, and
   release the lock.

.. vc:: Publication pushes the release branch before the release tag
   :id: VC_GEN_RELEASE_PUBLICATION_PUSHES_BRANCH
   :status: approved
   :verifies: REQ_GEN_RELEASE_PUBLICATION_TOPOLOGY

   ``{release branch}`` is pushed before the conforming tag placed solely on
   ``R``, under the ``{release branch}`` Resource Mutex lock.

.. req:: Two-Branch Release Squash-Merges Candidate Into Release Branch
   :id: REQ_GEN_RELEASE_PUBLICATION_SQUASH
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   In two-branch mode, ``Admin@<crew>`` shall squash-merge
   ``release/v{version}`` into ``{release branch}`` so ``R`` has exactly one
   parent equal to the prior ``{release branch}`` tip (single-branch mode
   retains a normal merge on the shared branch).

.. vc:: Two-branch release commit has sole parent equal to prior release tip
   :id: VC_GEN_RELEASE_PUBLICATION_SQUASH
   :status: approved
   :verifies: REQ_GEN_RELEASE_PUBLICATION_SQUASH

   In two-branch mode, ``R`` has exactly one parent and that parent equals the
   prior ``{release branch}`` tip; in single-branch mode, ``release/v{version}``
   is merged onto the shared branch without squashing.

.. req:: Release Publication Preserves Existing Tags And History
   :id: REQ_GEN_RELEASE_HISTORY_PRESERVED
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   Release publication shall not rewrite, move, or delete existing published
   tags or prior commits on ``{release branch}``.

.. vc:: Existing published tags and release history remain unchanged
   :id: VC_GEN_RELEASE_HISTORY_PRESERVED
   :status: approved
   :verifies: REQ_GEN_RELEASE_HISTORY_PRESERVED

   The prior ``{release branch}`` tip remains an ancestor of the final
   published ``{release branch}`` tip, and comparing pre- and post-publication
   published tag refs and targets shows no moved, rewritten, or deleted tag.

.. req:: Single-Branch Publication Crew-To-Root Handoff
   :id: REQ_GEN_RELEASE_PUBLICATION_SINGLE_BRANCH
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   Where ``{release branch}`` equals ``{integration branch}`` on the main
   checkout, ``Admin@<crew>`` shall hand off ``Publication`` to root ``Admin``
   before any main-checkout mutation so crew Actors stay off the main
   checkout.

.. vc:: Single-branch Publication transfers to root Admin
   :id: VC_GEN_RELEASE_PUBLICATION_SINGLE_BRANCH_TRANSFERS_ROOT
   :status: approved
   :verifies: REQ_GEN_RELEASE_PUBLICATION_SINGLE_BRANCH

   Independently of merge/push order, single-branch walkthroughs verify a
   committed ``Admin@<crew> -> root Admin`` handoff before any main-checkout
   mutation.

.. req:: Single-Branch Dirty-Checkout Safeguard
   :id: REQ_GEN_RELEASE_PUBLICATION_DIRTY_CHECKOUT
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   If the main checkout is dirty during single-branch ``Publication``, then
   root ``Admin`` shall stop with a concrete blocker without stashing or
   discarding existing changes.

.. vc:: Dirty main checkout blocks single-branch Publication without stash or discard
   :id: VC_GEN_RELEASE_PUBLICATION_DIRTY_CHECKOUT_BLOCKS
   :status: approved
   :verifies: REQ_GEN_RELEASE_PUBLICATION_DIRTY_CHECKOUT

   Independently of merge/push order, a dirty main checkout during
   single-branch ``Publication`` stops with a concrete blocker while leaving
   existing changes unstashed and undiscarded.

.. req:: Post-Tag Evidence Commit
   :id: REQ_GEN_RELEASE_PUBLICATION_POST_TAG
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   After tagging, ``Admin`` shall commit post-tag evidence (``R`` SHA, tag,
   workflow run, outcome, target evidence) in a later record-only commit
   without moving the tag.

.. vc:: Post-tag evidence does not retroactively change the tagged state
   :id: VC_GEN_RELEASE_PUBLICATION_POST_TAG_EVIDENCE
   :status: approved
   :verifies: REQ_GEN_RELEASE_PUBLICATION_POST_TAG

   A post-tag record-only commit records ``R``, tag, run, outcome, and target
   evidence without moving the tag.

.. vc:: Publication confirms the configured target
   :id: VC_GEN_RELEASE_PUBLICATION_CONFIRMS_CONFIGURED
   :status: approved
   :verifies: REQ_GEN_RELEASE_PUBLICATION_POST_TAG

   Recorded publication evidence matches the configured target and authorized
   tag; validation-only runs do not count as publication evidence.

.. req:: Post-Tag Failure Escalation
   :id: REQ_GEN_RELEASE_PUBLICATION_FAILURE
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   If a post-tag workflow or partial publication fails, then ``Admin`` shall
   stop publication and escalate to ``User`` with the tag left unmoved pending
   a User decision.

.. vc:: Post-tag workflow failure requires escalation
   :id: VC_GEN_RELEASE_PUBLICATION_POST_TAG_WORKFLOW
   :status: approved
   :verifies: REQ_GEN_RELEASE_PUBLICATION_FAILURE

   Failed post-tag runs (including partial publication) leave a blocker,
   escalation to User, and an unmoved tag absent a User decision.

.. req:: Release Closure
   :id: REQ_GEN_RELEASE_CLOSURE
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :specializes: REQ_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   Once all other active Goals are ``checked @ <sha>`` and publication
   evidence is recorded, ``Project Manager`` shall complete ``Closure``
   (``Checked by: —``, ``done @ <sha>``), run contract statistics, and release
   crew and ``release-slot`` locks.

.. vc:: Release closure has complete terminal evidence
   :id: VC_GEN_RELEASE_CLOSURE_COMPLETE_TERMINAL
   :status: approved
   :verifies: REQ_GEN_RELEASE_CLOSURE

   Closure Goal and Records prove terminal Goal states, publication outcome,
   checkout statistics, and release of crew and ``release-slot`` locks.

.. req:: Release Two-Branch Back-Merge
   :id: REQ_GEN_RELEASE_CLOSURE_BACKMERGE
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   Where ``{release branch}`` differs from ``{integration branch}``,
   ``Project Manager`` shall perform a normal merge (not squash or rebase) of
   the final evidence tip of ``{release branch}`` back into
   ``{integration branch}`` and push both branches at closure so ``R`` and its
   post-tag evidence commits are anchored in ``{integration branch}``'s
   history.

.. vc:: Two-branch release back-merges release branch into integration branch
   :id: VC_GEN_RELEASE_CLOSURE_BACKMERGE_INTEGRATION_BRANCH
   :status: approved
   :verifies: REQ_GEN_RELEASE_CLOSURE_BACKMERGE

   In two-branch mode, Git history shows the final post-tag evidence tip of
   ``{release branch}`` back-merged into ``{integration branch}`` with a
   normal (two-parent) merge commit and both branches pushed; single-branch
   mode skips back-merge.

Release Version Consistency
---------------------------

.. req:: Release Version Is Consistent
   :id: REQ_GEN_RELEASE_VERSION
   :status: approved
   :implements: US_GEN_RELEASE_CONTRACT
   :specializes: REQ_GEN_RELEASE_CONTRACT
   :realized_by: profiles/generic/contracts/release.md

   The Release Contract shall verify on commit ``P`` (via the adopting
   project's version check, reviewed by ``Quality``) that the tag, newest
   release-notes heading, and release version metadata agree.

   Tag form, metadata source, and check implementation are project choices.

.. vc:: Release version agrees in tag, notes, and documentation
   :id: VC_GEN_RELEASE_VERSION_TAG_NOTES_DOCS
   :status: approved
   :verifies: REQ_GEN_RELEASE_VERSION

   The record shows matching tag, newest release-notes heading, and metadata;
   any mismatch fails the ``Version`` Goal.

.. vc:: The project identifies its release version evidence
   :id: VC_GEN_RELEASE_VERSION_PROJECT_IDENTIFIES
   :status: approved
   :verifies: REQ_GEN_RELEASE_VERSION

   The ``Version`` Goal names the project's version metadata independently of
   the Syspilot baseline and ontology schema.

.. vc:: Preflight records the project's version check on P
   :id: VC_GEN_RELEASE_VERSION_PREFLIGHT_CHECK
   :status: approved
   :verifies: REQ_GEN_RELEASE_VERSION

   Preflight names the version check command and result on recorded ``P``.

.. vc:: Release notes identify the reviewed version
   :id: VC_GEN_RELEASE_VERSION_NOTES_IDENTIFY
   :status: approved
   :verifies: REQ_GEN_RELEASE_VERSION

   The newest heading in the reviewed release notes matches the ``Version``
   Goal version.

.. vc:: Version evidence has independent review
   :id: VC_GEN_RELEASE_VERSION_INDEPENDENT_REVIEW
   :status: approved
   :verifies: REQ_GEN_RELEASE_VERSION

   Admin records the version evidence and Quality checks the ``Version`` Goal.
