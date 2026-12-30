Tool Development Profile (``tool-dev``)
=======================================

User Story
----------

.. story:: Tool Development Flight Profile With Sphinx-Needs
   :id: US_TD_PROFILE_TOOL_DEV
   :status: approved
   :tracked_by: AREA_TOOL_DEV

   As a project adopter building developer tools, VS Code extensions, CLI
   utilities, or libraries with Specification-Driven Development, I want a
   default ``tool-dev`` Flight Profile that installs project-owned Role Cards,
   Contracts, starter memory seeds, a Sphinx-Needs ontology and build
   scaffold, and Actor-scoped analysis, statistics, and Retrospective skills
   so my team can run traceable Changes and Releases from day one.

.. ac:: Tool Development profile supplies a complete self-contained SDD package
   :id: AC_TD_PROFILE_TOOL_DEV_1
   :status: approved
   :validates: US_TD_PROFILE_TOOL_DEV

   Given ``profiles/tool-dev/``, when inspected or installed by Setup, then it
   supplies ``profile.toml``, ``profile.md``, ``setup-admin.md``, 8 Role Cards
   in ``actors/``, 8 single-line memory seeds in ``seeds/``, 5 flat Contracts
   plus ``index.md`` in ``contracts/``, ``instructions/``, ``ontology/``,
   ``scaffold/``, and 8 skills in ``skills/``
   (``REQ_TD_PROFILE_TOOL_DEV_PACKAGE``,
   ``REQ_TD_PROFILE_TOOL_DEV_RETRO``,
   ``REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK``,
   ``REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING``,
   ``REQ_MODEL_CONSIDERATIONS``) with no remaining ``docs/Example */``
   directories in the repository.

.. ac:: Tool Development profile includes a working Sphinx-Needs ontology
   :id: AC_TD_PROFILE_TOOL_DEV_2
   :status: approved
   :validates: US_TD_PROFILE_TOOL_DEV

   Given ``profiles/tool-dev/ontology/``, when installed into a target project
   without an existing ontology, then ``ontology.toml`` defines the eight-type
   SDD ontology (including ``area``, ``design`` and ``details``) and ``ontology.md``
   renders cleanly under a strict Sphinx build with zero warnings.

.. ac:: Tool Development profile scopes its skills to the relevant roles
   :id: AC_TD_PROFILE_TOOL_DEV_3
   :status: approved
   :validates: US_TD_PROFILE_TOOL_DEV

   Given a target project installed with ``tool-dev``, when skills are
   installed into ``<jarvis-actors-folder>/skills/``, then root
   ``Project Manager`` links
   ``[syspilot.contract-statistics](../skills/syspilot.contract-statistics/SKILL.md)``
   and ``[syspilot.retro](../skills/syspilot.retro/SKILL.md)``
   (``REQ_TD_PROFILE_TOOL_DEV_RETRO``), ``Architect@<Crew>`` links
   ``syspilot.impact-python``, ``syspilot.ontology``, ``syspilot.mece``,
   ``syspilot.trace``, and ``syspilot.need-authoring`` via
   ``../../skills/<name>/SKILL.md``, ``Quality@<Crew>``
   links ``syspilot.mece``, ``syspilot.trace``, and ``syspilot.need-authoring``
   (plus conditional optional ``syspilot.needs-check`` code-span reference)
   via ``../../skills/<name>/SKILL.md`` for linked skills, ``Tester@<Crew>``
   conditionally references optional ``syspilot.needs-check`` as a code span
   (avoiding dead links when omitted), and ``.github/skills/`` receives no
   profile skills.

Requirements
------------

.. req:: Tool Development Flight Profile Package
   :id: REQ_TD_PROFILE_TOOL_DEV_PACKAGE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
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
     ``syspilot.ontology``, ``syspilot.mece``, ``syspilot.trace``,
     ``syspilot.need-authoring``; Quality:
     ``syspilot.mece``, ``syspilot.trace``, ``syspilot.need-authoring``, and
     conditional optional ``syspilot.needs-check``; Tester: conditional
     optional ``syspilot.needs-check``);
   - ``contracts/`` with ``index.md`` preamble and flat Contracts
     (``contract-documents.md``, ``change.md``, ``release.md``,
     ``process-change.md``, ``model-considerations.md`` per
     ``REQ_MODEL_CONSIDERATIONS``, and ``update.md`` per
     ``REQ_TD_PROFILE_TOOL_DEV_UPDATE``) using ``{integration branch}`` and
     ``{release branch}`` placeholders in ``change.md`` and ``release.md``;
   - ``instructions/syspilot.contract-handling.instructions.md``;
   - ``scaffold/`` containing ``docs-build.py``, ``requirements.txt``, and
     ``coding-guidelines.md``;
   - ``skills/`` containing Python-script skills
     ``syspilot.contract-statistics``, ``syspilot.impact-python``,
     ``syspilot.ontology``, ``syspilot.mece``, ``syspilot.trace``, and the
     optional ``syspilot.needs-check`` oracle
     (``REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK``) with working-directory root
     resolution (``REQ_ACTOR_SKILLS_PLACEMENT``), plus Markdown-only
     ``syspilot.retro`` (``REQ_TD_PROFILE_TOOL_DEV_RETRO``) and
     ``syspilot.need-authoring`` (``REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING``).

.. vc:: Tool Development package layout, seeds, and neutral content are complete
   :id: VC_TD_PROFILE_TOOL_DEV_PACKAGE_1
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_PACKAGE

   ``profiles/tool-dev/`` contains the required manifest (including the
   ``contracts`` inventory), Flight Profile Card,
   ``setup-admin.md``, 8 neutral Role Cards, 8 single-line seeds with exact
   placeholder and skill-link bindings, the listed flat Contracts + ``index.md``,
   instruction file, 3 scaffold files, and 8 skills per
   ``REQ_TD_PROFILE_TOOL_DEV_PACKAGE``; the former ``docs/Example */``
   directories are absent.

.. vc:: Tool Development skills and seeds obey Actor-scoped placement
   :id: VC_TD_PROFILE_TOOL_DEV_PACKAGE_2
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_PACKAGE

   ``profiles/tool-dev/setup-admin.md`` installs the 8 skills per
   ``REQ_TD_PROFILE_TOOL_DEV_PACKAGE`` into
   ``<jarvis-actors-folder>/skills/<name>/``, installs zero profile skills into
   ``.github/skills/``, and renders role seeds with ``context.md``-relative
   Markdown links (``../skills/<name>/SKILL.md`` for root ``Project Manager``
   and ``../../skills/<name>/SKILL.md`` for ``Architect@<Crew>`` and
   ``Quality@<Crew>``) for required profile skills only; optional
   ``syspilot.needs-check`` is referenced conditionally as a code span in
   ``Quality@<Crew>`` and ``Tester@<Crew>`` seeds (using
   ``../../skills/<name>/SKILL.md``) so no dead Markdown link appears when
   omitted.
