User Documentation
==================

These Needs form the Technical Writer-owned documentation ownership map. The
realized documents remain free of Sphinx-Needs markup.

.. doc:: Project README
   :id: DOC_README
   :status: verified
   :realized_by: README.md
   :includes: REQ_ACTOR_MODEL, REQ_SETUP, REQ_SETUP_SOURCE, REQ_SETUP_BOOTSTRAP, REQ_SETUP_JARVIS, REQ_FLIGHT_PROFILE_PACKAGE, REQ_ACTOR_WORKTREES

   The concise project portal for project leads evaluating or returning to
   Syspilot.

.. doc:: Rendered Documentation Portal
   :id: DOC_PORTAL
   :status: implemented
   :realized_by: docs/index.rst
   :includes: REQ_ACTOR_MODEL, REQ_CONTRACT_DOCUMENTS, REQ_CONTRACT_GOALS, REQ_CONTRACT_STATE, REQ_SETUP, REQ_SETUP_SOURCE, REQ_FLIGHT_PROFILE_PACKAGE, REQ_ACTOR_WORKTREES

   Syspilot's own rendered documentation entry point, introducing the method,
   supported installation and navigation to guides, product artifacts and
   evidence limits; not the neutral index generated in an adopting project.

.. doc:: Getting Started Guide
   :id: DOC_GETTING_STARTED
   :status: verified
   :realized_by: docs/getting-started.md
   :includes: REQ_ACTOR_MODEL, REQ_SETUP, REQ_SETUP_SOURCE, REQ_SETUP_BOOTSTRAP, REQ_TD_SETUP_INSTALLATION, REQ_TD_SETUP_BRANCHES, REQ_TD_SETUP_TOOLS, REQ_TD_SETUP_ONTOLOGY, REQ_TD_SETUP_HANDOFF, REQ_TD_SETUP_NAMING, REQ_SETUP_JARVIS, REQ_SETUP_CONTINUATION, REQ_SETUP_ADMIN_TRANSFER, REQ_SETUP_ADMIN_DELIVERY, REQ_SETUP_CONTINUATION_REQUEST, REQ_SETUP_CONTINUATION_LANGUAGE, REQ_TD_SETUP_CONTINUATION_RECEIPT, REQ_SETUP_CONTINUATION_FAILURE, REQ_TD_SETUP_ACTORS, REQ_TD_SETUP_GATES, REQ_TD_SETUP_DOCS, REQ_CONTRACT_DOCUMENTS, REQ_CONTRACT_STATE, REQ_CONTRACT_HANDLING, REQ_TD_TECHNICAL_WRITER, REQ_MODEL_CONSIDERATIONS, REQ_FLIGHT_PROFILE_PACKAGE, REQ_ACTOR_SKILLS_PLACEMENT, REQ_TD_PROFILE_TOOL_DEV_PACKAGE, REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY, REQ_GEN_PROFILE_GENERIC_PACKAGE, REQ_GEN_PROFILE_GENERIC_SETUP, REQ_ACTOR_WORKTREES, REQ_TD_CODING_GUIDELINES, REQ_UPDATE_CONTRACT

   The shortest supported path from prerequisites to a working Syspilot
   project and first actor interaction.

.. doc:: Flight Profiles Guide
   :id: DOC_PROFILES
   :status: implemented
   :realized_by: docs/profiles.md
   :includes: REQ_FLIGHT_PROFILE_PACKAGE, REQ_ACTOR_SKILLS_PLACEMENT, REQ_TD_PROFILE_TOOL_DEV_PACKAGE, REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY, REQ_GEN_PROFILE_GENERIC_PACKAGE, REQ_UPDATE_CONTRACT

   How Flight Profiles package roles, Contracts, skills, and optional ontology,
   comparing ``tool-dev`` and ``generic`` and explaining how to create an
   external profile.

