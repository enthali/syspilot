Tool Development Documentation Trace
====================================

.. req:: Tool Development documentation traces to Needs
   :id: REQ_TD_PROFILE_TOOL_DEV_DOCUMENTATION_TRACE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_TD_TECHNICAL_WRITER
   :realized_by: profiles/tool-dev/actors/Technical Writer.md

   The ``tool-dev`` ``Technical Writer`` shall maintain one ``doc`` Need per
   independently maintained user-facing surface (``:realized_by:`` pointing to
   the document and ``:includes:`` listing the covered requirements) while
   keeping the realized document free of Needs markup.

.. vc:: Tool Development documentation links the requirements it explains
   :id: VC_TD_TECHNICAL_WRITER_REQUIREMENT_LINKS
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_DOCUMENTATION_TRACE

   Each independently maintained surface has a ``doc`` Need with a valid
   path and ``includes`` links; the requirements expose the surface through
   ``included_in``.

.. vc:: Realized user documentation remains markup-free
   :id: VC_TD_TECHNICAL_WRITER_REALIZED_USER
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_DOCUMENTATION_TRACE

   Realized user-facing documents contain no Needs markup.
