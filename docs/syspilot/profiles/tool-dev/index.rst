Tool Development Profile (``tool-dev``)
=======================================

.. toctree::
   :maxdepth: 1

   setup

User Story
----------

.. story:: Tool Development Flight Profile With Sphinx-Needs
   :id: SYSP_US_PROFILE_TOOL_DEV
   :status: approved
   :tracked_by: AREA_TOOL_DEV

   As a project adopter building developer tools, VS Code extensions, CLI
   utilities, or libraries with Specification-Driven Development, I want a
   default ``tool-dev`` Flight Profile that installs project-owned Role Cards,
   Contracts, starter memory seeds, a Sphinx-Needs ontology and build
   scaffold, and Actor-scoped analysis, statistics, and Retrospective skills
   so my team can run traceable Changes and Releases from day one.

.. ac:: Tool Development profile supplies a complete self-contained SDD package
   :id: SYSP_AC_PROFILE_TOOL_DEV_1
   :status: approved
   :validates: SYSP_US_PROFILE_TOOL_DEV

   Given ``profiles/tool-dev/``, when inspected or installed by Setup, then it
   supplies ``profile.toml``, ``profile.md``, ``setup-admin.md``, 8 Role Cards
   in ``actors/``, 8 single-line memory seeds in ``seeds/``, 5 flat Contracts
   plus ``index.md`` in ``contracts/``, ``instructions/``, ``ontology/``,
   ``scaffold/``, and 7 skills in ``skills/``
   (``SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE``,
   ``SYSP_REQ_PROFILE_TOOL_DEV_RETRO``,
   ``SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK``,
   ``SYSP_REQ_MODEL_CONSIDERATIONS``) with no remaining ``docs/Example */``
   directories in the repository.

.. ac:: Tool Development profile includes a working Sphinx-Needs ontology
   :id: SYSP_AC_PROFILE_TOOL_DEV_2
   :status: approved
   :validates: SYSP_US_PROFILE_TOOL_DEV

   Given ``profiles/tool-dev/ontology/``, when installed into a target project
   without an existing ontology, then ``ontology.toml`` defines the eight-type
   SDD ontology (including ``area``, ``design`` and ``details``) and ``ontology.md``
   renders cleanly under a strict Sphinx build with zero warnings.

.. ac:: Tool Development profile scopes its six skills to the relevant roles
   :id: SYSP_AC_PROFILE_TOOL_DEV_3
   :status: approved
   :validates: SYSP_US_PROFILE_TOOL_DEV

   Given a target project installed with ``tool-dev``, when skills are
   installed into ``<jarvis-actors-folder>/skills/``, then root
   ``Project Manager`` links
   ``[syspilot.contract-statistics](../skills/syspilot.contract-statistics/SKILL.md)``
   and ``[syspilot.retro](../skills/syspilot.retro/SKILL.md)``
   (``SYSP_REQ_PROFILE_TOOL_DEV_RETRO``), ``Architect@<Crew>`` links
   ``syspilot.impact-python``, ``syspilot.ontology``, ``syspilot.mece``, and
   ``syspilot.trace`` via ``../../skills/<name>/SKILL.md``, ``Quality@<Crew>``
   links ``syspilot.mece`` and ``syspilot.trace`` via
   ``../../skills/<name>/SKILL.md``, and ``.github/skills/`` receives no
   profile skills.

Requirements
------------

