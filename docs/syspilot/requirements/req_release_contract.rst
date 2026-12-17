Release Contract
================

.. req:: Release Contract Definitions, Intent And Goals
   :id: SYSP_REQ_RELEASE_CONTRACT
   :status: approved
   :implements: SYSP_US_RELEASE_CONTRACT
   :specializes: SYSP_REQ_CONTRACT_HANDLING
   :realized_by: docs/Syspilot Contracts/release.md

   Every publication shall use a Release Contract initialized by Project Manager
   from the canonical template at ``docs/releases/v{version}.md`` after
   acquiring ``release-slot`` and an assigned crew lock via the Jarvis Resource
   Mutex, creating and checking out a distinct release preparation branch
   ``release/v{version}`` from ``development`` / ``{integration branch}``
   inside ``<repo>.worktrees/<crew>``, recording ``**Assigned crew:**`` and
   ``## Resources`` (covering ``release-slot``, the assigned crew,
   ``{integration branch}`` and ``{release branch}``, deduplicated in
   single-branch mode), and committing before first handoff to
   ``Admin@<crew>``. Release preparation work shall execute on
   ``release/v{version}`` inside the assigned crew worktree without switching
   the main checkout off ``development`` / ``{integration branch}``.
   Project Manager shall own the Contract, what the release gate checks and
   publishes, and mandatory-consultee
   acceptance decisions on release workflow or gate changes (while Admin owns
   workflow wiring and Quality independently reviews changes).
   The Contract shall be listed in the registry.

   Its template shall offer only ``autonomous | user-guided`` with their complete
   rules, agreed with the User; publication shall require the User reachable.
   Only the User checking ``Release start`` as ``checked @ <sha>`` shall
   authorize release work.

   The canonical template and both Flight Profiles shall use
   ``SYSP_REQ_CONTRACT_TWO_PART``. Intent shall state the release outcome,
   included scope and known limitations. Immediately after the User checks
   ``Release start``, Project Manager hands off to ``Admin@<crew>`` on
   ``release/v{version}`` inside the assigned crew worktree. The Goals table
   shall assign these Owner / Checked by pairs (11 Goals):

   - ``Release start``: Project Manager / User (authorizes release preparation
     only; never authorizes branch or tag push);
   - ``Change inventory``: Admin / Quality (``Admin@<crew>`` prepares the
     inventory table and classifications in the crew worktree; Project Manager
     retains scope and open-Change inclusion authority);
   - ``Version``, ``Archive``, ``Infrastructure`` and ``Preflight``: Admin /
     Quality;
   - ``Release notes``: Technical Writer / User (User reviews the candidate's
     release notes and checking this Goal explicitly authorizes publication —
     pushing the release branch and tag — once all technical gates pass);
   - ``Documentation``: Technical Writer / Quality;
   - ``Release verification``: Quality / Admin (Admin confirms receipt of
     Quality's direct proceed and no open findings, not a second Quality
     review);
   - ``Publication``: publishing Admin / Project Manager (``Admin@<crew>`` in
     two-branch mode inside the crew worktree; root ``Admin`` only in
     single-branch mode on a clean shared main checkout);
   - ``Closure``: Project Manager / ``—`` (administrative completion at
     ``done @ <sha>`` once all prior active Goals are ``checked @ <sha>``).

   Quality's max-5 review rounds rule (``SYSP_REQ_CONTRACT_STATE``) applies in
   a Release only to findings against Release-Contract work itself (such as
   archive, release notes, version, or release docs); any product or code
   defect outside Release-Contract scope cannot be fixed inside a Release and
   shall immediately block and escalate to Project Manager to abort the
   release for remediation via a Change Contract.

   Records shall hold the version, inventory, preflight commands and results,
   trigger and runner evidence, verification, uniform
   ``### Findings & Final Approval``
   (``Round | Severity | Goal | Owner | Finding or approval | Commit``),
   authorizations and publication/closure evidence. Profile commands and
   publication destinations shall stay project-specific; Generic shall not
   require Syspilot's toolchain. Technical Writer shall be the sole writer of
   ``docs/releasenotes.md`` and user-facing documentation.

