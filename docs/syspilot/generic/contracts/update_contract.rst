Update Contract
===============

.. req:: Generic Update Contract
   :id: SYSP_REQ_GEN_PROFILE_GENERIC_UPDATE
   :status: approved
   :implements: SYSP_US_GEN_PROFILE_GENERIC
   :specializes: SYSP_REQ_UPDATE_CONTRACT
   :realized_by: profiles/generic/contracts/update.md

   Generic shall supply its own ontology-free ``contracts/update.md`` with
   the shared Update structure, listed in ``profile.toml`` and the Contract
   registry. Its delta and revalidation use the project's affected artifacts
   and checks without requiring a specification graph or an SDD toolchain.

.. vc:: Generic registers its reviewed Update Contract
   :id: SYSP_VC_GEN_PROFILE_GENERIC_UPDATE_1
   :status: approved
   :verifies: SYSP_REQ_GEN_PROFILE_GENERIC_UPDATE

   The manifest and registry reference the shipped two-part template, a
   project can open an instance from it, and its Goals and Records expose
   the shared method without ontology obligations.
