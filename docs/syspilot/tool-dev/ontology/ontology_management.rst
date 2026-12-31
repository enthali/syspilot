Ontology Management
===================

User Story
----------

.. story:: Safe Project Ontology Maintenance
   :id: US_TD_ONTOLOGY_MANAGEMENT
   :status: approved
   :priority: mandatory
   :tags: skill, ontology, schema
   :tracked_by: AREA_TOOL_DEV

   **As** a participant maintaining a syspilot project ontology,
   **I want** current technical guidance for understanding, editing, and
   validating the ontology schema,
   **so that** an ontology decision recorded in the applicable Contract can be
   realized without introducing invalid Needs configuration or stale process
   governance.

   **Context:**

   The Ontology skill explains and applies the technical schema. The applicable
   Contract owns the decision, responsibility, scope, and evidence for each
   ontology change.

.. ac:: A Contract-owned ontology decision is safely realized
   :id: AC_TD_ONTOLOGY_MANAGEMENT_CONTRACT_OWNED
   :status: approved
   :validates: US_TD_ONTOLOGY_MANAGEMENT

   Given an applicable Contract records an ontology decision and responsibility,
   When the responsible participant uses the Ontology skill to inspect or edit
   the project ontology,
   Then the guidance matches the active project schema, the resulting documentation
   build validates the configuration strictly, and the skill does not introduce
   a separate governance authority.

Requirements
------------

.. req:: Current Ontology Schema Guidance
   :id: REQ_TD_ONTOLOGY_SCHEMA
   :status: approved
   :implements: US_TD_ONTOLOGY_MANAGEMENT
   :realized_by: profiles/tool-dev/skills/syspilot.ontology/SKILL.md

   When explaining the active ontology, ``syspilot.ontology`` shall derive
   types, statuses (``fields.status`` enum in modern ``sphinx-needs`` 7+
   schemas or legacy ``[[needs.statuses]]``), options/fields, and links
   (``links`` or legacy ``[[needs.extra_links]]``) from the active
   ``needs_from_toml`` schema (separating ``[needs]`` from optional
   ``[syspilot]`` metadata), omit removed types/actors/absent fields, and
   leave ownership and governance to Contracts.

.. vc:: Ontology guidance matches the current schema
   :id: VC_TD_ONTOLOGY_SCHEMA_GUIDANCE_SYNC
   :status: approved
   :verifies: REQ_TD_ONTOLOGY_SCHEMA

   Every skill section and example holds for both Syspilot's own ontology and
   ``profiles/tool-dev/ontology/``, or names the bound ontology as its source;
   removed types, obsolete actors and absent fields are not taught.

.. vc:: Ontology guidance leaves governance with Contracts
   :id: VC_TD_ONTOLOGY_SCHEMA_CONTRACT_GOVERNANCE
   :status: approved
   :verifies: REQ_TD_ONTOLOGY_SCHEMA

   Guidance distinguishes ``[needs]`` configuration from optional metadata;
   neither mandatory graph/transition metadata nor centralized actor ownership
   is introduced.

.. req:: Contract-Owned Ontology Editing And Validation
   :id: REQ_TD_ONTOLOGY_EDITING
   :status: approved
   :implements: US_TD_ONTOLOGY_MANAGEMENT
   :realized_by: profiles/tool-dev/skills/syspilot.ontology/SKILL.md

   When a Contract scopes an ontology edit, ``syspilot.ontology`` shall guide
   editing current-schema ``[needs]`` surfaces while preserving unrelated
   configuration, recording governance in the Contract, and requiring
   zero-warning strict validation before completion.

   Establishing a project-specific ontology immediately after Setup requires
   explicit Contract scope.

.. vc:: Contract-owned ontology edits preserve unrelated configuration
   :id: VC_TD_ONTOLOGY_EDITING_CONTRACT_OWNED
   :status: approved
   :verifies: REQ_TD_ONTOLOGY_EDITING

   A representative edit changes only Contract-included current-schema
   surfaces and preserves unrelated ontology content and Setup's install-only-when-absent behavior.

.. vc:: Ontology editing records governance in the Contract
   :id: VC_TD_ONTOLOGY_EDITING_RECORDS_GOVERNANCE
   :status: approved
   :verifies: REQ_TD_ONTOLOGY_EDITING

   Skill instructions record decision, responsibility, affected artifacts and
   evidence in the applicable Contract, with no separate CR or migration gate.

.. vc:: Ontology editing requires strict validation
   :id: VC_TD_ONTOLOGY_EDITING_REQUIRES_STRICT
   :status: approved
   :verifies: REQ_TD_ONTOLOGY_EDITING

   The edit's documentation and schema validation report zero warnings before
   completion.

