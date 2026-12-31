Update Contract
===============

.. req:: Generic Update Contract
   :id: REQ_GEN_PROFILE_GENERIC_UPDATE
   :status: approved
   :implements: US_GEN_PROFILE_GENERIC
   :specializes: REQ_UPDATE_CONTRACT
   :realized_by: profiles/generic/contracts/update.md

   Generic shall ship a registered, ontology-free two-part
   ``contracts/update.md`` following the shared Update method with no
   specification graph or SDD toolchain requirement.

.. vc:: Generic registers its reviewed Update Contract
   :id: VC_GEN_PROFILE_GENERIC_UPDATE_REGISTERS_REVIEWED
   :status: approved
   :verifies: REQ_GEN_PROFILE_GENERIC_UPDATE

   ``profile.toml`` and the Contract registry reference the shipped two-part
   ``update.md``, and its Goals/Records expose the shared Update method with
   zero ontology obligations.
