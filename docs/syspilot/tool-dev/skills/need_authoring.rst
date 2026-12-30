Need Authoring
==============

.. req:: Tool Development Need Authoring Skill
   :id: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md

   ``profiles/tool-dev/skills/syspilot.need-authoring/`` shall provide a
   Markdown-only Actor-Skill for the ``Architect`` consisting solely of
   ``SKILL.md`` (YAML frontmatter ``name: syspilot.need-authoring``,
   ``group: authoring``, ``description``, and ``requirements``; zero Python
   scripts).

   When an ``Architect`` authors or updates Needs in a ``tool-dev`` project,
   ``SKILL.md`` shall refer to the target project's active ontology
   configuration (typically bound through ``needs_from_toml`` in ``docs/conf.py``
   and discovered via ``syspilot.ontology``, or a preserved inline
   ``docs/conf.py`` / other supported configuration without requiring
   ``needs_from_toml``), keeping it distinct from the shipped
   ``profiles/tool-dev/ontology/ontology.toml`` source template (which Setup
   installs under ``docs/<Project name> Ontology/`` only when no ontology
   exists), introduce MECE before the type-specific rules as a general
   authoring check for overlap and gaps among comparable Needs in their defined
   scope, and define concise authoring rules and self-checks for every content
   Need type in that ontology:

   - ``story``: ``As a / I want / so that`` value statement with short
     INVEST-inspired self-checks covering all six properties (independent — can
     be planned and delivered as independently as possible, negotiable, valuable,
     estimable/bounded, small, and testable; concise original wording without
     verbatim SAFe text);
   - ``req``: EARS phrasing with one atomic obligation per Need and rationale
     separated from the normative statement;
   - ``design``: explicitly optional (``root <- area <- story <- req <- vc``
     stays closed without it); added only when the *how* carries its own
     structure or decision (states, flow, interface, format, invariant, or
     pattern), with no code duplication (use ``realized_by``), a small diagram
     (``<= ~12`` nodes; SVG without Node, self-hosted Mermaid where Node is
     available) or compact table before prose, 1-2 sentence rationale, at least
     one testable edge or invariant for a ``vc``, and 3 self-check questions
     (could a Developer go wrong without it; does it repeat ``req`` or code; is
     the core graspable in 30 seconds);
   - ``ac``: concise ``Given / When / Then`` acceptance check linked via
     ``validates``;
   - ``vc``: falsifiable, testable verification assertion linked via
     ``verifies``; and
   - ``doc``: file/section pointer via ``realized_by`` and ``includes`` with no
     duplicated prose.

   The skill shall remind authors to add a matching writing rule whenever a
   custom ontology introduces a new Need type, and shall place no restriction
   against cleaning up existing Needs while touching them.

.. vc:: Need authoring skill covers all tool-dev content types concisely
   :id: VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_1
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING

   ``profiles/tool-dev/skills/syspilot.need-authoring/`` contains ``SKILL.md``
   with valid frontmatter and zero Python scripts, introduces MECE as a general
   authoring check before the type-specific rules, covers ``story``, ``req``,
   ``design``, ``ac``, ``vc``, and ``doc`` (including EARS, all six
   INVEST-inspired ``story`` checks — including independence — without verbatim
   SAFe text, optional ``design`` with diagram/renderer guidance and 3
   self-checks), notes custom-type extension, and forbids no cleanup of touched
   existing Needs.

.. vc:: Need authoring skill is linked from Architect seed and absent from generic
   :id: VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_2
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING

   ``profiles/tool-dev/seeds/Architect.md`` links
   ``[syspilot.need-authoring]({skills relpath}/syspilot.need-authoring/SKILL.md)``
   on its single-line seed, ``profiles/tool-dev/setup-admin.md`` installs the
   skill under ``<jarvis-actors-folder>/skills/`` (not ``.github/skills/``),
   and ``profiles/generic/`` remains unchanged.
