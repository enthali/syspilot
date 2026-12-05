Example Actors And Contracts
============================

.. req:: Example Actors And Example Contracts
   :id: SYSP_REQ_EXAMPLES
   :status: approved
   :implements: SYSP_US_EXAMPLES
   :realized_by: docs/Example Actors/index.md

   Syspilot shall ship generic, plain-Markdown examples:

   - ``docs/Example Actors/`` contains nine persistent role cards and a
     documentation-only ``index.md``;
   - ``docs/Example Contracts/`` is flat and contains ``contract-documents.md``,
     ``change.md``, ``release.md``, ``process-change.md`` and a
     documentation-only ``index.md``; Setup reuses its pre-``Processes`` preamble;
   - Contract examples install directly under their own file names; neither
     index nor Syspilot's Setup Contracts (``setup.md``, ``setup-admin.md``)
     are installed;
   - each inter-Contract relative link targets Contract Documents or a
     dependency declared in Setup's selection table and resolves after copying;
   - Contract examples leave project-specific branches, tag form, workflows,
     publication targets and repository paths as fill-in values;
   - role cards and Contracts name no installed Syspilot folder; they use
     neighbor-relative links and ``docs/changes/`` for project Change records;
   - example role cards match their active counterparts after line-ending
     normalization, except differences named with reasons in the ``Deviations``
     table of ``docs/Example Actors/index.md``;
   - the Technical Writer owns one ``doc`` Need per folder with ``includes``
     links for its requirements and incoming ``included_in`` impact;
   - examples contain no Needs markup and build with zero warnings; and
   - Technical Writer maintains them through every Change's ``Example sync`` row.

   ``docs/Syspilot Actors/`` and ``docs/Syspilot Contracts/`` remain Syspilot's
   active artifacts, not installation sources.

.. req:: Example Ontology
   :id: SYSP_REQ_EXAMPLE_ONTOLOGY
   :status: approved
   :implements: SYSP_US_EXAMPLES
   :realized_by: docs/Example Ontology/ontology.toml

   Syspilot shall ship ``docs/Example Ontology/`` with ``ontology.toml`` and a
   hand-written ``ontology.md`` as the general-purpose starting ontology of an
   adopting project:

   - the types are ``root``, ``story``, ``req``, ``design``, ``ac``, ``vc`` and
     ``doc``; ``design`` is the detailed-design level below ``req`` and exists
     only in this ontology;
   - the links are ``tracked_by`` (story to root), ``implements`` (req to
     story), ``specializes`` (req to req), ``details`` (design to req),
     ``validates`` (ac to story), ``verifies`` (vc to req or design) and
     ``includes`` (doc to req);
   - the options, statuses and Sphinx-Needs settings equal Syspilot's own
     ontology, so the generated ``conf.py`` and the Impact, MECE and Trace
     skills work unchanged;
   - ``ontology.md`` explains the types, links and statuses for a reader;
   - ``ontology.md`` shows a Mermaid link diagram, written as a ``{mermaid}``
     directive block, with one node per type and one edge per link endpoint
     pair, so ``specializes`` is a self-edge on ``req``;
   - ``ontology.md`` holds after copying under another folder name and contains
     no Needs markup; and
   - the Technical Writer owns one ``doc`` Need for the folder, linked by
     ``includes`` to this requirement, and maintains the folder through every
     Change's ``Example sync`` row.

.. req:: Example Actor Memory Seeds
   :id: SYSP_REQ_ACTOR_SEEDS
   :status: approved
   :implements: SYSP_US_EXAMPLES
   :realized_by: docs/Example Actor Memory Seeds/index.md

   Syspilot shall ship ``docs/Example Actor Memory Seeds/`` with one seed per
   persistent Actor and a documentation-only ``index.md``, as the starter
   memory of each new Actor of an adopting project:

   - each seed file is named like its role card and contains the title line
     ``# <Actor name>``, a blank line and exactly one paragraph on one physical
     line, which is the complete starter text of the role; the single line makes
     the Jarvis summary and the single-line manual Description input the same
     string, because Jarvis does not preserve a line break in ``actor.yaml``,
     so that the text Jarvis writes as
     ``context.md`` after the same title equals the seed once the placeholders
     are replaced;
   - every paragraph names the role and points to its role card with the
     placeholder ``{role card path}``;
   - the placeholders beyond the role card are exactly these: the Project
     Manager seed carries ``{contract registry path}`` for initializing
     Contracts; the Developer and Tester seeds carry
     ``{coding guidelines path}`` for changing code or tests and for writing or
     changing tests; the Quality seed carries ``{coding guidelines path}`` for
     reviewing code and test changes and for citing the applicable rule; the
     Admin, Architect, Release, Research and Technical Writer seeds carry no
     further placeholder;
   - each placeholder stands inside a code span, so that the replaced path is
     a project-root-relative code span;
   - a seed points to the guidelines and role card instead of restating their
     rules or content, and contains no link, Needs markup or reference to a
     Syspilot folder; and
   - the folder is a release-owned input that Setup reads from the pinned
     release and does not install; an existing Actor keeps its own memory.

   The Technical Writer owns one ``doc`` Need for the folder, linked by
   ``includes`` to this requirement, and maintains the folder through every
   Change's ``Example sync`` row. Setup's use of the seeds is specified in
   ``SYSP_REQ_SETUP_ACTORS``.

