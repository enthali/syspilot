Needs-Check Oracle
==================

.. req:: Tool Development Optional Needs-Check Oracle Skill
   :id: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.needs-check/SKILL.md

   The ``tool-dev`` profile shall ship
   ``profiles/tool-dev/skills/syspilot.needs-check/`` (``SKILL.md`` plus
   stdlib-only ``scripts/check_contract_needs.py``, absent from ``generic``) as
   an optional, read-only oracle referenced conditionally (only when installed)
   from ``Quality`` and ``Tester`` starter seeds.

   ``SKILL.md`` and ``scripts/check_contract_needs.py`` are the single source
   for exact CLI flags and diagnostic wording.

.. vc:: Needs-check skill package is standalone, optional, and absent from generic
   :id: VC_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_SKILL_PACKAGE
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK

   Automated tests copying ``syspilot.needs-check`` outside the repository
   verify valid ``SKILL.md`` frontmatter, stdlib-only execution of
   ``scripts/check_contract_needs.py``, absence from ``profiles/generic/``,
   and conditional references from ``Quality`` and ``Tester`` starter seeds.

.. req:: Needs-Check Resolves Root And Loads Active Ontology Dynamically
   :id: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_INPUTS
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.needs-check/scripts/check_contract_needs.py

   When checking a Contract, ``check_contract_needs.py`` shall resolve the
   project root (``Path.cwd()`` or ``--project-root``) and load Need type
   prefixes and statuses dynamically from the active ontology TOML without
   hardcoded project prefixes.

.. vc:: Needs-check resolves root and loads active ontology dynamically
   :id: VC_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_RESOLVES_ROOT
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_INPUTS

   Tests verify ``Path.cwd()``/``--project-root`` resolution and dynamic
   loading of Need type prefixes and statuses against both a synthetic
   non-Jarvis ontology and project-namespaced IDs without hardcoded prefixes.

.. req:: Needs-Check Reports Deterministic Exit Codes And Streams
   :id: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_EXIT_CODES
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.needs-check/scripts/check_contract_needs.py

   When concluding a run, ``check_contract_needs.py`` shall exit ``0`` when
   clean, ``1`` on rule violations (sorted ``stdout``), or ``2`` on unusable
   inputs or prerequisites (``stderr``).

.. vc:: Needs-check reports deterministic exit codes and output streams
   :id: VC_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_REPORTS_DETERMINISTIC
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_EXIT_CODES

   Tests verify exit codes ``0`` (clean), ``1`` (rule violations sorted on
   ``stdout``), and ``2`` (``stderr`` for malformed ``needs.json``/non-object
   Need records, missing ``## Goals``/``Status``, incomplete paired arguments,
   or non-``feature/*`` branch without ``--contract``).

.. req:: Needs-Check Verifies Impact Reference Resolution And Changed-Need Coverage
   :id: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_IMPACT
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.needs-check/scripts/check_contract_needs.py

   In both modes, ``check_contract_needs.py`` shall extract exact IDs
   (including whole-token IDs such as bare ``ROOT``) and ``*`` wildcards solely
   from the first column (``Artifact or Need``) of ``### Impact``, requiring
   every extracted reference to resolve in ``base | head`` and every changed
   Need (new, or changed ``status``/``content``, ignoring link-only edits) to
   be covered.

.. vc:: Needs-check extracts first-column Impact references and checks coverage
   :id: VC_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_EXTRACTS_COLUMN
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_IMPACT

   Tests verify first-column ``### Impact`` extraction (including bare ``ROOT``,
   trailing punctuation, and ``*`` wildcards), ignoring prose outside that
   column, catching unresolved references, detecting omitted changed Needs, and
   ignoring link-only edits.

.. req:: Needs-Check Enforces Type-To-Status Mapping
   :id: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_STATUSES
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.needs-check/scripts/check_contract_needs.py

   In both modes, ``check_contract_needs.py`` shall require changed ``story``,
   ``req``, ``design``, and ``spec`` Needs to hold ``implemented`` or
   ``verified``, changed ``ac`` and ``vc`` Needs to hold ``verified`` if named
   in ``### Verification`` or ``approved`` otherwise, and structural, doc, or
   unmapped types to have ``### Impact`` coverage only.

.. vc:: Needs-check enforces type-to-status mapping
   :id: VC_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_ENFORCES_TYPE
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_STATUSES

   Tests cover mismatched ``story``/``req``/``design``/``spec`` statuses,
   ``ac``/``vc`` Verification-row cross-checks (``verified`` when named,
   ``approved`` otherwise), and structural/doc/unmapped types requiring
   ``### Impact`` coverage only.

.. req:: Needs-Check Separates After-Validation And Verification-Only Modes
   :id: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_MODES
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.needs-check/scripts/check_contract_needs.py

   Where ``--mode`` is ``after-validation`` (default),
   ``check_contract_needs.py`` shall additionally enforce ``User``-owned
   ``### Verification`` rows for changed ``story`` Needs, ``accepted``
   outcomes for User-named ``story``/``ac`` Needs, and ``User Validation``
   ``checked @ <sha>`` (7–40 lowercase hex) or ``n/a (<reason>)`` (non-empty,
   no nested parentheses); ``verification-only`` shall omit those ``User
   Validation`` checks.

.. vc:: Needs-check oracle separates after-validation and verification-only modes
   :id: VC_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_MODES_SPLIT
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_MODES

   Automated and adversarial tests exercise ``after-validation`` and
   ``verification-only`` across unaccepted or unvalidated ``User`` rows
   (failing in ``after-validation``, passing in ``verification-only``),
   ``checked @ <sha>`` format checks, and acceptance of ``n/a (<reason>)``
   versus rejection of bare ``n/a``, empty ``n/a ()``, and nested parentheses.
