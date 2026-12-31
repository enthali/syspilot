Change Contract
===============

User Story
----------

.. story:: Change Contract
   :id: US_CHANGE_CONTRACT
   :status: approved
   :priority: mandatory
   :tags: change, contract, traceability
   :tracked_by: AREA_CORE

   As a stakeholder of a versioned change, I want each change governed by a
   Change Contract linking intent, owned artifacts, decisions, evidence, and
   closure, so that completeness is verifiable without auditing prior chats.

.. ac:: Stakeholder can assess a completed change from its outcome
   :id: AC_CHANGE_CONTRACT_STAKEHOLDER_ASSESS
   :status: approved
   :validates: US_CHANGE_CONTRACT

   Given a change to versioned source or docs completes, when a stakeholder
   inspects its Change Contract, then they can trace the Intent to included
   artifacts, decisions, evidence, Quality judgment, User validation, and
   closure outcome.

Requirements
------------

.. req:: Two-Part Change Contract Structure
   :id: REQ_CHANGE_CONTRACT
   :status: approved
   :implements: US_CHANGE_CONTRACT
   :specializes: REQ_CONTRACT_DOCUMENTS, REQ_CONTRACT_HANDLING

   Every versioned source or documentation change shall use a two-part Change
   Contract (per ``REQ_CONTRACT_DOCUMENTS``) with ``## Intent`` containing only
   ``**Intent:**`` and ``**Oracle:**`` and without repeating shared rules.

   The shipped ``change.md`` templates are the authoritative source for the
   slim Part 2 header and nine-Goal table structure; this requirement does not
   duplicate them inline.

.. vc:: Change Contract uses two-part structure and nine Goals
   :id: VC_CHANGE_CONTRACT_PART_STRUCTURE
   :status: approved
   :verifies: REQ_CHANGE_CONTRACT

   Both profile ``change.md`` templates omit ``**Contract owner:**`` and
   shared rules, keep only ``**Intent:**`` and ``**Oracle:**`` in ``## Intent``,
   and list the nine Goals matching ``REQ_CONTRACT_DOCUMENTS``.

.. req:: Pre-Implementation Design Review Goal
   :id: REQ_CHANGE_CONTRACT_DESIGN_REVIEW
   :status: approved
   :implements: US_CHANGE_CONTRACT

   ``Design Review`` (``Developer`` / ``Architect``, explicit exception to
   ``Quality`` checking) shall run one round before ``Implementation``,
   independently of ``Infrastructure Impact``, recording up to three simpler
   alternatives (or one ``"none"`` row) with ``Architect`` accept/reject
   decisions (``n/a (reason)`` reserved for skipping the Goal).

.. vc:: Design Review runs one round checked by Architect before Implementation
   :id: VC_CHANGE_CONTRACT_DESIGN_REVIEW_ROUND_CHECKED
   :status: approved
   :verifies: REQ_CHANGE_CONTRACT_DESIGN_REVIEW

   Both profile ``change.md`` templates assign ``Design Review`` to
   ``Developer`` / ``Architect`` (exception) before ``Implementation``, allow
   one ``"none"`` row when empty, and reserve ``n/a (reason)`` for skipping the
   Goal itself.

.. req:: Change Operation Mode
   :id: REQ_CHANGE_CONTRACT_MODE
   :status: approved
   :implements: US_CHANGE_CONTRACT

   Part 1 ``## Definitions`` shall define ``Operation Mode``
   (``user-guided (default) | autonomous | unattended``; each instance retains
   one rule; ``unattended`` marks ``USER REVIEW REQUIRED``, takes the simplest
   reversible path, keeps ownership, and leaves User checks open).

.. vc:: Operation Mode retains one rule and preserves unattended ownership
   :id: VC_CHANGE_CONTRACT_MODE_UNATTENDED_OWNERSHIP
   :status: approved
   :verifies: REQ_CHANGE_CONTRACT_MODE

   Instances retain exactly one mode rule, and ``unattended`` marks
   ``USER REVIEW REQUIRED`` with reversible disposition while keeping Actor
   ownership and User checks open.

.. req:: Change Start Gate
   :id: REQ_CHANGE_CONTRACT_START
   :status: approved
   :implements: US_CHANGE_CONTRACT

   No work on other Change Goals shall start until ``User`` sets
   ``Intent & Release`` to ``checked @ <sha>`` with the Contract opened in the
   User's editor.

.. vc:: Change start gate blocks other Goals before User release
   :id: VC_CHANGE_CONTRACT_START_GATE
   :status: approved
   :verifies: REQ_CHANGE_CONTRACT_START

   No other Goal starts before ``User`` sets ``Intent & Release`` to
   ``checked @ <sha>`` with the Contract opened in the User's editor.

