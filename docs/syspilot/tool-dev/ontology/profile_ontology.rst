Tool Development Ontology
=========================

.. req:: Tool Development Sphinx-Needs Ontology
   :id: REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/ontology/ontology.toml

   ``profiles/tool-dev/ontology/ontology.toml`` shall define the project-ready,
   Syspilot-neutral eight-type Sphinx-Needs ontology (``root``, ``area``,
   ``story``, ``req``, ``design``, ``ac``, ``vc``, ``doc``), statuses,
   ``realized_by`` option, and eight directed extra links installed when a
   target repository has no existing ontology.

   ``profiles/tool-dev/ontology/ontology.toml`` is the single source for the
   exact schema entries; this requirement does not duplicate them inline.

.. vc:: Tool Development ontology schema matches the eight-type SDD model
   :id: VC_TD_PROFILE_TOOL_DEV_ONTOLOGY_EIGHT_TYPE_SCHEMA
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY

   Parsing ``profiles/tool-dev/ontology/ontology.toml`` confirms the eight types
   (including ``area`` and ``design``), ``realized_by`` extra option, and 8
   directed extra links (including ``details`` and optional ``relates_to``) with
   valid Sphinx-Needs configuration and no Syspilot-only paths.

.. vc:: Tool Development ontology builds in an isolated Sphinx-Needs fixture
   :id: VC_TD_PROFILE_TOOL_DEV_ONTOLOGY_ISOLATED_FIXTURE
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY

   A strict Sphinx build in a temporary target project binding
   ``needs_from_toml = "<Project> Ontology/ontology.toml"`` succeeds with zero
   warnings for small/flat (single ``AREA_CORE``) and multi-area projects. The
   exports expose the ``tracked_by`` chain and valid per-ID JSON for the Needs.

.. req:: Tool Development Ontology Reference Page
   :id: REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY_PAGE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/ontology/ontology.md

   ``profiles/tool-dev/ontology/ontology.md`` shall be a hand-written,
   Needs-markup-free MyST page documenting the ontology's types, statuses,
   links, and options with a self-contained hand-written SVG link diagram
   (``<title>``, ``<desc>``, named ``<g>`` node groups, ``<text>`` labels,
   light/dark legible, zero external resources) that builds with zero warnings.

.. vc:: Tool Development ontology page renders cleanly without Needs markup
   :id: VC_TD_PROFILE_TOOL_DEV_ONTOLOGY_PAGE_NO_MARKUP
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY_PAGE

   ``profiles/tool-dev/ontology/ontology.md`` includes a hand-written SVG link
   diagram (with ``<title>``, ``<desc>``, named node groups, and ``<text>``
   labels, legible in light and dark themes, and no external script, style, or
   image references), documents every configured type, status, and link,
   contains no Sphinx-Needs directives or ``{need}`` references, and builds
   with zero warnings under strict Sphinx.
