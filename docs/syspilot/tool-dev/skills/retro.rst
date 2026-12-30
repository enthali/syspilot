Retrospective
=============

.. req:: Tool Development Project Manager Retro Skill
   :id: REQ_TD_PROFILE_TOOL_DEV_RETRO
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.retro/SKILL.md

   The ``tool-dev`` profile shall ship
   ``profiles/tool-dev/skills/syspilot.retro/SKILL.md`` as a Markdown-only
   Actor-Skill (YAML frontmatter ``name: syspilot.retro``, ``description``,
   ``requirements``; zero Python scripts) maintained as a self-contained copy
   matching ``profiles/generic/skills/syspilot.retro/SKILL.md``.

   ``SKILL.md`` is the single source for the one-round dispatch, three-step
   prompt, counterpart peer-sync rules, Git/local memory discipline,
   consolidation, and post-Retro ``/compact`` dispatch rules; this requirement
   does not duplicate them inline.

.. vc:: Tool Development Retro skill defines one-round single-crew and multi-crew Retro rules
   :id: VC_TD_PROFILE_TOOL_DEV_RETRO_1
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_RETRO

   Automated structural checks verify that
   ``profiles/tool-dev/skills/syspilot.retro/`` contains ``SKILL.md`` with
   valid ``syspilot.retro`` YAML frontmatter, zero Python scripts, and Retro
   rules identical to ``profiles/generic/skills/syspilot.retro/SKILL.md``
   covering trigger conditions, single-call ``jarvis_sendMessage`` dispatch,
   the three-step reference prompt with post-step-``(1)`` message exchange
   and completion gating for each actor's counterpart set, shared-repository
   ``git add -- "<own Actor directory>"`` plus
   ``git commit --only -- "<own Actor directory>"`` persistence alongside
   unversioned local Actor folders, outcome recording locations, and
   ``Project Manager`` consolidation with the Process Change boundary; and
   recorded adversarial checks verify reciprocal root/crew Admin exchange with
   one and multiple crews, unequal peer completion order, three-or-more-crew
   counterpart coverage, and first-time ``memory/`` file Git commits that
   exclude unrelated Actor files. Compaction dispatch checks verify that after
   consolidation only idle participating sessions are targeted with unchanged
   ``list_sessions`` identifiers and literal ``/compact``, that busy sessions
   are deferred and unresolved targets or send failures are reported, and that
   dispatch is not reported as completed compaction.