.. req:: Change Crew Lock And Main Checkout Isolation
   :id: REQ_CHANGE_CONTRACT_TOPOLOGY
   :status: approved
   :implements: US_CHANGE_CONTRACT

   ``Project Manager`` shall hold the assigned crew lock from feature-branch
   creation in ``<repo>.worktrees/<crew>`` until closure while keeping the main
   checkout on ``{integration branch}``.

.. vc:: Change crew lock keeps main checkout on integration branch
   :id: VC_CHANGE_CONTRACT_TOPOLOGY_CREW_LOCK
   :status: approved
   :verifies: REQ_CHANGE_CONTRACT_TOPOLOGY

   Both profile ``change.md`` templates specify PM's full-Contract crew lock in
   ``<repo>.worktrees/<crew>`` and main checkout on ``{integration branch}``.

.. req:: Crew Actors Never Acquire Own Crew Lock
   :id: REQ_CHANGE_CONTRACT_CREW_NO_SELF_LOCK
   :status: approved
   :implements: US_CHANGE_CONTRACT

   Crew Actors (``Role@<crew>``) shall never acquire their own crew lock.

.. vc:: Crew Actors never acquire their own crew lock
   :id: VC_CHANGE_CONTRACT_CREW_NO_SELF_LOCK_ACTORS_ACQUIRE
   :status: approved
   :verifies: REQ_CHANGE_CONTRACT_CREW_NO_SELF_LOCK

   Both profile ``change.md`` templates state explicitly that
   ``Role@<crew>`` Actors never acquire their own crew lock.

.. req:: Integration Lock And Release Promotion Boundary
   :id: REQ_CHANGE_CONTRACT_RELEASE_BOUNDARY
   :status: approved
   :implements: US_CHANGE_CONTRACT

   ``Project Manager`` shall acquire the integration-branch lock only for
   squash-integration and push, leaving promotion to a distinct
   ``{release branch}`` in Release Contracts.

.. vc:: Integration lock covers only squash/push and distinct release stays in Release
   :id: VC_CHANGE_CONTRACT_RELEASE_BOUNDARY_INTEGRATION_LOCK
   :status: approved
   :verifies: REQ_CHANGE_CONTRACT_RELEASE_BOUNDARY

   Both profile ``change.md`` templates scope the integration lock strictly to
   squash/push and keep distinct ``{release branch}`` promotion in Release
   Contracts.

.. req:: Round-3 Look-Back Rule
   :id: REQ_CHANGE_CONTRACT_LOOKBACK
   :status: approved
   :implements: US_CHANGE_CONTRACT

   If findings remain open in review round 3, then before handing back
   ``Quality`` shall commission a fresh subagent (given Intent, handover log,
   findings history, and diff) asking *"What is the actual problem? Do we know
   the root cause? Is there a simpler way, including dropping a part or a
   requirement?"*, revise its findings accordingly, and record the outcome as a
   ``Look-back:`` row in ``### Findings & Final Approval``.

   Intent stays fixed unless changed by ``User``; max-5 rounds is unchanged.

.. vc:: Round-3 Look-back triggers only on open round-3 findings
   :id: VC_CHANGE_CONTRACT_LOOKBACK_ROUND_LOOK
   :status: approved
   :verifies: REQ_CHANGE_CONTRACT_LOOKBACK

   Both profile ``change.md`` templates include the verbatim ``Look-back``
   question, require a fresh subagent only when findings remain open in round
   3, require ``Quality`` to revise its findings in light of that look-back
   before recording the ``Look-back:`` row in ``### Findings & Final Approval``
   (not merely logging the row), and keep Intent fixed and max-5 rounds
   unchanged.

