---
name: syspilot.root-cause
description: >
  Add a pre-Implementation Root Cause Goal and open-length Why-chain table
  (ending with "Why wasn't it noticed earlier?") to bug-fix Change Contracts
  so root causes are verified with a failing reproduction before coding.
  USE FOR: bug-fix Change Contracts where the underlying cause is not yet
  proven by verified causal evidence.
requirements: [REQ_TD_ROOT_CAUSE_SKILL, REQ_GEN_ROOT_CAUSE_SKILL]
---

# Root Cause Analysis

Verify the root cause of a bug (including why it went unnoticed earlier) with a
failing reproduction **before** implementing a fix.

## When to Use (and When to Skip)

- **Use** when initializing or working on a bug-fix Change Contract whose
  underlying cause is not yet proven by verified causal evidence. A
  reproducible symptom whose underlying cause remains unresolved **still opens**
  the `Root Cause` Goal.
- **Skip setup** only when the **cause itself** is already proven by verified
  causal evidence (for example, a small localized fix with the fault directly
  verified). Skipping the `Root Cause` Goal and table never waives the
  Contract's pre-fix reproduction evidence gate.

## Contract Setup (`Project Manager`)

Add these two elements to the bug-fix Change Contract before release:

1. One `Root Cause` row in `## Goals`, placed **before `Implementation`** and
   `Checked by: User`:

   ```markdown
   | **Root Cause** | {Architect or Developer} | Causal chain traced with verified evidence to the root cause (or labeled `unverified upstream boundary` with the exact gap and explicit `User` containment sign-off, without marking the cause verified) plus row `D` ("Why wasn't it noticed earlier?"); causal chain and proposed fix (or justified containment) presented in plain chat text; failing repro precedes each fix; explicit `User` go precedes coding. | User | open |
   ```

2. One open-length `### Root Cause Analysis` table under `## Records` (above
   `### Verification`). Add or remove numbered rows as needed — stop at the real
   cause, never pad — and keep row `D` at the end:

   ```markdown
   ### Root Cause Analysis

   | # | Why? | Verified answer | Evidence |
   |---|---|---|---|
   | 1 | Why did the observed symptom happen? | | |
   | 2 | Why did (1) happen? | | |
   | 3 | Why did (2) happen? (add rows until the root cause or upstream boundary is reached) | | |
   | D | Why wasn't it noticed earlier? | | |
   ```

At Contract release, confirm the Goal owner (`Architect` for
architecture/protocol/host-boundary bugs; `Developer` for localized
code/runtime bugs).

## Execution Gates (`Architect` / `Developer`)

1. **Plain-chat review and explicit `User` go (before coding):** present the
   completed causal chain and proposed fix in **plain chat text** (not an
   `ask_user` form) so the User can rethink, challenge the diagnosis, and state
   what counts as an acceptable fix. Wait for explicit `User` approval before
   coding begins; no response or rejection leaves `Implementation` blocked.
2. **Failing reproduction before each fix:** produce a failing reproduction
   before implementing each fix. If no local reproduction exists, record the
   live evidence and mark the reproduction `not run` — marking it `not run`
   does **not** prove the cause or authorize coding, and fixing remains blocked
   (neither `not run` nor PM-only approval waives this gate).
3. **Unverified upstream boundary:** if the Why-chain stops at a host or
   external system without direct verification, do **not** mark it as the root
   cause. Either verify the host/API contract directly or label the row
   `unverified upstream boundary` with the exact gap. Any workaround-only fix
   remains blocked unless the `User` explicitly signs off (routed by
   `Project Manager`; PM-only approval is insufficient). That approval
   authorizes **containment only** — it does not prove or mark the cause
   verified and does not replace the separate explicit `User` go before coding.
