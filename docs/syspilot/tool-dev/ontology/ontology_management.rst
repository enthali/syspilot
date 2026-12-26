Ontology Management
===================

User Story
----------

.. story:: Safe Project Ontology Maintenance
   :id: SYSP_US_TD_ONTOLOGY_MANAGEMENT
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
   :id: SYSP_AC_TD_ONTOLOGY_MANAGEMENT_1
   :status: approved
   :validates: SYSP_US_TD_ONTOLOGY_MANAGEMENT

   Given an applicable Contract records an ontology decision and responsibility,
   When the responsible participant uses the Ontology skill to inspect or edit
   the project ontology,
   Then the guidance matches the active project schema, the resulting documentation
   build validates the configuration strictly, and the skill does not introduce
   a separate governance authority.

Requirements
------------

.. req:: Current Ontology Schema Guidance
   :id: SYSP_REQ_TD_ONTOLOGY_SCHEMA
   :status: approved
   :implements: SYSP_US_TD_ONTOLOGY_MANAGEMENT
   :realized_by: profiles/tool-dev/skills/syspilot.ontology/SKILL.md

   The Ontology skill shall explain the active project ontology, the one
   bound through ``needs_from_toml``, without naming a fixed path or a fixed
   type list, including:

   - the separation between Sphinx-Needs configuration under ``[needs]`` and
     optional syspilot-specific metadata under ``[syspilot]``;
   - the configured Need types, statuses, extra options, and extra links;
   - the absence of a required Syspilot type-pair or status-transition schema
     under ``[syspilot]``; configured link kinds and statuses come from
     ``[needs]``; and
   - the absence of centralized artifact-owner or actor-name assignments,
     because applicable Contracts declare ownership and responsibility.

   The guidance shall not describe removed Need types, obsolete actors, or
   schema fields that are absent from the active project ontology.

.. vc:: Ontology guidance matches the current schema
   :id: SYSP_VC_TD_ONTOLOGY_SCHEMA_1
   :status: approved
   :verifies: SYSP_REQ_TD_ONTOLOGY_SCHEMA

   Every skill section and example holds for both Syspilot's own ontology and
   ``profiles/tool-dev/ontology/``, or names the bound ontology as its source;
   removed types, obsolete actors and absent fields are not taught.

.. vc:: Ontology guidance leaves governance with Contracts
   :id: SYSP_VC_TD_ONTOLOGY_SCHEMA_2
   :status: approved
   :verifies: SYSP_REQ_TD_ONTOLOGY_SCHEMA

   Guidance distinguishes ``[needs]`` configuration from optional metadata;
   neither mandatory graph/transition metadata nor centralized actor ownership
   is introduced.

.. req:: Contract-Owned Ontology Editing And Validation
   :id: SYSP_REQ_TD_ONTOLOGY_EDITING
   :status: approved
   :implements: SYSP_US_TD_ONTOLOGY_MANAGEMENT
   :realized_by: profiles/tool-dev/skills/syspilot.ontology/SKILL.md

   When an applicable Contract includes an ontology change, the Ontology skill
   shall provide technical instructions to:

   - edit Need types, statuses, extra options, extra links, and other
     project-configured Sphinx-Needs options represented by the current schema,
     without requiring Syspilot graph or transition metadata;
   - preserve unrelated existing project ontology content and Setup's rule that
     installs ``profiles/tool-dev/ontology/`` only when none exists;
   - record the decision, responsibility, affected artifacts, and evidence in
     the applicable Contract rather than defining separate CR or migration
     governance in the skill; and
   - run the project's strict documentation and schema validation after the
     edit and resolve ontology warnings before completion.

   Establishing a project-specific ontology immediately after Setup is outside
   this capability unless a future Contract explicitly includes that work.

.. vc:: Contract-owned ontology edits preserve unrelated configuration
   :id: SYSP_VC_TD_ONTOLOGY_EDITING_1
   :status: approved
   :verifies: SYSP_REQ_TD_ONTOLOGY_EDITING

   A representative edit changes only Contract-included current-schema
   surfaces and preserves unrelated ontology content and Setup's install-only-when-absent behavior.

.. vc:: Ontology editing records governance in the Contract
   :id: SYSP_VC_TD_ONTOLOGY_EDITING_2
   :status: approved
   :verifies: SYSP_REQ_TD_ONTOLOGY_EDITING

   Skill instructions record decision, responsibility, affected artifacts and
   evidence in the applicable Contract, with no separate CR or migration gate.

.. vc:: Ontology editing requires strict validation
   :id: SYSP_VC_TD_ONTOLOGY_EDITING_3
   :status: approved
   :verifies: SYSP_REQ_TD_ONTOLOGY_EDITING

   The edit's documentation and schema validation report zero warnings before
   completion.

.. vc:: Post-Setup ontology establishment needs explicit scope
   :id: SYSP_VC_TD_ONTOLOGY_EDITING_4
   :status: approved
   :verifies: SYSP_REQ_TD_ONTOLOGY_EDITING

   Establishing a project-specific ontology immediately after Setup is included
   only by explicit Contract scope, not assumed from the editing capability.

