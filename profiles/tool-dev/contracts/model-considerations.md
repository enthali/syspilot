# Model Considerations

**Status:** current<br>
**Last reviewed:** 2026-11-20<br>
**Next monthly review:** 2026-12-20<br>
**Living location:** `docs/<Project name> Contracts/model-considerations.md`<br>
**Process owner:** Technical Writer<br>
**Current responsibility:** Technical Writer<br>
**Current blocker:** none<br>

This optional living Contract governs actor-model selection rationale and
monthly or offering-driven refresh for the Tool Development profile. It is
updated in place; Git retains prior revisions rather than creating per-refresh
instances. Recommendations are dated starting choices, not requirements or a
claim that one model fits every task.

## Process Definition

The monthly review, an offering change, or incomplete/stale evidence opens a
new cycle in this living document. Technical Writer alone sets this cycle's
header and recommendation row, while each later row remains under its recorded
owner. Refresh applicability and owner decisions are distinct: `Required when`
states whether a gate is applicable for the active date/proposal, while only
that row's owner writes its `Status`. Every changed-cycle decision cites the
committed `<date> @ <proposal-sha>`.

At cycle start, Technical Writer sets `Status` to `refreshing`, sets the
recommendations row to `evaluating (<date>)`, updates pricing and recommendation
evidence, and leaves the User and Admin rows untouched. Complete evidence with
no role-model change yields `no_change (<date>)`: Technical Writer records that
both later gates are `not_required for <date>`, sets the recommendation row to
`current (<date>; no_change)`, updates the dates, clears the blocker, and returns
the header to `current` without a handoff. Any `unset` or older proposal-scoped
value in a User/Admin row is historical state, not an active decision for the
date. Missing or stale evidence is `incomplete (<date>)`, not `no_change`; the
cycle remains open with a blocker and no gate writes or handoff.

When a model changes, Technical Writer records `changed (<date>)`, sets the
recommendations row to `proposed (<date>)`, commits the proposal with
`Status: refreshing`, `Current responsibility: User`, and a handover entry, and
opens the Contract for direct review. The User alone writes
`agreed (<date> @ <proposal-sha>)` or `rejected (<date> @ <proposal-sha>)` in
the Recommendation agreement row and transfers responsibility to Admin only
after agreement. An unset or older decision is unfulfilled for that exact
proposal, so prior agreement never authorizes alignment. Admin accepts only the
committed agreed proposal, updates applicable agent files, verifies next-session
selection, writes `complete (<date> @ <proposal-sha>)` in its own row, and hands
back to Technical Writer. Technical Writer then closes the cycle without
editing either gate row. A rejection makes the alignment row `not_required for
<proposal-sha>`, causes no Admin action, and returns responsibility to
Technical Writer.

## Handover Log

| Date | Time | From | To | Note |
|--|--|--|--|--|

## Artifacts, Ownership And Process Gates

| Artifact or gate | Required when | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Dated model recommendations and pricing rationale | every refresh | Technical Writer | `evaluating`, `incomplete`, `proposed`, or `current` status and complete refresh evidence identify the active date/proposal | current |
| Recommendation agreement | changed proposal; `not_required for <date>` after complete `no_change` evidence | User | User alone writes `agreed` or `rejected` with the exact `<date> @ <proposal-sha>`; older or unset state is historical and not a current decision | unset |
| Agent model-line alignment | User agreed the exact proposal; `not_required for <date>` after no change or rejection | Admin | Admin alone writes `complete` with the exact `<date> @ <proposal-sha>` after root/worktree `model:` readback | unset |

## Contract Rules

- **Handover log:** append one transition line in the same commit that changes
  `Current responsibility`; the header remains authoritative.
- **Scope change:** if a settled review changes scope, reopen affected rows and
  restore `Status` to `refreshing` until their evidence is current.
- **Single ownership:** the table above is the only ownership statement; section
  headings name no actor owner.
- **Present for User-owned gate:** when recommendation agreement is requested,
  open this Contract for the User in the same step.
- **Refresh before acknowledgement:** a receiver re-reads this Contract, the
  applicable role card, and `context.md`, then verifies the committed
  `Current responsibility` before ACK.

## Selection Principles

- **Cognitive and orchestration tier (`Min Index ~55–60`, `CR 10, CW 0`):**
  open-ended ambiguity, specification boundaries, shared process, and
  sustained tool use benefit from strong reasoning and zero cache-write cost.
- **Dissimilar review (`Min Index ~50`, `CR 10`):** Quality uses a vendor family
  distinct from specification, documentation, implementation, and test roles.
- **Structured execution tier (`Min Index ~50`, `CR 5, CW 0`):** settled
  implementation and verification favor low-cost capable code models.
- **Expository writing tier (`Min Index ~54–55`, `CR 7.5, CW 0`):** user-facing
  prose favors clear natural writing and fidelity to authoritative sources.
- **Bounded-task floor (`Min Index ~35`, `CR 1, CW 0`):** short helper runs
  prioritize low first-token and cache-write cost; escalate unresolved
  reasoning instead of retrying a cheap model.
- **Context discipline:** avoid long-context surcharges when the default
  context is sufficient.

`Min Index` is a soft re-mapping floor, not a qualification gate. The review
date controls the leaderboard observation and every effort span used here.

## Actor Model Mapping

