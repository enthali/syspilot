Migration Contract
==================

.. req:: Generic Optional Migration Contract
   :id: SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION
   :status: approved
   :implements: SYSP_US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/contracts/migration.md

   ``profiles/generic/contracts/migration.md`` shall define an optional,
   ontology-free two-part Migration Contract (``SYSP_REQ_CONTRACT_TWO_PART``)
   for porting an existing program, library, or service to a target stack using
   the original system as behavioral oracle:

   - **Part 1** shall define applicability, ``Project Manager`` Contract
     ownership, default concrete instance path
     ``docs/changes/migration-<name>.md``, feature-branch execution from
     ``{integration branch}`` inside ``<repo>.worktrees/<crew>`` under a
     ``Project Manager``-held crew lock (with root ``Project Manager`` reading
     and committing the Contract in the assigned crew worktree while leaving
     the main checkout on ``{integration branch}``),
     squash integration into ``{integration branch}`` at closure, and shared
     Contract rules from ``contract-documents.md``;
   - **Gates and escalations** shall require the User to check ``Intent &
     Release`` before artifact work starts and ``User Validation`` before
     closure, and require immediate blocker escalation to
     ``Project Manager`` for a ``User`` decision whenever ``Architect``'s
     feasibility verdict is not ``migrate``, source capabilities would be
     dropped outside approved ``Intent``, or unapproved behavioral
     divergences from the original system arise;
   - **Part 2** shall use the shared headers and ``## Intent`` containing only
     ``**Intent:**`` (porting the original system to the target stack using the
     original as behavioral oracle) and ``**Oracle:**`` (build, differential
     oracle, edge-case, and full-suite parity evidence). Source baseline and
     target stack, external interface boundary, and approved intentional drops
     shall be recorded under ``## Records`` (``### Baseline And Decisions``)
     and remain subject to User approval at ``Intent & Release``. ``## Goals``
     shall assign ``Intent &
     Release`` and ``User Validation`` to Project Manager / User and
     ``Integration & Closure`` to Project Manager / ``—`` (administrative
     completion at ``done @ <sha>``), with
     integration, remote disposition and statistics at closure. Quality shall
     check the following delivery Goals and record independent review and
     findings in the uniform ``### Findings & Final Approval`` table before
     Project Manager presents the outcome:
     tailorable ``Infrastructure impact`` (``Admin``);
     ``Feasibility assessment`` with source census, portable-test inventory,
     rough effort band, drop check, and verdict ``migrate`` / ``build oracle
     first`` / ``do not migrate`` (``Architect``, consulting ``Research``
     read-only when needed); ``Behavioral oracle`` with a
     byte-capable differential harness proven to pass on the original and fail
     on at least one intentional defect, plus approved divergences (``Tester``);
     ``Target architecture and migration map`` with target layout, library and
     construct translation policy, and ``syspilot.migration-map`` batch waves
     (``Architect``); ``Incremental port and parity verification`` in wave
     order with clean build, oracle runs, zero unresolved stub/deferred
     markers, and all units ``done`` in ``syspilot.migration-map``
     (``Developer``); tailorable ``User-facing documentation`` (``Technical
     Writer``); ``Acceptance verification`` running black-box differential,
     edge-case, and full-suite checks (``Tester``). ``## Records`` shall
     preserve the decisions, baseline, check results and dispositions
     without duplicating Goal ownership, and shall include a concise
     pre-implementation ``### Evidence Matrix`` distinguishing original-side
     oracle, target-side interface, and acceptance scopes, comparison methods
     (``exact``, ``shape-only``, ``error-only``) and limits, nondeterministic
     fields and approved normalization, test environments, approved
     divergences, and a named decision owner for unresolved cases, without
     mandating one test framework.

.. vc:: Generic Migration Contract obeys two-part structure and behavioral-oracle flow
   :id: SYSP_VC_GEN_PROFILE_GENERIC_MIGRATION_1
   :status: approved
   :verifies: SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION

   Automated structural checks verify that
   ``profiles/generic/contracts/migration.md`` is ontology-free, contains Part
   1 rules and a Part 2 ``# Migration Contract: {NAME}`` template with
   ``**Definitions:**``, ``**Assigned crew:**``, ``## Handover log``,
   ``## Resources``, ``{integration branch}``, ``## Intent`` before
   ``## Goals``, User checks for the start and validation Goals, ``## Records``
   (including ``### Evidence Matrix`` distinguishing ``exact``/``shape-only``/
   ``error-only``, original-side/target-side/acceptance scopes, normalization,
   environments, approved divergences, and decision owner),
   ``syspilot.contract-statistics``, and zero
   role names in Part 2 section headings; and a recorded adversarial scenario
   walkthrough verifies handoff and blocker behavior for happy-path parity,
   non-``migrate`` feasibility or unapproved drops, defective-port oracle
   rejection, cyclic dependency batches, and unapproved behavioral divergence.
