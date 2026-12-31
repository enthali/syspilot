Change Contract
===============

User Story
----------

.. story:: Change Contract
   :id: US_TD_CHANGE_CONTRACT
   :status: approved
   :priority: mandatory
   :tags: change, contract, traceability
   :tracked_by: AREA_TOOL_DEV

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
   :id: AC_TD_CHANGE_CONTRACT_STAKEHOLDER_ASSESS
   :status: approved
   :validates: US_TD_CHANGE_CONTRACT

   Given a change to versioned source code or documentation is complete,
   When a stakeholder inspects its Change Contract,
   Then the stakeholder can relate the intended outcome to the included
   artifacts, durable decisions, completion evidence, quality judgment, user
   validation disposition, and closure outcome.

Requirements
------------

.. req:: Change Contract Definitions And Goals
   :id: REQ_TD_CHANGE_CONTRACT
   :status: approved
   :implements: US_TD_CHANGE_CONTRACT
   :specializes: REQ_TD_CONTRACT_DOCUMENTS, REQ_TD_CONTRACT_HANDLING
   :realized_by: profiles/tool-dev/contracts/change.md

   Every modification to versioned source code or documentation shall use the
   two-part ``profiles/tool-dev/contracts/change.md`` Contract
   (``REQ_TD_CONTRACT_DOCUMENTS``) with Part 1 ``## Definitions``
   (``Operation Mode``, ``Start gate``, ``Execution topology``, ``Look-back``),
   Part 2 ``## Intent`` (only ``**Intent:**`` and ``**Oracle:**``), and the
   nine-Goal ``## Goals`` table (including ``Design Review`` by ``Developer`` /
   ``Architect`` before ``Implementation``).

   ``profiles/tool-dev/contracts/change.md`` is the single source for the full
   template wording; this requirement does not duplicate its prose inline.

.. vc:: Change Contract uses declarative Definitions and nine Goals
   :id: VC_TD_CHANGE_CONTRACT_DECLARATIVE_DEFINITIONS
   :status: approved
   :verifies: REQ_TD_CHANGE_CONTRACT

   ``profiles/tool-dev/contracts/change.md`` follows
   ``REQ_CONTRACT_DOCUMENTS`` (Core shared policy) with concise ``## Definitions``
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

.. req:: Change Work Waits For User Release Gate
   :id: REQ_TD_CHANGE_RELEASE_GATE
   :status: approved
   :implements: US_TD_CHANGE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/change.md

   No work on other Change Contract Goals shall start before ``User`` checks
   ``Intent & Release`` (``checked @ <sha>``).

.. vc:: Change start authorization and unattended ownership remain unambiguous
   :id: VC_TD_CHANGE_CONTRACT_START_AUTHORIZATION
   :status: approved
   :verifies: REQ_TD_CHANGE_RELEASE_GATE

   No work on other Goals starts before ``User`` sets ``Intent & Release`` to
   ``checked @ <sha>`` (with Project Manager opening the Contract in the
   User's editor), an instance retains only its chosen ``Operation Mode`` rule,
   and ``unattended`` decisions record ``USER REVIEW REQUIRED`` with
   reversible disposition while preserving Actor ownership and open User
   checks.

.. req:: Change Records And Tiered Verification
   :id: REQ_TD_CHANGE_VERIFICATION
   :status: approved
   :implements: US_TD_CHANGE_CONTRACT
   :specializes: REQ_TD_CHANGE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/change.md

   Part 2 ``## Records`` shall capture hash-anchored proof-of-work tables
   (``Impact``, ``ADR``, ``DDR``, ``Design Review``, ``Infrastructure &
   Tooling``, ``Verification``, and uniform ``Findings & Final Approval``
   retaining resolved findings as ``resolved @ <sha>`` with max-5 rounds and
   Round-3 ``Look-back:``).

.. vc:: Change Records capture hash-anchored proof of work
   :id: VC_TD_CHANGE_VERIFICATION_RECORDS_CAPTURE
   :status: approved
   :verifies: REQ_TD_CHANGE_VERIFICATION

   Part 2 ``## Records`` provides ``Impact`` (disposition for every
   impact-script ID and separate direct artifact entries), ``ADR`` (Architect), ``DDR``
   (Developer), ``Design Review`` (Developer suggestions / Architect decisions,
   with ``"none"`` row when empty), ``Infrastructure & Tooling`` (Admin),
   ``Verification``, and ``Findings & Final Approval`` (retaining resolved
   findings as ``resolved @ <sha>`` with the resolving working-branch commit,
   Round-3 ``Look-back:`` row when triggered, explicit ``No findings`` row when
   clean, and final approval), each anchored with Git commit hashes.

