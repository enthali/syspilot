---
name: syspilot.parallel-change-integration
description: >
  Rebase, reverify, and integrate a parallel Change B into development after
  earlier Change A has moved the base.
requirements: [REQ_TD_PARALLEL_INTEGRATION_SKILL, REQ_GEN_PARALLEL_INTEGRATION_SKILL]
---

# Parallel Change Integration

1. **Compare base.** Integrate A normally. When Quality reports B ready,
   compare B's checked base SHA against current `development`; if unknown, ask
   Quality first. If it matches, go straight to step 3 (never skip the locked
   check).
2. **Return on moved base.** Without holding the integration lock, return B
   through its Contract with the target `development` SHA and instruct the crew:
   - Rebase B's local crew branch onto that SHA (do not merge or rewrite an
     already shared branch without coordination).
   - Immediately `reopen` affected active Goals and mark prior candidate
     evidence historical/invalid, preserving handover history and unaffected
     gates (e.g., `Intent & Release`).
   - Re-produce and re-check fresh evidence for every applicable B check (not
     only changed hunks), then follow normal Contract handoff order
     (Owner `done @ <new SHA>` before handoff; Checker `checked @ <new SHA>`
     after verification) and replace superseded active Verification pointers.
   - Verify affected accepted A outcomes (including indirect effects); a clean
     rebase or green build alone is not proof. Escalate any intended change to
     A's accepted outcome as a scope decision.
3. **Verify under lock.** For both unchanged-base and rebased paths, Quality
   records B's checked base SHA and checked candidate SHA in B's Contract.
   While holding the integration lock, verify the base still matches
   `development` and the candidate still matches B's branch tip aside from
   pure bookkeeping commits in B's own Contract (checked SHAs, handover
   entries, `Current responsibility`)—not deliverable edits or substantive
   Contract changes such as Intent or Oracle. On any mismatch, release the lock
   and return B for recheck.
