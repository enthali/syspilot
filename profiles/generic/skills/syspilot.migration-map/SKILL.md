---
name: syspilot.migration-map
description: >
  Deterministic dependency-wave planning, source-to-target manifest mapping,
  and target completion status for behavioral-oracle migrations.
requirements: [SYSP_REQ_PROFILE_GENERIC_MIGRATION_MAP]
---

# Migration Map

Run from the project root:

```
$skill = "<jarvis-actors-folder>/skills/syspilot.migration-map"
python "$skill/scripts/migration_map.py" <map-json> [--project-root <path>] [--format {markdown,json}] [--require-done]
```

`<map-json>` is a JSON object with a non-empty `units` list. Each unit requires
a unique `id`, `source`, and `target`; `deps` defaults to `[]`. `source` and
`target` accept one project-root-relative file path or a non-empty list of
paths.

The command reports deterministic Tarjan strongly connected components and
topological waves. Cyclic units remain in one lexically sorted component. Each
unit receives one disk status: `missing` when a target file is absent, `empty`
when every target exists but at least one has no non-whitespace bytes, or
`done` when every target has content. `ready` is true for unfinished units
whose external dependencies are all `done`.

Use `--format json` for automation or the default Markdown table for a
Migration Contract. The JSON object contains `project_root`, `summary`,
`batches`, and `manifest`. `--require-done` exits non-zero unless every unit is
`done`. Markdown table cells escape delimiters and line breaks so valid IDs and
paths cannot create extra columns or rows. Without `--project-root`, paths
resolve from `Path.cwd()`.

## Failure

The skill exits non-zero with a diagnostic on `stderr` for malformed JSON,
invalid or duplicate units and dependencies, missing source files, or paths
that are absolute or escape the project root.
