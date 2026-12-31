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
   :id: VC_TD_CODING_GUIDELINES_PAGE_VISIBLE
   :status: approved
   :verifies: REQ_TD_CODING_GUIDELINES

   ``profiles/tool-dev/scaffold/coding-guidelines.md`` opens with the ownership statement naming Quality and
   User agreement, and contain numbered rules that a finding can cite.

.. vc:: Guidelines page is copyable without Syspilot content
   :id: VC_TD_CODING_GUIDELINES_PAGE_COPYABLE
   :status: approved
   :verifies: REQ_TD_CODING_GUIDELINES

   ``profiles/tool-dev/scaffold/coding-guidelines.md`` contains no Needs markup or Syspilot-specific
   references. Setup keeps an existing project page unchanged.
