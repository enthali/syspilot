User Documentation
==================

These Needs form the Technical Writer-owned documentation ownership map. The
realized documents remain free of Sphinx-Needs markup.

.. doc:: Project README
   :id: SYSP_DOC_README
   :status: verified
   :realized_by: README.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_SETUP, SYSP_REQ_SETUP_SOURCE, SYSP_REQ_SETUP_BOOTSTRAP, SYSP_REQ_SETUP_JARVIS, SYSP_REQ_FLIGHT_PROFILE_PACKAGE, SYSP_REQ_ACTOR_WORKTREES

   The concise project portal for project leads evaluating or returning to
   Syspilot.

.. doc:: Rendered Documentation Portal
   :id: SYSP_DOC_PORTAL
   :status: implemented
   :realized_by: docs/index.rst
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_GOALS, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_SETUP, SYSP_REQ_SETUP_SOURCE, SYSP_REQ_FLIGHT_PROFILE_PACKAGE, SYSP_REQ_ACTOR_WORKTREES

   Syspilot's own rendered documentation entry point, introducing the method,
   supported installation and navigation to guides, product artifacts and
   evidence limits; not the neutral index generated in an adopting project.

.. doc:: Getting Started Guide
   :id: SYSP_DOC_GETTING_STARTED
   :status: verified
   :realized_by: docs/getting-started.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_SETUP, SYSP_REQ_SETUP_SOURCE, SYSP_REQ_SETUP_BOOTSTRAP, SYSP_REQ_TD_SETUP_INSTALLATION, SYSP_REQ_TD_SETUP_BRANCHES, SYSP_REQ_TD_SETUP_TOOLS, SYSP_REQ_TD_SETUP_ONTOLOGY, SYSP_REQ_TD_SETUP_HANDOFF, SYSP_REQ_TD_SETUP_NAMING, SYSP_REQ_SETUP_JARVIS, SYSP_REQ_SETUP_CONTINUATION, SYSP_REQ_SETUP_ADMIN_TRANSFER, SYSP_REQ_SETUP_ADMIN_DELIVERY, SYSP_REQ_SETUP_CONTINUATION_REQUEST, SYSP_REQ_SETUP_CONTINUATION_LANGUAGE, SYSP_REQ_TD_SETUP_CONTINUATION_RECEIPT, SYSP_REQ_SETUP_CONTINUATION_FAILURE, SYSP_REQ_TD_SETUP_ACTORS, SYSP_REQ_TD_SETUP_GATES, SYSP_REQ_TD_SETUP_DOCS, SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_CONTRACT_HANDLING, SYSP_REQ_TD_TECHNICAL_WRITER, SYSP_REQ_MODEL_CONSIDERATIONS, SYSP_REQ_FLIGHT_PROFILE_PACKAGE, SYSP_REQ_ACTOR_SKILLS_PLACEMENT, SYSP_REQ_TD_PROFILE_TOOL_DEV_PACKAGE, SYSP_REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY, SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE, SYSP_REQ_GEN_PROFILE_GENERIC_SETUP, SYSP_REQ_ACTOR_WORKTREES, SYSP_REQ_TD_CODING_GUIDELINES, SYSP_REQ_UPDATE_CONTRACT

   The shortest supported path from prerequisites to a working Syspilot
   project and first actor interaction.

.. doc:: Flight Profiles Guide
   :id: SYSP_DOC_PROFILES
   :status: implemented
   :realized_by: docs/profiles.md
   :includes: SYSP_REQ_FLIGHT_PROFILE_PACKAGE, SYSP_REQ_ACTOR_SKILLS_PLACEMENT, SYSP_REQ_TD_PROFILE_TOOL_DEV_PACKAGE, SYSP_REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY, SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE, SYSP_REQ_UPDATE_CONTRACT

   How Flight Profiles package roles, Contracts, skills, and optional ontology,
   comparing ``tool-dev`` and ``generic`` and explaining how to create an
   external profile.

.. doc:: Product Model Guide
   :id: SYSP_DOC_PRODUCT_MODEL
   :status: verified
   :realized_by: docs/product-model.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_TD_PROJECT_MANAGER, SYSP_REQ_TD_ARCHITECT, SYSP_REQ_TD_DEVELOPER, SYSP_REQ_TD_TESTER, SYSP_REQ_TD_QUALITY, SYSP_REQ_SETUP, SYSP_REQ_TD_SETUP_INSTALLATION, SYSP_REQ_TD_SETUP_HANDOFF, SYSP_REQ_TD_RESEARCH, SYSP_REQ_TD_TECHNICAL_WRITER, SYSP_REQ_TD_ADMIN, SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_GOALS, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_CONTRACT_HANDLING, SYSP_REQ_FLIGHT_PROFILE_PACKAGE, SYSP_REQ_ACTOR_SKILLS_PLACEMENT, SYSP_REQ_ACTOR_WORKTREES

   A user-oriented explanation of actors, authority, specifications, Contracts,
   memory, and the product-versus-instance boundary.

