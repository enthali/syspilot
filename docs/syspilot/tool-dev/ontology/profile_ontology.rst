Tool Development Ontology
=========================

.. req:: Tool Development Sphinx-Needs Ontology
   :id: SYSP_REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY
   :status: approved
   :implements: SYSP_US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/ontology/ontology.toml

   ``profiles/tool-dev/ontology/`` shall hold the project-ready Sphinx-Needs
   ontology installed by ``tool-dev`` Setup when a target repository has no
   existing ontology. ``ontology.toml`` shall declare the eight Need types
   ``root``, ``area``, ``story``, ``req``, ``design``, ``ac``, ``vc``, and ``doc``, the
   statuses ``draft``, ``approved``, ``implemented``, ``verified``, and
   ``deprecated``, the extra option ``realized_by``, and the 8 directed extra
   links ``tracked_by``, ``relates_to``, ``implements``, ``specializes``,
   ``details``, ``validates``, ``verifies``, and ``includes``, with no
   Syspilot-only metadata or paths.

   ``ontology.md`` shall be a hand-written MyST Markdown page describing the
   types, statuses, links, and options, including a hand-written SVG diagram of
   the link structure (with ``<title>``, ``<desc>``, one named ``<g>`` group
   per node, and real ``<text>`` labels, legible in light and dark themes,
   loading no external resources), and containing zero Sphinx-Needs directives
   or cross-reference markup so it builds strictly with zero warnings in a
   target project.

.. vc:: Tool Development ontology schema matches the eight-type SDD model
   :id: SYSP_VC_TD_PROFILE_TOOL_DEV_ONTOLOGY_1
   :status: approved
   :verifies: SYSP_REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY

   Parsing ``profiles/tool-dev/ontology/ontology.toml`` confirms the eight types
   (including ``area`` and ``design``), ``realized_by`` extra option, and 8
   directed extra links (including ``details`` and optional ``relates_to``) with
   valid Sphinx-Needs configuration and no Syspilot-only paths.

.. vc:: Tool Development ontology page renders cleanly without Needs markup
   :id: SYSP_VC_TD_PROFILE_TOOL_DEV_ONTOLOGY_2
   :status: approved
   :verifies: SYSP_REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY

   ``profiles/tool-dev/ontology/ontology.md`` includes a hand-written SVG link
   diagram (with ``<title>``, ``<desc>``, named node groups, and ``<text>``
   labels, legible in light and dark themes, and no external script, style, or
   image references), documents every configured type, status, and link,
   contains no Sphinx-Needs directives or ``{need}`` references, and builds
   with zero warnings under strict Sphinx.

.. vc:: Tool Development ontology builds in an isolated Sphinx-Needs fixture
   :id: SYSP_VC_TD_PROFILE_TOOL_DEV_ONTOLOGY_3
   :status: approved
   :verifies: SYSP_REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY

   A strict Sphinx build in a temporary target project binding
   ``needs_from_toml = "<Project> Ontology/ontology.toml"`` succeeds with zero
   warnings for small/flat (single ``AREA_CORE``) and multi-area projects. The
   exports expose the ``tracked_by`` chain and valid per-ID JSON for the Needs.
