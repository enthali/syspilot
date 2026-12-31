Quality Review Methods
======================

User Story
----------

.. story:: Apply Named Quality Review Methods
   :id: US_TD_QUALITY_METHODS
   :status: approved
   :priority: mandatory
   :tags: quality, skill, review, method
   :tracked_by: AREA_TOOL_DEV

   **As** a stakeholder relying on a quality judgment,
   **I want** every Quality Review to apply named, inspectable analysis
   methods to the objects the applicable Contract records as impacted,
   **so that** the judgment rests on reproducible evidence rather than on an
   undefined instruction to review holistically.

   **Context:**

   Two methods answer different questions. Horizontal coverage analysis
   compares an object with its comparable peers and exposes overlap,
   duplication, contradiction, and missing coverage. Relationship analysis
   follows an object's observed relationships and exposes unresolved or
   semantically inconsistent connections. Both methods report findings to
   the applicable Contract, which retains scope and decision authority.

.. ac:: Both review methods produce inspectable evidence
   :id: AC_TD_QUALITY_METHODS_REVIEW_PRODUCE
   :status: approved
   :validates: US_TD_QUALITY_METHODS

   Given an applicable Contract records the impacted objects of a change,
   When Quality reviews the current outcome,
   Then it applies horizontal coverage analysis and relationship analysis to
   those objects, and records the examined peer set, the examined relationship
   neighborhood, the resulting findings, and the limits of both analyses in
   that Contract.

Requirements
------------

.. req:: MECE Horizontal Coverage Analysis
   :id: REQ_TD_MECE_ANALYSIS
   :status: approved
   :implements: US_TD_QUALITY_METHODS
   :realized_by: profiles/tool-dev/skills/syspilot.mece/SKILL.md

   When invoked on an impacted object, ``syspilot.mece`` shall remain
   read-only and assess its exact, deterministically discovered same-type peer
   set (``same-document`` or all-type scope from the active ontology and built
   Needs) for overlap, contradiction, missing coverage, ambiguous partitioning,
   and boundary collisions, explicitly stating data limits when peer data is
   incomplete.

.. vc:: MECE reports a deterministic peer set and coverage findings
   :id: VC_TD_MECE_ANALYSIS_REPORTS_DETERMINISTIC
   :status: approved
   :verifies: REQ_TD_MECE_ANALYSIS

   Automated discovery returns the exact same-document and all-type peer sets
   for current project data and synthetic type names; repeated runs agree.

.. vc:: MECE reports semantic findings and data limits
   :id: VC_TD_MECE_ANALYSIS_REPORTS_SEMANTIC
   :status: approved
   :verifies: REQ_TD_MECE_ANALYSIS

   Fixtures with overlap, contradiction and missing coverage yield findings.
   Incomplete or missing peer data yields an explicit limitation, not a clean
   empty result.

.. vc:: MECE reports its exact coverage scope
   :id: VC_TD_MECE_ANALYSIS_COVERAGE_SCOPE
   :status: approved
   :verifies: REQ_TD_MECE_ANALYSIS

   Reports identify the exact peer set, scope, coverage and responsibility
   boundaries.

.. vc:: MECE retains read-only authority
   :id: VC_TD_MECE_ANALYSIS_RETAINS_READ
   :status: approved
   :verifies: REQ_TD_MECE_ANALYSIS

   The skill remains read-only and claims no artifact correction, scope
   decision or handoff authority.

.. req:: Trace Relationship And Chain Analysis
   :id: REQ_TD_TRACE_ANALYSIS
   :status: approved
   :implements: US_TD_QUALITY_METHODS
   :realized_by: profiles/tool-dev/skills/syspilot.trace/SKILL.md

   When invoked on an impacted object, ``syspilot.trace`` shall remain
   read-only, reuse ``REQ_TD_IMPACT_QUERY`` traversal to the requested depth,
   report exact observed link names, directions, and unresolved targets without
   inferring requiredness or completeness, and separately assess linked-content
   consistency (including untouched and same-type links).

   Flagging an absent link as a defect requires an explicit requiredness rule
   outside this capability.

.. vc:: Trace reports a depth-bounded typed relationship assessment
   :id: VC_TD_TRACE_ANALYSIS_REPORTS_DEPTH
   :status: approved
   :verifies: REQ_TD_TRACE_ANALYSIS

   Automated fixtures return exact neighborhoods for depths one through four
   and a deeper value, preserving forward/backward sources and targets with
   both current and synthetic ontologies.

.. vc:: Trace uses the shared impact traversal
   :id: VC_TD_TRACE_ANALYSIS_SHARED_IMPACT
   :status: approved
   :verifies: REQ_TD_TRACE_ANALYSIS

   Trace obtains traversal from ``REQ_TD_IMPACT_QUERY``; it introduces no
   second depth, de-duplication or cycle implementation.

.. vc:: Trace distinguishes observed links from semantic conclusions
   :id: VC_TD_TRACE_ANALYSIS_DISTINGUISHES_OBSERVED
   :status: approved
   :verifies: REQ_TD_TRACE_ANALYSIS

   Reports state depth, exact neighborhood and unresolved targets without
   inferring required links, orphan status or graph completeness; an absent-link
   defect requires an explicit requiredness rule.

.. vc:: Trace preserves artifact and Contract authority
   :id: VC_TD_TRACE_ANALYSIS_PRESERVES_ARTIFACT
   :status: approved
   :verifies: REQ_TD_TRACE_ANALYSIS

   The skill remains read-only and claims no correction, scope or handoff
   authority.

.. vc:: Trace assesses linked-content consistency
   :id: VC_TD_TRACE_ANALYSIS_LINKED_CONSISTENCY
   :status: approved
   :verifies: REQ_TD_TRACE_ANALYSIS

   The semantic assessment includes linked content reached through untouched
   and same-type relationships, separately from observed edge data.