.. doc:: Product Model Guide
   :id: DOC_PRODUCT_MODEL
   :status: verified
   :realized_by: docs/product-model.md
   :includes: REQ_ACTOR_MODEL, REQ_TD_PROJECT_MANAGER, REQ_TD_ARCHITECT, REQ_TD_DEVELOPER, REQ_TD_TESTER, REQ_TD_QUALITY, REQ_SETUP, REQ_TD_SETUP_INSTALLATION, REQ_TD_SETUP_HANDOFF, REQ_TD_RESEARCH, REQ_TD_TECHNICAL_WRITER, REQ_TD_ADMIN, REQ_CONTRACT_DOCUMENTS, REQ_CONTRACT_GOALS, REQ_CONTRACT_STATE, REQ_CONTRACT_HANDLING, REQ_FLIGHT_PROFILE_PACKAGE, REQ_ACTOR_SKILLS_PLACEMENT, REQ_ACTOR_WORKTREES

   A user-oriented explanation of actors, authority, specifications, Contracts,
   memory, and the product-versus-instance boundary.

.. doc:: Change Contract Guide
   :id: DOC_CHANGE_CONTRACT
   :status: verified
   :realized_by: docs/change-contract.md
   :includes: REQ_CHANGE_CONTRACT, REQ_CHANGE_VERIFICATION, REQ_CHANGE_CLOSURE, REQ_CONTRACT_HANDLING, REQ_CONTRACT_DOCUMENTS, REQ_CONTRACT_GOALS, REQ_CONTRACT_STATE, REQ_TD_PROJECT_MANAGER, REQ_TD_ARCHITECT, REQ_TD_DEVELOPER, REQ_TD_TESTER, REQ_TD_QUALITY, REQ_TD_TECHNICAL_WRITER, REQ_TD_ADMIN, REQ_TD_IMPACT_QUERY, REQ_TD_MECE_ANALYSIS, REQ_TD_TRACE_ANALYSIS, REQ_CONTRACT_STATISTICS_CLOSURE, REQ_CONTRACT_TWO_PART, REQ_ACTOR_WORKTREES

   The project lead's journey through a Change, from intent and responsibility
   transfers to validation and closure.

.. doc:: Contract Statistics Guide
   :id: DOC_CONTRACT_STATISTICS
   :status: implemented
   :realized_by: docs/contract-statistics.md
   :includes: REQ_CONTRACT_STATISTICS_SKILL, REQ_CONTRACT_STATISTICS_RECORD, REQ_CONTRACT_STATISTICS_CLOSURE, REQ_SETUP_STATISTICS

   How the Project Manager runs the statistics skill at checkout, selects the
   window and interprets the local record without treating usage as a judgment
   of work or as exclusive attribution to one Contract.

.. doc:: Customization Guide
   :id: DOC_CUSTOMIZATION
   :status: verified
   :realized_by: docs/customization.md
   :includes: REQ_ACTOR_MODEL, REQ_SETUP, REQ_TD_SETUP_ONTOLOGY, REQ_TD_SETUP_HANDOFF, REQ_CONTRACT_DOCUMENTS, REQ_CONTRACT_GOALS, REQ_CONTRACT_STATE, REQ_TD_TECHNICAL_WRITER, REQ_MODEL_CONSIDERATIONS, REQ_TD_ONTOLOGY_SCHEMA, REQ_TD_ONTOLOGY_EDITING, REQ_TD_ONTOLOGY_LOCATION, REQ_FLIGHT_PROFILE_PACKAGE, REQ_ACTOR_SKILLS_PLACEMENT, REQ_TD_PROFILE_TOOL_DEV_PACKAGE, REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY, REQ_GEN_PROFILE_GENERIC_PACKAGE, REQ_PROCESS_MAINTENANCE, REQ_TD_ONTOLOGY_LINK_OBLIGATIONS, REQ_CONTRACT_TWO_PART, REQ_ACTOR_WORKTREES

   Practical guidance for tailoring project Contracts, ontology, documentation,
   specialist Actors, local memory, and skills without losing clean updates.

.. doc:: Actor-Skills Guide
   :id: DOC_ACTOR_SKILLS
   :status: implemented
   :realized_by: docs/actor-skills.md
   :includes: REQ_ACTOR_SKILLS_PLACEMENT

   How normal skills are scoped to specific Actors under
   ``<jarvis-actors-folder>/skills/`` and indexed in ``context.md``.

