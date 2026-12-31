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

.. vc:: Generic Retro skill matches Tool Development dispatch and peer-sync rules
   :id: VC_GEN_PROFILE_GENERIC_RETRO_DISPATCH_PARITY
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_RETRO

   Structural checks confirm ``SKILL.md`` frontmatter, zero Python scripts, and
   rules matching ``tool-dev``; adversarial checks cover single/multi-crew
   Admin exchange, unequal completion order, and 3+-crew peer coverage.

.. req:: Retro Cross-Role Rules Boundary
   :id: REQ_GEN_PROFILE_GENERIC_RETRO_BOUNDARY
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.retro/SKILL.md

   Retro lessons shall be stored solely in each Actor's ``context.md`` or
   ``memory/``, with cross-role rule proposals becoming binding only through a
   Process Change Contract.

.. vc:: Retro keeps lessons local and routes cross-role rules via Process Change
   :id: VC_GEN_PROFILE_GENERIC_RETRO_LOCAL_LESSONS_BOUNDARY
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_RETRO_BOUNDARY

   Walkthrough confirms Actors modify only their own ``context.md``/``memory/``
   and ``Project Manager`` presents cross-role rule proposals as binding only
   via Process Change.

.. req:: Retro Shared-Git And Local Memory Persistence
   :id: REQ_GEN_PROFILE_GENERIC_RETRO_GIT
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.retro/SKILL.md

   Where Actor memory uses a shared Git repository, the Retro prompt shall
   require ``git pull --no-rebase`` and path-scoped ``git add --`` /
   ``git commit --only --`` on only the Actor's own directory followed by
   ``git push`` (local unversioned folders omit Git commands).

.. vc:: Retro persistence protects concurrent Actor directories
   :id: VC_GEN_PROFILE_GENERIC_RETRO_GIT_PERSISTENCE_PROTECTS
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_RETRO_GIT

   Walkthroughs confirm path-scoped ``git add --``/``git commit --only --``
   includes new ``memory/`` files while excluding other Actors' dirty files,
   and unversioned folders omit Git commands.

.. req:: Post-Retro Compaction Dispatch
   :id: REQ_GEN_PROFILE_GENERIC_RETRO_COMPACT
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.retro/SKILL.md

   After consolidating all final replies, ``Project Manager`` shall send
   queued literal ``/compact`` via native ``send_message`` to each idle
   participating session using its unchanged ``list_sessions.session`` ID
   (excluding itself; deferring busy sessions and reporting dispatched-only).

.. vc:: Post-Retro compaction targets only idle unique sessions
   :id: VC_GEN_PROFILE_GENERIC_RETRO_COMPACT_POST_COMPACTION
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_RETRO_COMPACT

   Walkthroughs verify unchanged ``list_sessions`` IDs with queued literal
   ``/compact`` for idle sessions, deferral of busy sessions, reporting of
   unresolved targets/failures, and dispatched-only wording.

.. req:: Retro Discovers New And Changed Private Actor-Skills
   :id: REQ_GEN_RETRO_SKILL_DISCOVERY
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.retro/SKILL.md

   During the Retro peer-sync step, ``syspilot.retro`` shall require each
   Actor to report newly created or modified private skills (including
   content-only edits whose ``## Actor-Skills`` line did not change) in its
   post-step-(1) peer message, and require counterparts to compare
   ``## Actor-Skills`` entries and those reports without reading unchanged
   skills in full.

.. vc:: Retro skill discovery catches content-only edits without reloading unchanged skills
   :id: VC_GEN_RETRO_SKILL_DISCOVERY
   :status: approved
   :verifies: REQ_GEN_RETRO_SKILL_DISCOVERY

   Walkthrough matching ``tool-dev`` confirms an Actor reports a same-index
   ``SKILL.md`` content edit in its peer message and counterparts evaluate it
   without reading unchanged skills in full.

.. req:: Retro Promotes Private Skills Through Single-Writer Shared Persistence
   :id: REQ_GEN_RETRO_SKILL_PROMOTION
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.retro/SKILL.md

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
   :id: VC_GEN_RETRO_SKILL_PROMOTION
   :status: approved
   :verifies: REQ_GEN_RETRO_SKILL_PROMOTION

   Walkthroughs matching ``tool-dev`` confirm only one unique authorized
   writer writes and persists ``<actors-folder>/skills/<name>/`` (in a
   separate path-scoped commit/push under shared Git, distinct from
   own-directory memory commits), and both missing write authorization and a
   same-name collision between two peers are flagged in the Retro reply
   without either peer writing the shared folder.

.. req:: Retro Adopts Shared Skills Only After Availability
   :id: REQ_GEN_RETRO_SKILL_ADOPTION
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.retro/SKILL.md

   After confirming that the reconciled revision of
   ``<actors-folder>/skills/<name>/`` is available and persisted,
   ``syspilot.retro`` shall require each adopting counterpart to link that
   single shared copy from only its own ``context.md`` (committed with its own
   Actor directory under shared Git) rather than copying the skill into its
   own folder; if that reconciled revision is not yet available, adoption stays
   pending and is reported in the Retro reply.

.. vc:: Retro skill adoption links available shared copy in own context only
   :id: VC_GEN_RETRO_SKILL_ADOPTION
   :status: approved
   :verifies: REQ_GEN_RETRO_SKILL_ADOPTION

   Walkthroughs matching ``tool-dev`` confirm counterparts link
   ``<actors-folder>/skills/<name>/`` only in their own ``context.md`` after
   the reconciled revision is confirmed available and persisted (never before,
   never duplicating the skill, and never modifying another Actor's files),
   and report the update as pending when only an older copy exists at that
   path.
