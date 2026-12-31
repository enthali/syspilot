# Naming Conventions

Syspilot uses descriptive, human-readable IDs for specification elements:
`REQ_TD_IMPACT_QUERY` rather than `REQ_042`. This page explains why, what the
ontology actually enforces, and what this repository does by convention.

The distinction matters more than it sounds. Some of what follows is a rule the
build will enforce. The rest is a habit this repository keeps, and a customer
project is free to keep a different one.

## Why Descriptive IDs?

| Aspect | Sequential (`REQ_042`) | Descriptive (`REQ_TD_IMPACT_QUERY`) |
|--------|------------------------|---------------------------------------|
| Self-documenting | No — you have to look it up | Yes — readable where it appears |
| Inserting new items | Renumber, or leave gaps and hope | Just pick a name |
| Grep-friendly | Not really | `grep IMPACT_QUERY` finds everything |
| Link readability | Opaque | Clear |
| Ordering bias | Implies a priority or sequence | No false hierarchy |
| Duplicate safety | Manual tracking | Sphinx-Needs catches it at build time |

## What the Ontology Fixes

The project ontology decides three things, and the strict build enforces all of
them:

- **Every Need carries an explicit ID.** `id_required` is set, so nothing is
  auto-numbered behind your back.
- **IDs are globally unique.** Sphinx-Needs rejects a duplicate at build time
  rather than letting two elements quietly share a name.
- **Each type declares a `prefix`** — `ROOT_`, `US_`, `REQ_`, `AC_`, `VC_`,
  `DOC_` in the baseline ontology. Read the current values in the
  [Ontology Reference](<Syspilot Ontology/ontology.md>).

That last point is easy to misread. Sphinx-Needs uses a type `prefix` when it
*generates* an ID. Because Syspilot requires explicit IDs, the prefix is not a
naming contract for the IDs you write. Nothing validates that an explicit ID
begins with its type prefix.

## What This Repository Does

Every active non-root ID in this repository follows one shape:

```
<TYPE>_<SLUG>           # Core (shared, profile-independent)
<TYPE>_<AREA>_<SLUG>    # Flight Profile clone-and-own (e.g., TD_, GEN_)
```

Examples:

- Core: `US_SETUP`, `REQ_CONTRACT_HANDLING`, and `DOC_README` (for positive
  examples across ontology types, including descriptive `ac` and `vc` IDs, see
  the [`syspilot.naming-conventions` Actor-Skill](https://github.com/enthali/syspilot/blob/main/profiles/tool-dev/skills/syspilot.naming-conventions/SKILL.md)).
- Product Area / Flight Profile (`TD_` for `tool-dev`, `GEN_` for `generic`):
  `US_GEN_DEVELOPER`, `REQ_GEN_CONTRACT_DOCUMENTS`,
  `REQ_TD_CHANGE_CONTRACT`.

Putting the short area code immediately after `<TYPE>_` prevents ID collisions
when Flight Profiles clone-and-own specifications (such as the same actor role
or Contract template in both `tool-dev` and `generic`), while keeping the type
prefix recognizable to tooling such as `syspilot.needs-check`.

The graph root is `ROOT`, and Product Areas use `AREA_<NAME>` (`AREA_CORE`,
`AREA_TOOL_DEV`, `AREA_GENERIC`).

This shape is the current convention of the Syspilot product repository. It is
not a requirement, and no validator checks it.

## What Is Not Decided

Syspilot does not currently specify a universal project prefix or a full-ID
template for projects that adopt it. With the baseline ontology, a project
assigns explicit, globally unique, valid IDs — and that is the whole rule.

So a project may add its own prefix (such as `ACME_<TYPE>_<SLUG>`), use the
type prefixes alone, or something else entirely. Choosing one for your project
is a real decision that belongs in a Contract, not something to infer from this
page. Consistency inside a project is worth far more than matching Syspilot's
habits.

## Writing a Good Slug

1. **Keep slugs short**: 2–4 words maximum
2. **Be specific**: `ANALYZE` not `DO_ANALYSIS_OF_CHANGES`
3. **Use domain language**: terms stakeholders recognize
4. **Avoid ambiguity**: `NEW_PROJECT` vs `ADOPT_EXISTING`, not `INSTALL_1`
5. **ALL CAPS**: `US_CHG_ANALYZE` not `us_chg_analyze`
6. **Underscores only**: no hyphens, no dots

## Renaming an ID

When renaming an existing ID, two separate verification gates are required
because neither catches what the other misses:

- **Residual-reference search** checks the repository for mapped old IDs
  outside the Sphinx-Needs graph — in skills, instructions, Contracts, scripts,
  and release notes.
- **Strict documentation build** checks graph integrity inside the
  specification, ensuring Sphinx-Needs links resolve with zero errors. A clean
  build does not catch stale IDs outside the graph.

For naming rules on new IDs (not renaming workflows), see the standalone
[`syspilot.naming-conventions` Actor-Skill](https://github.com/enthali/syspilot/blob/main/profiles/tool-dev/skills/syspilot.naming-conventions/SKILL.md)
(`profiles/tool-dev/skills/syspilot.naming-conventions/SKILL.md`; see
[Naming Conventions (Actor-Skill)](syspilot/tool-dev/skills/naming_conventions.rst)
and [Actor-Skills](actor-skills.md) for specification and installation details).