.. req:: Tool Development Flight Profile Package
   :id: SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE
   :status: approved
   :implements: SYSP_US_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/profile.toml

   ``profiles/tool-dev/`` shall be the default shipped Flight Profile for
   Specification-Driven Development of software tools (prime examples: VS Code
   extensions, CLI tools, libraries), replacing the former ``docs/Example
   Actors/``, ``docs/Example Contracts/``, ``docs/Example Ontology/``, and
   ``docs/Example Actor Memory Seeds/`` folders. It shall contain:

   - ``profile.toml`` (``id = "tool-dev"``, ``title = "Tool Development"``,
     ``entry = "setup-admin.md"``, ``card = "profile.md"``, and ``contracts``
     listing its installable Contracts) and ``profile.md``
     (Flight Profile Card describing intended use, prime examples,
     Sphinx-Needs SDD method, roles, Contracts, skills including
     ``syspilot.retro``, prerequisites, and boundaries);
   - ``setup-admin.md`` realizing the Stage 2 Sphinx-Needs Admin Setup rules
     and writing ``flight_profile = "tool-dev"`` into ``.syspilot/project.toml``;
   - ``actors/`` with ``index.md`` and 8 neutral Role Cards (``Project
     Manager``, ``Architect``, ``Developer``, ``Tester``, ``Technical
     Writer``, ``Quality``, ``Research``, ``Admin``) carrying no Syspilot-only
     paths or project names;
   - ``seeds/`` with one single-line starter memory seed per Role Card plus
     ``index.md``, using project-root-relative code spans
     ``{role card path}``, ``{contract registry path}`` (Project Manager), and
     ``{coding guidelines path}`` (Developer, Tester, Quality) for repository
     files, plus ``context.md``-relative Markdown links
     ``[<name>]({skills relpath}/<name>/SKILL.md)`` (``{skills relpath}`` =
     ``../skills`` for root Actors and ``../../skills`` for crew Actors;
     read-only references to shared ``<jarvis-actors-folder>/skills/``) for
     profile skills (Project Manager: ``syspilot.contract-statistics``,
     ``syspilot.retro``; Architect: ``syspilot.impact-python``,
     ``syspilot.ontology``, ``syspilot.mece``, ``syspilot.trace``; Quality:
     ``syspilot.mece``, ``syspilot.trace``);
   - ``contracts/`` with ``index.md`` preamble and flat Contracts
     (``contract-documents.md``, ``change.md``, ``release.md``,
     ``process-change.md``, ``model-considerations.md`` per
     ``SYSP_REQ_MODEL_CONSIDERATIONS``, and ``update.md`` per
     ``SYSP_REQ_PROFILE_TOOL_DEV_UPDATE``) using ``{integration branch}`` and
     ``{release branch}`` placeholders in ``change.md`` and ``release.md``;
   - ``instructions/syspilot.contract-handling.instructions.md``;
   - ``scaffold/`` containing ``docs-build.py``, ``requirements.txt``, and
     ``coding-guidelines.md``;
   - ``skills/`` containing Python-script skills
     ``syspilot.contract-statistics``, ``syspilot.impact-python``,
     ``syspilot.ontology``, ``syspilot.mece``, ``syspilot.trace``, and the
     optional ``syspilot.needs-check`` oracle
     (``SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK``) with working-directory root
     resolution (``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``), plus Markdown-only
     ``syspilot.retro`` (``SYSP_REQ_PROFILE_TOOL_DEV_RETRO``).

.. vc:: Tool Development package layout, seeds, and neutral content are complete
   :id: SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE

   ``profiles/tool-dev/`` contains the required manifest (including the
   ``contracts`` inventory), Flight Profile Card,
   ``setup-admin.md``, 8 neutral Role Cards, 8 single-line seeds with exact
   placeholder and skill-link bindings, the listed flat Contracts + ``index.md``,
   instruction file, 3 scaffold files, and 7 skills per
   ``SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE``; the former ``docs/Example */``
   directories are absent.

.. req:: Tool Development Update Contract
   :id: SYSP_REQ_PROFILE_TOOL_DEV_UPDATE
   :status: approved
   :implements: SYSP_US_PROFILE_TOOL_DEV
   :specializes: SYSP_REQ_UPDATE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/update.md

   Tool Development shall supply its own ``contracts/update.md`` with the
   shared Update structure, listed in ``profile.toml`` and the Contract
   registry. Its delta and revalidation account for the installed ontology,
   specification checks and tooling when affected.