.. vc:: Release initialization establishes an authorized Contract
   :id: SYSP_VC_RELEASE_CONTRACT_1
   :status: approved
   :verifies: SYSP_REQ_RELEASE_CONTRACT

   The registered Contract initializes the record at the stated path with
   ``**Assigned crew:**``, ``## Resources``, ``Admin@<crew>`` as first receiver
   after the User checks ``Release start``, and Project Manager as Contract and
   closure owner.

.. vc:: Release mode requires a reachable User
   :id: SYSP_VC_RELEASE_CONTRACT_2
   :status: approved
   :verifies: SYSP_REQ_RELEASE_CONTRACT

   The template offers complete autonomous/user-guided rules and no unattended
   mode; publication evidence shows the User reachable.

.. vc:: Release start request opens the governing Contract
   :id: SYSP_VC_RELEASE_CONTRACT_4
   :status: approved
   :verifies: SYSP_REQ_RELEASE_CONTRACT

   Project Manager opens the Contract in the User's editor in the same step
   that requests the User's Release start check.

.. vc:: Release work starts only with the User release gate
   :id: SYSP_VC_RELEASE_CONTRACT_5
   :status: approved
   :verifies: SYSP_REQ_RELEASE_CONTRACT

   Every release start path requires the User's ``checked @ <sha>`` on
   ``Release start``; this does not authorize push or publication.

.. vc:: Release artifact ownership has a single statement
   :id: SYSP_VC_RELEASE_CONTRACT_3
   :status: approved
   :verifies: SYSP_REQ_RELEASE_CONTRACT

   All declared Goals have one Owner and one checker (or ``—`` on
   administrative ``Closure``) in Part 2, with Intent immediately before Goals
   and evidence in Records. The User alone checks the two distinct
   authorization Goals (``Release start`` for preparation and
   ``Release notes`` for release-notes review and publication authorization).

.. req:: Release Change Inventory And Archive
   :id: SYSP_REQ_RELEASE_INVENTORY
   :status: approved
   :implements: SYSP_US_RELEASE_CONTRACT
   :specializes: SYSP_REQ_RELEASE_CONTRACT
   :realized_by: docs/Syspilot Contracts/release.md

   Project Manager shall retain scope and open-Change inclusion authority,
   requiring each included Change closed or a recorded User decision for its
   inclusion while open. Immediately after ``Release start``,
   ``Admin@<crew>`` shall prepare ``Change Inventory`` on
   ``release/v{version}`` inside the assigned crew worktree, verifying the
   ``Example Sync`` Goal of each included Change that carries one as checked
   or reasoned ``n/a`` (recognizing legacy ``complete`` or reasoned
   ``not applicable`` rows and recording absence for older Changes).
   Flight Profile sync updates shall not be deferred to release-time merging.

   Before preflight, ``Admin@<crew>`` shall commit content-unchanged moves of
   all included Change Contracts to ``docs/changes/v{version}/`` on the release
   preparation branch ``release/v{version}`` inside the assigned crew worktree.
   Internal relative links shall not be rewritten. No shipped Contract shall
   remain directly in ``docs/changes/``.

   ``Change Inventory`` shall explicitly distinguish user-facing Changes from
   Process Change contracts and purely internal Changes (those with no
   user-facing product impact). All included Changes stay in ``Change Inventory``
   and are archived under ``docs/changes/v{version}/``, while user-facing
   release notes (``docs/releasenotes.md`` in Syspilot, ``{release notes file}``
   in Flight Profile templates) cover only user-facing Changes in integration order
   and exclude Process Change contracts and purely internal Changes. Quality's
   independent release verification shall check release-notes coverage only for
   user-facing entries.

