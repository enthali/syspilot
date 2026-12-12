Tool Development Profile (``tool-dev``)
=======================================

User Story
----------

.. story:: Tool Development Flight Profile With Sphinx-Needs
   :id: SYSP_US_PROFILE_TOOL_DEV
   :status: approved
   :tracked_by: ROOT_SYSPILOT

   As a project adopter building developer tools, VS Code extensions, CLI
   utilities, or libraries with Specification-Driven Development, I want a
   default ``tool-dev`` Flight Profile that installs project-owned Role Cards,
   Contracts, starter memory seeds, a Sphinx-Needs ontology and build
   scaffold, and Actor-scoped analysis skills so my team can run traceable
   Changes and Releases from day one.

.. ac:: Tool Development profile supplies a complete self-contained SDD package
   :id: SYSP_AC_PROFILE_TOOL_DEV_1
   :status: approved
   :validates: SYSP_US_PROFILE_TOOL_DEV

   Given ``profiles/tool-dev/``, when inspected or installed by Setup, then it
   supplies ``profile.toml``, ``profile.md``, ``setup-admin.md``, 8 Role Cards
   in ``actors/``, 8 single-line memory seeds in ``seeds/``, 4 flat Contracts
   plus ``index.md`` in ``contracts/``, ``instructions/``, ``ontology/``,
   ``scaffold/``, and 5 skills in ``skills/`` with no remaining
   ``docs/Example */`` directories in the repository.

.. ac:: Tool Development profile includes a working Sphinx-Needs ontology
   :id: SYSP_AC_PROFILE_TOOL_DEV_2
   :status: approved
   :validates: SYSP_US_PROFILE_TOOL_DEV

   Given ``profiles/tool-dev/ontology/``, when installed into a target project
   without an existing ontology, then ``ontology.toml`` defines the 7-type
   SDD ontology (including ``design`` and ``details``) and ``ontology.md``
   renders cleanly under a strict Sphinx build with zero warnings.

.. ac:: Tool Development profile scopes its five skills to the relevant roles
   :id: SYSP_AC_PROFILE_TOOL_DEV_3
   :status: approved
   :validates: SYSP_US_PROFILE_TOOL_DEV

   Given a target project installed with ``tool-dev``, when skills are
   installed into ``<jarvis-actors-folder>/skills/``, then root
   ``Project Manager`` links
   ``[syspilot.contract-statistics](../skills/syspilot.contract-statistics/SKILL.md)``,
   ``Architect@<Crew>`` links ``syspilot.impact-python``,
   ``syspilot.ontology``, ``syspilot.mece``, and ``syspilot.trace`` via
   ``../../skills/<name>/SKILL.md``, ``Quality@<Crew>`` links
   ``syspilot.mece`` and ``syspilot.trace`` via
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
     ``entry = "setup-admin.md"``, ``card = "profile.md"``) and ``profile.md``
     (Flight Profile Card describing intended use, prime examples,
     Sphinx-Needs SDD method, roles, Contracts, skills, prerequisites, and
     boundaries);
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
     profile skills (Project Manager: ``syspilot.contract-statistics``;
     Architect: ``syspilot.impact-python``, ``syspilot.ontology``,
     ``syspilot.mece``, ``syspilot.trace``; Quality: ``syspilot.mece``,
     ``syspilot.trace``);
   - ``contracts/`` with ``index.md`` preamble and 4 flat Contracts
     (``contract-documents.md``, ``change.md``, ``release.md``,
     ``process-change.md``) using ``{integration branch}`` and
     ``{release branch}`` placeholders in ``change.md`` and ``release.md``;
   - ``instructions/syspilot.contract-handling.instructions.md``;
   - ``scaffold/`` containing ``docs-build.py``, ``requirements.txt``,
     ``coding-guidelines.md``, and ``model-considerations.md``;
   - ``skills/`` containing ``syspilot.contract-statistics``,
     ``syspilot.impact-python``, ``syspilot.ontology``, ``syspilot.mece``, and
     ``syspilot.trace`` with working-directory root resolution
     (``SYSP_REQ_ACTOR_SKILLS_PLACEMENT``).

.. vc:: Tool Development package layout, seeds, and neutral content are complete
   :id: SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE

   ``profiles/tool-dev/`` contains the required manifest, Flight Profile Card,
   ``setup-admin.md``, 8 neutral Role Cards, 8 single-line seeds with exact
   placeholder bindings, 4 flat Contracts + ``index.md``, instruction file,
   4 scaffold files, and 5 skills; the former ``docs/Example */`` directories
   are absent.

.. vc:: Tool Development skills and seeds obey Actor-scoped placement
   :id: SYSP_VC_PROFILE_TOOL_DEV_PACKAGE_2
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_PACKAGE

   ``profiles/tool-dev/setup-admin.md`` installs the 5 skills into
   ``<jarvis-actors-folder>/skills/<name>/``, installs zero profile skills into
   ``.github/skills/``, and renders role seeds with ``context.md``-relative
   Markdown links (``../skills/<name>/SKILL.md`` for root ``Project Manager``
   and ``../../skills/<name>/SKILL.md`` for ``Architect@<Crew>`` and
   ``Quality@<Crew>``) for Project Manager, Architect, and Quality only.

.. req:: Tool Development Sphinx-Needs Ontology
   :id: SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY
   :status: approved
   :implements: SYSP_US_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/ontology/ontology.toml

   ``profiles/tool-dev/ontology/`` shall hold the project-ready Sphinx-Needs
   ontology installed by ``tool-dev`` Setup when a target repository has no
   existing ontology. ``ontology.toml`` shall declare the 7 Need types
   ``root``, ``story``, ``req``, ``design``, ``ac``, ``vc``, and ``doc``, the
   statuses ``draft``, ``approved``, ``implemented``, ``verified``, and
   ``deprecated``, the extra option ``realized_by``, and the 7 directed extra
   links ``tracked_by``, ``implements``, ``specializes``, ``details``,
   ``validates``, ``verifies``, and ``includes``, with no Syspilot-only
   metadata or paths.

   ``ontology.md`` shall be a hand-written MyST Markdown page describing the
   types, statuses, links, and options, including a ``{mermaid}`` diagram of
   the link structure, and containing zero Sphinx-Needs directives or
   cross-reference markup so it builds strictly with zero warnings in a target
   project.

.. vc:: Tool Development ontology schema matches the 7-type SDD model
   :id: SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_1
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY

   Parsing ``profiles/tool-dev/ontology/ontology.toml`` confirms the 7 types
   (including ``design``), 5 statuses, ``realized_by`` extra option, and 7
   directed extra links (including ``details``) with valid Sphinx-Needs
   configuration and no Syspilot-only paths.

.. vc:: Tool Development ontology page renders cleanly without Needs markup
   :id: SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_2
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY

   ``profiles/tool-dev/ontology/ontology.md`` contains a ``{mermaid}``
   diagram, documents all 7 types, 5 statuses, and 7 links, contains no
   Sphinx-Needs directives or ``{need}`` references, and builds with zero
   warnings under strict Sphinx.

.. vc:: Tool Development ontology builds in an isolated Sphinx-Needs fixture
   :id: SYSP_VC_PROFILE_TOOL_DEV_ONTOLOGY_3
   :status: approved
   :verifies: SYSP_REQ_PROFILE_TOOL_DEV_ONTOLOGY

   A strict Sphinx build in a temporary target project binding
   ``needs_from_toml = "<Project> Ontology/ontology.toml"`` succeeds with zero
   warnings and exports valid per-ID JSON for sample ``story``, ``req``,
   ``design``, ``ac``, ``vc``, and ``doc`` Needs.
