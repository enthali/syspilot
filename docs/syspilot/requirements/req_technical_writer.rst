Technical Writer
================

.. req:: Technical Writer Role
   :id: SYSP_REQ_TECHNICAL_WRITER
   :status: approved
   :implements: SYSP_US_TECHNICAL_WRITER
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: docs/Syspilot Actors/Technical Writer.md

   The Technical Writer shall:

   - own user-facing documentation assigned by the applicable process,
     including user-facing ``Release notes`` in ``docs/releasenotes.md``
     (covering ``user-facing`` Changes only) under the Release Contract;
   - own one ``doc`` Need for each independently maintained user-facing
     documentation surface, with ``:realized_by:`` pointing to the rendered
     source and ``:includes:`` linking every requirement it contains in
     user-oriented form;
   - maintain the collection of ``doc`` Needs as the documentation ownership
     map, while keeping the realized user documentation free of Needs markup;
   - derive user-oriented explanations from authoritative product artifacts
     while preserving each source artifact owner's factual authority;
   - consult factual artifact owners directly for clarification and for review
     of accuracy and understandability; and
   - keep consultation distinct from Contract handoff so that messaging alone
     transfers neither current responsibility nor artifact ownership;
   - own Syspilot's model considerations guide ``docs/model-considerations.md``
     (and, in adopting projects that install ``SYSP_REQ_MODEL_CONSIDERATIONS``,
     the project's ``Model Considerations`` Contract), which carries its review
     date, gives the reasoning for choosing a Copilot model and a starting
     model per Syspilot actor with the reasons, and holds the refresh steps;
     refresh it monthly, agree with the User every refresh that changes a
     recommendation, and only then leave the change of the ``model:`` lines of
     the agent files to the Admin;
   - maintain shipped Flight Profiles under ``profiles/``
     (``profiles/tool-dev/`` and ``profiles/generic/``) in every Syspilot
     Change through its ``Example sync`` row, deciding for each changed role
     card, Contract process, or ontology surface whether the change also holds
     for one or more shipped Flight Profiles under their clone-and-own boundary
     (``SYSP_REQ_FLIGHT_PROFILE_PACKAGE``).

.. vc:: Technical Writer maintains complete documentation traceability
   :id: SYSP_VC_TECHNICAL_WRITER_1
   :status: approved
   :verifies: SYSP_REQ_TECHNICAL_WRITER

   Each independently maintained user-facing surface has a ``doc`` Need with
   a valid realization path and complete ``includes`` links; changed
   requirements expose it through ``included_in``.

.. vc:: Documentation preserves factual authority
   :id: SYSP_VC_TECHNICAL_WRITER_2
   :status: approved
   :verifies: SYSP_REQ_TECHNICAL_WRITER

   Documentation evidence records direct factual-owner review of accuracy and
   understandability; consultation transfers neither ownership nor responsibility.

.. vc:: Documentation maintenance includes shipped Flight Profiles
   :id: SYSP_VC_TECHNICAL_WRITER_3
   :status: approved
   :verifies: SYSP_REQ_TECHNICAL_WRITER

   Syspilot's role card assigns Flight Profile sync maintenance across
   ``profiles/`` while shipped profile role cards stay project-neutral (naming
   the project's ``Model Considerations`` Contract when installed rather than
   hardcoding ``docs/model-considerations.md``); a closed Change's ``Example
   sync`` row records its profile disposition.

.. vc:: Realized user documentation remains markup-free
   :id: SYSP_VC_TECHNICAL_WRITER_4
   :status: approved
   :verifies: SYSP_REQ_TECHNICAL_WRITER

   Realized user-facing documents contain no Needs markup.

.. req:: Model Considerations Contract
   :id: SYSP_REQ_MODEL_CONSIDERATIONS
   :status: approved
   :implements: SYSP_US_TECHNICAL_WRITER, SYSP_US_FLIGHT_PROFILES
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS
   :realized_by: profiles/*/contracts/model-considerations.md

   Every shipped Flight Profile shall provide an optional, in-place living
   single-document ``Model Considerations`` Contract at
   ``profiles/tool-dev/contracts/model-considerations.md`` and
   ``profiles/generic/contracts/model-considerations.md``, listed in its
   ``contracts/index.md`` and ``profile.toml`` ``contracts`` inventory and
   installed at ``docs/<Project name> Contracts/model-considerations.md`` when
   selected during Setup (selected by default alongside the profile's other
   Contracts without a separate prompt):

   - **Process and living Contract structure:** it shall declare applicability
     (actor-model selection rationale and monthly or offering-driven refresh),
     canonical and living location
     (``docs/<Project name> Contracts/model-considerations.md``, updated in
     place with prior revisions preserved in Git rather than spawning per-run
     instance files), process owner and initial refresh responsibility
     (``Technical Writer``), single-source ``Artifacts, Ownership And Process
     Gates`` table (``Dated model recommendations and pricing rationale`` owned
     by ``Technical Writer``; ``Recommendation agreement`` gate owned by
     ``User``, required whenever any actor's recommended model changes and
     ``not_required`` when a review confirms no recommendation changed; ``Agent
     model-line alignment`` for ``.github/agents/*.agent.md`` owned by
     ``Admin``, required when ``User`` agreed a changed recommendation and
     ``not_required`` otherwise), refresh completion evidence and cycle closure
     (returning ``Status`` to ``current`` with updated ``Last reviewed`` date),
     and all five shared Contract rules from ``SYSP_REQ_CONTRACT_INHERITANCE``
     (``Handover log``, scope-change reassessment, single ownership statement
     with no owner names in section headings, editor presentation at the
     ``User``-owned gate, and receiver refresh before ``ACK``);
   - **Guidance, recommendations, and refresh workflow:** it shall carry the
     dated ``Last reviewed`` metadata, model-selection principles, eight-role
     actor-model recommendation table covering all eight Syspilot roles,
     Copilot credit-multiplier reference table and workload formula, and the
     three-step monthly refresh procedure (``Technical Writer`` refreshes dated
     recommendations and pricing rationale, obtains ``User`` agreement before
     any recommended model changes take effect, and hands agreed updates to
     ``Admin`` to update ``.github/agents/*.agent.md`` ``model:`` lines);
   - **Clone-and-own boundary and repository alignment:** under clone-and-own
     (``SYSP_REQ_FLIGHT_PROFILE_PACKAGE``),
     ``profiles/tool-dev/contracts/model-considerations.md`` reflects
     SDD/ontology/analyzer workloads while
     ``profiles/generic/contracts/model-considerations.md`` stays ontology-free
     (``SYSP_REQ_PROFILE_GENERIC_PACKAGE``), neither profile ships a duplicate
     ``scaffold/model-considerations.md``, and Syspilot's own
     ``docs/model-considerations.md`` stays aligned in review date, eight-role
     recommended models, and credit-multiplier table structure for Syspilot's
     own repository use.

.. vc:: Model Considerations Contract satisfies Contract invariants and profile boundaries
   :id: SYSP_VC_MODEL_CONSIDERATIONS_1
   :status: approved
   :verifies: SYSP_REQ_MODEL_CONSIDERATIONS

   ``profiles/tool-dev/contracts/model-considerations.md`` and
   ``profiles/generic/contracts/model-considerations.md`` exist, are listed in
   both profiles' ``contracts/index.md`` and ``profile.toml`` ``contracts``
   arrays (with no ``profiles/*/scaffold/model-considerations.md`` remaining),
   declare the required process fields, single-table ownership
   (``Technical Writer``, ``User``, ``Admin``) without owner names in section
   headings, and all five shared Contract rules from
   ``SYSP_REQ_CONTRACT_INHERITANCE``, while
   ``profiles/generic/contracts/model-considerations.md`` contains zero
   SDD/ontology obligations forbidden by ``SYSP_VC_PROFILE_GENERIC_PACKAGE_2``.

.. vc:: Structural check prevents cross-profile and Syspilot guide drift without prose pinning
   :id: SYSP_VC_MODEL_CONSIDERATIONS_2
   :status: approved
   :verifies: SYSP_REQ_MODEL_CONSIDERATIONS

   Structural inspection in the repository's existing domain test suite
   (without prose wording-pinning assertions, per ``SYSP_REQ_CODING_GUIDELINES``
   Rule 3) confirms that ``profiles/tool-dev/contracts/model-considerations.md``,
   ``profiles/generic/contracts/model-considerations.md``, and
   ``docs/model-considerations.md`` share aligned ``Last reviewed`` dates, the
   complete eight-role recommendation set and recommended model identifiers,
   and matching credit-multiplier table rows, and that both profile Contract
   copies share identical Contract section headings and artifact/gate ownership
   rows.