.. vc:: Release inventory has a disposition for every included Change
   :id: SYSP_VC_RELEASE_INVENTORY_1
   :status: approved
   :verifies: SYSP_REQ_RELEASE_INVENTORY

   Each included Change is closed or explicitly User-approved while open;
   its existing Example Sync Goal is checked or reasoned n/a, or its legacy
   Example sync row is complete or reasoned not applicable.

.. vc:: Release archives Change records before verification
   :id: SYSP_VC_RELEASE_INVENTORY_2
   :status: approved
   :verifies: SYSP_REQ_RELEASE_INVENTORY

   Git history shows content-unchanged moves into the version archive before P;
   no included record remains flat, and a move after P fails the record rule.

.. vc:: Release notes cover only user-facing Changes while inventory archives all
   :id: SYSP_VC_RELEASE_INVENTORY_3
   :status: approved
   :verifies: SYSP_REQ_RELEASE_INVENTORY

   The canonical and Flight Profile Release templates distinguish user-facing
   Changes from Process Change and purely internal Changes in ``Change Inventory``,
   archive every included Change under ``docs/changes/v{version}/``, require
   release-notes entries only for user-facing Changes, and instruct Quality to
   check release-notes coverage only for user-facing entries.

.. req:: Release Local Preflight
   :id: SYSP_REQ_RELEASE_PREFLIGHT
   :status: approved
   :implements: SYSP_US_RELEASE_CONTRACT
   :specializes: SYSP_REQ_RELEASE_CONTRACT
   :realized_by: docs/Syspilot Contracts/release.md

   Preflight shall run on the intended commit P on the release preparation
   branch ``release/v{version}`` (branched from ``development`` /
   ``{integration branch}`` inside the assigned crew worktree) after notes,
   version heading, documentation and archived Changes are committed.
   It shall record commands, commit and results for exactly four local checks:
   build-runner tests, strict clean documentation build, release QA suites and
   the shared automated version check of ``SYSP_REQ_RELEASE_VERSION``.

   The Contract shall state the build's external-inventory network requirement
   and that local evidence proves neither runner-platform execution nor
   publication; path case, line endings and runner-only tools may fail after tagging.
   Unavailable inventory shall be recorded as environment failure, not content failure.
   It shall state the configured publication gates and that a failure after
   the tag can leave a partial publication only if a target was already
   published. For Syspilot, the publication gates and single target are
   defined in ``SYSP_REQ_RELEASE_PUBLICATION``.

.. vc:: Preflight evidence covers the exact committed candidate
   :id: SYSP_VC_RELEASE_PREFLIGHT_1
   :status: approved
   :verifies: SYSP_REQ_RELEASE_PREFLIGHT

   Four local check records identify P, commands and results after all release
   content and archive moves are final.

.. vc:: Preflight evidence states its platform and publication limits
   :id: SYSP_VC_RELEASE_PREFLIGHT_2
   :status: approved
   :verifies: SYSP_REQ_RELEASE_PREFLIGHT

   The Contract distinguishes network/build failure, untested runner behavior,
   and partial publication where applicable. It identifies the prerequisites
   whose failure prevents any configured target from being published.

.. req:: Release Revalidation Triggers
   :id: SYSP_REQ_RELEASE_REVALIDATION
   :status: approved
   :implements: SYSP_US_RELEASE_CONTRACT
   :specializes: SYSP_REQ_RELEASE_CONTRACT
   :realized_by: docs/Syspilot Contracts/release.md

   A validation-only workflow run on a pushed branch of P shall be required
   only when an input path differs from the last successful tag run or Admin
   records an environment change since that run. When no successful tag run
   exists to compare against, both triggers count as fired. Before pushing the
   branch, the Contract shall record the User's explicit authorization naming
   that run.

   The trigger list shall include workflow definition, version checker,
   dependency/lock files, installed Python/Sphinx versions and all documentation
   configuration inputs except release notes. The notes exception shall hold
   only while heading parsing stays in the checker and configuration; a new
   parser file shall join the list.

   Admin shall record workflow facts, the trigger path list, the
   environment-change statement and which triggers fired, and Quality shall
   review their sufficiency in Release verification. Every successful tag run
   shall record run, commit, runner image and resolved build-tool versions in
   the release record as the next environment-comparison baseline.

