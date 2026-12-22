Update Contract
===============

.. req:: Reviewed Profile Update
   :id: SYSP_REQ_UPDATE_CONTRACT
   :status: approved
   :implements: SYSP_US_CONTRACT_DOCUMENTS
   :specializes: SYSP_REQ_CONTRACT_TWO_PART
   :realized_by: profiles/tool-dev/contracts/update.md, profiles/generic/contracts/update.md

   Syspilot's shipped profiles shall each own a separate, two-part Update
   Contract for an installed project. They share the method below, not a
   runtime template dependency. An independently maintained profile decides
   whether to provide an Update Contract and how to maintain it.

   Project Manager owns the Update Contract. Its Goals and Records expose:

   - **First Update governing references:** Use the installed Definitions and
     Contract Documents method when both local files exist. If either local
     ``update.md`` or ``contract-documents.md`` is missing, the User may
     explicitly approve both files from the corresponding profile at the
     same trusted target repository, tag and resolved commit as read-only
     governing references. Record that pin, both repository-relative source
     paths and the approval in the Update instance. Its ``Definitions``
     pointer identifies either the installed ``docs/<Project name>
     Contracts/update.md`` path or this recorded binding, so both files can
     be read directly from the pinned commit object without installing them
     in the target checkout. If either file is absent at the pinned target,
     stop; neither a different release nor a different profile is an implicit
     fallback. Approval of the binding does not authorize installing or
     replacing either file or changing the project registry; those edits
     require Delta and Pin Check approval.
   - **Delta and Pin Check:** Before any target edits, Admin records the
     installed baseline, the target pin, and the complete delta for the
     recorded profile. Use the configured trusted repository (never a
     convenient local sibling checkout) for both the installed profile and
     the target's corresponding profile; an untagged target pin requires
     explicit User approval, records an empty tag alongside the exact
     40-character commit, and verifies which branch or ref contains it. Read
     baseline sources and pinned governing references from their commit
     objects, never from an unchecked working tree. Scope the delta from
     ``git diff --stat <baseline> <target> -- profiles/<id>``, summarizing
     non-profile changes in one line. Account for each installed artifact and
     each target addition (installed, package-only, intentionally omitted, or
     ``project-owned equivalent`` with a short behavior comparison), plus
     affected tests, parsers, and workflows. Group unchanged-upstream items
     with retained local deviations where practical. Missing old upstream
     evidence is uncertainty, not proof that a file is unmodified. Upstream
     changes to User-owned parameters (such as ``Min Index`` in
     ``model-considerations.md``) always require an explicit User decision,
     never a default 1:1 adoption. Admin walks the User through every
     non-mechanical decision in chat with background, diff context,
     implications, and a clear recommendation (one by one when several
     exist), and records the User's decisions and deviation reasons per row.
     ``Delta and Pin Check`` = ``checked @ <sha>`` by the User is the single
     authoritative approval gate before Admin hands off to Developer; a new
     deviation requires User approval before application.
   - **Apply Update:** Developer applies the approved decisions against the
     exact target, adopting shipped content unchanged by default, using any
     prescribed profile substitutions, and recording the reason for each
     approved deviation. Migrate dependent checks, parsers and workflows
     directly; a compatibility shim is an exception requiring an explicit
     decision. Historical Contract and Release records remain untouched.
   - **Verification and closure:** Quality checks the applied delta, updated
     dependents and revalidation evidence. Publish the exact target in the
     installed baseline as verified only after the agreed checks succeed.
     Suspected inherited failures are reproduced on the exact update branch
     base under comparable conditions, recorded separately from update
     regressions, and sent to Project Manager for disposition. An unconfirmed
     failure remains unresolved; neither attribution nor notification is a
     successful check.

.. vc:: Update plan precedes target edits and accounts for local decisions
   :id: SYSP_VC_UPDATE_CONTRACT_1
   :status: approved
   :verifies: SYSP_REQ_UPDATE_CONTRACT

   In a walkthrough with a project-local edit, a ``project-owned equivalent``,
   a missing old-source artifact, a User-owned parameter change, an untagged
   target pin, an upstream addition and a dependent layout check, the delta
   starts from the profile diff, summarizes non-profile changes in one line,
   reads baseline sources from commit objects, uses the configured trusted
   repository, and exposes each decision and the exact target. Admin walks
   the User through non-mechanical decisions in chat; target edits begin only
   after ``Delta and Pin Check`` is ``checked @ <sha>`` by the User, and the
   applied state agrees with the decisions and leaves archived records intact.

.. vc:: Update verifies the exact target and separates inherited failures
   :id: SYSP_VC_UPDATE_CONTRACT_2
   :status: approved
   :verifies: SYSP_REQ_UPDATE_CONTRACT

   The record distinguishes a failure reproduced on the exact branch base
   under comparable conditions from an update regression or unconfirmed
   failure, and routes the inherited failure to Project Manager. The verified
   target pin is recorded only after the agreed checks succeed.

.. vc:: First Update uses an approved pinned governing pair
   :id: SYSP_VC_UPDATE_CONTRACT_3
   :status: approved
   :verifies: SYSP_REQ_UPDATE_CONTRACT

   For both shipped profiles, a walkthrough with either local governing
   file missing shows that the Update can start from the approved read-only
   pair. The instance records one trusted target repository, tag, resolved
   commit, both source paths and explicit User approval. If either target
   file is absent or the binding lacks approval, the Update does not
   proceed. Binding approval leaves both governing files and the registry
   untouched until Delta and Pin Check is approved. A complete local pair
   continues to govern without the fallback.