.. doc:: Change Contract Guide
   :id: SYSP_DOC_CHANGE_CONTRACT
   :status: verified
   :realized_by: docs/change-contract.md
   :includes: SYSP_REQ_CHANGE_CONTRACT, SYSP_REQ_CHANGE_VERIFICATION, SYSP_REQ_CHANGE_CLOSURE, SYSP_REQ_CONTRACT_HANDLING, SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_GOALS, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_TD_PROJECT_MANAGER, SYSP_REQ_TD_ARCHITECT, SYSP_REQ_TD_DEVELOPER, SYSP_REQ_TD_TESTER, SYSP_REQ_TD_QUALITY, SYSP_REQ_TD_TECHNICAL_WRITER, SYSP_REQ_TD_ADMIN, SYSP_REQ_TD_IMPACT_QUERY, SYSP_REQ_TD_MECE_ANALYSIS, SYSP_REQ_TD_TRACE_ANALYSIS, SYSP_REQ_CONTRACT_STATISTICS_CLOSURE, SYSP_REQ_CONTRACT_TWO_PART, SYSP_REQ_ACTOR_WORKTREES

   The project lead's journey through a Change, from intent and responsibility
   transfers to validation and closure.

.. doc:: Contract Statistics Guide
   :id: SYSP_DOC_CONTRACT_STATISTICS
   :status: implemented
   :realized_by: docs/contract-statistics.md
   :includes: SYSP_REQ_CONTRACT_STATISTICS_SKILL, SYSP_REQ_CONTRACT_STATISTICS_RECORD, SYSP_REQ_CONTRACT_STATISTICS_CLOSURE, SYSP_REQ_SETUP_STATISTICS

   How the Project Manager runs the statistics skill at checkout, selects the
   window and interprets the local record without treating usage as a judgment
   of work or as exclusive attribution to one Contract.

.. doc:: Customization Guide
   :id: SYSP_DOC_CUSTOMIZATION
   :status: verified
   :realized_by: docs/customization.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_SETUP, SYSP_REQ_TD_SETUP_ONTOLOGY, SYSP_REQ_TD_SETUP_HANDOFF, SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_GOALS, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_TD_TECHNICAL_WRITER, SYSP_REQ_MODEL_CONSIDERATIONS, SYSP_REQ_TD_ONTOLOGY_SCHEMA, SYSP_REQ_TD_ONTOLOGY_EDITING, SYSP_REQ_TD_ONTOLOGY_LOCATION, SYSP_REQ_FLIGHT_PROFILE_PACKAGE, SYSP_REQ_ACTOR_SKILLS_PLACEMENT, SYSP_REQ_TD_PROFILE_TOOL_DEV_PACKAGE, SYSP_REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY, SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE, SYSP_REQ_PROCESS_MAINTENANCE, SYSP_REQ_TD_ONTOLOGY_LINK_OBLIGATIONS, SYSP_REQ_CONTRACT_TWO_PART, SYSP_REQ_ACTOR_WORKTREES

   Practical guidance for tailoring project Contracts, ontology, documentation,
   specialist Actors, local memory, and skills without losing clean updates.

.. doc:: Actor-Skills Guide
   :id: SYSP_DOC_ACTOR_SKILLS
   :status: implemented
   :realized_by: docs/actor-skills.md
   :includes: SYSP_REQ_ACTOR_SKILLS_PLACEMENT

   How normal skills are scoped to specific Actors under
   ``<jarvis-actors-folder>/skills/`` and indexed in ``context.md``.

