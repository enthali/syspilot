# Contract Documents

A Contract is durable shared state for a goal-driven agreement. It defines
what must become true, not how Actors work.

`model-considerations.md` is the compactness and tone reference. Individual
Contract kinds reference this document in their opening line.

## Definitions

- **Goal:** a row in `## Goals` with
  `Goal | Owner | Oracle | Checked by | Status` that produces its own result:
  an artifact, a changed state, or a decision. Checking that result is its
  **Oracle** (the inspectable condition proving it) and **Checked by** (the
  actor checking it), not a further row. **Owner** is the actor delivering it.
- **Status:** `open`; `done @ <sha>` by Owner; `checked @ <sha>` by Checked by;
  `reopened` by Checked by or a blocked downstream Actor with a reason in
  `## Records`; or reasoned `n/a` in the row.
- **Records:** replace-in-place durable facts and evidence needed for Oracles;
  resolved findings are an explicit exception retained in
  `### Findings & Final Approval`. Git preserves history. Only
  `## Handover log` is append-only.
- **Handover log:** `Date-Time | From Actor | To Actor | Note`; the committed
  `Current responsibility` header remains authoritative.
- **Administrative closure:** a terminal PM-owned `Closure` Goal may use
  `Checked by: —` and completes with `done @ <sha>` only after all prior
  active Goals are `checked @ <sha>`.
- **Two-part Contract:** Part 1 defines domain terms and a Part 2 template.
  Part 2 uses `**Definitions:**`, `## Handover log`,
  `## Intent`, `## Goals`, and `## Records`.

## Intent

State the shared outcome once, immediately before `## Goals`, using only
`**Intent:**` and `**Oracle:**`. Intent explains what the actors aim to
achieve together and the observable condition proving it; it is neither a Goal
nor evidence.

## Goals

Every Contract has one `## Goals` table as the sole ownership statement. Only
Owner sets `done`; only Checked by sets `checked`; Checked by or a blocked
downstream Actor may set `reopened`. Scope widening reopens affected Goals.
After `done @ <sha>`, the Owner hands off directly to `Checked by` (even if that
actor owns no Goal). Requesting a User check presents the Contract in that step. A Contract closes
when every non-`n/a` Goal with an assigned checker is `checked @ <sha>` and
each administrative closure Goal (`Checked by: —`) is `done @ <sha>` with
traceable closure evidence in Records.

## Records

Records contain only current durable state: intent, blockers, findings,
decisions, verification, and otherwise untracked Oracle evidence. Replace stale
facts; do not duplicate workflow prose.

Quality-checked Contracts use one `### Findings & Final Approval` table with
`Round | Severity | Goal | Owner | Finding or approval | Commit`. Severity is
`blocker | major | minor`, or `—` for `No findings` / final approval. Resolved
findings stay in the table marked `resolved @ <sha>` in their existing row (no
new column), where `<sha>` is the commit on the working branch that resolves
the finding (not the re-check commit), because squash integration does not
reliably preserve cited commits. Quality stops after five unresolved review
rounds and escalates to Project Manager and User. Release Contract product
defects abort and escalate immediately.

## Definitions Boundary

Multiple Goals share one responsibility, release, validation, and integration
boundary. Operation and collaboration modes belong to the individual Contract,
not this method. Single-run Setup Contracts stay one document. Phase 2 legacy
Contracts may temporarily retain `Process:` until migrated.
