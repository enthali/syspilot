---
name: syspilot.migration-map
description: >
  Deterministic dependency-wave planning, source-to-target manifest mapping,
  and target completion status for behavioral-oracle migrations.
requirements: [SYSP_REQ_GEN_PROFILE_GENERIC_MIGRATION_MAP]
---

# Migration Map

Run from the project root:

```
$skill = "<jarvis-actors-folder>/skills/syspilot.migration-map"
python "$skill/scripts/migration_map.py" <map-json> [--project-root <path>] [--format {markdown,json}] [--require-done]
```

`<map-json>` is a JSON object with a non-empty `units` list. Each unit requires
a unique `id`, `source`, and `target`; `deps` defaults to `[]`, and optional
`allow_empty` (string or string list, default `[]`) names target files
intentionally kept empty (for example `__init__.py`, `py.typed`, or
placeholders). `source`, `target`, and `allow_empty` accept project-root-relative
file paths; every `allow_empty` path must match a declared `target` of that
same unit with no duplicates or out-of-unit paths.

The command reports deterministic Tarjan strongly connected components and
topological waves. Cyclic units remain in one lexically sorted component. Each
unit receives one structural disk status: `missing` when a target file is absent
(even if listed in `allow_empty`), `empty` when every target exists but at least
one target not listed in `allow_empty` has no non-whitespace bytes, or `done`
when every target exists and either has non-whitespace bytes or is listed in
`allow_empty`. `ready` is true for unfinished units whose external dependencies
are all `done`. Structural completion is distinct from behavioral verification.

Use `--format json` for automation or the default Markdown table for a
Migration Contract. The JSON object contains `project_root`, `summary`,
`batches`, and `manifest` (including sorted `allow_empty` per unit).
`--require-done` exits non-zero unless every unit is `done`. Markdown table cells
escape delimiters and line breaks so valid IDs and paths cannot create extra
columns or rows. Without `--project-root`, paths resolve from `Path.cwd()`.

## Contract Handoff Check

Validate committed Migration Contract handoffs and Goal transitions before
dispatch:

```
python "$skill/scripts/check_migration_contract.py" <contract-md> [--project-root <path>] [--recipient <actor>] [--kind {handoff,consult}] [--previous <prev-contract-md> | --base <git-ref>]
```

- `--kind handoff` (default) covers both `HANDOFF` and `ACK`: verifies
  `**Current responsibility:**` matches `--recipient` (when supplied) and the
  last `## Handover log` row's `To Actor` (when rows exist).
- `--kind consult` performs no responsibility-transfer check.
- Validates `## Goals` status syntax (`open`, `reopened`, `n/a` with optional
  parenthesized reason, `done @ <7-40 hex sha>`, `checked @ <7-40 hex sha>` with
  a non-`—` checker). The commit `<sha>` is the sole required evidence pointer.
- When `--previous` or `--base` is supplied (mutually exclusive), transitioning
  a Goal to `checked @ <sha>` requires a preceding `done @ <sha>` (or prior
  `checked @ <sha>`) in the previous snapshot; `reopened` Goals remain valid.
- Exit codes: `0` pass, `1` rule violation (`stdout` names conflicting field and
  corrective action), `2` unreadable or malformed input (`stderr`).

## Failure

Both scripts exit non-zero with a diagnostic on `stderr` for unreadable or
malformed inputs (including invalid JSON, duplicate or unknown units and
dependencies, missing source files, out-of-unit or duplicate `allow_empty`
paths, absolute or `..`-escaping paths, missing `## Goals` columns, or failed
`--base` Git lookup).