.. vc:: Tool Development registers its reviewed Update Contract
   :id: SYSP_VC_PROFILE_TOOL_DEV_UPDATE_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_UPDATE

   The manifest and registry reference the shipped two-part template, a
   project can open an instance from it, and its Goals and Records expose
   the authorization, application, and verification required by the shared
   method.

.. vc:: Tool Development skills and seeds obey Actor-scoped placement
   :id: SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_2
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE

   ``profiles/tool-dev/setup-admin.md`` installs the 7 skills per
   ``SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE`` into
   ``<jarvis-actors-folder>/skills/<name>/``, installs zero profile skills into
   ``.github/skills/``, and renders role seeds with ``context.md``-relative
   Markdown links (``../skills/<name>/SKILL.md`` for root ``Project Manager``
   and ``../../skills/<name>/SKILL.md`` for ``Architect@<Crew>`` and
   ``Quality@<Crew>``) for Project Manager, Architect, and Quality only
   (optional ``syspilot.needs-check`` is not linked in default starter seeds).

.. req:: Tool Development Sphinx-Needs Ontology
   :id: SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY
   :status: approved
   :implements: SYSP_US_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/ontology/ontology.toml

   ``profiles/tool-dev/ontology/`` shall hold the project-ready Sphinx-Needs
   ontology installed by ``tool-dev`` Setup when a target repository has no
   existing ontology. ``ontology.toml`` shall declare the eight Need types
   ``root``, ``area``, ``story``, ``req``, ``design``, ``ac``, ``vc``, and ``doc``, the
   statuses ``draft``, ``approved``, ``implemented``, ``verified``, and
   ``deprecated``, the extra option ``realized_by``, and the 8 directed extra
   links ``tracked_by``, ``relates_to``, ``implements``, ``specializes``,
   ``details``, ``validates``, ``verifies``, and ``includes``, with no
   Syspilot-only metadata or paths.

   ``ontology.md`` shall be a hand-written MyST Markdown page describing the
   types, statuses, links, and options, including a ``{mermaid}`` diagram of
   the link structure, and containing zero Sphinx-Needs directives or
   cross-reference markup so it builds strictly with zero warnings in a target
   project.

.. vc:: Tool Development ontology schema matches the eight-type SDD model
   :id: SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY

   Parsing ``profiles/tool-dev/ontology/ontology.toml`` confirms the eight types
   (including ``area`` and ``design``), ``realized_by`` extra option, and 8
   directed extra links (including ``details`` and optional ``relates_to``) with
   valid Sphinx-Needs configuration and no Syspilot-only paths.

.. vc:: Tool Development ontology page renders cleanly without Needs markup
   :id: SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_2
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY

   ``profiles/tool-dev/ontology/ontology.md`` contains a ``{mermaid}``
   diagram, documents every configured type, status, and link, contains no
   Sphinx-Needs directives or ``{need}`` references, and builds with zero
   warnings under strict Sphinx.

.. vc:: Tool Development ontology builds in an isolated Sphinx-Needs fixture
   :id: SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_3
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY

   A strict Sphinx build in a temporary target project binding
   ``needs_from_toml = "<Project> Ontology/ontology.toml"`` succeeds with zero
   warnings for small/flat (single ``AREA_CORE``) and multi-area projects. The
   exports expose the ``tracked_by`` chain and valid per-ID JSON for the Needs.

.. req:: Tool Development Project Manager Retro Skill
   :id: SYSP_REQ_PROFILE_TOOL_DEV_RETRO
   :status: approved
   :implements: SYSP_US_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.retro/SKILL.md

   ``profiles/tool-dev/skills/syspilot.retro/`` shall provide a Markdown-only
   Actor-Skill for the root ``Project Manager`` consisting solely of
   ``SKILL.md`` (YAML frontmatter ``name: syspilot.retro``, ``description``,
   and ``requirements``, with zero Python scripts) maintained as a
   self-contained profile copy whose Retrospective rules match
   ``profiles/generic/skills/syspilot.retro/SKILL.md``:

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

