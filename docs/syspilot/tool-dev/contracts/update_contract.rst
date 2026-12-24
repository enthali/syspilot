Update Contract
===============

.. req:: Tool Development Update Contract
   :id: SYSP_REQ_TD_PROFILE_TOOL_DEV_UPDATE
   :status: approved
   :implements: SYSP_US_TD_PROFILE_TOOL_DEV
   :specializes: SYSP_REQ_UPDATE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/update.md

   Tool Development shall supply its own ``contracts/update.md`` with the
   shared Update structure, listed in ``profile.toml`` and the Contract
   registry. Its delta and revalidation account for the installed ontology,
   specification checks and tooling when affected.

.. vc:: Tool Development registers its reviewed Update Contract
   :id: SYSP_VC_TD_PROFILE_TOOL_DEV_UPDATE_1
   :status: approved
   :verifies: SYSP_REQ_TD_PROFILE_TOOL_DEV_UPDATE

   The manifest and registry reference the shipped two-part template, a
   project can open an instance from it, and its Goals and Records expose
   the authorization, application, and verification required by the shared
   method.