.. vc:: Revalidation is conditional on observable staleness
   :id: SYSP_VC_RELEASE_REVALIDATION_1
   :status: approved
   :verifies: SYSP_REQ_RELEASE_REVALIDATION

   Trigger dispositions reference the last successful run and the explicit
   path and environment conditions; when no successful tag run exists, both
   are recorded as fired; no unconditional extra run is required.

.. vc:: Revalidation paths preserve the notes exception boundary
   :id: SYSP_VC_RELEASE_REVALIDATION_2
   :status: approved
   :verifies: SYSP_REQ_RELEASE_REVALIDATION

   The recorded list contains the required inputs; release notes are excepted
   only under the two-parser condition, with new parser paths included.

.. vc:: Revalidation evidence is recorded by Admin and reviewed by Quality
   :id: SYSP_VC_RELEASE_REVALIDATION_3
   :status: approved
   :verifies: SYSP_REQ_RELEASE_REVALIDATION

   Admin records workflow facts, path list, environment-change statement and
   fired triggers, and Quality reviews their sufficiency in Release
   verification.

.. vc:: Revalidation branch push has explicit User authorization
   :id: SYSP_VC_RELEASE_REVALIDATION_4
   :status: approved
   :verifies: SYSP_REQ_RELEASE_REVALIDATION

   Before a validation-only branch push, the record contains the User's explicit
   authorization naming that run.

.. vc:: Successful tag runs establish the next comparison baseline
   :id: SYSP_VC_RELEASE_REVALIDATION_5
   :status: approved
   :verifies: SYSP_REQ_RELEASE_REVALIDATION

   Each successful tag run records run, commit, runner image and resolved
   build-tool versions for the next release's environment comparison.

.. req:: Release Record Review And Isolation
   :id: SYSP_REQ_RELEASE_RECORD_REVIEW
   :status: approved
   :implements: SYSP_US_RELEASE_CONTRACT
   :specializes: SYSP_REQ_RELEASE_CONTRACT
   :realized_by: docs/Syspilot Contracts/release.md

   Before either publication push, Quality and Admin shall each review the
   complete, unfiltered ``git diff P R`` between the preflighted commit P and
   the exact release commit R, and record their dispositions. R shall descend
   from P. The diff shall show only evidence lines in
   ``docs/releases/v{version}.md``, with no rename, deletion, or mode change.
   Reviewers shall confirm that R records P's full SHA and contains the
   User-checked ``Release notes`` Goal and explicit publication authorization
   required by ``SYSP_REQ_RELEASE_AUTHORIZATION``. Non-evidence changes,
   including any other changed path, shall be rejected or require new preflight.

   The record-only exception shall hold only while the build excludes
   ``docs/releases/`` and no automated build, QA, or publication step uses
   those records as inputs.
   The introducing Change and any later Change adding a reader shall evidence
   this with the configuration exclusion and a build/QA run using an altered
   record, not a reference scan alone.

.. vc:: Manual record review gates publication on evidence-only changes
   :id: SYSP_VC_RELEASE_RECORD_REVIEW_1
   :status: approved
   :verifies: SYSP_REQ_RELEASE_RECORD_REVIEW

   Quality and Admin's dispositions for the exact P and R confirm the
   evidence-only diff and the recorded P and User authorization. Non-evidence
   edits or a second changed path block reuse of preflight.

