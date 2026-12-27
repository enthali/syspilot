Change Contract
===============

User Story
----------

.. story:: Change Contract
   :id: SYSP_US_CHANGE_CONTRACT
   :status: approved
   :priority: mandatory
   :tags: change, contract, traceability
   :tracked_by: AREA_CORE

   **As** a stakeholder of a change to versioned source code or documentation,
   **I want** every change to have a Change Contract that connects its intent,
   owned artifacts, durable decisions, evidence, quality judgment, validation
   disposition, and final outcome,
   **so that** I can understand what the change achieves and trust that it is
   complete without auditing the sequence of activities that produced it.

   **Context:**

   The Change Contract applies the generic Contract Document method to product
   changes. It makes the persistent outcome of architecture, implementation,
   testing, quality, and closure work inspectable while allowing each change to
   include only the artifacts it needs.

.. ac:: Stakeholder can assess a completed change from its outcome
   :id: SYSP_AC_CHANGE_CONTRACT_1
   :status: approved
   :validates: SYSP_US_CHANGE_CONTRACT

   Given a change to versioned source code or documentation is complete,
   When a stakeholder inspects its Change Contract,
   Then the stakeholder can relate the intended outcome to the included
   artifacts, durable decisions, completion evidence, quality judgment, user
   validation disposition, and closure outcome.

Requirements
------------

.. req:: Change Contract Definitions And Goals
   :id: SYSP_REQ_CHANGE_CONTRACT
   :status: approved
   :implements: SYSP_US_CHANGE_CONTRACT
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_HANDLING

   Every modification to versioned source code or documentation shall use a
   two-part Change Contract structured per ``SYSP_REQ_CONTRACT_DOCUMENTS``
   without repeating shared handling or Goal-state rules.
   Part 2 shall carry a compact header with ``Definitions``,
   ``Current responsibility``,
   ``Assigned crew``, ``Branch``, and ``Operation Mode``.

   Part 1 ``## Definitions`` shall define only Change-specific terms:

   - ``Operation Mode``: ``user-guided (default) | autonomous | unattended``
     with one concise rule each; the User agrees one mode before start and the
     instance retains only that rule. In ``unattended`` mode, an Actor unable
     to reach the User records ``USER REVIEW REQUIRED``, takes the simplest
     reversible path, keeps decision ownership, and leaves User checks open.
   - ``Start gate``: no work on other Goals starts until ``Intent & Release``
     is ``checked @ <sha>`` by ``User``; Project Manager opens the Contract in
     the User's editor when requesting release.
   - ``Execution topology``: Project Manager acquires an available crew lock
     via the Jarvis Resource Mutex, creates the feature branch inside
     ``<repo>.worktrees/<crew>`` (keeping the main checkout on
     ``{integration branch}``), holds the crew lock
     until closure, and acquires the integration-branch lock only for
     squash-integration and push. Crew Actors (``Role@<crew>``) never acquire
     their own crew lock. Promotion to a distinct ``{release branch}`` remains in a
     Release Contract.
   - ``Look-back``: if findings remain open in review round 3, before handing
     back, ``Quality`` shall commission a fresh subagent with the ``Intent``,
     handover log, findings history, and current diff asking *"What is the
     actual problem? Do we know the root cause? Is there a simpler way,
     including dropping a part or a requirement?"*. ``Quality`` revises its
     findings accordingly and records the outcome as a ``Look-back:`` row in
     ``### Findings & Final Approval``. ``Intent`` stays fixed unless changed
     by ``User``; the max-5 review rounds limit is unchanged.

   Part 2 ``## Intent`` shall contain only ``**Intent:**`` (what needs to
   change and why, leaving the solution space open) and ``**Oracle:**`` (the
   observable result proving the Intent). ``Intent & Release`` checks that the
   Intent and execution context are ready; it does not duplicate the Intent.

   ``## Goals`` (``Goal | Owner | Oracle | Checked by | Status``) shall carry
   the Change Goals:

   1. ``Intent & Release`` (``Project Manager`` / ``User``) — complete
      ``## Intent`` (``Intent`` and ``Oracle``), agreed Operation Mode, and
      feature branch in the assigned crew worktree.
   2. ``Architecture & Specification`` (``Architect`` / ``Quality``) —
      optional (``n/a`` with reason); affected Needs and architecture updated
      with clean strict docs build. In SDD templates, the Oracle shall name
      the project's impact skill script as authoritative for discovered Need
      IDs and require dispositions in ``### Impact``. Ontology-free
      ``generic`` omits the impact-script and ontology build gates.
   3. ``Design Review`` (``Developer`` / ``Architect``) — optional (``n/a``
      with reason reserved for skipping the Goal itself); one round before
      ``Implementation``, independent of ``Infrastructure Impact`` (either may
      run first, sequentially under single-writer ``Current responsibility``).
      ``### Design Review`` records up to three simpler alternatives (or one
      row reading ``"none"`` when none are proposed) with what each drops, and
      ``Architect`` records ``accept``/``reject`` decisions with reasons.
      Explicit exception to ``Quality`` checking technical Goals.
   4. ``Infrastructure Impact`` (``Admin`` / ``Quality``) — optional (``n/a``
      with reason); direct CI, workflow, packaging, runtime, and tooling
      confirmation in ``### Infrastructure & Tooling``, not Needs-only inference.
   5. ``Implementation`` (``Developer`` / ``Quality``) — optional (``n/a``
      with reason); realized code/templates match the specification.
   6. ``User Documentation`` (``Technical Writer`` / ``Quality``) — optional
      (``n/a`` with reason); affected guides updated with factual-owner review and
      applicable project documentation checks. Tool Development also checks
      the ``doc``/``includes`` links; Generic uses its project documentation map.
   7. ``Acceptance Testing`` (``Tester`` / ``Quality``) — optional (``n/a``
      with reason); domain requirement checks, adversarial walkthroughs for
      unautomated Markdown behavior, and the Change's single full-suite gate.
   8. ``User Validation`` (``Quality`` / ``User``) — observable outcome
      presented from the crew worktree and accepted directly by the User
      (``n/a`` only via explicit User delegation).
   9. ``Integration & Closure`` (``Project Manager`` / ``—``) — administrative
      closure completed with ``done @ <sha>`` once all prior active Goals are
      ``checked @ <sha>``: squash-integration into ``{integration branch}``,
      remote push, applicable contract statistics, and mutex
      release.

