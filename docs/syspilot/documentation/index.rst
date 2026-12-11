User Documentation
==================

These Needs form the Technical Writer-owned documentation ownership map. The
realized documents remain free of Sphinx-Needs markup.

.. doc:: Project README
   :id: SYSP_DOC_README
   :status: verified
   :realized_by: README.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_SETUP, SYSP_REQ_SETUP_SOURCE, SYSP_REQ_SETUP_BOOTSTRAP

   The concise project portal for project leads evaluating or returning to
   Syspilot.

.. doc:: Rendered Documentation Portal
   :id: SYSP_DOC_PORTAL
   :status: implemented
   :realized_by: docs/index.rst
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_RESPONSIBILITY, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_SETUP, SYSP_REQ_SETUP_SOURCE

   Syspilot's own rendered documentation entry point, introducing the method,
   supported installation and navigation to guides, product artifacts and
   evidence limits; not the neutral index generated in an adopting project.

.. doc:: Getting Started Guide
   :id: SYSP_DOC_GETTING_STARTED
   :status: verified
   :realized_by: docs/getting-started.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_SETUP, SYSP_REQ_SETUP_SOURCE, SYSP_REQ_SETUP_BOOTSTRAP, SYSP_REQ_SETUP_INSTALLATION, SYSP_REQ_SETUP_BRANCHES, SYSP_REQ_SETUP_TOOLS, SYSP_REQ_SETUP_ONTOLOGY, SYSP_REQ_SETUP_HANDOFF, SYSP_REQ_SETUP_NAMING, SYSP_REQ_SETUP_JARVIS, SYSP_REQ_SETUP_CONTINUATION, SYSP_REQ_SETUP_ADMIN_TRANSFER, SYSP_REQ_SETUP_AUTODELIVERY, SYSP_REQ_SETUP_ADMIN_DELIVERY, SYSP_REQ_SETUP_ADMIN_QUEUE, SYSP_REQ_SETUP_CONTINUATION_REQUEST, SYSP_REQ_SETUP_CONTINUATION_LANGUAGE, SYSP_REQ_SETUP_CONTINUATION_RECEIPT, SYSP_REQ_SETUP_CONTINUATION_FAILURE, SYSP_REQ_SETUP_ACTORS, SYSP_REQ_SETUP_GATES, SYSP_REQ_SETUP_DOCS, SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_LOG, SYSP_REQ_CONTRACT_REFRESH, SYSP_REQ_TECHNICAL_WRITER, SYSP_REQ_EXAMPLE_ONTOLOGY

   The shortest supported path from prerequisites to a working Syspilot
   project and first actor interaction.

.. doc:: Product Model Guide
   :id: SYSP_DOC_PRODUCT_MODEL
   :status: verified
   :realized_by: docs/product-model.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_PROJECT_MANAGER, SYSP_REQ_ARCHITECT, SYSP_REQ_DEVELOPER, SYSP_REQ_TESTER, SYSP_REQ_QUALITY, SYSP_REQ_SETUP, SYSP_REQ_SETUP_INSTALLATION, SYSP_REQ_SETUP_HANDOFF, SYSP_REQ_RESEARCH, SYSP_REQ_TECHNICAL_WRITER, SYSP_REQ_ADMIN, SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_CONTRACT_LOG, SYSP_REQ_CONTRACT_RESPONSIBILITY, SYSP_REQ_CONTRACT_OWNERSHIP, SYSP_REQ_CONTRACT_GATES, SYSP_REQ_CONTRACT_HANDLING

   A user-oriented explanation of actors, authority, specifications, Contracts,
   memory, and the product-versus-instance boundary.

.. doc:: Change Contract Guide
   :id: SYSP_DOC_CHANGE_CONTRACT
   :status: verified
   :realized_by: docs/change-contract.md
   :includes: SYSP_REQ_CHANGE_CONTRACT, SYSP_REQ_CHANGE_MODE, SYSP_REQ_CHANGE_START, SYSP_REQ_CHANGE_ARTIFACTS, SYSP_REQ_CHANGE_VERSION_CONTROL, SYSP_REQ_CHANGE_DOCUMENTATION, SYSP_REQ_CHANGE_VERIFICATION, SYSP_REQ_CHANGE_CLOSURE, SYSP_REQ_CONTRACT_HANDLING, SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_CONTRACT_LOG, SYSP_REQ_CONTRACT_RESPONSIBILITY, SYSP_REQ_CONTRACT_OWNERSHIP, SYSP_REQ_CONTRACT_GATES, SYSP_REQ_CONTRACT_SCOPE, SYSP_REQ_CONTRACT_TAILORING, SYSP_REQ_CONTRACT_INHERITANCE, SYSP_REQ_CONTRACT_MODES, SYSP_REQ_CONTRACT_PRESENTATION, SYSP_REQ_CONTRACT_REFRESH, SYSP_REQ_PROJECT_MANAGER, SYSP_REQ_ARCHITECT, SYSP_REQ_DEVELOPER, SYSP_REQ_TESTER, SYSP_REQ_QUALITY, SYSP_REQ_TECHNICAL_WRITER, SYSP_REQ_ADMIN, SYSP_REQ_IMPACT_QUERY, SYSP_REQ_MECE_ANALYSIS, SYSP_REQ_TRACE_ANALYSIS, SYSP_REQ_CONTRACT_STATISTICS_CLOSURE, SYSP_REQ_CONTRACT_TWO_PART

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

