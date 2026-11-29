Quality
=======

.. req:: Quality Role
   :id: SYSP_REQ_QUALITY
   :status: approved
   :implements: SYSP_US_QUALITY
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: docs/Syspilot Actors/Quality.md

   The Quality actor shall:

   - independently review all applicable artifacts and evidence without
     producing the artifacts it judges;
   - evaluate the current outcome holistically against its intent,
     specifications, verification, and process contract;
   - apply horizontal coverage analysis and relationship analysis to the
     objects the applicable Contract records as impacted, and record the
     selected scope, evidence, findings, and limits of both methods;
   - record a current ``proceed`` or ``blocked`` judgment;
   - review the commands and results that artifact owners recorded, executing
     a check itself only when a recorded result cannot support its judgment,
     and record the reason;
   - review code and test changes against the project's coding guidelines
     (``SYSP_REQ_CODING_GUIDELINES``) and name the applicable rule and the
     deviation in each finding that rests on it; and
   - keep only currently open quality issues, with each required correction
     returned to the owner of the affected artifact.

.. req:: Coding Guidelines Page
   :id: SYSP_REQ_CODING_GUIDELINES
   :status: approved
   :implements: SYSP_US_QUALITY
   :realized_by: docs/coding-guidelines.md

   Syspilot shall publish ``docs/coding-guidelines.md`` as a visible page of its
   documentation navigation, so that contributors and reviewers use the same
   rules instead of private reviewer memory:

   - the page opens with an ownership statement that names Quality as owner,
     states that Quality changes the guidelines only after agreement with the
     User, and states that anyone can propose a change;
   - the page states its rules as numbered items, so that a review finding can
     cite one rule by number; the page is the authoritative source of the
     rules, and no other artifact restates them;
   - contributors follow the guidelines whenever they change code or tests,
     whether or not their starter context mentions them;
   - the page is generic: it contains no Needs markup and no reference to a
     Syspilot folder, Need, tool or process, because Setup copies it unchanged
     as the adaptable starting guidelines of an adopting project, which owns its
     copy after handoff; and
   - the page of Syspilot and the example copied by Setup are one file, so the
     pilot and the released source share one baseline.

   The first content of the page is the wording the approved Intent of the
   Change ``coding-guidelines-and-actor-seeds`` records; the Quality row of
   that Contract verifies it. This requirement fixes the structure, not the
   rules, because the rules change by Quality and User agreement alone.

.. vc:: Guidelines page is visible, owned and citable
   :id: SYSP_VC_CODING_GUIDELINES_1
   :status: approved
   :verifies: SYSP_REQ_CODING_GUIDELINES

   The page is listed in the navigation of the documentation build, opens with
   the ownership statement naming Quality and User agreement, and has at least
   one numbered rule; a Quality finding can cite that rule by its number.

.. vc:: Guidelines page is copyable without Syspilot content
   :id: SYSP_VC_CODING_GUIDELINES_2
   :status: approved
   :verifies: SYSP_REQ_CODING_GUIDELINES

   The page contains no Needs markup and no reference to a Syspilot folder,
   Need, tool or process, and the documentation build including it reports zero
   warnings.

.. vc:: Quality records an independent current judgment
   :id: SYSP_VC_QUALITY_1
   :status: approved
   :verifies: SYSP_REQ_QUALITY

   A completed review records an independent holistic ``proceed`` or ``blocked``
   judgment and only current issues, each with a correction and artifact owner.

.. vc:: Quality records both required review methods
   :id: SYSP_VC_QUALITY_2
   :status: approved
   :verifies: SYSP_REQ_QUALITY

   For impacted objects, review evidence records horizontal coverage and
   relationship analyses with scope, evidence, findings and limits.

.. vc:: Quality reviews existing verification before executing checks
   :id: SYSP_VC_QUALITY_3
   :status: approved
   :verifies: SYSP_REQ_QUALITY

   Recorded commands and results support the judgment; each check executed
   by Quality has a recorded reason why existing evidence was insufficient.

.. vc:: Quality findings cite the applicable guideline
   :id: SYSP_VC_QUALITY_4
   :status: approved
   :verifies: SYSP_REQ_QUALITY

   A review finding on a code or test change that rests on the coding
   guidelines names the rule and the deviation; a change without such a finding
   shows no unresolved guideline deviation.