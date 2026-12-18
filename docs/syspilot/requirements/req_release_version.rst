Release Version Consistency
===========================

.. req:: Release Version Is Consistent
   :id: SYSP_REQ_RELEASE_VERSION
   :status: approved
   :implements: SYSP_US_RELEASE_CONTRACT
   :specializes: SYSP_REQ_RELEASE_CONTRACT
   :realized_by: profiles/tool-dev/contracts/release.md, profiles/generic/contracts/release.md

   The Release Contract shall record agreement between the tag, the newest
   release-notes heading, and the adopting project's release version
   metadata. Preflight shall run the project's version check on P; Quality
   reviews the evidence. The tag form, metadata source, and implementation
   of the check are project choices.

.. vc:: Release version agrees in tag, notes, and documentation
   :id: SYSP_VC_RELEASE_VERSION_1
   :status: approved
   :verifies: SYSP_REQ_RELEASE_VERSION

   The release record identifies matching tag, newest release-notes heading,
   and version metadata. A mismatch prevents a successful Version Goal.

.. vc:: The project identifies its release version evidence
   :id: SYSP_VC_RELEASE_VERSION_2
   :status: approved
   :verifies: SYSP_REQ_RELEASE_VERSION

   The Version Goal identifies the project's release version metadata,
   independently of the installed Syspilot baseline and ontology schema.

.. vc:: Preflight records the project's version check on P
   :id: SYSP_VC_RELEASE_VERSION_3
   :status: approved
   :verifies: SYSP_REQ_RELEASE_VERSION

   Preflight names the version check and its result on the recorded P.

.. vc:: Release notes identify the reviewed version
   :id: SYSP_VC_RELEASE_VERSION_4
   :status: approved
   :verifies: SYSP_REQ_RELEASE_VERSION

   The newest heading in the notes presented for review identifies the
   same version recorded in the Version Goal.

.. vc:: Version evidence has independent review
   :id: SYSP_VC_RELEASE_VERSION_5
   :status: approved
   :verifies: SYSP_REQ_RELEASE_VERSION

   Admin records the evidence and Quality checks the Version Goal.
