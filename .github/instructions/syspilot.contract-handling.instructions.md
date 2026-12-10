---
description: "Governs Contract responsibility, committed handoffs, consultation, and blocker escalation for every Syspilot actor."
applyTo: "**"
---
# Contract Handling

`Current responsibility` is temporary authority to maintain the Contract instance; durable artifact ownership does not change.

## Handoff

- **HANDOFF** (via `SEND`) — when your work is done, pick the next included artifact owner who can progress the Contract. Update status, artifact evidence and `Current responsibility`, and commit the Contract with its related artifacts as one consistent state before sending. This accepts a brief notification gap to keep a single writer and consistent state. The message names the Contract path and the commit; the completed outcome is the last Handover-log line and the remaining work is in the open rows. Keep notes and messages short: facts and decisions, no recited evidence, no instruction to a receiver who owns the next artifact. Consider updating your context.md per the memory instructions.
- **ACK** (via `RESPOND`) — before starting work from a HANDOFF, re-read your own `context.md`, public role card and the Contract instance, plus the Part 1 process document named in its `Process` header field when present. Verify that the named commit's Contract header states `Current responsibility` as yourself, then RESPOND with ACK. If it differs, escalate the discrepancy instead.

## Consultation

- **CONSULT** (via `SEND`) — ask another actor for advice or review at any time, marked as a consultation. It never transfers `Current responsibility`; the consulting actor stays read-only for the Contract and versioned work artifacts.
- **CONSULTRESPOND** (via `RESPOND`) — return your answer or findings to the asker. It does not transfer `Current responsibility`.

Questions and escalation do not transfer `Current responsibility`. When no included artifact owner can progress the Contract, record an actionable blocker and escalate.
