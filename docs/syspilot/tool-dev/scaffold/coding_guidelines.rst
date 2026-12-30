Coding Guidelines
=================

.. req:: Coding Guidelines Page
   :id: REQ_TD_CODING_GUIDELINES
   :status: approved
   :implements: US_TD_QUALITY
   :realized_by: profiles/tool-dev/scaffold/coding-guidelines.md

   The ``tool-dev`` profile shall ship a project-neutral, Needs-markup-free
   ``profiles/tool-dev/scaffold/coding-guidelines.md`` opening with Quality
   ownership (changed only with User agreement; anyone may propose) and
   numbered citable rules as the single authoritative rule source, preserved
   when a target already has its own page.

   Contributors follow the installed guidelines when changing code or tests
   regardless of whether their starter context mentions them.

.. vc:: Guidelines page is visible, owned and citable
   :id: VC_TD_CODING_GUIDELINES_1
   :status: approved
   :verifies: REQ_TD_CODING_GUIDELINES

   ``profiles/tool-dev/scaffold/coding-guidelines.md`` opens with the ownership statement naming Quality and
   User agreement, and contain numbered rules that a finding can cite.

.. vc:: Guidelines page is copyable without Syspilot content
   :id: VC_TD_CODING_GUIDELINES_2
   :status: approved
   :verifies: REQ_TD_CODING_GUIDELINES

   ``profiles/tool-dev/scaffold/coding-guidelines.md`` contains no Needs markup or Syspilot-specific
   references. Setup keeps an existing project page unchanged.

.. vc:: Quality records an independent current judgment
   :id: VC_TD_QUALITY_1
   :status: approved
   :verifies: REQ_TD_QUALITY

   A completed review records an independent holistic ``proceed`` or ``blocked``
   judgment and only current issues, each with a correction and artifact owner.

.. vc:: Quality records both required review methods
   :id: VC_TD_QUALITY_2
   :status: approved
   :verifies: REQ_TD_QUALITY

   For impacted objects, review evidence records horizontal coverage and
   relationship analyses with scope, evidence, findings and limits.

.. vc:: Quality reviews existing verification before executing checks
   :id: VC_TD_QUALITY_3
   :status: approved
   :verifies: REQ_TD_QUALITY

   Recorded commands and results support the judgment; each check executed
   by Quality has a recorded reason why existing evidence was insufficient.

.. vc:: Quality findings cite the applicable guideline
   :id: VC_TD_QUALITY_4
   :status: approved
   :verifies: REQ_TD_QUALITY

   A review finding on a code or test change that rests on the coding
   guidelines names the rule and the deviation; a change without such a finding
   shows no unresolved guideline deviation.
