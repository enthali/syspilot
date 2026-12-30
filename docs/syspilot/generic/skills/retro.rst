Retrospective
=============

``profiles/generic/skills/syspilot.retro/`` is a Markdown-only, ontology-free
Actor-Skill for root ``Project Manager`` (``SKILL.md`` only, zero Python
scripts, rules matching ``profiles/tool-dev/skills/syspilot.retro/SKILL.md``).

.. req:: One-Round Retro Dispatch And Three Steps
   :id: REQ_GEN_PROFILE_GENERIC_RETRO
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.retro/SKILL.md

   On User request or after closing a batch of Changes, ``Project Manager``
   shall dispatch one ``jarvis_sendMessage`` to root ``Admin@`` and all
   participating crew Actors covering the three Retro steps (own memory,
   counterpart peer-sync/reconciliation, and brief reply).

   ``profiles/generic/skills/syspilot.retro/SKILL.md`` is the authoritative
   source for counterpart sets, turn gating, and reply limits; this
   requirement does not duplicate them inline.

.. req:: Retro Cross-Role Rules Boundary
   :id: REQ_GEN_PROFILE_GENERIC_RETRO_BOUNDARY
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.retro/SKILL.md

   Retro lessons shall be stored solely in each Actor's ``context.md`` or
   ``memory/``, with cross-role rule proposals becoming binding only through a
   Process Change Contract.

.. req:: Retro Shared-Git And Local Memory Persistence
   :id: REQ_GEN_PROFILE_GENERIC_RETRO_GIT
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.retro/SKILL.md

   Where Actor memory uses a shared Git repository, the Retro prompt shall
   require ``git pull --no-rebase`` and path-scoped ``git add --`` /
   ``git commit --only --`` on only the Actor's own directory followed by
   ``git push`` (local unversioned folders omit Git commands).

.. req:: Post-Retro Compaction Dispatch
   :id: REQ_GEN_PROFILE_GENERIC_RETRO_COMPACT
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.retro/SKILL.md

   After consolidating all final replies, ``Project Manager`` shall send
   queued literal ``/compact`` via native ``send_message`` to each idle
   participating session using its unchanged ``list_sessions.session`` ID
   (excluding itself; deferring busy sessions and reporting dispatched-only).

.. vc:: Generic Retro skill matches Tool Development dispatch and peer-sync rules
   :id: VC_GEN_PROFILE_GENERIC_RETRO_1
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_RETRO

   Structural checks confirm ``SKILL.md`` frontmatter, zero Python scripts, and
   rules matching ``tool-dev``; adversarial checks cover single/multi-crew
   Admin exchange, unequal completion order, and 3+-crew peer coverage.

.. vc:: Retro keeps lessons local and routes cross-role rules via Process Change
   :id: VC_GEN_PROFILE_GENERIC_RETRO_BOUNDARY_1
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_RETRO_BOUNDARY

   Walkthrough confirms Actors modify only their own ``context.md``/``memory/``
   and ``Project Manager`` presents cross-role rule proposals as binding only
   via Process Change.

.. vc:: Retro persistence protects concurrent Actor directories
   :id: VC_GEN_PROFILE_GENERIC_RETRO_GIT_1
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_RETRO_GIT

   Walkthroughs confirm path-scoped ``git add --``/``git commit --only --``
   includes new ``memory/`` files while excluding other Actors' dirty files,
   and unversioned folders omit Git commands.

.. vc:: Post-Retro compaction targets only idle unique sessions
   :id: VC_GEN_PROFILE_GENERIC_RETRO_COMPACT_1
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_RETRO_COMPACT

   Walkthroughs verify unchanged ``list_sessions`` IDs with queued literal
   ``/compact`` for idle sessions, deferral of busy sessions, reporting of
   unresolved targets/failures, and dispatched-only wording.
