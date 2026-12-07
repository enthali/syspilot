Migration Contract
==================

.. story:: Migration Contract
   :id: SYSP_US_MIGRATION_CONTRACT
   :status: approved
   :priority: mandatory
   :tags: contract, process, example, migration
   :tracked_by: ROOT_SYSPILOT

   **As** a project that adopts syspilot and wants to move a codebase from
   one language to another,
   **I want** a Migration Contract that the existing Actors follow, with
   User-owned gates between the phases and evidence for each phase,
   **so that** I can migrate in a checkable way, with the old code as the
   specification, instead of improvised steps.

.. ac:: Adopter can run a migration from one Contract
   :id: SYSP_AC_MIGRATION_CONTRACT_1
   :status: approved
   :validates: SYSP_US_MIGRATION_CONTRACT

   Given a project starts a language migration,
   When it follows the Migration Contract,
   Then one Contract shows each phase with its owner, its evidence and the
   User's sign-off before the next phase, and no Actor beyond the nine
   existing ones is needed.