.. vc:: Change Contract uses declarative Definitions and nine Goals
   :id: SYSP_VC_CHANGE_CONTRACT_1
   :status: approved
   :verifies: SYSP_REQ_CHANGE_CONTRACT

   Both Flight Profile ``change.md`` templates follow
   ``SYSP_REQ_CONTRACT_DOCUMENTS`` with concise ``## Definitions``
   (``Operation Mode``, ``Start gate``, ``Execution topology``, ``Look-back``),
   no repeated shared handling or Goal-state prose, and only ``**Intent:**``
   and ``**Oracle:**`` in ``## Intent`` immediately before the
   nine-Goal ``## Goals`` table. ``Design Review`` assigns
   ``Owner: Developer`` and ``Checked by: Architect`` (explicit exception),
   runs before ``Implementation`` independently of ``Infrastructure Impact``,
   and reserves ``n/a (reason)`` for skipping the Goal while an empty table
   uses one row reading ``"none"``. Part 2 omits ``**Contract owner:**``, and
   ``Intent & Release`` asks for ``Intent``, ``Oracle``, mode, and feature
   branch only.

.. vc:: Change start authorization and unattended ownership remain unambiguous
   :id: SYSP_VC_CHANGE_CONTRACT_2
   :status: approved
   :verifies: SYSP_REQ_CHANGE_CONTRACT

   No work on other Goals starts before ``User`` sets ``Intent & Release`` to
   ``checked @ <sha>`` (with Project Manager opening the Contract in the
   User's editor), an instance retains only its chosen ``Operation Mode`` rule,
   and ``unattended`` decisions record ``USER REVIEW REQUIRED`` with
   reversible disposition while preserving Actor ownership and open User
   checks.

.. req:: Change Records And Tiered Verification
   :id: SYSP_REQ_CHANGE_VERIFICATION
   :status: approved
   :implements: SYSP_US_CHANGE_CONTRACT
   :specializes: SYSP_REQ_CHANGE_CONTRACT

   Part 2 ``## Records`` shall capture durable proof-of-work tables, with
   every substantive entry anchored to a Git commit hash:

   - ``### Impact`` (SDD templates; omitted in ontology-free ``generic``) —
     filled by ``Architect`` using the project's impact skill script as the
     authoritative source for discovered Need IDs, recording the ``Impact
     query`` line (start IDs, direction, depth), one row per reported ID with disposition
     ``no change | modified | added | removed``, and a Git hash. Directly
     identified artifacts outside the script's reach are recorded separately
     from the script results.
   - ``### Architecture Decision Records (ADR)`` — ``Architect``'s durable
     architecture decisions with rationale and Git hash (plus an optional
     ``Ontology Binding`` note only when an SDD ontology lacks ``doc`` Needs
     or typed links).
   - ``### Design Decision Records (DDR)`` — ``Developer``'s durable
     implementation and design decisions with rationale and Git hash.
   - ``### Design Review`` — records the one-round pre-``Implementation``
     simplicity review as
     ``Suggestion | Drops | Architect decision | Reason | Commit`` (up to
     three simpler alternatives, or one row reading ``"none"`` when none are
     proposed; ``n/a (reason)`` on the Goal row is reserved for skipping the
     Goal itself).
   - ``### Infrastructure & Tooling`` — follows ``Design Review`` and records ``Admin``'s
     directly confirmed changes or no-change assessments as
     ``Surface | Change or assessment | Rationale | Commit``; left empty when
     ``Infrastructure Impact`` is ``n/a``.
   - ``### Verification`` — tiered verification records with commands,
     outcomes, and Git hashes: ``Developer`` targeted checks (or reasoned
     non-applicability), ``Tester`` domain requirement tests, adversarial
     scenario walkthroughs for unautomated Markdown behavior, single
     full-suite gate run, and User-validation means, ``Admin`` verification
     checks, and ``Technical Writer`` factual-owner review. Standard Change
     templates do not require a separate executed-test-case register;
     projects with formal evidence requirements may add one.
   - ``### Findings & Final Approval`` — ``Quality``'s findings table using
     the uniform ``Round | Severity | Goal | Owner | Finding or approval |
     Commit`` schema and max-5 review rounds escalation from
     ``SYSP_REQ_CONTRACT_STATE`` (retaining resolved findings marked
     ``resolved @ <sha>`` with ``<sha>`` being the working-branch commit that
     resolves the finding, recording any Round-3 ``Look-back:`` outcome, or
     one explicit ``No findings`` row when clean) and ``Quality``'s final
     approval record, both with Git hash.

   Executable and machine-checkable structural verification (per
   ``SYSP_REQ_TD_CODING_GUIDELINES``) shall be automated; missing applicable
   automation remains an open finding. As ``Checked by`` on all technical
   Goals except ``Design Review`` (checked by ``Architect``), ``Quality`` shall review recorded evidence and applicable analysis results
   first (running its own checks only with a recorded insufficiency reason),
   guard Contracts against procedural workflow-prose creep, mark passing Goals
   ``checked @ <sha>``, and mark any failing Goal ``reopened`` back to its
   ``Owner``.

.. vc:: Change Records capture hash-anchored proof of work
   :id: SYSP_VC_CHANGE_VERIFICATION_1
   :status: approved
   :verifies: SYSP_REQ_CHANGE_VERIFICATION

   Part 2 ``## Records`` provides ``Impact`` (disposition for every
   impact-script ID and separate direct artifact entries in ``tool-dev``,
   omitted in ``generic``), ``ADR`` (Architect), ``DDR``
   (Developer), ``Design Review`` (Developer suggestions / Architect decisions,
   with ``"none"`` row when empty), ``Infrastructure & Tooling`` (Admin),
   ``Verification``, and ``Findings & Final Approval`` (retaining resolved
   findings as ``resolved @ <sha>`` with the resolving working-branch commit,
   Round-3 ``Look-back:`` row when triggered, explicit ``No findings`` row when
   clean, and final approval), each anchored with Git commit hashes.

