Quality
=======

.. req:: Quality Role
   :id: SYSP_REQ_QUALITY
   :status: approved
   :implements: SYSP_US_QUALITY
   :specializes: SYSP_REQ_ACTOR_MODEL
   :realized_by: profiles/tool-dev/actors/Quality.md, profiles/generic/actors/Quality.md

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
   :realized_by: profiles/tool-dev/scaffold/coding-guidelines.md, profiles/generic/scaffold/coding-guidelines.md

   Each shipped profile shall provide a project-neutral coding guidelines
   starter so contributors and reviewers can cite the same rules. Setup
   preserves an existing project page; the adopter owns its installed copy:

   - the page opens with an ownership statement that names Quality as owner,
     states that Quality changes the guidelines only after agreement with the
     User, and states that anyone can propose a change;
   - the page states its rules as numbered items, so that a review finding can
     cite one rule by number; the page is the authoritative source of the
     rules, and no other artifact restates them;
   - contributors follow the guidelines whenever they change code or tests,
     whether or not their starter context mentions them;
   - the shipped starter contains no Needs markup and no reference to a
     Syspilot folder, Need, tool or process, so either profile can copy it
     unchanged into an adopting project.

.. vc:: Guidelines page is visible, owned and citable
   :id: SYSP_VC_CODING_GUIDELINES_1
   :status: approved
   :verifies: SYSP_REQ_CODING_GUIDELINES

   Both shipped starters open with the ownership statement naming Quality and
   User agreement, and contain numbered rules that a finding can cite.

.. vc:: Guidelines page is copyable without Syspilot content
   :id: SYSP_VC_CODING_GUIDELINES_2
   :status: approved
   :verifies: SYSP_REQ_CODING_GUIDELINES

   Both shipped starters contain no Needs markup or Syspilot-specific
   references. Setup keeps an existing project page unchanged.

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