.. req:: Ontologies Live With The Specifications
   :id: SYSP_REQ_TD_ONTOLOGY_LOCATION
   :status: approved
   :implements: SYSP_US_TD_ONTOLOGY_MANAGEMENT
   :realized_by: profiles/tool-dev/setup-admin.md, profiles/tool-dev/ontology/ontology.md

   Each ontology shall be a folder ``docs/<Name> Ontology/`` that holds its
   ``ontology.toml`` and a reader-oriented ``ontology.md``:

   - ``docs/conf.py`` binds the project's ``ontology.toml`` through
     ``needs_from_toml``;
   - the documentation build leaves the tracked, hand-maintained
     ``ontology.md`` beside ``ontology.toml`` unchanged. The page has a type
     catalogue and a hand-written SVG link diagram (with ``<title>``,
     ``<desc>``, one named ``<g>`` group per node, and real ``<text>`` labels,
     legible in light and dark themes, loading no external script, style, or
     image) whose nodes are the configured types and whose edges are written in
     the diagram, because ``[[needs.extra_links]]`` does not name endpoint
     types; ``ontology.toml`` carries no diagram metadata and ``.gitignore``
     does not exclude the page;
   - an installed project's ``ontology.md`` is seeded from the profile
     when Setup installs a new ontology. ``.syspilot/`` is local installation
     and runtime state, not the ontology location.

.. vc:: Syspilot binds its ontology in the specification tree
   :id: SYSP_VC_TD_ONTOLOGY_LOCATION_1
   :status: approved
   :verifies: SYSP_REQ_TD_ONTOLOGY_LOCATION

   The strict documentation build passes with ``needs_from_toml`` naming
   ``docs/Syspilot Ontology/ontology.toml``, and no tracked file remains at
   ``.syspilot/ontology.toml`` or ``docs/ontology-reference.md``.

.. vc:: The tracked ontology page follows the ontology
   :id: SYSP_VC_TD_ONTOLOGY_LOCATION_2
   :status: approved
   :verifies: SYSP_REQ_TD_ONTOLOGY_LOCATION

   ``docs/Syspilot Ontology/ontology.md`` is tracked, is not ignored, lists
   every configured Need type and every configured link of
   ``docs/Syspilot Ontology/ontology.toml``, and a strict build leaves it
   unchanged; ``docs/conf.py`` contains no hook that writes it.

.. vc:: The link diagram matches the ontology and the graph
   :id: SYSP_VC_TD_ONTOLOGY_LOCATION_3
   :status: approved
   :verifies: SYSP_REQ_TD_ONTOLOGY_LOCATION

   The page's SVG link diagram has one named node group per configured type
   and every configured link has an edge between configured types. Its edges
   match the (type, link, type) triples observed across the strict product
   build and small/flat (single ``AREA_CORE``) and multi-area fixtures.
   ``ontology.toml`` holds no ``[[syspilot.diagram_edges]]``.

.. req:: Mandatory Link Obligations Fail The Strict Build
   :id: SYSP_REQ_TD_ONTOLOGY_LINK_OBLIGATIONS
   :status: approved
   :implements: SYSP_US_TD_ONTOLOGY_MANAGEMENT

   The strict documentation build of Syspilot's own documentation and of a
   project seeded with ``profiles/tool-dev/ontology/`` shall fail, naming the
   affected Need path and failed check, when any of these obligations is unmet:

   - an ``area`` has exactly one outgoing ``tracked_by`` to a ``root``;
   - a ``story`` has an incoming ``validates`` from an ``ac`` and an incoming
     ``implements`` from a ``req``, and exactly one outgoing ``tracked_by`` to
     an ``area``;
   - a ``req`` has an incoming ``verifies`` from a ``vc`` and an outgoing
     ``implements`` to a ``story``;
   - a ``design`` (``profiles/tool-dev/ontology/`` only) has an incoming
     ``verifies`` from a ``vc`` and an outgoing ``details`` to a ``req``; and
   - a ``doc`` has at least one outgoing ``includes`` (``doc_lacks_includes``).

   Only a ``story`` or ``area`` can originate ``tracked_by``. A small or flat
   project uses a single ``AREA_CORE`` node between ``root`` and its Stories;
   direct ``story`` to ``root`` links fail ``tracked_by_story_parent``.

   ``req`` to ``req`` via ``specializes`` and ``story`` to ``story`` via
   ``relates_to`` stay optional with no warning obligation. The obligations
   apply to the Syspilot ontology and ``profiles/tool-dev/ontology/``; an
   existing project ontology is user-owned and gains no obligation from
   installing Syspilot. The checks establish that the required links exist with
   the specified cardinality and endpoint types, not that they are semantically
   right.

.. vc:: A model lacking a mandatory link fails the strict build
   :id: SYSP_VC_TD_ONTOLOGY_LINK_OBLIGATIONS_1
   :status: approved
   :verifies: SYSP_REQ_TD_ONTOLOGY_LINK_OBLIGATIONS

   Strict fixtures reject missing mandatory links (including a ``doc`` without
   ``includes``), wrong endpoint types (including direct ``story`` to ``root``),
   and multiple ``tracked_by`` parents. The diagnostic identifies the
   corresponding Need path and check. Valid single-``AREA_CORE`` and multi-area
   fixtures, with and without optional ``relates_to`` links between Stories,
   build with zero warnings.

.. vc:: Existing intended builds satisfy the obligations
   :id: SYSP_VC_TD_ONTOLOGY_LINK_OBLIGATIONS_2
   :status: approved
   :verifies: SYSP_REQ_TD_ONTOLOGY_LINK_OBLIGATIONS

   Syspilot's own documentation and a project seeded with
   ``profiles/tool-dev/ontology/`` build with zero warnings, and a project with
   its own ontology gains no obligation.
