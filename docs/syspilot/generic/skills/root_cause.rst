Root Cause Analysis
===================

.. req:: Generic Root Cause Skill Package
   :id: REQ_GEN_ROOT_CAUSE_SKILL
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.root-cause/SKILL.md

   The ``generic`` profile shall ship
   ``profiles/generic/skills/syspilot.root-cause/SKILL.md`` as an
   ontology-free, Markdown-only Actor-Skill (YAML frontmatter
   ``name: syspilot.root-cause``, ``description``, ``requirements``; zero
   Python scripts) identical to
   ``profiles/tool-dev/skills/syspilot.root-cause/SKILL.md``, linked from
   ``Project Manager``, ``Architect``, and ``Developer`` starter seeds via
   ``{skills relpath}``.

   ``SKILL.md`` is the single source for the exact Goal row, table template,
   and phrasing; this specification does not duplicate them inline.

.. vc:: Generic root cause skill is Markdown-only, role-linked, and matched to tool-dev
   :id: VC_GEN_ROOT_CAUSE_SKILL_PACKAGE
   :status: approved
   :verifies: REQ_GEN_ROOT_CAUSE_SKILL

   Structural checks confirm ``profiles/generic/skills/syspilot.root-cause/``
   contains only ``SKILL.md`` with valid frontmatter and zero scripts, matches
   ``profiles/tool-dev/skills/syspilot.root-cause/SKILL.md`` byte-for-byte, is
   linked from ``Project Manager.md``, ``Architect.md``, and ``Developer.md``
   seeds under ``<jarvis-actors-folder>/skills/``, and is absent from
   ``.github/skills/``.

.. req:: Generic Root Cause Skill Adds Pre-Implementation Goal And Open Why-Chain
   :id: REQ_GEN_ROOT_CAUSE_CONTRACT_SETUP
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.root-cause/SKILL.md

   When initializing a bug-fix Change Contract whose underlying cause is not
   yet proven by verified causal evidence, ``syspilot.root-cause`` shall add a
   ``Root Cause`` Goal before ``Implementation`` (``Checked by: User``) and an
   open-length ``### Root Cause Analysis`` Why-chain table ending with row
   ``D`` (*"Why wasn't it noticed earlier?"*); skipping the Goal is permitted
   only when the cause itself is already proven by verified evidence and never
   waives pre-fix reproduction evidence.

.. vc:: Generic root cause walkthrough confirms Goal ordering, Why-chain, and skip boundary
   :id: VC_GEN_ROOT_CAUSE_CONTRACT_SETUP_ORDER
   :status: approved
   :verifies: REQ_GEN_ROOT_CAUSE_CONTRACT_SETUP

   Walkthroughs matching ``tool-dev`` confirm the ``Root Cause`` Goal precedes
   ``Implementation`` with ``Checked by: User``, the Why-chain is open-length
   and ends with row ``D`` (*"Why wasn't it noticed earlier?"*), a
   reproducible symptom with an unresolved cause still opens the Goal, and
   skipping setup requires verified causal evidence without waiving the
   Contract's pre-fix evidence gate.

.. req:: Generic Root Cause Skill Requires Plain-Chat Review And Explicit User Go
   :id: REQ_GEN_ROOT_CAUSE_PLAIN_CHAT_APPROVAL
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.root-cause/SKILL.md

   Before ``Implementation`` starts on a bug-fix Contract using
   ``syspilot.root-cause``, the skill shall require presenting the completed
   causal chain and proposed fix in plain chat text (not an ``ask_user`` form)
   and waiting for explicit ``User`` approval before coding begins.

.. vc:: Generic root cause walkthrough blocks coding without explicit User approval
   :id: VC_GEN_ROOT_CAUSE_PLAIN_CHAT_APPROVAL
   :status: approved
   :verifies: REQ_GEN_ROOT_CAUSE_PLAIN_CHAT_APPROVAL

   Walkthrough matching ``tool-dev`` confirms the causal chain and proposed fix
   are presented in plain chat text before coding starts, no response or
   rejection leaves ``Implementation`` blocked, and coding proceeds only after
   explicit ``User`` go.

.. req:: Generic Root Cause Skill Requires Failing Reproduction Before Each Fix
   :id: REQ_GEN_ROOT_CAUSE_FAILING_REPRO
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.root-cause/SKILL.md

   ``syspilot.root-cause`` shall require a failing reproduction before each
   fix; when no local reproduction exists, fixing shall remain blocked while
   the live evidence is recorded and the reproduction is marked ``not run``
   (marking it ``not run`` does not prove the cause or authorize coding).

.. vc:: Generic root cause walkthrough blocks fixing without a failing reproduction
   :id: VC_GEN_ROOT_CAUSE_FAILING_REPRO
   :status: approved
   :verifies: REQ_GEN_ROOT_CAUSE_FAILING_REPRO

   Walkthrough matching ``tool-dev`` confirms a failing reproduction precedes
   each fix when reproducible, and when no local reproduction exists the live
   evidence is recorded, the repro is marked ``not run``, and fixing remains
   blocked (not authorized by ``not run`` or by PM-only approval).

.. req:: Generic Root Cause Skill Bounds Unverified Upstream Causes
   :id: REQ_GEN_ROOT_CAUSE_UPSTREAM_BOUNDARY
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :realized_by: profiles/generic/skills/syspilot.root-cause/SKILL.md

   When a Why-chain stops at a host or external system without direct
   verification, ``syspilot.root-cause`` shall require labeling the row
   ``unverified upstream boundary`` with the exact gap and keeping any
   workaround-only fix blocked unless ``User`` explicitly signs off (routed by
   ``Project Manager``). That approval authorizes containment only, does not
   prove the cause, and does not replace the separate explicit ``User`` go
   before coding.

.. vc:: Generic root cause walkthrough enforces upstream boundary label and containment sign-off
   :id: VC_GEN_ROOT_CAUSE_UPSTREAM_BOUNDARY
   :status: approved
   :verifies: REQ_GEN_ROOT_CAUSE_UPSTREAM_BOUNDARY

   Walkthrough matching ``tool-dev`` confirms an unverified host or external
   cause is labeled ``unverified upstream boundary`` with the exact gap, a
   workaround-only fix stays blocked without explicit ``User`` sign-off
   (PM-only approval is insufficient), and that approval authorizes
   containment only rather than marking the cause verified or waiving the
   separate explicit ``User`` go.
