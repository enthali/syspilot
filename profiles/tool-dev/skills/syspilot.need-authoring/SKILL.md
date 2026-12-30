---
name: syspilot.need-authoring
group: authoring
description: >
  Concise authoring rules and self-checks for every content Need type in the
  tool-dev ontology (story, req, design, ac, vc, doc). Keeps specifications
  short, atomic, and reviewable. USE FOR: authoring, updating, or reviewing
  Sphinx-Needs specifications.
requirements: [REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING]
---

# Need Authoring

Concise authoring rules for every content Need type in the target project's
active ontology configuration (typically bound through `needs_from_toml` in
`docs/conf.py` and discovered via `syspilot.ontology`, or a preserved inline
`docs/conf.py` / other supported configuration without requiring
`needs_from_toml`). The active project ontology is distinct from the shipped
`profiles/tool-dev/ontology/ontology.toml` source template, which Setup
installs under `docs/<Project name> Ontology/` only when no ontology exists.
The ontology fixes graph shape; this skill keeps each Need short, atomic, and
reviewable.

When touching existing Needs, you may clean them up directly to satisfy these
rules. When reviewing, Quality applies these rules to new and changed Needs
without blocking unchanged legacy Needs. Whenever a custom ontology adds a new
Need type, add a matching writing rule below.

## General Check: MECE

Before applying the type-specific rules below, check comparable Needs within
their defined scope for **Mutually Exclusive, Collectively Exhaustive**
coverage:

- **No overlap:** each obligation or behavior belongs to one Need without
  contradicting or duplicating a peer.
- **No gaps:** together, the peer set covers the intended scope with no missing
  case or unowned boundary.

## `story` (`US_`)

- **Pattern:** `As a <role>, I want <capability>, so that <value>.`
- **Link:** `:tracked_by:` to its parent `area`.
- **Self-checks** (inspired by agile INVEST; concise original wording):
  - **Independent:** Can it be planned and delivered as independently as
    possible?
  - **Negotiable:** Does it leave room to choose the best solution instead of
    prescribing implementation?
  - **Valuable:** Does the `so that` clause name real user or operator value?
  - **Estimable / Bounded:** Is the boundary clear enough to scope and size?
  - **Small:** Can it be delivered in one Change?
  - **Testable:** Can acceptance criteria prove it?

## `req` (`REQ_`)

- **Pattern:** Use EARS phrasing with one atomic obligation per Need:
  - Ubiquitous: `<System> shall <response>.`
  - Event-driven: `When <trigger>, <system> shall <response>.`
  - State-driven: `While <state>, <system> shall <response>.`
  - Unwanted behavior: `If <condition>, then <system> shall <response>.`
  - Optional feature: `Where <feature>, <system> shall <response>.`
- **Link:** `:implements:` to its `story`; optional `:realized_by:` pointing to
  the implementing file or artifact.
- **Atomicity:** Give each independently failable obligation its own `req`
  Need, even when one `shall` governs multiple clauses or list items. A single
  obligation may reference a fixed structure through `:realized_by:` or a
  compact optional `design` when that reference describes the obligation rather
  than hiding separate ones.
- **Separation:** Keep rationale, background, and trade-offs outside the
  normative `shall` statement (in the Contract ADR/DDR or a short separate
  paragraph).
- **Review check (Quality):** Reject any new or changed `req` where one `shall`
  governs multiple clauses or list items that can pass or fail independently;
  accept a single obligation referencing a fixed structure via `:realized_by:`
  or a compact optional `design`.

## `design` (`DES_`) — Optional

- `design` is **optional**. The minimal chain
  `root <- area <- story <- req <- vc` stays closed without it.
- Add a `design` only when the *how* carries its own structure or decision
  (states, flow, interface, format, invariant, or pattern).
- **Link:** `:details:` to its `req`; use `:realized_by:` instead of copying
  code.
- **Format:** Lead with a small diagram (`<= ~12` nodes) or a compact table
  before prose. Match the renderer to the project stack (hand-written SVG
  without Node; self-hosted Mermaid where Node is available). Keep rationale to
  1–2 sentences.
- **Verifiability:** Include at least one testable edge or invariant for a `vc`.
- **Self-checks:**
  1. Could a Developer go wrong without this `design`?
  2. Does it repeat the `req` or code?
  3. Is the core graspable in 30 seconds?

## `ac` (`AC_`)

- **Pattern:** Concise `Given <context>, when <action>, then <observable outcome>.`
- **Link:** `:validates:` to its `story`.
- **Placement:** Put each new or changed `ac` in the contiguous `ac` block
  immediately after the `story` named by `:validates:` (first listed when
  multiple). Correctly colocated unchanged `ac` Needs for that same `story`
  belong to the block; unchanged legacy `ac` Needs outside it remain
  non-blocking.
- **Focus:** Human-judged, user-facing acceptance check — one behavior per `ac`.
- **Review check (Quality):** Reject any new or changed `ac` separated from its
  target `story`'s contiguous `ac` block by a different Need or section, or
  placed next to a different `story`, despite a valid `:validates:` link.
  Accept a mixed block where an unchanged `ac` for that same `story` sits
  between the `story` and the new or changed `ac`, and do not block on
  unchanged legacy `ac` Needs elsewhere.

## `vc` (`VC_`)

- **Pattern:** One falsifiable, testable verification assertion naming the exact
  observable condition and failure boundary.
- **Link:** `:verifies:` to its `req` or `design`.
- **Placement:** Put each new or changed `vc` in the contiguous `vc` block
  immediately after the `req` or `design` named by `:verifies:` (first listed
  when multiple). Correctly colocated unchanged `vc` Needs for that same parent
  belong to the block; unchanged legacy `vc` Needs outside it remain
  non-blocking.
- **Focus:** Executable or inspectable proof — never restate the `req` prose
  without saying how it is verified.
- **Review check (Quality):** Reject any new or changed `vc` separated from its
  target parent's contiguous `vc` block by a different Need or section, or
  placed next to a different parent, despite a valid `:verifies:` link. Accept
  a mixed block where an unchanged `vc` for that same parent sits between the
  parent and the new or changed `vc`, and do not block on unchanged legacy `vc`
  Needs elsewhere.

## `doc` (`DOC_`)

- **Pattern:** Short pointer Need naming the user-facing documentation surface.
- **Links:** `:realized_by:` pointing to the file (or file/section) and
  `:includes:` listing the covered `req` IDs.
- **Boundary:** Do not duplicate guide prose inside the `doc` Need; the realized
  document carries no Needs markup.
