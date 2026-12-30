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

.. req:: Retro Discovers New And Changed Private Actor-Skills
   :id: REQ_TD_RETRO_SKILL_DISCOVERY
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.retro/SKILL.md

   During the Retro peer-sync step, ``syspilot.retro`` shall require each
   Actor to report newly created or modified private skills (including
   content-only edits whose ``## Actor-Skills`` line did not change) in its
   post-step-(1) peer message, and require counterparts to compare
   ``## Actor-Skills`` entries and those reports without reading unchanged
   skills in full.

.. vc:: Retro skill discovery catches content-only edits without reloading unchanged skills
   :id: VC_TD_RETRO_SKILL_DISCOVERY
   :status: approved
   :verifies: REQ_TD_RETRO_SKILL_DISCOVERY

   Walkthrough of ``Admin@Crew1`` editing a private skill's ``SKILL.md``
   without changing its ``## Actor-Skills`` line confirms ``Admin@Crew1``
   reports the change in its peer message, and ``Admin@Crew2`` and root
   ``Admin@`` evaluate it without reading unchanged skills in full.

.. req:: Retro Promotes Private Skills Through Single-Writer Shared Persistence
   :id: REQ_TD_RETRO_SKILL_PROMOTION
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.retro/SKILL.md

   When a private skill warrants sharing across same-role counterparts,
   ``syspilot.retro`` shall require one unique authorized writer per shared
   destination ``<actors-folder>/skills/<name>/`` (as an explicit,
   path-scoped exception to own-directory Git persistence: a separate commit
   and push strictly for that shared skill directory, leaving own-directory
   memory commits scoped to the Actor's own folder), and shall require flagging
   the promotion in the Retro reply without writing when shared-folder write
   authorization is absent or two peers hold colliding private skills for the
   same destination.

.. vc:: Retro skill promotion enforces single writer and unauthorized-write flagging
   :id: VC_TD_RETRO_SKILL_PROMOTION
   :status: approved
   :verifies: REQ_TD_RETRO_SKILL_PROMOTION

   Walkthroughs confirm that only one unique authorized writer writes and
   persists ``<actors-folder>/skills/<name>/`` (in a separate path-scoped
   commit/push under shared Git, distinct from own-directory memory commits),
   and that both missing write authorization and a same-name private-skill
   collision between two peers are flagged in the Retro reply without either
   peer writing the shared folder.

.. req:: Retro Adopts Shared Skills Only After Availability
   :id: REQ_TD_RETRO_SKILL_ADOPTION
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.retro/SKILL.md

   After confirming that the reconciled revision of
   ``<actors-folder>/skills/<name>/`` is available and persisted,
   ``syspilot.retro`` shall require each adopting counterpart to link that
   single shared copy from only its own ``context.md`` (committed with its own
   Actor directory under shared Git) rather than copying the skill into its
   own folder; if that reconciled revision is not yet available, adoption stays
   pending and is reported in the Retro reply.

.. vc:: Retro skill adoption links available shared copy in own context only
   :id: VC_TD_RETRO_SKILL_ADOPTION
   :status: approved
   :verifies: REQ_TD_RETRO_SKILL_ADOPTION

   Walkthroughs confirm counterparts link ``<actors-folder>/skills/<name>/``
   only in their own ``context.md`` after the reconciled revision is confirmed
   available and persisted (never before, never duplicating per-actor, and
   never modifying another Actor's files), and report the update as pending
   when only an older copy exists at that path.
