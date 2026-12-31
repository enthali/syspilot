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
   :id: VC_GEN_CODING_GUIDELINES_PAGE_VISIBLE
   :status: approved
   :verifies: REQ_GEN_CODING_GUIDELINES

   ``profiles/generic/scaffold/coding-guidelines.md`` opens with Quality
   ownership and User-agreement statement and lists numbered rules citable by
   number.

.. vc:: Guidelines page is copyable without Syspilot content
   :id: VC_GEN_CODING_GUIDELINES_PAGE_COPYABLE
   :status: approved
   :verifies: REQ_GEN_CODING_GUIDELINES

   Inspecting ``profiles/generic/scaffold/coding-guidelines.md`` confirms zero
   Needs markup or Syspilot-specific references; Setup keeps pre-existing pages
   unchanged.
