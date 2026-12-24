Tool Development Documentation Trace
====================================

.. req:: Tool Development documentation traces to Needs
   :id: SYSP_REQ_TD_PROFILE_TOOL_DEV_DOCUMENTATION_TRACE
   :status: approved
   :implements: SYSP_US_TD_PROFILE_TOOL_DEV
   :specializes: SYSP_REQ_TD_TECHNICAL_WRITER
   :realized_by: profiles/tool-dev/actors/Technical Writer.md

   The tool-dev Technical Writer maintains one ``doc`` Need per independently
   maintained user-facing surface. ``realized_by`` points to the user document
   and ``includes`` links the requirements that it presents. The documents
   themselves carry user-oriented prose without Needs markup.

.. vc:: Tool Development documentation links the requirements it explains
   :id: SYSP_VC_TD_TECHNICAL_WRITER_3
   :status: approved
   :verifies: SYSP_REQ_TD_PROFILE_TOOL_DEV_DOCUMENTATION_TRACE

   Each independently maintained surface has a ``doc`` Need with a valid
   path and ``includes`` links; the requirements expose the surface through
   ``included_in``.

.. vc:: Realized user documentation remains markup-free
   :id: SYSP_VC_TD_TECHNICAL_WRITER_4
   :status: approved
   :verifies: SYSP_REQ_TD_PROFILE_TOOL_DEV_DOCUMENTATION_TRACE

   Realized user-facing documents contain no Needs markup.
