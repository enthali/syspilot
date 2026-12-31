Update Contract
===============

Shipped profiles each own a two-part Update Contract sharing the method below
without a runtime template dependency; independent profiles decide whether to
provide one. Project Manager owns the Update Contract.

.. req:: Profile-Owned Update Contract
   :id: REQ_UPDATE_CONTRACT
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS
   :specializes: REQ_CONTRACT_TWO_PART

   Each shipped Flight Profile shall provide a separate, two-part Update
   Contract owned by ``Project Manager`` covering governing references, delta
   and pin check, apply update, and verification and closure.

.. vc:: Update Contract uses two-part structure per shipped profile
   :id: VC_UPDATE_CONTRACT_STRUCTURE
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT

   Inspecting both shipped profiles confirms each owns a standalone two-part
   Update Contract assigned to ``Project Manager`` with no runtime template
   dependency between profiles.

.. req:: First Update Pinned Governing Pair Approval
   :id: REQ_UPDATE_CONTRACT_GOVERNING_PAIR
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   If local ``update.md`` or ``contract-documents.md`` is missing, then the
   Update shall proceed only after explicit User approval of both files from
   the matching profile at the same trusted target repository, tag, and
   resolved commit as read-only governing references (stopping if either file
   is absent there).

.. vc:: First Update uses an approved pinned governing pair
   :id: VC_UPDATE_CONTRACT_APPROVED_PINNED
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_GOVERNING_PAIR

   For both shipped profiles, missing either local governing file blocks the
   Update unless the User approves both files from the same trusted repo, tag,
   and commit (and still stops if either file is absent at that target).

.. req:: Record Pinned Governing Pair Binding
   :id: REQ_UPDATE_CONTRACT_GOVERNING_PAIR_HOLD
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   While using an approved pinned governing pair, the Update instance shall
   record the trusted pin, both repository-relative source paths, and the
   explicit User approval in its ``Definitions`` pointer.

.. vc:: Pinned governing pair records pin, paths, and approval in Definitions
   :id: VC_UPDATE_CONTRACT_GOVERNING_PAIR_PIN_APPROVAL
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_GOVERNING_PAIR_HOLD

   Inspecting the Update instance confirms its ``Definitions`` pointer records
   the trusted pin, both repository-relative source paths, and the User's
   explicit approval.

.. req:: Pinned Governing Pair Write Hold
   :id: REQ_UPDATE_CONTRACT_GOVERNING_PAIR_WRITE_HOLD
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Approval of a pinned governing pair shall leave local governing files and
   the contract registry untouched until ``Delta and Pin Check`` is approved.

.. vc:: Pinned governing approval leaves local files and registry untouched
   :id: VC_UPDATE_CONTRACT_GOVERNING_PAIR_WRITE_HOLD_PINNED_APPROVAL
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_GOVERNING_PAIR_WRITE_HOLD

   ``git diff`` after governing-pair approval shows zero edits to local
   ``update.md``, ``contract-documents.md``, or the contract registry prior to
   ``Delta and Pin Check`` approval.

.. req:: Record Baseline, Target Pin, And Profile Delta
   :id: REQ_UPDATE_CONTRACT_DELTA
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Before any target edit, ``Admin`` shall record the installed baseline,
   trusted target pin, and profile delta
   (``git diff --stat <baseline> <target> -- profiles/<id>`` plus a one-line
   non-profile summary).

.. vc:: Update records baseline, target pin, and profile delta before edits
   :id: VC_UPDATE_CONTRACT_RECORDS_BASELINE
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_DELTA

   Inspecting the Update record before any target edit confirms the installed
   baseline, trusted target pin, profile diff stat, and one-line non-profile
   summary are all recorded.

.. req:: User Delta And Pin Check Approval Gate
   :id: REQ_UPDATE_CONTRACT_DELTA_GATE
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Target Update edits shall begin only after ``User`` sets
   ``Delta and Pin Check`` to ``checked @ <sha>``.

.. vc:: Target edits block until User checks Delta and Pin Check
   :id: VC_UPDATE_CONTRACT_DELTA_GATE_TARGET_EDITS
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_DELTA_GATE

   An Update whose ``Delta and Pin Check`` is ``open``, ``reopened``, or
   ``done @ <sha>`` (not yet ``checked @ <sha>`` by ``User``) permits zero
   target edits.

.. req:: Update Reads Trusted Commit Objects
   :id: REQ_UPDATE_CONTRACT_DELTA_SOURCES
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   ``Admin`` shall read baseline sources and pinned governing references from
   commit objects in the configured trusted repository (never an unchecked
   working tree or sibling checkout).

.. vc:: Update reads commit objects from the trusted repository
   :id: VC_UPDATE_CONTRACT_DELTA_SOURCES_READS_COMMIT
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_DELTA_SOURCES

   Evidence confirms baseline and pinned governing reads came from commit
   objects in the configured trusted repository, not a working tree or sibling
   checkout.

.. req:: Untagged Target Pin User Approval
   :id: REQ_UPDATE_CONTRACT_DELTA_UNTAGGED
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Where the target pin is untagged, ``Admin`` shall obtain explicit User
   approval before proceeding with that pin.

.. vc:: Untagged target pins require explicit User approval
   :id: VC_UPDATE_CONTRACT_DELTA_UNTAGGED_TARGET_PINS
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_DELTA_UNTAGGED

   An untagged target pin without explicit User approval blocks the Update
   before delta approval or target edits.

