---
description: "Governs committed handoffs, Goal state, ACK, consultation, and blockers."
applyTo: "**"
---
# Contract Handling

- `Current responsibility` is temporary authority to maintain the Contract.
  Durable authority stays with each Goal's `Owner` and `Checked by`.
- Status: `open`; Owner sets `done @ <sha>`; Checked by sets
  `checked @ <sha>`; Checked by or a blocked downstream Actor may set
  `reopened` with a reason in `## Records`; use reasoned `n/a`.
- **HANDOFF (SEND):** commit status, evidence, records, owned work, and next
  responsibility as one state, then send only the Contract path and commit.
  After `done @ <sha>`, hand off directly to `Checked by` (even if it owns no
  Goal; request `User` checks in chat).
  Outcome is the last Handover-log line; remaining work is open Goals.
  Example (to the single Actor in `Current responsibility`): `HANDOFF: docs/changes/example.md at abc12345`
- **ACK (RESPOND):** re-read own `context.md`, role card, Contract, and named
  `Definitions` (`Process` for a Phase 2 legacy Contract); verify the named
  commit assigns you in `Current responsibility`. Otherwise escalate.
- **CONSULT (SEND) / CONSULTRESPOND (RESPOND):** transfer no responsibility and
  write no Contract or versioned artifact.
- When no included Owner can progress, record an actionable blocker and
  escalate. Questions and escalations transfer no responsibility.
- Prefer committed single-writer consistency over uninterrupted notification.