.. doc:: Model Considerations
   :id: SYSP_DOC_MODEL_RECOMMENDATION
   :status: implemented
   :realized_by: docs/model-considerations.md
   :includes: SYSP_REQ_TECHNICAL_WRITER, SYSP_REQ_ADMIN, SYSP_REQ_SETUP_ACTORS, SYSP_REQ_SETUP_ADMIN_DELIVERY

   Dated actor-model recommendations, their workload and pricing rationale,
   and the monthly refresh with User agreement before Admin changes models.

.. doc:: Customization Guide
   :id: SYSP_DOC_CUSTOMIZATION
   :status: verified
   :realized_by: docs/customization.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_SETUP, SYSP_REQ_SETUP_ONTOLOGY, SYSP_REQ_SETUP_HANDOFF, SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_CONTRACT_RESPONSIBILITY, SYSP_REQ_TECHNICAL_WRITER, SYSP_REQ_ONTOLOGY_SCHEMA, SYSP_REQ_ONTOLOGY_EDITING, SYSP_REQ_ONTOLOGY_LOCATION, SYSP_REQ_EXAMPLE_ONTOLOGY, SYSP_REQ_PROCESS_MAINTENANCE, SYSP_REQ_ONTOLOGY_LINK_OBLIGATIONS, SYSP_REQ_CONTRACT_TWO_PART

   Practical guidance for tailoring project Contracts, ontology, documentation,
   specialist Actors, local memory, and skills without losing clean updates.

.. doc:: Operations Guide
   :id: SYSP_DOC_OPERATIONS
   :status: verified
   :realized_by: docs/operations.md
   :includes: SYSP_REQ_SETUP, SYSP_REQ_SETUP_SOURCE, SYSP_REQ_SETUP_INSTALLATION, SYSP_REQ_SETUP_BRANCHES, SYSP_REQ_SETUP_TOOLS, SYSP_REQ_SETUP_SCRIPT, SYSP_REQ_SETUP_ONTOLOGY, SYSP_REQ_SETUP_HANDOFF, SYSP_REQ_SETUP_UPDATES, SYSP_REQ_SETUP_JARVIS, SYSP_REQ_SETUP_CONTINUATION, SYSP_REQ_SETUP_ADMIN_TRANSFER, SYSP_REQ_SETUP_AUTODELIVERY, SYSP_REQ_SETUP_ADMIN_DELIVERY, SYSP_REQ_SETUP_ADMIN_QUEUE, SYSP_REQ_SETUP_CONTINUATION_REQUEST, SYSP_REQ_SETUP_CONTINUATION_RECEIPT, SYSP_REQ_SETUP_ACTORS, SYSP_REQ_SETUP_GATES, SYSP_REQ_CONTRACT_LOG, SYSP_REQ_CONTRACT_SCOPE, SYSP_REQ_CONTRACT_PRESENTATION, SYSP_REQ_RELEASE_CONTRACT, SYSP_REQ_RELEASE_INVENTORY, SYSP_REQ_RELEASE_PREFLIGHT, SYSP_REQ_RELEASE_REVALIDATION, SYSP_REQ_RELEASE_RECORD, SYSP_REQ_RELEASE_RECORD_CONTENT, SYSP_REQ_RELEASE_RECORD_REVIEW, SYSP_REQ_RELEASE_AUTHORIZATION, SYSP_REQ_RELEASE_PUBLICATION, SYSP_REQ_RELEASE_CLOSURE, SYSP_REQ_RELEASE_VERSION, SYSP_REQ_ADMIN, SYSP_REQ_ONTOLOGY_LINK_OBLIGATIONS, SYSP_REQ_SETUP_STATISTICS, SYSP_REQ_CONTRACT_STATISTICS_CLOSURE

   Installation, updates, compatibility, recovery, and routine maintenance for
   a Syspilot project.