.. doc:: Operations Guide
   :id: DOC_OPERATIONS
   :status: verified
   :realized_by: docs/operations.md
   :includes: REQ_SETUP, REQ_SETUP_SOURCE, REQ_TD_SETUP_INSTALLATION, REQ_TD_SETUP_BRANCHES, REQ_TD_SETUP_TOOLS, REQ_TD_SETUP_SCRIPT, REQ_TD_SETUP_ONTOLOGY, REQ_TD_SETUP_HANDOFF, REQ_TD_SETUP_UPDATES, REQ_SETUP_JARVIS, REQ_SETUP_CONTINUATION, REQ_SETUP_ADMIN_TRANSFER, REQ_SETUP_ADMIN_DELIVERY, REQ_SETUP_CONTINUATION_REQUEST, REQ_TD_SETUP_CONTINUATION_RECEIPT, REQ_TD_SETUP_ACTORS, REQ_TD_SETUP_GATES, REQ_CONTRACT_GOALS, REQ_CONTRACT_STATE, REQ_RELEASE_CONTRACT, REQ_RELEASE_INVENTORY, REQ_RELEASE_PREFLIGHT, REQ_RELEASE_REVALIDATION, REQ_RELEASE_RECORD_REVIEW, REQ_RELEASE_AUTHORIZATION, REQ_RELEASE_PUBLICATION, REQ_RELEASE_CLOSURE, REQ_RELEASE_VERSION, REQ_TD_ADMIN, REQ_TD_ONTOLOGY_LINK_OBLIGATIONS, REQ_SETUP_STATISTICS, REQ_CONTRACT_STATISTICS_CLOSURE, REQ_FLIGHT_PROFILE_PACKAGE, REQ_ACTOR_SKILLS_PLACEMENT, REQ_TD_PROFILE_TOOL_DEV_PACKAGE, REQ_GEN_PROFILE_GENERIC_PACKAGE, REQ_GEN_PROFILE_GENERIC_SETUP, REQ_MODEL_CONSIDERATIONS, REQ_ACTOR_WORKTREES, REQ_TD_CODING_GUIDELINES, REQ_UPDATE_CONTRACT

   Installation, updates, compatibility, recovery, and routine maintenance for
   a Syspilot project.

.. doc:: Upgrade Guide
   :id: DOC_UPGRADE
   :status: verified
   :realized_by: docs/upgrade.md
   :includes: REQ_ACTOR_MODEL, REQ_SETUP, REQ_TD_SETUP_INSTALLATION, REQ_TD_SETUP_ONTOLOGY, REQ_TD_SETUP_UPDATES, REQ_CONTRACT_HANDLING, REQ_CHANGE_CONTRACT, REQ_TD_ONTOLOGY_SCHEMA, REQ_TD_IMPACT_QUERY, REQ_FLIGHT_PROFILE_PACKAGE, REQ_ACTOR_SKILLS_PLACEMENT, REQ_TD_PROFILE_TOOL_DEV_PACKAGE, REQ_TD_ONTOLOGY_LOCATION, REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY, REQ_CONTRACT_STATISTICS_SKILL, REQ_SETUP_STATISTICS, REQ_ACTOR_WORKTREES, REQ_SETUP_JARVIS, REQ_TD_SETUP_ACTORS, REQ_UPDATE_CONTRACT

   A checklist for moving an existing project to Contract-driven actors,
   used as input to the project's Update Contract.

.. doc:: Branching Guide
   :id: DOC_BRANCHING
   :status: verified
   :realized_by: docs/branching.md
   :includes: REQ_CHANGE_CONTRACT, REQ_CHANGE_CLOSURE, REQ_SETUP, REQ_SETUP_SOURCE, REQ_TD_SETUP_BRANCHES, REQ_TD_SETUP_HANDOFF, REQ_RELEASE_CONTRACT, REQ_RELEASE_INVENTORY, REQ_RELEASE_PREFLIGHT, REQ_RELEASE_REVALIDATION, REQ_RELEASE_RECORD_REVIEW, REQ_RELEASE_AUTHORIZATION, REQ_RELEASE_PUBLICATION, REQ_RELEASE_CLOSURE, REQ_RELEASE_VERSION, REQ_ACTOR_WORKTREES

   Where a Change states its branch, what the Change and Setup processes
   prescribe, and what this repository practices beyond that.

