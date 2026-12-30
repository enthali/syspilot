Need Authoring
==============

.. req:: Tool Development Need Authoring Skill
   :id: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md

   The ``tool-dev`` profile shall ship
   ``profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md`` as a
   Markdown-only Actor-Skill (YAML frontmatter ``name``, ``group``,
   ``description``, and ``requirements``; zero Python scripts) defining MECE and
   concise authoring, updating, and reviewing rules for every content Need type
   (``story``, ``req``, optional ``design``, ``ac``, ``vc``, and ``doc``) plus
   a reminder to add a rule for custom Need types.

   ``SKILL.md`` is the single source for the detailed rules, checklists, and
   self-check questions; this requirement does not duplicate them inline.

.. req:: Need Authoring Skill Uses Active Project Ontology
   :id: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_ACTIVE_ONTOLOGY
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md

   When authoring, updating, or reviewing Needs, ``syspilot.need-authoring``
   shall refer to the target project's active ontology configuration (standard
   ``needs_from_toml`` discovered via ``syspilot.ontology``, or a preserved
   inline ``docs/conf.py`` / other supported configuration without requiring
   ``needs_from_toml``), distinct from the shipped
   ``profiles/tool-dev/ontology/ontology.toml`` source template.

.. req:: Need Authoring Skill Scopes Quality Review To Changed Needs
   :id: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_REVIEW_SCOPE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md

   While reviewing Needs, ``Quality`` shall apply ``syspilot.need-authoring``
   to new and changed Needs without blocking unchanged legacy Needs, while
   authors may clean up existing Needs they touch.

.. vc:: Need authoring skill is Markdown-only and covers MECE and all content types
   :id: VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_1
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING

   ``profiles/tool-dev/skills/syspilot.need-authoring/`` contains only
   ``SKILL.md`` with valid frontmatter (``authoring, updating, or reviewing``
   scope) and zero scripts; inspection confirms a general MECE section before
   type-specific rules for ``story`` (all six INVEST checks), ``req`` (EARS),
   optional ``design``, ``ac``, ``vc``, and ``doc``, plus the custom-type
   extension reminder.

.. vc:: Need authoring skill is linked from Architect and Quality seeds and absent from generic
   :id: VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_2
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING

   ``profiles/tool-dev/seeds/Architect.md`` and
   ``profiles/tool-dev/seeds/Quality.md`` link
   ``[syspilot.need-authoring]({skills relpath}/syspilot.need-authoring/SKILL.md)``
   on their single-line seeds, ``profiles/tool-dev/setup-admin.md`` installs the
   skill under ``<jarvis-actors-folder>/skills/`` (not ``.github/skills/``),
   and ``profiles/generic/`` remains unchanged.

.. vc:: Need authoring skill handles standard and preserved ontology configurations
   :id: VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_3
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_ACTIVE_ONTOLOGY

   Walkthroughs against both a standard ``needs_from_toml`` target and a
   preserved inline ``docs/conf.py`` target (without ``needs_from_toml``)
   confirm ``SKILL.md`` directs users to the active project ontology without
   requiring migration and distinguishes it from the shipped template.

.. vc:: Need authoring skill separates author cleanup from Quality review scope
   :id: VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_4
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_REVIEW_SCOPE

   Walkthrough confirms ``SKILL.md`` instructs ``Quality`` to check new and
   changed Needs without blocking unchanged legacy Needs, and places no
   restriction against authors cleaning up existing Needs while touching them.