.. vc:: Record isolation supports reuse of preflight evidence
   :id: SYSP_VC_RELEASE_RECORD_REVIEW_2
   :status: approved
   :verifies: SYSP_REQ_RELEASE_RECORD_REVIEW

   Configuration excludes release and archived Change records. Evidence for
   the introducing/reader-adding Change includes altered-record build and QA,
   with no automated build, QA, or publication dependency on the release record.

.. req:: Release Notes Review And Publication Authorization
   :id: SYSP_REQ_RELEASE_AUTHORIZATION
   :status: approved
   :implements: SYSP_US_RELEASE_CONTRACT
   :specializes: SYSP_REQ_RELEASE_CONTRACT
   :realized_by: docs/Syspilot Contracts/release.md

   Publication shall require the User's review of the candidate's release
   notes and explicit authorization to push ``main`` (``{release branch}``)
   and the tag once all technical gates pass, recorded as the User-checked
   ``Release notes`` Goal (``checked @ <sha>``) distinct from
   ``Release start``. When requesting this check, Technical Writer shall
   present the release-notes file and Contract to the User.
   The combined authorization shall acknowledge local-only tests, runner
   execution first proven by the tag run, a new-version fix without moving the
   tag after failure, and any triggered validation-only run before push.
   It shall be committed in the record on ``release/v{version}`` before the
   merge to R, and reviewed by Quality; no append-only mechanism shall be
   claimed.

.. vc:: Tagged state already contains the reviewed publication authorization
   :id: SYSP_VC_RELEASE_AUTHORIZATION_1
   :status: approved
   :verifies: SYSP_REQ_RELEASE_AUTHORIZATION

   Git history places the record-only User-checked ``Release notes``
   publication authorization before R; R contains all acknowledgements and
   Quality's review covers them.

.. req:: Release Publication Evidence And Failure
   :id: SYSP_REQ_RELEASE_PUBLICATION
   :status: approved
   :implements: SYSP_US_RELEASE_CONTRACT
   :specializes: SYSP_REQ_RELEASE_CONTRACT
   :realized_by: docs/Syspilot Contracts/release.md, .github/workflows/release.yml

   Before any publication branch or tag push, the candidate P shall have
   passed preflight and any validation-only run required by
   ``SYSP_REQ_RELEASE_REVALIDATION``. The validation-only branch push requires
   its own prior User permission naming that run, distinct from the User's
   ``Release start`` check and the User-checked ``Release notes`` publication
   authorization.
   Publication also requires Quality's direct ``proceed`` judgment with
   ``No findings`` in ``### Findings & Final Approval`` and completed Admin and
   Quality full-diff review of P to R (``SYSP_REQ_RELEASE_RECORD_REVIEW``).

   In two-branch mode (``{release branch}``
   distinct from ``{integration branch}``), ``Admin@<crew>`` shall acquire the
   ``{release branch}`` Resource Mutex lock, check out ``{release branch}``
   inside the assigned crew worktree, merge ``release/v{version}`` to form R,
   push ``main`` / ``{release branch}``
   before the tag, place the tag only on R on ``main`` / ``{release branch}``,
   and release the lock. In single-branch mode (``{release branch}`` equals
   ``{integration branch}``, which remains checked out in the main checkout),
   ``Admin@<crew>`` shall hand off Publication to root ``Admin`` (so no crew
   Actor mutates the main checkout): root ``Admin`` shall acquire the shared
   branch Resource Mutex lock, verify the main checkout is clean (stopping with
   a concrete blocker if dirty, never stashing or discarding), merge
   ``release/v{version}`` into ``{release branch}`` on the main checkout to
   form R, push ``{release branch}``
   before the tag, record post-tag evidence on ``{release branch}``, release
   the branch lock, and hand back to root Project Manager for Closure (with no
   separate back-merge needed).
   The tag shall satisfy ``SYSP_REQ_RELEASE_VERSION``.

   Syspilot's release workflow shall create a GitHub Release only on a
   matching tag push and only after validation, the strict documentation
   build, and the release QA suites succeed. Manual runs shall validate and
   build without publishing. Neither path shall deploy GitHub Pages; a
   workflow documentation artifact is not a publication target.

   The record shall contain P and push authorization before R.
   Evidence unavailable in R (R SHA, tag, workflow run, outcome, and evidence
   for the configured publication targets) shall be committed after the tag
   in a later record-only commit without moving the tag. For Syspilot the
   publication target is the GitHub Release, with no Pages evidence required.

   Any workflow failure after tagging, including partial publication where
   applicable, shall stop publication work, record a blocker and escalate to
   the User. The tag shall remain; moving/deleting it or force-pushing shall
   require the User's decision.

