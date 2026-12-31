Need Authoring
==============

.. req:: Tool Development Need Authoring Skill
   :id: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md

   The ``tool-dev`` profile shall ship
   ``profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md`` as a
   Markdown-only Actor-Skill (YAML frontmatter ``name``, ``group``, and
   ``description``; zero Python scripts) defining MECE and
   concise authoring, updating, and reviewing rules for every content Need type
   (``story``, ``req``, optional ``design``, ``ac``, ``vc``, and ``doc``) plus
   a reminder to add a rule for custom Need types.

   ``SKILL.md`` is the single source for the detailed rules, checklists, and
   self-check questions; this requirement does not duplicate them inline.

.. vc:: Need authoring skill is Markdown-only and covers MECE and all content types
   :id: VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_SKILL_MARKDOWN
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING

   ``profiles/tool-dev/skills/syspilot.need-authoring/`` contains only
   ``SKILL.md`` with valid frontmatter (``authoring, updating, or reviewing``
   scope) and zero scripts; inspection confirms a general MECE section before
   type-specific rules for ``story`` (all six INVEST checks), ``req`` (EARS),
   optional ``design``, ``ac``, ``vc``, and ``doc``, plus the custom-type
   extension reminder.

.. vc:: Need authoring skill is linked from Architect and Quality seeds and absent from generic
   :id: VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_SEED_LINKS
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING

   ``profiles/tool-dev/seeds/Architect.md`` and
   ``profiles/tool-dev/seeds/Quality.md`` link
   ``[syspilot.need-authoring]({skills relpath}/syspilot.need-authoring/SKILL.md)``
   on their single-line seeds, ``profiles/tool-dev/setup-admin.md`` installs the
   skill under ``<jarvis-actors-folder>/skills/`` (not ``.github/skills/``),
   and ``profiles/generic/`` remains unchanged.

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

.. vc:: Need authoring skill handles standard and preserved ontology configurations
   :id: VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_ONTOLOGY_CONFIGS
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_ACTIVE_ONTOLOGY

   Walkthroughs against both a standard ``needs_from_toml`` target and a
   preserved inline ``docs/conf.py`` target (without ``needs_from_toml``)
   confirm ``SKILL.md`` directs users to the active project ontology without
   requiring migration and distinguishes it from the shipped template.

.. req:: Need Authoring Skill Scopes Quality Review To Changed Needs
   :id: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_REVIEW_SCOPE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md

   While reviewing Needs, ``Quality`` shall apply ``syspilot.need-authoring``
   to new and changed Needs without blocking unchanged legacy Needs, while
   authors may clean up existing Needs they touch.

.. vc:: Need authoring skill separates author cleanup from Quality review scope
   :id: VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_REVIEW_SCOPE
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_REVIEW_SCOPE

   Walkthrough confirms ``SKILL.md`` instructs ``Quality`` to check new and
   changed Needs without blocking unchanged legacy Needs, and places no
   restriction against authors cleaning up existing Needs while touching them.

.. req:: Need Authoring Requires One Independently Failable Obligation
   :id: REQ_TD_NEED_AUTHORING_ATOMIC_OBLIGATION
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md

   When defining an EARS requirement, ``syspilot.need-authoring`` shall
   require a separate Need for each independently failable obligation, even
   when one ``shall`` governs multiple clauses or list items.

.. vc:: Quality Distinguishes Independent Obligations From a Fixed Structure
   :id: VC_TD_NEED_AUTHORING_ATOMIC_OBLIGATION
   :status: approved
   :verifies: REQ_TD_NEED_AUTHORING_ATOMIC_OBLIGATION

   In a Quality walkthrough of changed Needs, a requirement with one
   ``shall`` governing two list items that can pass or fail independently is
   rejected. A single obligation referencing a fixed structure through
   ``:realized_by:`` or a compact optional design is accepted when the
   reference describes that obligation rather than hiding separate ones.

.. req:: Need Authoring Places Acceptance Criteria After Their Story
   :id: REQ_TD_NEED_AUTHORING_AC_PLACEMENT
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md

   When a story has new or changed acceptance criteria,
   ``syspilot.need-authoring`` shall require each new or changed ``ac`` Need to
   sit in the contiguous ``ac`` block immediately after the story identified by
   ``:validates:`` (first listed when multiple); correctly colocated unchanged
   ``ac`` Needs for that same story belong to the block, and unchanged legacy
   criteria outside it remain non-blocking.

.. vc:: Quality Checks Acceptance Criterion Placement Against Validates
   :id: VC_TD_NEED_AUTHORING_AC_PLACEMENT
   :status: approved
   :verifies: REQ_TD_NEED_AUTHORING_AC_PLACEMENT

   In a Quality walkthrough of changed Needs, a new or changed ``ac`` passes
   when it sits in the contiguous ``ac`` block immediately after the story
   named by ``:validates:`` (first listed when multiple), including when an
   unchanged ``ac`` for that same story sits between the story and the new or
   changed ``ac``. An unchanged legacy ``ac`` outside that block does not
   block a new/changed ``ac`` or a changed story. A new or changed criterion
   separated from its target story's block by a different Need or section, or
   placed next to a different story, fails despite a valid link.

.. req:: Need Authoring Places Verification Criteria After Their Parent
   :id: REQ_TD_NEED_AUTHORING_VC_PLACEMENT
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md

   When a requirement or design has new or changed verification criteria,
   ``syspilot.need-authoring`` shall require each new or changed ``vc`` Need to
   sit in the contiguous ``vc`` block immediately after the parent identified
   by ``:verifies:`` (first listed when multiple); correctly colocated
   unchanged ``vc`` Needs for that same parent belong to the block, and
   unchanged legacy criteria outside it remain non-blocking.

.. vc:: Quality Checks Verification Criterion Placement Against Verifies
   :id: VC_TD_NEED_AUTHORING_VC_PLACEMENT
   :status: approved
   :verifies: REQ_TD_NEED_AUTHORING_VC_PLACEMENT

   In a Quality walkthrough of changed Needs, a new or changed ``vc`` passes
   when it sits in the contiguous ``vc`` block immediately after the parent
   named by ``:verifies:`` (first listed when multiple), including when an
   unchanged ``vc`` for that same parent sits between the parent and the new or
   changed ``vc``. An unchanged legacy ``vc`` outside that block does not
   block a new/changed ``vc`` or a changed parent. A new or changed criterion
   separated from its target parent's block by a different Need or section, or
   placed next to a different parent, fails despite a valid link.
