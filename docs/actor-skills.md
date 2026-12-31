# Actor-Skills

**Actor-Skills** are ordinary Agent Skills (`SKILL.md` plus optional
`scripts/`) made visible only to the Actors that need them — instead of being
loaded into every workspace chat session.

## Where They Live

Skill placement is intentionally simple and binary:

| Location | Use when |
|---|---|
| `.github/skills/<name>/` | Every Actor session in the workspace needs the skill |
| `<jarvis-actors-folder>/skills/<name>/` (default `.jarvis/actors/skills/<name>/`) | Only specific Actors use the skill |

Syspilot Flight Profile skills install once under
`<jarvis-actors-folder>/skills/<name>/` — never into `.github/skills/` and
never into a separate `.syspilot/skills/` directory. In Jarvis Core, the
`skills/` folder name under the Actors folder is reserved so it is not treated
as an Actor.

## How an Actor Uses One

Because Actor-Skills are not auto-surfaced to every chat session, each Actor
that should use a skill indexes it in its own `context.md`:

- **Index entry:** add a `context.md`-relative Markdown link to `SKILL.md`
  (mirroring the skill's `name` and `description` from its frontmatter when
  you want the Actor to know when to pick it up):
  - root Actors (main checkout): `../skills/<name>/SKILL.md`
  - crew Actors (worktree): `../../skills/<name>/SKILL.md`
- **Role-scoped seeds:** the starter seeds in `profiles/<id>/seeds/` link each
  role only to the skills it actually uses. For example, `Architect` links to
  `syspilot.impact-python`, `syspilot.ontology`, `syspilot.mece`,
  `syspilot.trace`, `syspilot.need-authoring`, `syspilot.naming-conventions`,
  and `syspilot.root-cause`, while `Research` carries no profile skill links.

Actors that do not list a skill in their `context.md` stay focused and do not
carry unrelated skill instructions.

## Helper Scripts

When an Actor-Skill ships scripts under `scripts/`, those scripts run from the
project you are working on — not from the skill folder's own path. They resolve
the target repository from the current working directory and accept
`--project-root <path>` as an explicit override, so the same installed skill
works whether `.jarvis/actors/skills/` sits inside the repo or in an external
actors repository.

## Next Steps

- See [Flight Profiles](profiles.md) for which Actor-Skills ship with
  `tool-dev` and `generic`.
- See [Customizing Syspilot](customization.md) for adding specialist Actors
  or tailoring your own profile.