| Actor | Min Index | Recommended Model (Index) | Task Profile, Fallback, and Rationale |
|---|---:|---|---|
| **Research** | ~60 *(task-dep.)* | `Gemini 4 Carbon` (**60**) | Open-ended investigation, external ecosystem research, and feasibility spikes; cheaper models may fit bounded lookups. |
| **Architect** | ~55 | `Gemini 4 Carbon` (**60**) | Specifications, architecture, ontology links, and traceable system boundaries; `Claude Sonnet 5.5` (**55**) is the capable alternative. |
| **Admin** | ~55 | `Gemini 4 Carbon` (**60**) | Infrastructure, tooling, process, and shared configuration with low token volume and broad impact. |
| **Project Manager** | ~55 | `Claude Sonnet 5.5` (**55**) | Responsive User dialogue, scoping, handoffs, and closure; `Gemini 4 Carbon` (**60**) is lower-cost when latency is less important. |
| **Quality** | ~50 | `GPT-6.2 Sol` (**57**) | Independent cross-family review of specification, implementation, and verification; fallback `GPT-6.1 Terra` (**51**). |
| **Technical Writer** | ~54–55 | `Gemini 4 Hydrogen` (**54**) | User-facing documentation, release notes, and documentation ownership mapping with strict source fidelity; fallbacks `Claude Sonnet 5.5` (**55**) or `Gemini 4 Carbon` (**60**). |
| **Developer** | ~50 | `MAI Code 2` *(n/a, `powerful`)* | Specification-driven implementation and unit verification across high diff volume; fallback `GPT-6.1 Terra` (**51**). |
| **Tester** | ~50 | `MAI Code 2` *(n/a, `powerful`)* | Adversarial requirement-based tests and repeated black-box execution; fallback `GPT-6.1 Terra` (**51**). |
| *Subagents (`explore` / `task`)* | ~35 | `MAI Code 2 Flash` *(n/a, `lightweight`)* | Short cold-cache helper runs (1–4 turns): read-only searches and build/test runners; fallback `Claude Haiku 5.5` (**36**). |

## Copilot Model Reference And Workload Cost

Rates are Copilot Credits per one million tokens from cached Copilot model
metadata on the `Last reviewed` date. Promotional rates below already include
the discount. The table uses Input descending, then AA Index descending.

| Model | GH Category | AA Index (Max) | Effort Span | Input | Output | Cache Read | Cache Write | Long-Context / Promo Note |
|---|---|---:|---:|---:|---:|---:|---:|---|
| GPT-6.2 Astra | `powerful` | 62 | 46–62 | 800 | 4000 | 40 | 1000 | 2× (`CR 80, CW 2000`) |
| Claude Opus 5.5 | `powerful` | 59 | 35–59 | 400 | 2000 | 20 | 500 | none |
| Gemini 4 Neon | `versatile` | 61 | 44–61 | 300 | 1500 | 15 | 0 | none |
| **Gemini 4 Carbon** | **`powerful`** | **60** | **54–60** | **200** | **1000** | **10** | **0** | **none** |
| **GPT-6.2 Sol** | **`powerful`** | **57** | **41–57** | **200** | **1000** | **10** | **250** | **2× (`CR 20, CW 500`)** |
| **Claude Sonnet 5.5** | **`versatile`** | **55** | **26–55** | **200** | **1000** | **10** | **250** | **none** |
| **Gemini 4 Hydrogen** | **`versatile`** | **54** | **27–54** | **150** | **750** | **7.5** | **0** | **none** |
| GPT-6.1 Terra *(fallback)* | `versatile` | 51 | 29–51 | 100 | 500 | 5 | 125 | 2× (`CR 10, CW 250`) |
| **MAI Code 2** | **`powerful`** | **n/a** | **–** | **100** | **500** | **5** | **0** | **none (50% promo until 2027-05-18 UTC; base In 200)** |
| Claude Haiku 5.5 *(fallback)* | `lightweight` | 36 | 19–36 | 10 | 50 | 1 | 12.5 | 5× (`CR 5, CW 62.5`) |
| GPT-6 Luna | `lightweight` | 28 | 9–28 | 10 | 50 | 1 | 12.5 | 2× (`CR 2, CW 25`) |
| **MAI Code 2 Flash** | **`lightweight`** | **n/a** | **–** | **10** | **50** | **1** | **0** | **none (50% promo until 2027-05-18 UTC; base In 20)** |

Exclude warning-flagged, deprecated, superseded, or unpriced routing models.
Do not halve promotional rates again. Calculate workload cost from observed
uncached-input, cache-read, cache-write, and output token buckets:

```text
credits = (uncached_input * input_rate
         + cache_read * cache_read_rate
         + cache_write * cache_write_rate
         + output * output_rate) / 1,000,000
```

## Monthly Refresh

1. **Read active Copilot pricing:** query VS Code's cached model metadata
   read-only, filter to Copilot vendor entries, retain the listed pricing and
   promo fields, and exclude warning, deprecated, superseded, and unpriced
   models. If data is incomplete, retain the stale dated table and report the
   missing evidence.
2. **Refresh benchmark and usage evidence:** inspect current benchmark scores,
   effort spans, release warnings, and project usage; leave unbenchmarked
   models as `n/a` and sort the table structurally.
3. **Re-map and hand off:** propose role changes from the refreshed table,
   record whether any recommendation changed, and obtain User agreement before
   handing changes to Admin. Admin updates applicable `.github/agents/*.agent.md`
   root and worktree actor files without changing settings, then verifies
   model selection on the next session start. A missing scheduler is recorded
   and replaced by a User-agreed manual reminder.

## Refresh Evidence

| Date | Inputs and pricing evidence | Benchmark and usage evidence | Recommendation disposition | Admin alignment |
|---|---|---|---|---|
| 2026-11-20 | Cached Copilot vendor metadata | Artificial Analysis leaderboard and project usage review | Baseline recommendations recorded | next refresh |

## Cycle Closure

Close a refresh by returning `Status` to `current`, updating `Last reviewed`,
recording the next review date, setting all required artifact/gate rows to
terminal states, clearing the blocker, and restoring `Current responsibility`
to Technical Writer. Unagreed recommendation changes remain pending and block
Admin alignment.