.. vc:: Tool Development Retro skill defines one-round single-crew and multi-crew Retro rules
   :id: SYSP_VC_PROFILE_TOOL_DEV_RETRO_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_RETRO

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

.. req:: Tool Development Optional Needs-Check Oracle Skill
   :id: SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK
   :status: approved
   :implements: SYSP_US_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/skills/syspilot.needs-check/SKILL.md

   ``profiles/tool-dev/skills/syspilot.needs-check/`` shall provide an optional,
   read-only Actor-Skill for verifying that Needs changed on a feature branch
   agree with the active Change Contract. It shall exist in
   ``profiles/tool-dev/`` only (``profiles/generic/`` uses no Sphinx-Needs),
   consist of ``SKILL.md`` (YAML frontmatter ``name: syspilot.needs-check``,
   ``group: verification``, ``description``, and ``requirements``) and
   ``scripts/check_contract_needs.py`` (Python standard library only, invoking
   ``git`` and ``sphinx`` only when prebuilt ``needs.json`` inputs are not
   supplied), and omit forced links from default starter seeds so projects opt
   in explicitly.

   The script shall resolve the target repository root from ``Path.cwd()`` (or
   ``--project-root``) and accept ``--contract PATH`` (defaulting to
   ``docs/changes/<name>.md`` on branch ``feature/<name>``), ``--base REF``
   (default ``development``), ``--mode {after-validation,verification-only}``
   (default ``after-validation``), ``--ontology PATH`` (defaulting to the
   static literal ``needs_from_toml`` string in ``docs/conf.py`` inspected via
   ``ast`` without executing configuration, matching
   ``SYSP_REQ_IMPACT_QUERY``), and paired ``--base-needs`` / ``--head-needs``
   files (requiring ``--contract`` and skipping Git worktrees and Sphinx
   builds). It shall carry zero hardcoded Jarvis paths, ontology paths, or
   Need ID prefixes.

   The script shall read ``[[needs.types]]`` prefixes and ``[[needs.statuses]]``
   names dynamically from the active ontology TOML without hardcoding any
   project namespace prefix (such as ``SYSP_``). It shall recognize a Need ID
   token as matching the active ontology when it either starts with a declared
   type ``prefix`` (for example ``AREA_TOOL_DEV`` or ``REQ_FOO``) or contains
   ``_<prefix>`` at an underscore segment boundary (for example
   ``SYSP_REQ_FOO`` when ``req`` declares ``prefix = "REQ_"``). It shall
   validate that ``needs.json`` contains a mapping of JSON object Need records
   (failing with exit code ``2`` rather than dropping malformed entries), detect
   changed Needs as IDs new in ``head`` or whose ``status`` or ``content``
   differs from ``base`` (ignoring link-only changes), and enforce:

   - **Exit codes:** ``0`` when no rule is violated, ``1`` when at least one
     rule is violated (printing sorted ``<ID>: <rule>: <detail>`` lines to
     ``stdout``), and ``2`` when the check cannot run (printing diagnostics to
     ``stderr``, including missing/unreadable Contract, missing ``## Goals``
     table or ``Status`` column, missing/invalid ontology or non-literal
     ``needs_from_toml`` without ``--ontology``, malformed ``needs.json`` or
     non-object Need records, non-``feature/*`` branch without ``--contract``,
     incomplete ``--base-needs``/``--head-needs``/``--contract`` flags, or
     failed Git/Sphinx prerequisites).
   - **Impact references and coverage (both modes):** the authoritative source
     of Impact references is the first column (``Artifact or Need``) of the
     ``### Impact`` Markdown table (prose outside the table and text in
     ``Disposition``/``Rationale``/``Commit`` columns are ignored so literal
     examples such as ``PREFIX_*`` do not trigger false violations). Token
     extraction shall handle trailing sentence punctuation (such as ``.``,
     ``,``, ``;``, ``:``, ``)``, ``]``, and backticks). Every extracted exact
     uppercase Need ID token must exist in ``base | head`` (distinguishing a
     token matching no declared ontology prefix from a missing Need ID). Every
     extracted wildcard family reference ending in ``*`` must match a declared
     ontology prefix (leading or segment-bounded ``_<prefix>``) and match at
     least one Need ID in ``base | head``. Conversely, every changed Need ID
     in ``head`` must be covered by an exact ID or matching wildcard in the
     ``### Impact`` table's ``Artifact or Need`` column.
   - **Type-to-status mapping (both modes):** changed ``story``, ``req``,
     ``design`` (and ``spec`` if present in a custom ontology) require status
     ``implemented`` or ``verified``; changed ``ac`` and ``vc`` require status
     ``approved`` or ``verified``, and must be ``verified`` if named in any
     ``### Verification`` row (recognized by the same segment-aware prefix rule
     or exact membership in ``base | head``) or ``approved`` otherwise.
     Structural/document types (``root``, ``area``, ``doc``) and unmapped custom
     types are checked for Impact existence and coverage without an assumed
     status lifecycle.
   - **Target mode ``after-validation`` (default):** unless the ``User
     Validation`` row in ``## Goals`` is waived (``n/a (<reason>)`` with a
     non-empty reason and no nested parentheses; bare ``n/a``, empty
     ``n/a ()``, and nested parentheses are rejected), every changed ``story``
     must be named in a ``User``-owned ``### Verification`` row, and every
     changed ``story`` or ``ac`` named in a ``User``-owned row must have an
     ``Outcome`` starting with ``accepted`` (case-insensitive) plus
     ``User Validation`` status ``checked @ <sha>`` (7 to 40 lowercase hex
     characters).
   - **Target mode ``verification-only``:** applies the same Impact, wildcard,
     type-to-status, and Verification-row ``ac``/``vc`` checks without requiring
     changed ``story`` Needs in ``User``-owned rows, ``accepted`` User
     outcomes, or ``checked @ <sha>`` on ``User Validation`` (supporting
     verification-only Changes between User Validations).

.. vc:: Needs-check oracle enforces dynamic ontology, wildcards, coverage, and exit codes
   :id: SYSP_VC_PROFILE_TOOL_DEV_NEEDS_CHECK_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK

   Automated tests copying ``syspilot.needs-check`` outside the repository
   verify ``SKILL.md`` frontmatter, ``Path.cwd()``/``--project-root`` root
   resolution, dynamic ontology prefix loading against both a synthetic
   non-Jarvis ontology and real project-namespaced IDs (``<NS>_<PREFIX>_...``
   with no hardcoded namespace prefix), table-first-column ``### Impact``
   extraction (ignoring prose examples such as ``PREFIX_*`` while catching
   missing exact and wildcard references before sentence punctuation),
   omitted changed-Need detection, changed-Need detection ignoring link-only
   edits, and exit codes ``0``, ``1``, and ``2`` (including malformed non-object
   Need records in ``needs.json``) with diagnostics.

.. vc:: Needs-check oracle separates after-validation and verification-only modes
   :id: SYSP_VC_PROFILE_TOOL_DEV_NEEDS_CHECK_2
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_NEEDS_CHECK

   Automated and adversarial tests exercise both ``--mode after-validation``
   and ``--mode verification-only`` across fixtures covering mismatched
   ``story``/``req``/``design``/``ac``/``vc`` statuses, Verification-row
   ``ac``/``vc`` cross-checks, ``n/a (<reason>)`` waiver acceptance versus
   rejection of bare ``n/a``, empty ``n/a ()``, and nested parentheses,
   ``checked @ <sha>`` length/format expectations, unaccepted or
   unvalidated ``User`` rows (failing in ``after-validation``, passing in
   ``verification-only``), and malformed Contracts missing ``## Goals`` or
   ``Status``.
