Naming Conventions
==================

.. req:: Tool Development Naming Conventions Skill
   :id: REQ_TD_NAMING_CONVENTIONS_SKILL
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.naming-conventions/SKILL.md

   The ``tool-dev`` profile shall ship
   ``profiles/tool-dev/skills/syspilot.naming-conventions/SKILL.md`` as a
   Markdown-only Actor-Skill (YAML frontmatter ``name``, ``group``,
   ``description``, and ``requirements``; zero Python scripts) that leads with
   naming rationale and principles, then illustrates one or two positive
   examples per ``tool-dev`` ontology type (while deferring actual types,
   prefixes, and links to the active ontology), covering slug rules,
   area-prefix collision avoidance, and repository-versus-project prefix
   boundaries.

   ``SKILL.md`` is the single source for the detailed rules and workflow; this
   requirement does not duplicate them inline.

.. vc:: Naming conventions skill is Markdown-only and covers naming rules
   :id: VC_TD_NAMING_CONVENTIONS_SKILL_1
   :status: approved
   :verifies: REQ_TD_NAMING_CONVENTIONS_SKILL

   ``profiles/tool-dev/skills/syspilot.naming-conventions/`` contains only
   ``SKILL.md`` with valid frontmatter (``name: syspilot.naming-conventions``,
   ``group: authoring``, ``requirements: [REQ_TD_NAMING_CONVENTIONS_SKILL]``)
   and zero scripts; inspection confirms rationale and principles appear before
   one or two positive examples per ``tool-dev`` ontology type, descriptive
   slug rules, area-prefix collision handling, and repository-versus-project
   prefix boundaries aligned with ``docs/namingconventions.md``.

.. vc:: Naming conventions skill is linked from Architect and Quality seeds and absent from generic
   :id: VC_TD_NAMING_CONVENTIONS_SKILL_2
   :status: approved
   :verifies: REQ_TD_NAMING_CONVENTIONS_SKILL

   ``profiles/tool-dev/seeds/Architect.md`` and
   ``profiles/tool-dev/seeds/Quality.md`` link
   ``[syspilot.naming-conventions]({skills relpath}/syspilot.naming-conventions/SKILL.md)``
   on their single-line seeds, ``profiles/tool-dev/setup-admin.md`` installs the
   skill under ``<jarvis-actors-folder>/skills/`` (not ``.github/skills/``),
   and ``profiles/generic/`` and ``.github/skills/`` contain no
   ``syspilot.naming-conventions`` directory.

.. req:: Naming Conventions Skill Covers AC And VC ID Naming
   :id: REQ_TD_NAMING_CONVENTIONS_CRITERION_IDS
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.naming-conventions/SKILL.md

   When assigning new ``ac`` or ``vc`` Need IDs, ``syspilot.naming-conventions``
   shall require descriptive suffixes derived from each criterion's observable
   check and parent target (using the active ontology's type prefixes and
   ``validates``/``verifies`` targets, without changing ontology enforcement)
   and explain once why ordinal ``_<N>`` suffixes are uninformative for new
   IDs without showing numbered negative examples.

.. vc:: Naming conventions skill walkthrough covers AC and VC ID naming
   :id: VC_TD_NAMING_CONVENTIONS_CRITERION_IDS
   :status: approved
   :verifies: REQ_TD_NAMING_CONVENTIONS_CRITERION_IDS

   Inspection and walkthrough confirm ``SKILL.md`` requires descriptive suffixes
   for new ``ac`` and ``vc`` IDs using active-ontology prefixes and
   ``validates``/``verifies`` targets, shows two positive sibling ``ac``
   examples for one ``story`` and two positive sibling ``vc`` examples for one
   ``req`` or supported ``design`` distinguished by meaning, explains once why
   ordinal ``_<N>`` suffixes add no meaning, and omits numbered negative
   examples.

.. req:: Naming Conventions Skill Uses Active Project Ontology
   :id: REQ_TD_NAMING_CONVENTIONS_ACTIVE_ONTOLOGY
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.naming-conventions/SKILL.md

   When assigning Need IDs, ``syspilot.naming-conventions`` shall refer to
   the target project's active ontology configuration (standard
   ``needs_from_toml`` discovered via ``syspilot.ontology``, or a preserved
   inline ``docs/conf.py`` / other supported configuration without requiring
   ``needs_from_toml``) for type prefixes and link options, distinct from the
   shipped ``profiles/tool-dev/ontology/ontology.toml`` source template.

.. vc:: Naming conventions skill handles standard and preserved ontology configurations
   :id: VC_TD_NAMING_CONVENTIONS_ACTIVE_ONTOLOGY
   :status: approved
   :verifies: REQ_TD_NAMING_CONVENTIONS_ACTIVE_ONTOLOGY

   Walkthroughs against both a standard ``needs_from_toml`` target and a
   preserved inline ``docs/conf.py`` target confirm ``SKILL.md`` reads type
   prefixes and typed link options from the active project ontology without
   requiring migration and distinguishes it from the shipped template.

.. req:: Naming Conventions Skill Remains Separate From Need Authoring
   :id: REQ_TD_NAMING_CONVENTIONS_BOUNDARY
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.naming-conventions/SKILL.md

   When shipping ``syspilot.naming-conventions`` without a migration Change,
   ``syspilot.naming-conventions`` shall remain standalone from
   ``syspilot.need-authoring``, omit existing-ID migration instructions
   (deferred to K81), leave
   ``profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md`` and the
   ontology unmodified, and preserve every existing Need's ID and source
   placement.

.. vc:: Need authoring skill and existing Needs remain unchanged
   :id: VC_TD_NAMING_CONVENTIONS_BOUNDARY
   :status: approved
   :verifies: REQ_TD_NAMING_CONVENTIONS_BOUNDARY

   Inspection of the delivery diff confirms ``SKILL.md`` contains no migration
   or renaming workflow,
   ``profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md`` and the
   ontology are unmodified, and every existing Need across the entire
   specification — including ``docs/syspilot/tool-dev/profile.rst`` and
   ``docs/syspilot/documentation/index.rst`` — retains its ID and source
   placement; only permitted content and link updates (skill count, seed links,
   and ``:includes:``) appear on existing Needs.