.. vc:: Tiered verification and Quality Goal checking remain distinct
   :id: SYSP_VC_CHANGE_VERIFICATION_2
   :status: approved
   :verifies: SYSP_REQ_CHANGE_VERIFICATION

   Developer runs targeted checks, Tester runs domain checks, adversarial
   walkthroughs, and the single full-suite gate, Architect checks
   ``Design Review`` (explicit exception), and Quality acts as
   ``Checked by`` on the remaining technical Goals — reviewing recorded results first,
   reopening failing Goals directly to their Owners, and guarding against
   workflow prose.

.. req:: Change Validation And Closure
   :id: SYSP_REQ_CHANGE_CLOSURE
   :status: approved
   :implements: SYSP_US_CHANGE_CONTRACT
   :specializes: SYSP_REQ_CHANGE_CONTRACT

   ``Quality`` shall own ``User Validation`` inside the assigned crew
   worktree, where the feature branch and built environment are active, and
   present the observable outcome directly to the ``User`` after all technical
   Goals are ``checked @ <sha>`` and ``Findings & Final Approval`` records
   ``No findings`` and final approval. ``User`` shall set ``User Validation``
   to ``checked @ <sha>`` directly; forwarded claims establish neither Quality
   nor User decisions, and ``n/a`` applies only through explicit User
   delegation (never through ``Operation Mode``).

   ``Project Manager`` shall complete ``Integration & Closure`` only when all
   other non-``n/a`` Goals are ``checked @ <sha>``. Closure shall:

   - squash-integrate the feature branch into ``{integration branch}`` under the
     integration-branch Resource Mutex lock (unless ``Branch`` is recorded
     ``n/a`` with reason),
   - commit the closure record and push ``{integration branch}``
     to its configured remote (recording local-only when no remote
     is configured; a failed push blocks closure; feature branches stay
     local),
   - record the applicable profile's contract statistics, and
   - release the integration-branch and crew Resource Mutex locks.

.. vc:: User Validation occurs in the crew worktree with direct User acceptance
   :id: SYSP_VC_CHANGE_CLOSURE_1
   :status: approved
   :verifies: SYSP_REQ_CHANGE_CLOSURE

   ``User Validation`` is owned by ``Quality`` in the assigned crew worktree
   and checked directly by ``User`` (or explicit delegation), never inferred
   from ``Operation Mode`` or forwarded claims.

.. vc:: Change closure enforces integration, push, statistics, and lock release
   :id: SYSP_VC_CHANGE_CLOSURE_2
   :status: approved
   :verifies: SYSP_REQ_CHANGE_CLOSURE

   ``Integration & Closure`` requires all other active Goals to be
   ``checked @ <sha>`` and enforces squash-integration into ``development`` /
   ``{integration branch}``, remote push (or local-only record; failed push
   blocks), contract statistics capture, and Resource Mutex lock release
   without promotion to ``main``.
