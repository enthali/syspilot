---
name: syspilot.needs-check
group: verification
description: >
  Optional read-only oracle skill that compares Sphinx-Needs changed on a
  feature branch against the active Change Contract. Reads the active ontology
  dynamically from docs/conf.py, validates exact and PREFIX_* wildcard Impact
  references, enforces type-to-status rules, and supports after-validation and
  verification-only target modes. USE FOR: checking Change Contract Need
  consistency before merge.
---

# Needs-Check Oracle

Read-only verification skill that checks whether Sphinx-Needs changed on a
feature branch agree with the active Change Contract.

## Tool

Run `syspilot.needs-check/scripts/check_contract_needs.py --help` for the
complete CLI. Resolve the skill directory below to the configured
`<jarvis-actors-folder>/skills/` location.

```powershell
$skill = "<jarvis-actors-folder>/skills/syspilot.needs-check"
python "$skill/scripts/check_contract_needs.py" --mode after-validation
python "$skill/scripts/check_contract_needs.py" --mode verification-only
```

With prebuilt `needs.json` snapshots (skips Git worktrees and Sphinx builds):

```powershell
python "$skill/scripts/check_contract_needs.py" `
  --contract docs/changes/my-change.md `
  --base-needs path/to/base-needs.json `
  --head-needs path/to/head-needs.json `
  --ontology path/to/ontology.toml `
  --mode after-validation
```

## Inputs and Defaults

- Target repository root: current working directory (override with `--project-root <path>`).
- `--contract <path>`: defaults to `docs/changes/<name>.md` when the current branch is `feature/<name>`. Required when `--base-needs` and `--head-needs` are supplied.
- `--base <ref>`: base Git ref to compare against (default: `development`).
- `--mode {after-validation,verification-only}`: target check mode (default: `after-validation`).
- `--ontology <path>`: active ontology TOML. Defaults to the static literal `needs_from_toml` string in `docs/conf.py`, resolved relative to that file without executing configuration.
- `--base-needs <path>` / `--head-needs <path>`: paired prebuilt `needs.json` files (must be passed together with `--contract`).

The script uses the Python standard library only. When prebuilt `--base-needs` / `--head-needs` files are supplied, it skips Git worktrees and Sphinx builds (no `uv` required). Otherwise, it invokes `git` and `uv run sphinx-build` only (no bare `sphinx-build` fallback) for both head and base snapshots, building into temporary directories so the caller's checkout stays untouched and reporting `uv`'s exit code and output on failure. It reads both modern (`[needs.fields.status.schema]` / `[needs.links.*]`) and legacy (`[[needs.statuses]]` / `[[needs.extra_links]]` / `extra_options`) ontology keys, emitting deprecation warnings to `stderr` only.

## Checks

Changed Needs are IDs new in `head` or whose `status` or `content` differs from `base` (link-only changes are ignored). Need IDs match the active ontology when they start with a declared type `prefix` or contain a segment-bounded `_<prefix>` (no hardcoded project namespace). Non-object Need records and unavailable explicitly declared `current_version` values in `needs.json` fail with exit code `2`.

- **Impact references and coverage (both modes):** the first column (`Artifact or Need`) of the `### Impact` Markdown table is the authoritative source of Impact references (prose outside the table and non-first columns are ignored; trailing sentence punctuation is handled). Exact uppercase Need IDs must exist in `base | head` (distinguishing an unknown ontology prefix from a missing Need ID). Wildcard family tokens ending in `*` must match a declared ontology prefix (leading or segment-bounded `_<prefix>`) and match at least one Need ID in `base | head`. Every changed Need ID in `head` must be covered by an exact ID or matching wildcard in the first column of the `### Impact` table.
- **Type-to-status mapping (both modes):** changed `story`, `req`, `design` (and `spec` when present in a custom ontology) require status `implemented` or `verified`. Changed `ac` and `vc` require status `verified` when named in any `### Verification` row (matched by the same segment-aware prefix rule or exact membership in `base | head`), or `approved` otherwise. Structural/document types (`root`, `area`, `doc`) and unmapped custom types are checked for Impact existence and coverage only.
- **Target mode `after-validation` (default):** unless the `User Validation` row in `## Goals` is waived (`n/a (<reason>)` with a non-empty reason and no nested parentheses; bare `n/a`, empty `n/a ()`, and nested parentheses are rejected), every changed `story` must be named in a `User`-owned `### Verification` row, and every changed `story` or `ac` named in a `User`-owned row must have an `Outcome` starting with `accepted` (case-insensitive) plus `User Validation` status `checked @ <sha>` (7 to 40 lowercase hex characters).
- **Target mode `verification-only`:** keeps Impact, wildcard, type-to-status, and Verification-row `ac`/`vc` checks without requiring `User`-owned rows for changed stories, `accepted` outcomes, or `checked @ <sha>` on `User Validation`.

## Exit Codes

- `0`: all checks passed.
- `1`: one or more rule violations (sorted `<ID>: <rule>: <detail>` lines on `stdout`).
- `2`: check could not run (diagnostics on `stderr`).

## Verification

Release QA is maintained in Syspilot's repository test suite, outside the installed skill folder.