.. doc:: Upgrade Guide
   :id: SYSP_DOC_UPGRADE
   :status: verified
   :realized_by: docs/upgrade.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_SETUP, SYSP_REQ_SETUP_INSTALLATION, SYSP_REQ_SETUP_ONTOLOGY, SYSP_REQ_SETUP_UPDATES, SYSP_REQ_CONTRACT_HANDLING, SYSP_REQ_CHANGE_CONTRACT, SYSP_REQ_CHANGE_VERSION_CONTROL, SYSP_REQ_ONTOLOGY_SCHEMA, SYSP_REQ_IMPACT_QUERY, SYSP_REQ_EXAMPLES, SYSP_REQ_ONTOLOGY_LOCATION, SYSP_REQ_EXAMPLE_ONTOLOGY, SYSP_REQ_CONTRACT_STATISTICS_SKILL, SYSP_REQ_SETUP_STATISTICS

   A checklist for moving an existing project to Contract-driven actors,
   used as input to the project's update Change.

.. doc:: Branching Guide
   :id: SYSP_DOC_BRANCHING
   :status: verified
   :realized_by: docs/branching.md
   :includes: SYSP_REQ_CHANGE_CONTRACT, SYSP_REQ_CHANGE_VERSION_CONTROL, SYSP_REQ_CHANGE_CLOSURE, SYSP_REQ_SETUP, SYSP_REQ_SETUP_SOURCE, SYSP_REQ_SETUP_BRANCHES, SYSP_REQ_SETUP_HANDOFF, SYSP_REQ_RELEASE_CONTRACT, SYSP_REQ_RELEASE_INVENTORY, SYSP_REQ_RELEASE_PREFLIGHT, SYSP_REQ_RELEASE_REVALIDATION, SYSP_REQ_RELEASE_RECORD, SYSP_REQ_RELEASE_RECORD_CONTENT, SYSP_REQ_RELEASE_RECORD_REVIEW, SYSP_REQ_RELEASE_AUTHORIZATION, SYSP_REQ_RELEASE_PUBLICATION, SYSP_REQ_RELEASE_CLOSURE, SYSP_REQ_RELEASE_VERSION

   Where a Change states its branch, what the Change and Setup processes
   prescribe, and what this repository practices beyond that.

.. doc:: Release Notes
   :id: SYSP_DOC_RELEASE_NOTES
   :status: verified
   :realized_by: docs/releasenotes.md
   :includes: SYSP_REQ_TECHNICAL_WRITER, SYSP_REQ_RELEASE_CONTRACT, SYSP_REQ_RELEASE_INVENTORY, SYSP_REQ_RELEASE_VERSION

   Versioned notes that the Technical Writer prepares under the Release
   Contract, covering only the user-facing Changes in the release inventory.

.. doc:: Methodology Guide
   :id: SYSP_DOC_METHODOLOGY
   :status: verified
   :realized_by: docs/methodology.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_CONTRACT_LOG, SYSP_REQ_CONTRACT_RESPONSIBILITY, SYSP_REQ_CONTRACT_OWNERSHIP, SYSP_REQ_CONTRACT_GATES, SYSP_REQ_CONTRACT_SCOPE, SYSP_REQ_CONTRACT_TAILORING, SYSP_REQ_CONTRACT_INHERITANCE, SYSP_REQ_CONTRACT_MODES, SYSP_REQ_CONTRACT_PRESENTATION, SYSP_REQ_CONTRACT_REFRESH, SYSP_REQ_CONTRACT_HANDLING, SYSP_REQ_CHANGE_CONTRACT, SYSP_REQ_CHANGE_MODE, SYSP_REQ_CHANGE_START, SYSP_REQ_CHANGE_ARTIFACTS, SYSP_REQ_CHANGE_CLOSURE, SYSP_REQ_SETUP, SYSP_REQ_SETUP_SOURCE, SYSP_REQ_RELEASE_CONTRACT, SYSP_REQ_RELEASE_RECORD_CONTENT, SYSP_REQ_PROCESS_MAINTENANCE, SYSP_REQ_EXAMPLES, SYSP_REQ_CONTRACT_TWO_PART

   Why Syspilot works through Contracts rather than a fixed workflow, and what
   a Contract must name.

