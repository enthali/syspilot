# Design Review Before Code: Letting the Developer Ask "What Can We Drop?"

**Topic:** Adding one short simplicity round before implementation, a Round-3 look-back when reviews stall, and keeping resolved findings visible

## Versions

| Component | Version |
|-----------|---------|
| syspilot | 0.14.0 |
| Jarvis | 0.45.x |

---

## The Situation

Architects design carefully, and Developers implement faithfully. That leaves an
awkward gap: once a design looks complete on paper, nobody has a dedicated moment
to ask *"Wait — do we actually need all of this?"*

By the time a review catches unnecessary complexity, the code, tests, and docs
are already written. Simplifying then feels like throwing away finished work.

## What I Tried

I added three small rules to the Change Contract and tried them live across
four Syspilot Changes and six Jarvis Changes in a single day:

1. **One-round `Design Review` before `Implementation`.** The Developer looks
   at the finished design and proposes up to three simpler alternatives — each
   saying explicitly *what it drops* — or writes `none`. The Architect accepts
   or rejects each with a reason. As a narrow exception, the Architect checks
   this Goal rather than Quality.
2. **Round-3 `Look-back`.** If findings are still open in review round 3,
   Quality stops and asks a fresh subagent: *What is the actual problem? Do we
   know the root cause? Is there a simpler way, including dropping a part?*
3. **Retained findings (`resolved @ <sha>`).** Resolved review findings stay in
   the Contract instead of disappearing, because squash integration does not
   reliably preserve the working-branch commits cited in a review.

## What It Actually Brought

In **Syspilot** (four Changes, nine suggestions: eight accepted, one rejected):

- **Generic Migration improvements (`#67`, `#68`, `#69`):** collapsed an
  unnecessary `--kind ack` alias into `--kind handoff` (identical checks) and
  treated `<sha>` as the sole required evidence pointer instead of parsing
  free-form `## Records` tables. Rejected dropping `--base <git-ref>`, keeping
  direct CLI usability.
- **Setup fixes:** folded `Research@Lab` into the existing Actor-creation
  sentence instead of adding a duplicate verification paragraph, and stated a
  legacy tool alias once instead of repeating it.
- **Two Changes (`handoff-positive-example` and `promote-change-review-rules`):**
  dropped brittle prose-wording test assertions in favor of existing structural
  and byte-equality checks, and cleaned out stale prototype wording.
- **One honest catch:** in `handoff-positive-example`, the Design Review
  dropped the `HANDOFF:` prefix — and after validation I reopened the Change to
  keep it. Simplification is great, as long as you actually read what gets
  dropped.

In **Jarvis** (six live Changes: two accepted, four rejected, three `none`):

- Dropped a single-importer constant (`DEFAULT_ACTOR_NAME`) and edited an
  existing line in place instead of duplicating an acceptance criterion.
- Surfaced trade-offs *before* implementation on four rejected suggestions.
- Even the `none` rounds paid off: one caught an unconditional
  `filterInput.focus()` focus-steal bug along the way, and another confirmed the
  new API surface was already minimal.

The biggest effect was quieter than the table counts: **knowing a simplicity
check is coming makes Architects design simpler upfront.**

## When the Round-3 Look-Back Fired

Twice on day one — and both times it changed the shape of the work:

- In Syspilot's generic Migration Contract check, rounds 1–2 kept chasing
  individual malformed-input symptoms. The fresh look-back named the common root
  cause: the checker was interpreting values before establishing which template
  location was authoritative. Scoping `Current responsibility` to the preamble
  and rejecting duplicate headers fixed the class of bugs without building a
  Markdown parser.
- In Jarvis's Calendar Write work, the look-back pushed me to go even simpler
  than the subagent suggested and drop **Undo** completely for the first slice
  — cutting an entire module, stack, and eviction chain before shipping.

## What to Watch Out For

**Read the "Drops" column closely.** A suggestion can look cleaner and still
drop something you actually care about (like the `HANDOFF:` prefix). That is
why the column exists.

**`none` is a good result.** The goal is not to invent three suggestions to fill
a quota; it is to confirm that nothing obvious can go.

**Keep the look-back conditional.** Triggering it only when findings are still
open in round 3 keeps smooth Changes fast and kicks in exactly when a review
starts spiraling.

## The Payoff

Smaller diffs, fewer brittle tests, and hard trade-offs decided *before* code
exists. Retained `resolved @ <sha>` findings made multi-round reviews readable
inside the Contract itself, even after squash merging. That was enough evidence
to promote all three rules into `v0.14.0`.
