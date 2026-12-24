Retrospective
=============

.. req:: Generic Project Manager Retro Skill
   :id: SYSP_REQ_GEN_PROFILE_GENERIC_RETRO
   :status: approved
   :implements: SYSP_US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.retro/SKILL.md

   ``profiles/generic/skills/syspilot.retro/`` shall provide a Markdown-only,
   ontology-free Actor-Skill for the root ``Project Manager`` consisting solely
   of ``SKILL.md`` (YAML frontmatter ``name: syspilot.retro``, ``description``,
   and ``requirements``, with zero Python scripts or SDD dependencies)
   maintained as a self-contained profile copy whose Retrospective rules match
   ``profiles/tool-dev/skills/syspilot.retro/SKILL.md``:

   - **Trigger and one-round dispatch:** ``Project Manager`` runs a
     Retrospective on ``User`` request or after closing a batch of Changes,
     sending a single ``jarvis_sendMessage`` whose ``session`` list addresses
     the root ``Admin@`` and all participating crew Actors
     (``<Role>@<Crew>``) across the participating ``<Crews>`` at once so no
     second ``Project Manager`` broadcast is needed;
   - **Reference prompt and three Retro steps:** naming
     the reviewed ``<Changes>`` and participating ``<Crews>``, the prompt
     instructs every recipient in that single round to: ``(1)`` record
     durable lessons from ``<Changes>`` in its own ``context.md`` or
     ``memory/`` and commit them (durable items only, one concise line per
     entry, replacing outdated entries rather than appending logs); ``(2)``
     peer-sync with its counterpart set: the root Admin exchanges with every
     participating crew Admin, each crew Admin exchanges with the root Admin
     and every other participating crew Admin, and other crew Actors exchange
     with their same-role counterparts on the other participating crews.
     Actors with an empty set omit step ``(2)``. All others send one
     ``jarvis_sendMessage`` to their entire counterpart set immediately after
     step ``(1)`` (including when step ``(1)`` needed no own-memory edit) with
     its current-Retro lessons/commit (or ``no new lessons``) and any outdated
     or contradictory entries spotted, ending its turn without polling if any
     counterpart's current-Retro peer-sync message has not yet arrived, and —
     once current-Retro messages from all counterparts have arrived — reading
     their post-step-``(1)`` memories read-only (``git pull --no-rebase`` first when
     shared Git is used) and reconciling missing durable peer lessons or
     reported contradictions in only its own ``context.md`` / ``memory/``
     (sending a direct note if a newly arrived peer lesson contains a
     contradiction, since only the owner modifies its own memory); and ``(3)``
     only after step ``(2)`` completes for all counterparts or is omitted,
     reply briefly to ``Project Manager`` (at most 4 sentences) stating
     reconciled durable lessons, open contradictions if any, and proposals for
     cross-role rules (named only, because making them binding requires a
     Process Change), with no Contract handoff and no Contract change;
   - **Post-Retro compaction dispatch:** after receiving all recipients' final
     replies and completing consolidation, ``Project Manager`` shall use
     ``list_sessions`` to identify each participating Actor's unique existing
     session in the expected workspace and working directory, including the
     root Admin but not the dispatching Project Manager. Once the listing shows
     the session is idle, pass its returned ``session`` identifier unchanged
     to native ``send_message`` with the literal message ``/compact`` and
     queued delivery, never steering. Do not look up nested chats or create or
     unarchive sessions for this step. Defer non-idle sessions, report unresolved
     targets and dispatch failures, and describe successful sends as dispatched
     or queued, not as completed compaction;
   - **Memory commit discipline, outcome locations, and consolidation:** when
     Actor memory lives in a shared Git repository, the prompt states the
     concurrent write discipline that includes newly created ``memory/`` files
     while excluding other Actors' modified, staged, or untracked files: run
     ``git pull --no-rebase`` before reading or editing, stage only the
     Actor's own directory (``git add -- "<own Actor directory>"``, never bare
     ``git add -A`` or ``git add .``), commit path-scoped
     (``git commit --only -m "..." -- "<own Actor directory>"``), and
     ``git push`` immediately (retrying ``git pull --no-rebase`` and
     ``git push`` if rejected by a concurrent push); when Actor memory sits in
     an unversioned local folder (such as the default ignored
     ``.jarvis/actors/`` directory), Actors omit Git commands and update only
     their own Actor directory in place. Role-specific lessons and
     peer-reconciled updates are recorded only in each Actor's own
     ``context.md`` or ``memory/`` (never in repository source or Contract
     files), and ``Project Manager`` consolidates the replies by merging
     duplicates and presenting consolidated lessons, any open contradictions,
     and cross-role rule proposals to the ``User``, stating that cross-role
     rules become binding only through a Process Change Contract.

.. vc:: Generic Retro skill defines one-round single-crew and multi-crew Retro rules matching Tool Development
   :id: SYSP_VC_GEN_PROFILE_GENERIC_RETRO_1
   :status: approved
   :verifies: SYSP_REQ_GEN_PROFILE_GENERIC_RETRO

   Automated structural checks verify that
   ``profiles/generic/skills/syspilot.retro/`` contains ``SKILL.md`` with valid
   ``syspilot.retro`` YAML frontmatter, zero Python scripts, and Retro rules
   identical to ``profiles/tool-dev/skills/syspilot.retro/SKILL.md`` covering
   trigger conditions, single-call ``jarvis_sendMessage`` dispatch, the
   three-step reference prompt with post-step-``(1)`` message exchange and
   completion gating for each actor's counterpart set, shared-repository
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
