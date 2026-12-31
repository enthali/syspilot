# Flight Profiles

A **Flight Profile** is the self-contained package you choose when installing
Syspilot into a project. It bundles everything Setup installs from Stage 2
onward — role cards, starter memory seeds, Contract templates, workspace
instructions, Actor-scoped skills, and any optional ontology or scaffold — so
your project owns and adapts its copy without changing Syspilot Core.

There is no inheritance and no merging between profiles at Setup: a project
selects exactly one profile.

## Shipped Profiles

Syspilot ships two independent clone-and-own profiles under `profiles/`:

| Aspect | `tool-dev` | `generic` |
|---|---|---|
| **Best for** | Developer tools, VS Code extensions, CLI utilities, libraries | Audits, reports, migrations, and general repositories |
| **Method** | Specification-Driven Development (SDD) with Sphinx-Needs | Ontology-free Contract-Driven Development (CDD) |
| **Contracts** (default: all) | 6: `contract-documents`, `change`, `update`, `release`, `process-change`, `model-considerations` | 7: same 6 plus `migration` |
| **Role cards & seeds** | 8 role cards, 8 single-line seeds | 8 neutral role cards, 8 single-line seeds |
| **Ontology & scaffold** | Sphinx-Needs ontology with Product Areas (`ontology.toml` + `ontology.md`), documentation build scaffold, `coding-guidelines.md` | None (only `coding-guidelines.md` starter) |
| **Actor-Skills** | `syspilot.impact-python`, `syspilot.ontology`, `syspilot.need-authoring`, `syspilot.naming-conventions`, `syspilot.mece`, `syspilot.trace`, `syspilot.contract-statistics`, `syspilot.parallel-change-integration`, `syspilot.root-cause`, `syspilot.retro`, optional `syspilot.needs-check` | `syspilot.contract-statistics`, `syspilot.migration-map`, `syspilot.parallel-change-integration`, `syspilot.root-cause`, `syspilot.retro` |
| **Prerequisites** | Python 3.13+, `uv`, Git, GitHub Copilot, Sphinx-Needs, Jarvis Core 0.42.0+, Jarvis Flow | Git, GitHub Copilot, Jarvis Core 0.42.0+, Jarvis Flow (helper scripts use standard-library Python 3 when invoked) |

### Which one should I pick?

- Pick **`tool-dev`** when your repository benefits from a traceable
  Sphinx-Needs specification graph and strict documentation build gate.
- Pick **`generic`** when you want Contracts, clear ownership, and durable
  evidence without Python, `uv`, Sphinx-Needs, or a documentation build at
  Setup.

## How a Profile Is Structured

Every Flight Profile — shipped or external — is a single directory following
the same interface:

```text
<profile>/
  profile.toml          # manifest: schema_version, id, title, summary, entry, card, contracts
  profile.md            # human-readable Flight Profile Card
  setup-admin.md        # Stage 2 Admin Setup Contract
  actors/               # public role cards + index.md
  seeds/                # single-line starter context templates (read at creation, not installed)
  contracts/            # flat Contract templates + index.md preamble
  instructions/         # workspace instructions copied to .github/instructions/
  skills/               # Actor-scoped skills copied to <jarvis-actors-folder>/skills/
  ontology/             # optional: ontology.toml + ontology.md
  scaffold/             # optional: starter files such as coding-guidelines.md
```

- `profile.toml` uses `schema_version = 1`, `entry = "setup-admin.md"`,
  `card = "profile.md"`, and lists all installable `contracts/*.md` files
  (excluding `index.md`).
- Shared Core files (`contracts/contract-documents.md`,
  `instructions/syspilot.contract-handling.instructions.md`, and
  `skills/syspilot.contract-statistics/`) stay identical across shipped profiles
  so projects share the same Contract mechanics.
- After Setup, the selected profile ID is recorded in `.syspilot/project.toml`
  as `flight_profile = "<id>"`.

## Creating Your Own Profile

An organization or team can maintain an external Flight Profile — for example,
for domain-specific tooling, regulated workflows, or custom review skills —
without forking Syspilot Core:

1. Copy the closest shipped profile (`profiles/tool-dev/` or
   `profiles/generic/`) to a local directory or repository you control.
2. Update `profile.toml` (`id`, `title`, `summary`, and `contracts`),
   `profile.md`, and any role cards, Contracts, skills, or optional ontology
   you need.
3. Point Core Bootstrap (`profiles/bootstrap.md`) to your external profile path
   during pristine Setup. Bootstrap discovers shipped profiles from
   `profiles/*/profile.toml` and accepts any external path that conforms to the
   same manifest and `setup-admin.md` contract.

Your profile may define a different number of Actors — add or remove roles to
match the specialists your project needs. It also decides its own update policy
(shipped profiles provide `contracts/update.md` for reviewed updates — see
[Operations](operations.md) under "Updates Are Separate Changes").

## Next Steps

- Run your first installation with [Getting Started](getting-started.md).
- Tailor an installed project's Contracts, ontology, documentation, and
  specialist Actors in [Customization](customization.md).
- See [The Product Model](product-model.md) for how Core, profiles, and your
  project's local working artifacts fit together.
