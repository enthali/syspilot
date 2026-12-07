---
name: syspilot.migration-map
description: >
  Order of migration batches and a work manifest, computed from an edge list with prerequisites first,
  cycles as batches, group cycles reported apart; status of the manifest from
  disk and the none, scaffold and support rows. Standard library only.
  USE FOR: phases 2 and 4 of a Migration Contract.
requirements: [SYSP_REQ_MIGRATION_MAP]
---

# Migration Map

The script computes the migration order and the work manifest of a [Migration Contract](../../../docs/Example%20Contracts/migration.md) from an edge list. The result is the same for every language and the same bytes for the same input.

It does not extract edges from source code. That depends on the language, so each migration writes its own extraction (imports, include directives, build files), covers in-repo files only, and has it checked by two separate reviewers before the map is used.

## Order

```
python .github/skills/syspilot.migration-map/scripts/migration_map.py order --edges edges.tsv --out migration/depmap [--nodes nodes.txt] [--groups groups.tsv]
```

`--out` is a directory. The command creates it and writes `order.txt` and `cycles.txt` inside; a file name such as `order.txt` makes a folder of that name.

- `edges.tsv` has the header `from` and `to`; a row means that `from` depends on `to`. Duplicate rows count once; an edge from a path to itself is ignored.
- `--nodes` lists one path per line, so files without edges are in the order. With it, an edge that names an unlisted path is an error.
- `order.txt` lists the batches, each on its own line with its paths separated by tabs; whatever a batch needs comes earlier. A batch is a strongly connected component, so a cycle is one batch. Independent batches are ordered by their first path.
- `cycles.txt` lists the batches of more than one path.
- `--groups` is a tab-separated list of `path` and `group` that covers every node. It adds `group-cycles.txt`: cycles between groups, ignoring edges inside a group.

## Manifest

```
python .github/skills/syspilot.migration-map/scripts/migration_map.py manifest --order migration/depmap/order.txt --out migration/manifest.tsv --sub 'src/=lib/' --sub '.py=.ts'
```

It writes `source` and `target` rows in the order of `order.txt`. Every `--sub OLD=NEW` option replaces text literally, one option after the next in the order typed; the options together express the naming rules of the rulebook. Python sources need two rules in this order: the folder rule, then the suffix rule `.py=.rs`; one rule alone leaves the old suffix on the target. It refuses to write when a target equals its source.

## Mark

```
python .github/skills/syspilot.migration-map/scripts/migration_map.py mark --manifest migration/manifest.tsv [--none SOURCE ...] [--scaffold TARGET ...] [--support TARGET ...]
```

Each of `--none`, `--scaffold` and `--support` is given at most once and takes one or more values (`--scaffold A B`); repeating the flag is an error.

`--none` sets the target of each listed unit row to `none` (a row that already has `none` stays). `--scaffold` and `--support` append one row each after the last row, with `scaffold` or `support` in the `source` column and the path in `target`. A duplicate is any manifest row or earlier row of the same call with the same target, whatever its `source`. `scaffold` and `support` are reserved source values; a `--none` source must be the source of exactly one row that is not scaffold or support. A target is a relative path with `/`; an empty path, an absolute path or a path with a `..` segment is an error, for `mark` and for `status`. It needs at least one option and applies all of them or none. The reason for each `none` row still goes into the Deviation Log by hand.

## Status

```
python .github/skills/syspilot.migration-map/scripts/migration_map.py status --manifest migration/manifest.tsv --root DIR
```

It prints `done N`, `missing M` and one line `missing<TAB>TARGET` per missing target in manifest order. When a target is an empty file, it also prints `empty E` and one line `empty<TAB>TARGET` per such target, after the missing lines; these two kinds of line stay out when no target is empty. A row with target `none` is done; any other row is done when its target resolves under `DIR` to a regular file that is not empty (a directory does not count, and an empty file is not done). `status` reads existence and size only, so it alone does not support Gate 5. Scaffold and support rows count like unit rows. Exit status 0 for any report, also when files are missing.

## Confirmation lines

On success `order`, `manifest` and `mark` print one line to standard output: `wrote OUT: N batches`, `wrote OUT: N units` and `wrote MANIFEST: A none, B appended`. `status` prints its report only.

## Failures

A missing input, a row without two columns, a missing header, a node missing from `--groups`, an unlisted edge node with `--nodes`, or a `--sub` without `=` or with an empty left side, and for `mark` a `--none` source that is no unit row, an appended row that already exists, an empty path or a call with no option: exit status 1, a message on standard error, and no output file (`mark` leaves the manifest unchanged).
