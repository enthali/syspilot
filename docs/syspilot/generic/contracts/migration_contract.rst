Migration Contract
==================

.. req:: Generic Migration Contract Two-Part Structure
   :id: REQ_GEN_PROFILE_GENERIC_MIGRATION
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/contracts/migration.md

   ``profiles/generic/contracts/migration.md`` shall ship an optional,
   ontology-free two-part Migration Contract (``REQ_CONTRACT_TWO_PART``) for
   behavioral-oracle ports with default instance path
   ``docs/changes/migration-<name>.md``.

   ``profiles/generic/contracts/migration.md`` is the authoritative source for
   Part 1 applicability, crew worktree execution, and Part 2 layout; this
   requirement does not duplicate them inline.

.. vc:: Generic Migration Contract obeys two-part structure and behavioral-oracle flow
   :id: VC_GEN_PROFILE_GENERIC_MIGRATION_CONTRACT_OBEYS
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_MIGRATION

   Structural checks verify ``migration.md`` is ontology-free with Part 1 rules
   and Part 2 ``# Migration Contract: {NAME}`` headers, ``{integration branch}``,
   ``## Intent`` before ``## Goals``, ``syspilot.contract-statistics``, and
   zero role names in Part 2 section headings.

.. req:: Migration Gates And Escalation Triggers
   :id: REQ_GEN_PROFILE_GENERIC_MIGRATION_GATES
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/contracts/migration.md

   The Migration Contract shall require ``User`` checks on ``Intent & Release``
   and ``User Validation``.

.. vc:: Migration Contract enforces User start and validation gates
   :id: VC_GEN_PROFILE_GENERIC_MIGRATION_GATES_USER_VALIDATION
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_MIGRATION_GATES

   Checking ``migration.md`` confirms ``User`` alone checks ``Intent & Release``
   and ``User Validation``.

.. req:: Migration Blocker Escalations
   :id: REQ_GEN_PROFILE_GENERIC_MIGRATION_ESCALATION
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/contracts/migration.md

   If feasibility is not ``migrate``, capabilities would drop outside approved
   ``Intent``, or unapproved behavioral divergences arise, then the executing
   actor shall escalate immediately to ``Project Manager`` for a ``User``
   decision.

.. vc:: Migration blockers escalate immediately for User decision
   :id: VC_GEN_PROFILE_GENERIC_MIGRATION_ESCALATION_BLOCKERS_ESCALATE
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_MIGRATION_ESCALATION

   Adversarial walkthroughs verify immediate blocker escalation to
   ``Project Manager`` for non-``migrate`` feasibility, unapproved drops,
   defective-port oracle rejection, cyclic batches, and unapproved behavioral
   divergence.

.. req:: Migration Part 2 Goals And Records Structure
   :id: REQ_GEN_PROFILE_GENERIC_MIGRATION_RECORDS
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/contracts/migration.md

   Part 2 of ``migration.md`` shall use shared headers, ``## Intent``,
   ``## Goals``, and ``## Records`` including ``### Baseline And Decisions``,
   ``### Findings & Final Approval``, and a pre-implementation
   ``### Evidence Matrix``.

   ``profiles/generic/contracts/migration.md`` is the authoritative source for
   the ten Goal rows and ``### Evidence Matrix`` columns; this requirement does
   not duplicate them inline.

.. vc:: Migration Part 2 includes required Goals and Evidence Matrix
   :id: VC_GEN_PROFILE_GENERIC_MIGRATION_GOALS_MATRIX
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_MIGRATION_RECORDS

   Checking ``migration.md`` confirms all ten Goal rows with required owners/
   checkers, ``### Baseline And Decisions``, ``### Findings & Final Approval``,
   and ``### Evidence Matrix`` fields without mandating one test framework.
