Impact Analysis
===============

User Story
----------

.. story:: Discover Ontology-Defined Impact
   :id: US_TD_IMPACT_QUERY
   :status: approved
   :priority: mandatory
   :tags: skill, impact, traceability
   :tracked_by: AREA_TOOL_DEV

   **As** a participant determining the scope of a Change,
   **I want** impact analysis to traverse the link types declared by the
   project's active ontology,
   **so that** affected specification candidates are discovered without
   assuming Syspilot-specific link names or overlooking customer-defined
   relationships.

   **Context:**

   Impact output informs the applicable Contract's scope and evidence. It does
   not independently decide scope or replace Contract-owned judgment.

.. ac:: Ontology-defined relationships inform Contract scope
   :id: AC_TD_IMPACT_QUERY_ONTOLOGY_DEFINED
   :status: approved
   :validates: US_TD_IMPACT_QUERY

   Given an active project ontology declares standard or project-configured
   Sphinx-Needs link options,
   When a participant queries an existing Need in either direction to a chosen
   depth,
   Then the corresponding outgoing and incoming relationships are returned
   without duplicates, and the participant records their scope disposition in
   the applicable Contract.

Requirements
------------

.. req:: Ontology-Driven Impact Query
   :id: REQ_TD_IMPACT_QUERY
   :status: approved
   :implements: US_TD_IMPACT_QUERY
   :realized_by: profiles/tool-dev/skills/syspilot.impact-python/scripts/get_need_links.py

   When queried for a Need ID, ``syspilot.impact-python`` shall traverse
   standard ``links``/``links_back`` and every link option declared in the
   active ontology (default ``needs_from_toml``, overridable via
   ``--ontology``) in the requested direction and depth, returning
   de-duplicated, cycle-safe tree, flat, direct, or opt-in typed relationship
   output.

   Query results supply candidate scope and traceability evidence; the
   applicable Contract retains scope authority.

.. vc:: Impact Python traverses active ontology links
   :id: VC_TD_IMPACT_QUERY_PYTHON_TRAVERSES
   :status: approved
   :verifies: REQ_TD_IMPACT_QUERY

    Automated fixtures discover the expected standard, configured Syspilot and
    synthetic customer-defined links for each direction and depth, without
    duplicates or unbounded cycles.

.. vc:: Impact query outputs preserve the selected relationship information
   :id: VC_TD_IMPACT_QUERY_OUTPUTS_PRESERVE
   :status: approved
   :verifies: REQ_TD_IMPACT_QUERY

   Tree, flat and direct outputs match their expected shapes. Requested
   per-pair output names link option and direction; default output is unchanged.

.. vc:: Impact guidance preserves Contract authority
   :id: VC_TD_IMPACT_QUERY_CONTRACT_AUTHORITY
   :status: approved
   :verifies: REQ_TD_IMPACT_QUERY

   Skill guidance matches tested discovery behavior and assigns scope decisions
   and evidence disposition to the applicable Contract.

.. req:: Impact Query Failure Diagnostics
   :id: REQ_TD_IMPACT_QUERY_ERRORS
   :status: approved
   :implements: US_TD_IMPACT_QUERY
   :realized_by: profiles/tool-dev/skills/syspilot.impact-python/scripts/get_need_links.py

   If a Need, ontology, built Needs data, or build prerequisite is missing or
   invalid, then ``syspilot.impact-python`` shall fail with a non-zero exit code
   and a diagnostic message.

.. vc:: Impact query failures are explicit
   :id: VC_TD_IMPACT_QUERY_EXPLICIT_FAILURES
   :status: approved
   :verifies: REQ_TD_IMPACT_QUERY_ERRORS

   Unknown Needs, missing or invalid ontology, missing built data and failed
   build prerequisites each produce a non-success result with a diagnostic.

.. req:: Impact Query Dual-Reads Modern And Legacy Ontology Keys
   :id: REQ_TD_IMPACT_QUERY_DUAL_READ_ONTOLOGY
   :status: approved
   :implements: US_TD_IMPACT_QUERY
   :realized_by: profiles/tool-dev/skills/syspilot.impact-python/scripts/get_need_links.py

   When reading an ontology TOML, both copies of ``get_need_links.py`` shall
   accept modern ``sphinx-needs`` 7+ ``links`` definitions cleanly, accept
   legacy ``[[needs.extra_links]]`` definitions while emitting a deprecation
   warning naming the deprecated key and replacement to ``stderr`` only
   (keeping ``stdout`` intact), and union both sets when a mixed ontology
   declares distinct link names in both keys so fallback never hides declared
   links.

.. vc:: Impact query warns on stderr for legacy ontology keys
   :id: VC_TD_IMPACT_QUERY_DUAL_READ_ONTOLOGY_STDERR
   :status: approved
   :verifies: REQ_TD_IMPACT_QUERY_DUAL_READ_ONTOLOGY

   Automated tests for both copies of ``get_need_links.py`` verify equivalent
   modern ``links`` and legacy ``[[needs.extra_links]]`` ontologies return the
   same expected named custom edges and backlinks; modern-only emits zero
   deprecation warnings, legacy emits a deprecation warning naming the
   deprecated key and replacement on ``stderr`` with intact ``stdout``, and a
   mixed ontology declaring distinct names in both keys traverses their union
   while warning on ``stderr``.

.. req:: Impact Query Uses uv Run Without Bare sphinx-build Fallback
   :id: REQ_TD_IMPACT_QUERY_UV_ONLY_BUILD
   :status: approved
   :implements: US_TD_IMPACT_QUERY
   :realized_by: profiles/tool-dev/skills/syspilot.impact-python/scripts/get_need_links.py

   When building missing Needs data, both copies of ``get_need_links.py`` shall
   invoke ``uv run sphinx-build`` only and shall never fall back to a bare
   ``sphinx-build`` on ``PATH``, reporting ``uv``'s exit code and error output
   (or a clear ``uv``-missing message) on failure.

.. vc:: Impact query never falls back to bare sphinx-build on PATH
   :id: VC_TD_IMPACT_QUERY_UV_ONLY_BUILD_NO_FALLBACK
   :status: approved
   :verifies: REQ_TD_IMPACT_QUERY_UV_ONLY_BUILD

   Tests placing a sentinel ``sphinx-build`` on ``PATH`` verify that when
   ``uv run`` succeeds, fails, or ``uv`` is missing, the sentinel is never
   invoked and failures report ``uv``'s exit code and error output (or a
   clear ``uv``-missing message).
