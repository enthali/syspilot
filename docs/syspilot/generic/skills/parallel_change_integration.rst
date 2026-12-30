Parallel Change Integration
===========================

``profiles/generic/skills/syspilot.parallel-change-integration/`` is a
Markdown-only, ontology-free Actor-Skill for root ``Project Manager``
(``SKILL.md`` only, zero scripts, rules matching
``profiles/tool-dev/skills/syspilot.parallel-change-integration/SKILL.md``).

.. req:: Generic Parallel Change Integration Skill
   :id: REQ_GEN_PARALLEL_INTEGRATION_SKILL
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.parallel-change-integration/SKILL.md

   The ``generic`` profile shall ship
   ``profiles/generic/skills/syspilot.parallel-change-integration/SKILL.md`` as
   a concise, Markdown-only Actor-Skill (YAML frontmatter
   ``name: syspilot.parallel-change-integration``, ``description``,
   ``requirements``; zero scripts, no new Goal type) matching
   ``profiles/tool-dev/skills/syspilot.parallel-change-integration/SKILL.md``.

   ``SKILL.md`` is the single source for the procedure, written for a capable
   LLM: keep decision boundaries and outcomes explicit (rebase local branch onto
   moved ``development`` without uncoordinated shared-branch rewrite; reopen
   affected Goals and replace active SHA pointers with fresh evidence while
   preserving history and unaffected gates; verify affected A outcomes and
   escalate intended changes, with a green build alone insufficient; verify
   Quality's recorded base and candidate SHAs under the integration lock) and
   rely on existing Contract rules for routine mechanics.

.. vc:: Generic parallel change integration skill is Markdown-only and matches tool-dev
   :id: VC_GEN_PARALLEL_INTEGRATION_PACKAGE
   :status: approved
   :verifies: REQ_GEN_PARALLEL_INTEGRATION_SKILL

   Structural checks verify ``profiles/generic/skills/syspilot.parallel-change-integration/``
   contains only ``SKILL.md`` with valid YAML frontmatter, zero scripts, and
   content matching
   ``profiles/tool-dev/skills/syspilot.parallel-change-integration/SKILL.md``.

.. vc:: Generic parallel change integration skill passes Contract acceptance walkthrough
   :id: VC_GEN_PARALLEL_INTEGRATION_WALKTHROUGH
   :status: approved
   :verifies: REQ_GEN_PARALLEL_INTEGRATION_SKILL

   Walkthrough against the Contract's acceptance scenarios confirms the skill
   stays concise for a capable LLM (relying on existing Contract rules for
   routine mechanics) while catching clean-rebase regressions in A, scope
   escalation, invalidated evidence/active SHA pointer replacement (preserving
   history and unaffected gates), and stale base or candidate SHAs under the
   lock.