.. req:: Untagged Target Pin Full Identity Record
   :id: REQ_UPDATE_CONTRACT_DELTA_UNTAGGED_RECORD
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   Where an untagged target pin is used, ``Admin`` shall record an empty tag
   beside the exact 40-character commit SHA and its containing branch or ref.

.. vc:: Untagged target pins record empty tag, 40-char SHA, and containing ref
   :id: VC_UPDATE_CONTRACT_DELTA_UNTAGGED_RECORD_TARGET_PINS
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_DELTA_UNTAGGED_RECORD

   Inspecting an approved untagged pin record confirms an empty tag, the full
   40-character commit SHA, and its containing branch or ref.

.. req:: Complete Update Delta Accounting
   :id: REQ_UPDATE_CONTRACT_DELTA_INVENTORY
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   The Update delta shall account for every installed artifact, addition
   (installed, package-only, omitted, or ``project-owned equivalent`` with
   behavior comparison), and affected test, parser, or workflow, treating
   missing old evidence as uncertainty.

.. vc:: Update delta accounts for all artifacts, dependents, and missing evidence
   :id: VC_UPDATE_CONTRACT_DELTA_INVENTORY_ACCOUNTS_ARTIFACTS
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_DELTA_INVENTORY

   Checking the delta confirms dispositions for installed artifacts, additions,
   ``project-owned equivalent`` comparisons, affected checks/parsers/workflows,
   and explicit uncertainty when old upstream evidence is missing.

.. req:: User Walkthrough For Non-Mechanical Update Decisions
   :id: REQ_UPDATE_CONTRACT_DELTA_DECISIONS
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   ``Admin`` shall walk the User through every non-mechanical decision
   (including every User-owned parameter change such as ``Min Index``) in chat
   and record each decision and deviation reason per row, obtaining User
   approval before applying any new deviation.

.. vc:: Non-mechanical Update decisions and parameters are decided by User
   :id: VC_UPDATE_CONTRACT_DELTA_DECISIONS_NON_MECHANICAL
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_DELTA_DECISIONS

   Chat and Contract records confirm User decisions and deviation reasons for
   every non-mechanical item and User-owned parameter (such as ``Min Index``),
   blocking unapproved new deviations before application.

.. req:: Apply Approved Update Decisions
   :id: REQ_UPDATE_CONTRACT_APPLY
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   When applying an approved Update, ``Developer`` shall apply the recorded
   decisions against the exact target, adopting shipped content unchanged by
   default with any prescribed profile substitutions and recording the reason
   for each approved deviation.

.. vc:: Applied Update matches approved decisions and shipped-content default
   :id: VC_UPDATE_CONTRACT_APPLY_APPROVED_DECISIONS
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_APPLY

   Comparing the applied diff against the approved delta confirms exact target
   adherence, shipped content adopted unchanged by default with prescribed
   profile substitutions, and a recorded reason for each approved deviation.

.. req:: Direct Migration Of Update Dependents
   :id: REQ_UPDATE_CONTRACT_APPLY_MIGRATE
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   During Update application, ``Developer`` shall migrate affected checks,
   parsers, and workflows directly, treating any compatibility shim as an
   exception requiring an explicit decision.

.. vc:: Update migrates dependents directly without unapproved shims
   :id: VC_UPDATE_CONTRACT_APPLY_MIGRATE_MIGRATES_DEPENDENTS
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_APPLY_MIGRATE

   Inspecting changed checks, parsers, and workflows confirms direct migration
   with explicit recorded decisions for any compatibility shim.

.. req:: Preserve Historical Contract And Release Records
   :id: REQ_UPDATE_CONTRACT_APPLY_HISTORY
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   During Update application, ``Developer`` shall leave historical Contract and
   Release records untouched.

.. vc:: Historical records remain unchanged during Update
   :id: VC_UPDATE_CONTRACT_APPLY_HISTORY_UNCHANGED
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_APPLY_HISTORY

   ``git diff`` on historical Contract and Release record directories shows
   zero edits after applying the Update.

.. req:: Publish Verified Update Baseline
   :id: REQ_UPDATE_CONTRACT_VERIFY
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   When agreed Update checks pass, ``Quality`` shall record the exact target
   pin as the verified installed baseline.

.. vc:: Verified baseline updates only after checks succeed
   :id: VC_UPDATE_CONTRACT_VERIFIED_BASELINE
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_VERIFY

   The installed baseline records the verified target pin only after agreed
   checks succeed; any failing check leaves it unverified.

.. req:: Separate Inherited Failures From Update Regressions
   :id: REQ_UPDATE_CONTRACT_VERIFY_INHERITED
   :status: approved
   :implements: US_CONTRACT_DOCUMENTS

   When a failure occurs during Update verification, ``Quality`` shall classify
   failures reproduced on the exact update branch base under comparable
   conditions separately (routing them to ``Project Manager``) from update
   regressions and unresolved unconfirmed failures.

.. vc:: Inherited failures are reproduced on base under comparable conditions
   :id: VC_UPDATE_CONTRACT_VERIFY_INHERITED_FAILURES_REPRODUCED
   :status: approved
   :verifies: REQ_UPDATE_CONTRACT_VERIFY_INHERITED

   Verification classifies a failure as inherited only when reproduced on the
   exact branch base under comparable conditions (routed to
   ``Project Manager``); a base run under different conditions remains
   unconfirmed rather than inherited.
