Needs-Check Oracle
==================

.. req:: Tool Development Optional Needs-Check Oracle Skill
   :id: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.needs-check/SKILL.md

   ``profiles/tool-dev/skills/syspilot.needs-check/`` shall provide an optional,
   read-only Actor-Skill for verifying that Needs changed on a feature branch
   agree with the active Change Contract. It shall exist in
   ``profiles/tool-dev/`` only (``profiles/generic/`` uses no Sphinx-Needs),
   consist of ``SKILL.md`` (YAML frontmatter ``name: syspilot.needs-check``,
   ``group: verification``, ``description``, and ``requirements``) and
   ``scripts/check_contract_needs.py`` (Python standard library only, invoking
   ``git`` and ``sphinx`` only when prebuilt ``needs.json`` inputs are not
   supplied), and be referenced conditionally (only when installed) from the
   ``Quality`` and ``Tester`` starter seeds so installations omitting the
   optional skill carry no broken expectation.

   The script shall resolve the target repository root from ``Path.cwd()`` (or
   ``--project-root``) and accept ``--contract PATH`` (defaulting to
   ``docs/changes/<name>.md`` on branch ``feature/<name>``), ``--base REF``
   (default ``development``), ``--mode {after-validation,verification-only}``
   (default ``after-validation``), ``--ontology PATH`` (defaulting to the
   static literal ``needs_from_toml`` string in ``docs/conf.py`` inspected via
   ``ast`` without executing configuration, matching
   ``REQ_TD_IMPACT_QUERY``), and paired ``--base-needs`` / ``--head-needs``
   files (requiring ``--contract`` and skipping Git worktrees and Sphinx
   builds). It shall carry zero hardcoded Jarvis paths, ontology paths, or
   Need ID prefixes.

   The script shall read ``[[needs.types]]`` prefixes and ``[[needs.statuses]]``
   names dynamically from the active ontology TOML without hardcoding any
   project namespace prefix (such as ``ACME_``). It shall recognize a Need ID
   token as matching the active ontology when it either starts with a declared
   type ``prefix`` (for example ``AREA_TOOL_DEV`` or ``REQ_FOO``) or contains
   ``_<prefix>`` at an underscore segment boundary (for example
   ``ACME_REQ_FOO`` when ``req`` declares ``prefix = "REQ_"``). It shall
   validate that ``needs.json`` contains a mapping of JSON object Need records
   (failing with exit code ``2`` rather than dropping malformed entries), detect
   changed Needs as IDs new in ``head`` or whose ``status`` or ``content``
   differs from ``base`` (ignoring link-only changes), and enforce:

   - **Exit codes:** ``0`` when no rule is violated, ``1`` when at least one
     rule is violated (printing sorted ``<ID>: <rule>: <detail>`` lines to
     ``stdout``), and ``2`` when the check cannot run (printing diagnostics to
     ``stderr``, including missing/unreadable Contract, missing ``## Goals``
     table or ``Status`` column, missing/invalid ontology or non-literal
     ``needs_from_toml`` without ``--ontology``, malformed ``needs.json`` or
     non-object Need records, non-``feature/*`` branch without ``--contract``,
     incomplete ``--base-needs``/``--head-needs``/``--contract`` flags, or
     failed Git/Sphinx prerequisites).
   - **Impact references and coverage (both modes):** the authoritative source
     of Impact references is the first column (``Artifact or Need``) of the
     ``### Impact`` Markdown table (prose outside the table and text in
     ``Disposition``/``Rationale``/``Commit`` columns are ignored so literal
     examples such as ``PREFIX_*`` do not trigger false violations). Token
     extraction shall handle trailing sentence punctuation (such as ``.``,
     ``,``, ``;``, ``:``, ``)``, ``]``, and backticks) and recognize exact
     Need IDs present in ``base | head`` (such as a bare graph root ID) as
     whole tokens even when the ID does not carry a trailing suffix after a
     declared type ``prefix``, without hardcoding any specific ID. Every
     extracted exact
     uppercase Need ID token must exist in ``base | head`` (distinguishing a
     token matching no declared ontology prefix from a missing Need ID). Every
     extracted wildcard family reference ending in ``*`` must match a declared
     ontology prefix (leading or segment-bounded ``_<prefix>``) and match at
     least one Need ID in ``base | head``. Conversely, every changed Need ID
     in ``head`` must be covered by an exact ID or matching wildcard in the
     ``### Impact`` table's ``Artifact or Need`` column.
   - **Type-to-status mapping (both modes):** changed ``story``, ``req``,
     ``design`` (and ``spec`` if present in a custom ontology) require status
     ``implemented`` or ``verified``; changed ``ac`` and ``vc`` require status
     ``approved`` or ``verified``, and must be ``verified`` if named in any
     ``### Verification`` row (recognized by the same segment-aware prefix rule
     or exact membership in ``base | head``) or ``approved`` otherwise.
     Structural/document types (``root``, ``area``, ``doc``) and unmapped custom
     types are checked for Impact existence and coverage without an assumed
     status lifecycle.
   - **Target mode ``after-validation`` (default):** unless the ``User
     Validation`` row in ``## Goals`` is waived (``n/a (<reason>)`` with a
     non-empty reason and no nested parentheses; bare ``n/a``, empty
     ``n/a ()``, and nested parentheses are rejected), every changed ``story``
     must be named in a ``User``-owned ``### Verification`` row, and every
     changed ``story`` or ``ac`` named in a ``User``-owned row must have an
     ``Outcome`` starting with ``accepted`` (case-insensitive) plus
     ``User Validation`` status ``checked @ <sha>`` (7 to 40 lowercase hex
     characters).
   - **Target mode ``verification-only``:** applies the same Impact, wildcard,
     type-to-status, and Verification-row ``ac``/``vc`` checks without requiring
     changed ``story`` Needs in ``User``-owned rows, ``accepted`` User
     outcomes, or ``checked @ <sha>`` on ``User Validation`` (supporting
     verification-only Changes between User Validations).

.. vc:: Needs-check oracle enforces dynamic ontology, wildcards, coverage, and exit codes
   :id: VC_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_1
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK

   Automated tests copying ``syspilot.needs-check`` outside the repository
   verify ``SKILL.md`` frontmatter, ``Path.cwd()``/``--project-root`` root
   resolution, dynamic ontology prefix loading against both a synthetic
   non-Jarvis ontology and real project-namespaced IDs (``<NS>_<PREFIX>_...``
   with no hardcoded namespace prefix), table-first-column ``### Impact``
   extraction (ignoring prose examples such as ``PREFIX_*`` while catching
   missing exact and wildcard references before sentence punctuation),
   omitted changed-Need detection, changed-Need detection ignoring link-only
   edits, and exit codes ``0``, ``1``, and ``2`` (including malformed non-object
   Need records in ``needs.json``) with diagnostics.

.. vc:: Needs-check oracle separates after-validation and verification-only modes
   :id: VC_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_2
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK

   Automated and adversarial tests exercise both ``--mode after-validation``
   and ``--mode verification-only`` across fixtures covering mismatched
   ``story``/``req``/``design``/``ac``/``vc`` statuses, Verification-row
   ``ac``/``vc`` cross-checks, ``n/a (<reason>)`` waiver acceptance versus
   rejection of bare ``n/a``, empty ``n/a ()``, and nested parentheses,
   ``checked @ <sha>`` length/format expectations, unaccepted or
   unvalidated ``User`` rows (failing in ``after-validation``, passing in
   ``verification-only``), and malformed Contracts missing ``## Goals`` or
   ``Status``.
