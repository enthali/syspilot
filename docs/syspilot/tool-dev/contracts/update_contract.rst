Update Contract
===============

.. req:: Tool Development Update Contract
   :id: REQ_TD_PROFILE_TOOL_DEV_UPDATE
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :specializes: REQ_UPDATE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/update.md

   The ``tool-dev`` profile shall ship its own ``contracts/update.md`` using
   the shared two-part Update structure, registered in ``profile.toml`` and the
   Contract registry.

.. vc:: Tool Development registers its reviewed Update Contract
   :id: VC_TD_PROFILE_TOOL_DEV_UPDATE_CONTRACT_REGISTERED
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_UPDATE

   The manifest and registry reference the shipped two-part template, a
   project can open an instance from it, and its Goals and Records expose
   the authorization, application, and verification required by the shared
   method.

.. req:: Tool Development Update Revalidation Scope
   :id: REQ_TD_PROFILE_TOOL_DEV_UPDATE_REVALIDATION
   :status: approved
   :implements: US_TD_PROFILE_TOOL_DEV
   :realized_by: profiles/tool-dev/contracts/update.md

   When affected, ``profiles/tool-dev/contracts/update.md`` shall account for
   the installed ontology, specification checks, and tooling in delta and
   revalidation.

.. vc:: Update delta and revalidation cover ontology, spec checks, and tooling
   :id: VC_TD_PROFILE_TOOL_DEV_UPDATE_DELTA_REVALIDATION
   :status: approved
   :verifies: REQ_TD_PROFILE_TOOL_DEV_UPDATE_REVALIDATION

   When an update touches ontology, specification checks, or tooling,
   ``profiles/tool-dev/contracts/update.md`` records their delta and
   revalidation scope.