.. req:: Hash-Anchored Change Proof-Of-Work Records
   :id: REQ_CHANGE_VERIFICATION
   :status: approved
   :implements: US_CHANGE_CONTRACT
   :specializes: REQ_CHANGE_CONTRACT

   Part 2 ``## Records`` shall capture hash-anchored proof-of-work records
   covering decisions, ``Design Review``, ``Infrastructure & Tooling``,
   ``Verification``, and ``Findings & Final Approval``.

   The shipped ``change.md`` templates are the authoritative source for exact
   table schemas (omitting ``### Impact`` in ontology-free ``generic``); this
   requirement does not duplicate them inline.

.. vc:: Change Records capture hash-anchored proof of work
   :id: VC_CHANGE_VERIFICATION_RECORDS_CAPTURE
   :status: approved
   :verifies: REQ_CHANGE_VERIFICATION

   Part 2 ``## Records`` provides every template table anchored with Git commit
   hashes (omitting ``### Impact`` in ``generic``).

.. req:: SDD Change Impact Dispositions
   :id: REQ_CHANGE_VERIFICATION_IMPACT
   :status: approved
   :implements: US_CHANGE_CONTRACT

   In SDD Change Contracts, ``### Impact`` shall record the impact-script query,
   one disposition row per script-reported ID, and directly identified
   artifacts outside script reach separately.

.. vc:: SDD Impact table disposes of every script-reported ID
   :id: VC_CHANGE_VERIFICATION_IMPACT_SDD_TABLE
   :status: approved
   :verifies: REQ_CHANGE_VERIFICATION_IMPACT

   Re-running the recorded query in an SDD Change confirms every reported ID
   has an explicit disposition row and out-of-reach artifacts appear separately.

.. req:: Automated Verification Requirement
   :id: REQ_CHANGE_VERIFICATION_AUTOMATION
   :status: approved
   :implements: US_CHANGE_CONTRACT

   Where executable or machine-checkable behavior changes (per
   ``REQ_TD_CODING_GUIDELINES``), verification shall be automated; missing
   applicable automation remains an open finding.

.. vc:: Missing applicable test automation stays an open finding
   :id: VC_CHANGE_VERIFICATION_MISSING_AUTOMATION_FINDING
   :status: approved
   :verifies: REQ_CHANGE_VERIFICATION_AUTOMATION

   A change to executable or machine-checkable behavior lacking automated
   checks remains an open finding rather than passing on manual inspection.

.. req:: Quality Evidence-First Technical Checking
   :id: REQ_CHANGE_VERIFICATION_QUALITY
   :status: approved
   :implements: US_CHANGE_CONTRACT

   As ``Checked by`` on all technical Goals except ``Design Review``
   (``Architect``), ``Quality`` shall review recorded evidence first (re-running
   checks only with a recorded insufficiency reason), guard against workflow
   prose creep, mark passing Goals ``checked @ <sha>``, and reopen failing
   Goals directly to their ``Owner``.

.. vc:: Tiered verification and Quality Goal checking remain distinct
   :id: VC_CHANGE_VERIFICATION_TIERED_QUALITY
   :status: approved
   :verifies: REQ_CHANGE_VERIFICATION_QUALITY

   Evidence shows Developer targeted checks, Tester domain checks/walkthroughs/
   single full-suite gate, Architect checking ``Design Review``, and Quality
   checking remaining technical Goals — reviewing evidence first, reopening
   failures to Owners, and flagging workflow prose.

.. req:: Change User Validation Gate
   :id: REQ_CHANGE_CLOSURE
   :status: approved
   :implements: US_CHANGE_CONTRACT
   :specializes: REQ_CHANGE_CONTRACT

   Once all technical Goals are ``checked @ <sha>`` and
   ``### Findings & Final Approval`` records ``No findings`` and approval,
   ``Quality`` shall present the observable outcome from the crew worktree
   directly to ``User`` for ``checked @ <sha>`` on ``User Validation``
   (``n/a`` only via explicit User delegation, never from mode or forwarded
   claims).

.. vc:: User Validation occurs in the crew worktree with direct User acceptance
   :id: VC_CHANGE_CLOSURE_USER_VALIDATION
   :status: approved
   :verifies: REQ_CHANGE_CLOSURE

   ``User Validation`` runs in the crew worktree owned by ``Quality`` and is
   checked directly by ``User`` (or explicit delegation), never inferred from
   ``Operation Mode`` or forwarded claims.

.. req:: Change Squash Integration And Lock Release
   :id: REQ_CHANGE_CLOSURE_INTEGRATION
   :status: approved
   :implements: US_CHANGE_CONTRACT

   Once all other non-``n/a`` Goals are ``checked @ <sha>``,
   ``Project Manager`` shall squash-integrate the feature branch into
   ``{integration branch}`` under its lock (unless ``Branch`` is
   ``n/a (reason)``), record contract statistics, and release integration and
   crew locks.

.. vc:: Change closure enforces squash-integration, statistics, and lock release
   :id: VC_CHANGE_CLOSURE_ENFORCES_SQUASH
   :status: approved
   :verifies: REQ_CHANGE_CLOSURE_INTEGRATION

   ``Integration & Closure`` verifies prior active Goals ``checked @ <sha>``,
   squash-integration into ``{integration branch}``, contract statistics, and
   lock release with no promotion to ``main``.

.. req:: Change Closure Remote Push Rule
   :id: REQ_CHANGE_CLOSURE_PUSH
   :status: approved
   :implements: US_CHANGE_CONTRACT

   At Change closure, ``Project Manager`` shall push ``{integration branch}``
   to its configured remote (recording local-only if no remote exists, blocking
   closure if push fails, and keeping feature branches local).

.. vc:: Change closure pushes integration branch and keeps feature branches local
   :id: VC_CHANGE_CLOSURE_PUSH_PUSHES_INTEGRATION
   :status: approved
   :verifies: REQ_CHANGE_CLOSURE_PUSH

   Closure records remote push success (or local-only with no remote), blocks
   on failed push, and leaves feature branches unpushed.