.. req:: Executable And Structural Verification Is Automated
   :id: REQ_TD_CHANGE_VERIFICATION_AUTOMATION
   :status: approved
   :implements: US_TD_CHANGE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/change.md

   Where a Change affects executable or machine-checkable structural behavior
   (``REQ_TD_CODING_GUIDELINES``), the responsible Actor shall provide
   automated verification rather than manual-only claims.

.. vc:: Applicable executable and structural checks are automated
   :id: VC_TD_CHANGE_VERIFICATION_APPLICABLE_EXECUTABLE
   :status: approved
   :verifies: REQ_TD_CHANGE_VERIFICATION_AUTOMATION

   A Change altering executable or machine-checkable structural behavior
   records automated check commands and outcomes; missing applicable automation
   remains an open Quality finding.

.. req:: Quality Checks Technical Goals Against Recorded Evidence
   :id: REQ_TD_CHANGE_VERIFICATION_QUALITY_CHECK
   :status: approved
   :implements: US_TD_CHANGE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/change.md

   While checking technical Goals (except ``Design Review``), ``Quality`` shall
   review recorded evidence first, guard against workflow-prose creep, mark
   passing Goals ``checked @ <sha>``, and mark failing Goals ``reopened``.

.. vc:: Tiered verification and Quality Goal checking remain distinct
   :id: VC_TD_CHANGE_VERIFICATION_TIERED_QUALITY
   :status: approved
   :verifies: REQ_TD_CHANGE_VERIFICATION_QUALITY_CHECK

   Developer runs targeted checks, Tester runs domain checks, adversarial
   walkthroughs, and the single full-suite gate, Architect checks
   ``Design Review`` (explicit exception), and Quality acts as
   ``Checked by`` on the remaining technical Goals — reviewing recorded results first,
   reopening failing Goals directly to their Owners, and guarding against
   workflow prose.

.. req:: Change Integration And Closure
   :id: REQ_TD_CHANGE_CLOSURE
   :status: approved
   :implements: US_TD_CHANGE_CONTRACT
   :specializes: REQ_TD_CHANGE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/change.md

   ``Project Manager`` shall complete ``Integration & Closure`` only after all
   other active Goals are ``checked @ <sha>`` (squash-integrating into
   ``{integration branch}``, pushing, recording contract statistics, and
   releasing locks).

.. vc:: Change closure enforces integration, push, statistics, and lock release
   :id: VC_TD_CHANGE_CLOSURE_ENFORCES_INTEGRATION
   :status: approved
   :verifies: REQ_TD_CHANGE_CLOSURE

   ``Integration & Closure`` requires all other active Goals to be
   ``checked @ <sha>`` and enforces squash-integration into ``development`` /
   ``{integration branch}``, remote push (or local-only record; failed push
   blocks), contract statistics capture, and Resource Mutex lock release
   without promotion to ``main``.

.. req:: Change User Validation In Crew Worktree
   :id: REQ_TD_CHANGE_USER_VALIDATION
   :status: approved
   :implements: US_TD_CHANGE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/change.md

   ``Quality`` shall own ``User Validation`` in the assigned crew worktree,
   checked directly by ``User`` (``n/a`` only via explicit User delegation).

.. vc:: User Validation occurs in the crew worktree with direct User acceptance
   :id: VC_TD_CHANGE_CLOSURE_USER_VALIDATION
   :status: approved
   :verifies: REQ_TD_CHANGE_USER_VALIDATION

   ``User Validation`` is owned by ``Quality`` in the assigned crew worktree
   and checked directly by ``User`` (or explicit delegation), never inferred
   from ``Operation Mode`` or forwarded claims.