.. vc:: Seeds carry exactly the specified pointers
   :id: SYSP_VC_ACTOR_SEEDS_1
   :status: approved
   :verifies: SYSP_REQ_ACTOR_SEEDS

   The folder holds nine seeds and the index; each seed is a title and one
   paragraph on a single physical line, names its role and ``{role card path}``, and contains exactly the
   additional placeholders its role specifies, each inside a code span.

.. vc:: Seeds hold pointers, not rules
   :id: SYSP_VC_ACTOR_SEEDS_2
   :status: approved
   :verifies: SYSP_REQ_ACTOR_SEEDS

   No seed contains a link, Needs markup, a reference to a Syspilot folder or
   the wording of a coding guideline or role-card responsibility, and the
   documentation build including the folder reports zero warnings.

.. vc:: Example Ontology defines the complete type and link set
   :id: SYSP_VC_EXAMPLE_ONTOLOGY_1
   :status: approved
   :verifies: SYSP_REQ_EXAMPLE_ONTOLOGY

   ``ontology.toml`` defines exactly the seven types and seven links, and the
   statuses and options of Syspilot's ontology.

.. vc:: Example Ontology builds strictly with every type and link
   :id: SYSP_VC_EXAMPLE_ONTOLOGY_2
   :status: approved
   :verifies: SYSP_REQ_EXAMPLE_ONTOLOGY

   A sample project with at least one Need of every type and every link, bound
   to this ontology, builds with zero warnings, and Impact, MECE and Trace run
   against it.

.. vc:: Example Ontology page is hand-written Markdown
   :id: SYSP_VC_EXAMPLE_ONTOLOGY_3
   :status: approved
   :verifies: SYSP_REQ_EXAMPLE_ONTOLOGY

   ``ontology.md`` describes every type and link of ``ontology.toml``, its
   Mermaid diagram has an edge for every link endpoint pair of the link table,
   it contains no Needs markup and no reference to the source-project folder
   name, and the documentation build including it reports zero warnings.

.. vc:: Example inventory is flat and installable
   :id: SYSP_VC_EXAMPLES_1
   :status: approved
   :verifies: SYSP_REQ_EXAMPLES

   Folder contents match the declared inventory; example Contracts have no
   subfolder, install under their own names and exclude Setup and the indexes.

.. vc:: Example links resolve without source-project assumptions
   :id: SYSP_VC_EXAMPLES_2
   :status: approved
   :verifies: SYSP_REQ_EXAMPLES

   Cross-Contract links target declared dependencies. Cards and Contracts
   contain no installed Syspilot folder or fixed project-specific values.

.. vc:: Example role-card differences have exact declarations
   :id: SYSP_VC_EXAMPLES_3
   :status: approved
   :verifies: SYSP_REQ_EXAMPLES

   Automated comparison rejects both an undeclared normalized difference and
   a deviation declaration whose cards are identical.

.. vc:: Example documentation exposes complete requirement impact
   :id: SYSP_VC_EXAMPLES_4
   :status: approved
   :verifies: SYSP_REQ_EXAMPLES

   Each folder's ``doc`` Need exposes all included requirements and incoming
   impact.

.. vc:: Example documents contain no Needs markup
   :id: SYSP_VC_EXAMPLES_5
   :status: approved
   :verifies: SYSP_REQ_EXAMPLES

   Markdown in both example folders contains no Needs markup.

.. vc:: Example documentation builds strictly
   :id: SYSP_VC_EXAMPLES_6
   :status: approved
   :verifies: SYSP_REQ_EXAMPLES

   The documentation build includes both example folders and reports zero warnings.