.. vc:: Publication follows verification on the authorized release commit
   :id: SYSP_VC_RELEASE_PUBLICATION_1
   :status: approved
   :verifies: SYSP_REQ_RELEASE_PUBLICATION

   In both branch topologies, failed or missing preflight, a failed or missing
   required validation-only run, an unchecked ``Release notes`` publication
   authorization, or missing or adverse Admin or Quality full-diff
   approval blocks both publication pushes. A validation-only branch push
   requires separate prior User permission naming the run. Direct Quality
   proceed and ``No findings`` are required independently of the diff review.

.. vc:: Post-tag evidence does not retroactively change the tagged state
   :id: SYSP_VC_RELEASE_PUBLICATION_2
   :status: approved
   :verifies: SYSP_REQ_RELEASE_PUBLICATION

   A later record-only commit contains R, tag, run, outcome, and evidence
   for the configured publication targets (the GitHub Release for Syspilot);
   it does not move the tag.

.. vc:: Post-tag workflow failure requires escalation
   :id: SYSP_VC_RELEASE_PUBLICATION_3
   :status: approved
   :verifies: SYSP_REQ_RELEASE_PUBLICATION

   Failed post-tag runs, including partial publication where applicable, have
   a blocker/escalation disposition and an unmoved tag absent a User decision.

.. vc:: Publication pushes main before the release tag
   :id: SYSP_VC_RELEASE_PUBLICATION_4
   :status: approved
   :verifies: SYSP_REQ_RELEASE_PUBLICATION

   ``main`` is pushed first; the conforming tag sits only on release commit R
   on ``main`` and is pushed afterwards.

.. vc:: Syspilot publishes only a validated tagged GitHub Release
   :id: SYSP_VC_RELEASE_PUBLICATION_5
   :status: approved
   :verifies: SYSP_REQ_RELEASE_PUBLICATION

   For Syspilot, a matching tag run can create the GitHub Release only if
   validation, the strict documentation build, and release QA succeed.
   Failure or skipping of those prerequisites prevents release creation.
   A manual run executes validation and build but cannot create a release.
   Neither path deploys Pages or requests Pages-specific permissions.

.. req:: Release Closure
   :id: SYSP_REQ_RELEASE_CLOSURE
   :status: approved
   :implements: SYSP_US_RELEASE_CONTRACT
   :specializes: SYSP_REQ_RELEASE_CONTRACT
   :realized_by: docs/Syspilot Contracts/release.md

   Project Manager shall complete administrative ``Closure`` (``Checked by: —``,
   set to ``done @ <sha>``) only when all other active Goals are
   ``checked @ <sha>`` and publication evidence is recorded. In two-branch mode
   the release state on ``main`` shall be merged back into ``development``
   before both branches are pushed with the post-release evidence and closure
   record. In single-branch mode the shared branch shall be pushed without a
   back-merge. At checkout the Project Manager runs statistics and releases
   the held crew and release-slot locks.

.. vc:: Release closure has complete terminal evidence
   :id: SYSP_VC_RELEASE_CLOSURE_1
   :status: approved
   :verifies: SYSP_REQ_RELEASE_CLOSURE

   The Closure Goal and Records establish terminal Goal evidence, publication
   outcome, applicable back-merge and pushes, checkout statistics and lock
   release, with Project Manager responsible for closure.