.. doc:: Operations Guide
   :id: SYSP_DOC_OPERATIONS
   :status: verified
   :realized_by: docs/operations.md
   :includes: SYSP_REQ_SETUP, SYSP_REQ_SETUP_SOURCE, SYSP_REQ_TD_SETUP_INSTALLATION, SYSP_REQ_TD_SETUP_BRANCHES, SYSP_REQ_TD_SETUP_TOOLS, SYSP_REQ_TD_SETUP_SCRIPT, SYSP_REQ_TD_SETUP_ONTOLOGY, SYSP_REQ_TD_SETUP_HANDOFF, SYSP_REQ_TD_SETUP_UPDATES, SYSP_REQ_SETUP_JARVIS, SYSP_REQ_SETUP_CONTINUATION, SYSP_REQ_SETUP_ADMIN_TRANSFER, SYSP_REQ_SETUP_ADMIN_DELIVERY, SYSP_REQ_SETUP_CONTINUATION_REQUEST, SYSP_REQ_TD_SETUP_CONTINUATION_RECEIPT, SYSP_REQ_TD_SETUP_ACTORS, SYSP_REQ_TD_SETUP_GATES, SYSP_REQ_CONTRACT_GOALS, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_RELEASE_CONTRACT, SYSP_REQ_RELEASE_INVENTORY, SYSP_REQ_RELEASE_PREFLIGHT, SYSP_REQ_RELEASE_REVALIDATION, SYSP_REQ_RELEASE_RECORD_REVIEW, SYSP_REQ_RELEASE_AUTHORIZATION, SYSP_REQ_RELEASE_PUBLICATION, SYSP_REQ_RELEASE_CLOSURE, SYSP_REQ_RELEASE_VERSION, SYSP_REQ_TD_ADMIN, SYSP_REQ_TD_ONTOLOGY_LINK_OBLIGATIONS, SYSP_REQ_SETUP_STATISTICS, SYSP_REQ_CONTRACT_STATISTICS_CLOSURE, SYSP_REQ_FLIGHT_PROFILE_PACKAGE, SYSP_REQ_ACTOR_SKILLS_PLACEMENT, SYSP_REQ_TD_PROFILE_TOOL_DEV_PACKAGE, SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE, SYSP_REQ_GEN_PROFILE_GENERIC_SETUP, SYSP_REQ_MODEL_CONSIDERATIONS, SYSP_REQ_ACTOR_WORKTREES, SYSP_REQ_TD_CODING_GUIDELINES, SYSP_REQ_UPDATE_CONTRACT

   Installation, updates, compatibility, recovery, and routine maintenance for
   a Syspilot project.

.. doc:: Upgrade Guide
   :id: SYSP_DOC_UPGRADE
   :status: verified
   :realized_by: docs/upgrade.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_SETUP, SYSP_REQ_TD_SETUP_INSTALLATION, SYSP_REQ_TD_SETUP_ONTOLOGY, SYSP_REQ_TD_SETUP_UPDATES, SYSP_REQ_CONTRACT_HANDLING, SYSP_REQ_CHANGE_CONTRACT, SYSP_REQ_TD_ONTOLOGY_SCHEMA, SYSP_REQ_TD_IMPACT_QUERY, SYSP_REQ_FLIGHT_PROFILE_PACKAGE, SYSP_REQ_ACTOR_SKILLS_PLACEMENT, SYSP_REQ_TD_PROFILE_TOOL_DEV_PACKAGE, SYSP_REQ_TD_ONTOLOGY_LOCATION, SYSP_REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY, SYSP_REQ_CONTRACT_STATISTICS_SKILL, SYSP_REQ_SETUP_STATISTICS, SYSP_REQ_ACTOR_WORKTREES, SYSP_REQ_SETUP_JARVIS, SYSP_REQ_TD_SETUP_ACTORS, SYSP_REQ_UPDATE_CONTRACT

   A checklist for moving an existing project to Contract-driven actors,
   used as input to the project's Update Contract.

.. doc:: Branching Guide
   :id: SYSP_DOC_BRANCHING
   :status: verified
   :realized_by: docs/branching.md
   :includes: SYSP_REQ_CHANGE_CONTRACT, SYSP_REQ_CHANGE_CLOSURE, SYSP_REQ_SETUP, SYSP_REQ_SETUP_SOURCE, SYSP_REQ_TD_SETUP_BRANCHES, SYSP_REQ_TD_SETUP_HANDOFF, SYSP_REQ_RELEASE_CONTRACT, SYSP_REQ_RELEASE_INVENTORY, SYSP_REQ_RELEASE_PREFLIGHT, SYSP_REQ_RELEASE_REVALIDATION, SYSP_REQ_RELEASE_RECORD_REVIEW, SYSP_REQ_RELEASE_AUTHORIZATION, SYSP_REQ_RELEASE_PUBLICATION, SYSP_REQ_RELEASE_CLOSURE, SYSP_REQ_RELEASE_VERSION, SYSP_REQ_ACTOR_WORKTREES

   Where a Change states its branch, what the Change and Setup processes
   prescribe, and what this repository practices beyond that.