.. doc:: Example Actors
   :id: SYSP_DOC_EXAMPLE_ACTORS
   :status: implemented
   :realized_by: docs/Example Actors/index.md
   :includes: SYSP_REQ_ACTOR_MODEL, SYSP_REQ_PROJECT_MANAGER, SYSP_REQ_ARCHITECT, SYSP_REQ_DEVELOPER, SYSP_REQ_TESTER, SYSP_REQ_QUALITY, SYSP_REQ_RESEARCH, SYSP_REQ_TECHNICAL_WRITER, SYSP_REQ_ADMIN, SYSP_REQ_EXAMPLES

   The generic role cards of the eight persistent actors that Setup copies into
   an adopting project, with the declaration of deliberate deviations from
   Syspilot's own cards.

.. doc:: Example Actor Memory Seeds
   :id: SYSP_DOC_ACTOR_SEEDS
   :status: implemented
   :realized_by: docs/Example Actor Memory Seeds/index.md
   :includes: SYSP_REQ_ACTOR_SEEDS

   The release-owned starter texts that Setup renders for new Actors without
   installing the source folder.

.. doc:: Coding Guidelines
   :id: SYSP_DOC_CODING_GUIDELINES
   :status: implemented
   :realized_by: docs/coding-guidelines.md
   :includes: SYSP_REQ_CODING_GUIDELINES

   The Quality-owned guidelines for Syspilot, also supplied as an editable
   example in a project that has no confirmed guidelines.

.. doc:: Syspilot Ontology Reference
   :id: SYSP_DOC_SYSPILOT_ONTOLOGY
   :status: implemented
   :realized_by: docs/Syspilot Ontology/ontology.md
   :includes: SYSP_REQ_ONTOLOGY_LOCATION, SYSP_REQ_ONTOLOGY_LINK_OBLIGATIONS

   Syspilot's tracked, hand-maintained ontology reference: types, named links,
   diagram, mandatory relationships, options and statuses, kept beside the
   configuration it explains.

.. doc:: Example Ontology
   :id: SYSP_DOC_EXAMPLE_ONTOLOGY
   :status: implemented
   :realized_by: docs/Example Ontology/ontology.md
   :includes: SYSP_REQ_EXAMPLE_ONTOLOGY, SYSP_REQ_SETUP_ONTOLOGY, SYSP_REQ_ONTOLOGY_LINK_OBLIGATIONS

   The general-purpose starting ontology that Setup copies into an adopting
   project without one, explained for a reader: types, links, options, and
   statuses.

.. doc:: Example Contracts
   :id: SYSP_DOC_EXAMPLE_CONTRACTS
   :status: implemented
   :realized_by: docs/Example Contracts/index.md
   :includes: SYSP_REQ_CONTRACT_DOCUMENTS, SYSP_REQ_CONTRACT_STATE, SYSP_REQ_CONTRACT_LOG, SYSP_REQ_CONTRACT_RESPONSIBILITY, SYSP_REQ_CONTRACT_OWNERSHIP, SYSP_REQ_CONTRACT_GATES, SYSP_REQ_CONTRACT_SCOPE, SYSP_REQ_CONTRACT_TAILORING, SYSP_REQ_CONTRACT_INHERITANCE, SYSP_REQ_CONTRACT_COMPOSITION, SYSP_REQ_CONTRACT_MODES, SYSP_REQ_CONTRACT_PRESENTATION, SYSP_REQ_CONTRACT_REFRESH, SYSP_REQ_CHANGE_CONTRACT, SYSP_REQ_CHANGE_MODE, SYSP_REQ_CHANGE_START, SYSP_REQ_CHANGE_ARTIFACTS, SYSP_REQ_CHANGE_VERSION_CONTROL, SYSP_REQ_CHANGE_DOCUMENTATION, SYSP_REQ_CHANGE_VERIFICATION, SYSP_REQ_CHANGE_CLOSURE, SYSP_REQ_RELEASE_CONTRACT, SYSP_REQ_RELEASE_INVENTORY, SYSP_REQ_RELEASE_PREFLIGHT, SYSP_REQ_RELEASE_REVALIDATION, SYSP_REQ_RELEASE_RECORD, SYSP_REQ_RELEASE_RECORD_CONTENT, SYSP_REQ_RELEASE_RECORD_REVIEW, SYSP_REQ_RELEASE_AUTHORIZATION, SYSP_REQ_RELEASE_PUBLICATION, SYSP_REQ_RELEASE_CLOSURE, SYSP_REQ_RELEASE_VERSION, SYSP_REQ_PROCESS_MAINTENANCE, SYSP_REQ_EXAMPLES, SYSP_REQ_CONTRACT_STATISTICS_CLOSURE, SYSP_REQ_CONTRACT_TWO_PART

   The generic Contract processes that Setup copies into an adopting project:
   the registry, the Contract Document method, the Change and Release
   templates, and the Process Change example.
