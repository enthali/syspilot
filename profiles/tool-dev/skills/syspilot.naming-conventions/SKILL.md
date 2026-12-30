---
name: syspilot.naming-conventions
group: authoring
description: >
  Descriptive Need ID naming and area-prefix collision avoidance for
  Sphinx-Needs specifications. USE FOR: assigning new Need IDs or checking ID
  naming conventions.
requirements: [REQ_TD_NAMING_CONVENTIONS_SKILL]
---

# Naming Conventions

Descriptive Need IDs stay readable where they appear — in links, diffs, grep
output, and reviews — without forcing a lookup or implying false priority or
sequence.

## Principles and Active Ontology

1. **Read the active project ontology first.** Always take actual Need types,
   type prefixes, and typed link options from the target project's active
   ontology configuration — discovered via `syspilot.ontology` in standard
   `needs_from_toml` setups, or read directly from a preserved inline
   `docs/conf.py` / other supported configuration without requiring migration.
   The active project ontology is distinct from the shipped
   `profiles/tool-dev/ontology/ontology.toml` template.
2. **Separate build enforcement from convention.**
   - **Baseline ontology settings (build-checked when enabled):** in the
     baseline ontology, `id_required` requires an explicit ID, Sphinx-Needs
     enforces global uniqueness, and each type declares a `prefix` (used when
     Sphinx-Needs *generates* an ID — a type `prefix` by itself does not
     validate explicit IDs you write). In a preserved or custom configuration,
     check the active project's own `id_required`, `needs_id_regex`, and
     project validation rules rather than assuming the baseline settings apply.
   - **Syspilot repository convention (not validator-enforced):** use
     `<TYPE>_<SLUG>` for shared core Needs and `<TYPE>_<AREA>_<SLUG>` for
     Flight Profile / Product Area clone-and-own Needs (for example `TD_` for
     `tool-dev`, `GEN_` for `generic`). Placing the short area code right after
     `<TYPE>_` prevents collisions when profiles clone-and-own specifications
     while keeping the type prefix recognizable.
   - **Project-decided boundary:** Syspilot does not mandate a universal
     project prefix or full-ID template. Record a customer project's chosen
     prefix scheme (such as `ACME_<TYPE>_<SLUG>`) in a Contract rather than
     inferring it from this repository.
3. **Write clear, descriptive slugs.**
   - **Short:** 2–4 words maximum.
   - **Specific and domain-grounded:** name the capability or behavior in
     stakeholder terms (e.g., `ANALYZE`, `NEW_PROJECT`, `ADOPT_EXISTING`).
   - **ALL CAPS with underscores only:** no lowercase, hyphens, or dots.
4. **Name new `ac` and `vc` criteria by observable check and parent target.**
   Derive each new criterion's suffix from what it checks using the active
   ontology's type prefixes and `validates` (`ac`) / `verifies` (`vc`) link
   targets; ordinal `_<N>` suffixes add no meaning and force readers to look up
   what each sibling checks. This rule does not change ontology enforcement or
   require migrating existing legacy IDs.

## Positive Examples (`tool-dev` Ontology Types)

Illustrative only — take actual types, prefixes, and link options from the
active project ontology:

| Type | Prefix | Positive example(s) |
|---|---|---|
| `root` | `ROOT_` | `ROOT` |
| `area` | `AREA_` | `AREA_CORE`, `AREA_TOOL_DEV` |
| `story` | `US_` | `US_SETUP`, `US_TD_EXPORT` |
| `req` | `REQ_` | `REQ_CONTRACT_HANDLING`, `REQ_TD_EXPORT_SCHEMA` |
| `design` | `DES_` | `DES_TD_EXPORT_FLOW` |
| `ac` | `AC_` | `AC_TD_EXPORT_HEADER_LABELS` (header labels), `AC_TD_EXPORT_EMPTY_STATE` (empty-result message) — two siblings validating `US_TD_EXPORT` |
| `vc` | `VC_` | `VC_TD_EXPORT_COLUMN_ORDER` (column ordering), `VC_TD_EXPORT_MISSING_FIELD` (missing required field) — two siblings verifying `REQ_TD_EXPORT_SCHEMA` |
| `doc` | `DOC_` | `DOC_README`, `DOC_TD_EXPORT_GUIDE` |