.. doc:: Release Notes
   :id: SYSP_DOC_RELEASE_NOTES
   :status: verified
   :realized_by: docs/releasenotes.md
   :includes: SYSP_REQ_TD_TECHNICAL_WRITER, SYSP_REQ_RELEASE_CONTRACT, SYSP_REQ_RELEASE_INVENTORY, SYSP_REQ_RELEASE_VERSION

   Versioned notes that the Technical Writer prepares under the Release
   Contract, covering only the user-facing Changes in the release inventory.

.. doc:: Methodology Guide
   :id: SYSP_DOC_METHODOLOGY
   :status: verified
   :realized_by: docs/methodology.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_GOALS, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_CONTRACT_HANDLING, SYSP_REQ_CHANGE_CONTRACT, SYSP_REQ_CHANGE_VERIFICATION, SYSP_REQ_CHANGE_CLOSURE, SYSP_REQ_SETUP, SYSP_REQ_SETUP_SOURCE, SYSP_REQ_RELEASE_CONTRACT, SYSP_REQ_PROCESS_MAINTENANCE, SYSP_REQ_FLIGHT_PROFILE_PACKAGE, SYSP_REQ_CONTRACT_TWO_PART, SYSP_REQ_ACTOR_WORKTREES

   Why Syspilot works through Contracts rather than a fixed workflow, and what
   a Contract must name.

.. doc:: Coding Guidelines
   :id: SYSP_DOC_CODING_GUIDELINES
   :status: implemented
   :realized_by: docs/coding-guidelines.md
   :includes: SYSP_REQ_TD_CODING_GUIDELINES

   The Quality-owned guidelines used by Syspilot itself.

.. doc:: Syspilot Ontology Reference
   :id: SYSP_DOC_SYSPILOT_ONTOLOGY
   :status: implemented
   :realized_by: docs/Syspilot Ontology/ontology.md
   :includes: SYSP_REQ_TD_ONTOLOGY_LOCATION, SYSP_REQ_TD_ONTOLOGY_LINK_OBLIGATIONS

   Syspilot's tracked, hand-maintained ontology reference: types, named links,
   diagram, mandatory relationships, options and statuses, kept beside the
   configuration it explains.

.. doc:: Tool Development Flight Profile Card
   :id: SYSP_DOC_PROFILE_TOOL_DEV
   :status: implemented
   :realized_by: profiles/tool-dev/profile.md
   :includes: SYSP_REQ_FLIGHT_PROFILE_PACKAGE, SYSP_REQ_SETUP_JARVIS, SYSP_REQ_ACTOR_SKILLS_PLACEMENT, SYSP_REQ_TD_PROFILE_TOOL_DEV_PACKAGE, SYSP_REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY, SYSP_REQ_TD_PROFILE_TOOL_DEV_RETRO, SYSP_REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK, SYSP_REQ_MODEL_CONSIDERATIONS, SYSP_REQ_CONTRACT_TWO_PART, SYSP_REQ_ACTOR_WORKTREES, SYSP_REQ_TD_PROFILE_TOOL_DEV_UPDATE

   The shipped Tool Development Flight Profile Card describing the
   Sphinx-Needs SDD profile (role cards, starter seeds, Contracts, ontology,
   scaffold, and Actor-scoped analysis skills).

.. doc:: Generic Flight Profile Card
   :id: SYSP_DOC_PROFILE_GENERIC
   :status: implemented
   :realized_by: profiles/generic/profile.md
   :includes: SYSP_REQ_FLIGHT_PROFILE_PACKAGE, SYSP_REQ_SETUP_JARVIS, SYSP_REQ_ACTOR_SKILLS_PLACEMENT, SYSP_REQ_GEN_PROFILE_GENERIC_PACKAGE, SYSP_REQ_GEN_PROFILE_GENERIC_SETUP, SYSP_REQ_GEN_PROFILE_GENERIC_RETRO, SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION, SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP, SYSP_REQ_MODEL_CONSIDERATIONS, SYSP_REQ_CONTRACT_TWO_PART, SYSP_REQ_ACTOR_WORKTREES, SYSP_REQ_GEN_PROFILE_GENERIC_UPDATE

   The shipped Generic Flight Profile Card describing the ontology-free
   Contract-Driven Development profile without Python, uv, Sphinx-Needs, or an
   ontology build gate.
