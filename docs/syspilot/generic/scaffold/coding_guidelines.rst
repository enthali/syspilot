Coding Guidelines
=================

Setup preserves an existing project coding-guidelines page; the adopter owns
its installed copy.

.. req:: Coding Guidelines Starter Page
   :id: REQ_GEN_CODING_GUIDELINES
   :status: approved
   :implements: US_GEN_QUALITY
   :realized_by: profiles/generic/scaffold/coding-guidelines.md

   Each shipped profile shall provide a project-neutral
   ``coding-guidelines.md`` starter opening with Quality ownership (changed
   only after User agreement; anyone may propose changes), numbered citable
   rules as their sole authoritative source, contributor duty whenever changing
   code or tests, and zero Needs markup or Syspilot-specific references.

.. vc:: Guidelines page is visible, owned and citable
   :id: VC_GEN_CODING_GUIDELINES_1
   :status: approved
   :verifies: REQ_GEN_CODING_GUIDELINES

   ``profiles/generic/scaffold/coding-guidelines.md`` opens with Quality
   ownership and User-agreement statement and lists numbered rules citable by
   number.

.. vc:: Guidelines page is copyable without Syspilot content
   :id: VC_GEN_CODING_GUIDELINES_2
   :status: approved
   :verifies: REQ_GEN_CODING_GUIDELINES

   Inspecting ``profiles/generic/scaffold/coding-guidelines.md`` confirms zero
   Needs markup or Syspilot-specific references; Setup keeps pre-existing pages
   unchanged.

.. vc:: Quality records an independent current judgment
   :id: VC_GEN_QUALITY_1
   :status: approved
   :verifies: REQ_GEN_QUALITY

   A completed review records an independent ``proceed`` or ``blocked``
   judgment with only currently open issues, each naming correction and owner.

.. vc:: Quality records both required review methods
   :id: VC_GEN_QUALITY_2
   :status: approved
   :verifies: REQ_GEN_QUALITY

   For impacted objects, review records horizontal coverage and relationship
   analyses with scope, evidence, findings, and limits.

.. vc:: Quality reviews existing verification before executing checks
   :id: VC_GEN_QUALITY_3
   :status: approved
   :verifies: REQ_GEN_QUALITY

   Recorded commands/results back the judgment; any check Quality runs itself
   states why existing evidence was insufficient.

.. vc:: Quality findings cite the applicable guideline
   :id: VC_GEN_QUALITY_4
   :status: approved
   :verifies: REQ_GEN_QUALITY

   Findings resting on coding guidelines name the rule number and deviation;
   clean reviews show zero unresolved guideline deviations.
