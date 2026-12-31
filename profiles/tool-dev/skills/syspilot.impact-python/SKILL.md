---
name: syspilot.impact-python
group: impact
description: >
  Ontology-driven impact analysis using built Sphinx-Needs data.
  Discovers candidate affected elements through standard, project-defined,
  incoming, and outgoing links. USE FOR: Contract scoping, relationship
  inspection, and evidence before specification or implementation changes.
---

# Impact Analysis

## Tool

Run the installed `syspilot.impact-python/scripts/get_need_links.py --help` for the complete CLI. Resolve the
skill directory below to the configured `<jarvis-actors-folder>/skills/` location.

```powershell
$skill = "<jarvis-actors-folder>/skills/syspilot.impact-python"
python "$skill/scripts/get_need_links.py" NEED_ID --direction both --depth 2
```

The default inputs are:

- active ontology: the literal `needs_from_toml` string in `docs/conf.py`, resolved relative to that configuration file;
- built per-ID Needs data: `docs/_build/html/needs_id/`.

The target repository defaults to the current working directory; use `--project-root <path>` when invoking the installed skill from elsewhere. Use `--ontology` or `--needs-dir` to override the derived inputs. Configuration is inspected without executing it; use `--ontology` when `needs_from_toml` is computed rather than a literal string. Missing or invalid bindings fail explicitly. The tool attempts a Sphinx HTML build when default Needs data is absent; use `--no-build` when the caller must control that prerequisite.

## Traversal

The tool reads every link option declared by the active ontology's `[needs.links.<option>]` (and legacy `[[needs.extra_links]]`, emitting a deprecation warning on `stderr` without affecting `stdout`). When Needs data is missing and `--no-build` is not passed, it builds exclusively via `uv run sphinx-build` with no bare `sphinx-build` fallback. It traverses each `<option>` and `<option>_back` field in addition to standard `links` and `links_back`, so customer-defined link types work without code changes.

- `--direction out` follows outgoing fields.
- `--direction in` follows incoming `*_back` fields.
- `--direction both` follows both.
- `--depth N` bounds traversal depth.
- `--flat` returns sorted unique linked IDs.
- `--simple` returns direct incoming and/or outgoing IDs plus metadata.
- `--typed` returns relationship pairs with `source`, `target`, `option`, direction, and discovery depth for analyzers such as Trace.
- Default output is a nested tree with cycle/repeated-node truncation.

Typed output is opt-in; without it, the existing nested, flat, and simple formats are unchanged. IDs reached through multiple link options are de-duplicated. Cycles do not recurse indefinitely.

## Contract Use

Run impact analysis from existing elements whose relationships can expose affected work. Query output supplies candidate scope and traceability evidence to the applicable Contract. The Contract records the disposition of each candidate and remains authoritative for included artifacts, responsibility, and scope decisions.

Do not treat an empty or failed query as authoritative evidence. The command exits non-zero for an unknown Need, missing or invalid ontology, missing built Needs data, or an unusable build prerequisite. Resolve the reported prerequisite before recording impact conclusions.

## Verification

Release QA is maintained in Syspilot's repository test suite, outside the installed skill folder.