.. doc:: Release Notes
   :id: DOC_RELEASE_NOTES
   :status: verified
   :realized_by: docs/releasenotes.md
   :includes: REQ_TD_TECHNICAL_WRITER, REQ_RELEASE_CONTRACT, REQ_RELEASE_INVENTORY, REQ_RELEASE_VERSION

   Versioned notes that the Technical Writer prepares under the Release
   Contract, covering only the user-facing Changes in the release inventory.

.. doc:: Methodology Guide
   :id: DOC_METHODOLOGY
   :status: verified
   :realized_by: docs/methodology.md
   :includes: REQ_ACTOR_MODEL, REQ_CONTRACT_DOCUMENTS, REQ_CONTRACT_GOALS, REQ_CONTRACT_STATE, REQ_CONTRACT_HANDLING, REQ_CHANGE_CONTRACT, REQ_CHANGE_VERIFICATION, REQ_CHANGE_CLOSURE, REQ_SETUP, REQ_SETUP_SOURCE, REQ_RELEASE_CONTRACT, REQ_PROCESS_MAINTENANCE, REQ_FLIGHT_PROFILE_PACKAGE, REQ_CONTRACT_TWO_PART, REQ_ACTOR_WORKTREES

   Why Syspilot works through Contracts rather than a fixed workflow, and what
   a Contract must name.

.. doc:: Coding Guidelines
   :id: DOC_CODING_GUIDELINES
   :status: implemented
   :realized_by: docs/coding-guidelines.md
   :includes: REQ_TD_CODING_GUIDELINES

   The Quality-owned guidelines used by Syspilot itself.

.. doc:: Syspilot Ontology Reference
   :id: DOC_SYSPILOT_ONTOLOGY
   :status: implemented
   :realized_by: docs/Syspilot Ontology/ontology.md
   :includes: REQ_TD_ONTOLOGY_LOCATION, REQ_TD_ONTOLOGY_LINK_OBLIGATIONS

   Syspilot's tracked, hand-maintained ontology reference: types, named links,
   diagram, mandatory relationships, options and statuses, kept beside the
   configuration it explains.

.. doc:: Tool Development Flight Profile Card
   :id: DOC_PROFILE_TOOL_DEV
   :status: implemented
   :realized_by: profiles/tool-dev/profile.md
   :includes: REQ_FLIGHT_PROFILE_PACKAGE, REQ_SETUP_JARVIS, REQ_ACTOR_SKILLS_PLACEMENT, REQ_TD_PROFILE_TOOL_DEV_PACKAGE, REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY, REQ_TD_PARALLEL_INTEGRATION_SKILL, REQ_TD_ROOT_CAUSE_SKILL, REQ_TD_PROFILE_TOOL_DEV_RETRO, REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK, REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING, REQ_TD_NAMING_CONVENTIONS_SKILL, REQ_MODEL_CONSIDERATIONS, REQ_CONTRACT_TWO_PART, REQ_ACTOR_WORKTREES, REQ_TD_PROFILE_TOOL_DEV_UPDATE

   The shipped Tool Development Flight Profile Card describing the
   Sphinx-Needs SDD profile (role cards, starter seeds, Contracts, ontology,
   scaffold, and Actor-scoped analysis skills).

.. doc:: Generic Flight Profile Card
   :id: DOC_PROFILE_GENERIC
   :status: implemented
   :realized_by: profiles/generic/profile.md
   :includes: REQ_FLIGHT_PROFILE_PACKAGE, REQ_SETUP_JARVIS, REQ_ACTOR_SKILLS_PLACEMENT, REQ_GEN_PROFILE_GENERIC_PACKAGE, REQ_GEN_PROFILE_GENERIC_SETUP, REQ_GEN_PARALLEL_INTEGRATION_SKILL, REQ_GEN_ROOT_CAUSE_SKILL, REQ_GEN_PROFILE_GENERIC_RETRO, REQ_GEN_PROFILE_GENERIC_MIGRATION, REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP, REQ_MODEL_CONSIDERATIONS, REQ_CONTRACT_TWO_PART, REQ_ACTOR_WORKTREES, REQ_GEN_PROFILE_GENERIC_UPDATE

   The shipped Generic Flight Profile Card describing the ontology-free
   Contract-Driven Development profile without Python, uv, Sphinx-Needs, or an
   ontology build gate.