.. vc:: Post-Setup ontology establishment needs explicit scope
   :id: VC_TD_ONTOLOGY_EDITING_EXPLICIT_SCOPE
   :status: approved
   :verifies: REQ_TD_ONTOLOGY_EDITING

   Establishing a project-specific ontology immediately after Setup is included
   only by explicit Contract scope, not assumed from the editing capability.

.. req:: Ontologies Live With The Specifications
   :id: REQ_TD_ONTOLOGY_LOCATION
   :status: approved
   :implements: US_TD_ONTOLOGY_MANAGEMENT
   :realized_by: profiles/tool-dev/setup-admin.md, profiles/tool-dev/ontology/ontology.md

   Each ontology shall reside under ``docs/<Name> Ontology/`` containing
   ``ontology.toml`` (bound via ``needs_from_toml`` in ``docs/conf.py``) and
   a tracked, hand-maintained ``ontology.md`` (type catalogue + self-contained
   SVG link diagram, zero external resources, untouched by the build, not
   ignored by ``.gitignore``).

   ``.syspilot/`` holds installation/runtime state, not the ontology.

.. vc:: Syspilot binds its ontology in the specification tree
   :id: VC_TD_ONTOLOGY_LOCATION_SPEC_TREE
   :status: approved
   :verifies: REQ_TD_ONTOLOGY_LOCATION

   The strict ``-W`` documentation build of Syspilot's own repository passes
   with zero warnings and without ``suppress_warnings = ["needs.deprecated"]``,
   with ``needs_from_toml`` naming ``docs/Syspilot Ontology/ontology.toml``,
   and no tracked file remains at ``.syspilot/ontology.toml`` or
   ``docs/ontology-reference.md``.

.. vc:: The tracked ontology page follows the ontology
   :id: VC_TD_ONTOLOGY_LOCATION_TRACKED_PAGE
   :status: approved
   :verifies: REQ_TD_ONTOLOGY_LOCATION

   ``docs/Syspilot Ontology/ontology.md`` is tracked, is not ignored, lists
   every configured Need type and every configured link of
   ``docs/Syspilot Ontology/ontology.toml``, and a strict build leaves it
   unchanged; ``docs/conf.py`` contains no hook that writes it.

.. vc:: The link diagram matches the ontology and the graph
   :id: VC_TD_ONTOLOGY_LOCATION_LINK_DIAGRAM
   :status: approved
   :verifies: REQ_TD_ONTOLOGY_LOCATION

   The page's SVG link diagram has one named node group per configured type
   and every configured link has an edge between configured types. Its edges
   match the (type, link, type) triples observed across the strict product
   build and small/flat (single ``AREA_CORE``) and multi-area fixtures.
   ``ontology.toml`` holds no ``[[syspilot.diagram_edges]]``.

.. req:: Mandatory Link Obligations Fail The Strict Build
   :id: REQ_TD_ONTOLOGY_LINK_OBLIGATIONS
   :status: approved
   :implements: US_TD_ONTOLOGY_MANAGEMENT

   The strict build of Syspilot and projects seeded with
   ``profiles/tool-dev/ontology/`` shall fail (naming the Need path and failed
   check) whenever mandatory ``area``/``story``/``req``/``design``/``doc``
   link obligations declared in ``ontology.toml`` are unmet.

   ``specializes`` and ``relates_to`` remain optional; small/flat projects use
   a single ``AREA_CORE`` node; existing user-owned ontologies gain no
   obligations from Setup.

.. vc:: A model lacking a mandatory link fails the strict build
   :id: VC_TD_ONTOLOGY_LINK_OBLIGATIONS_MODEL_LACKING
   :status: approved
   :verifies: REQ_TD_ONTOLOGY_LINK_OBLIGATIONS

   Strict fixtures reject missing mandatory links (including a ``doc`` without
   ``includes``), wrong endpoint types (including direct ``story`` to ``root``),
   and multiple ``tracked_by`` parents. The diagnostic identifies the
   corresponding Need path and check. Valid single-``AREA_CORE`` and multi-area
   fixtures, with and without optional ``relates_to`` links between Stories,
   build with zero warnings.

.. vc:: Existing intended builds satisfy the obligations
   :id: VC_TD_ONTOLOGY_LINK_OBLIGATIONS_INTENDED_BUILDS
   :status: approved
   :verifies: REQ_TD_ONTOLOGY_LINK_OBLIGATIONS

   Syspilot's own documentation and a project seeded with
   ``profiles/tool-dev/ontology/`` build with zero warnings, and a project with
   its own ontology gains no obligation.
