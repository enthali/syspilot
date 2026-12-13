# Tool Development Admin Setup

**Status:** preparing | blocked | verified | handed off<br>
**Executor:** Admin<br>
**Current responsibility:** Admin | Project Manager<br>
**Current blocker:** none | {unmet condition and required action}<br>
**Target project root:** {path}<br>
**Provided release tag:** {exact SemVer tag}<br>
**Pinned Core commit:** pending | {full SHA}<br>
**Profile source:** pending | {pinned Core commit for `tool-dev`}<br>
**Project name:** pending | {confirmed project name}<br>
**Flight profile:** `tool-dev`<br>

This is the Sphinx-Needs Stage 2 Contract for the selected Tool Development
profile. Materialize it as `.syspilot/setup-admin-contract.md` from the
recorded profile source. Core release identity and Core license/notice assets
remain pinned to the Core commit.

## Handover Log

Append one line in the commit that changes `Current responsibility` to
`Project Manager`.

| Date | Time | From | To | Note |
|--|--|--|--|--|

## Phase 1: Verify Continuation

1. Read Admin's `context.md`, role card, and `.syspilot/setup-contract.md`.
   Verify Admin authority, target, next Contract, pinned Core commit, selected
   `tool-dev` profile, profile source, and release tag. Stop on disagreement.
2. Materialize this runbook from the profile source, record continuation
   acknowledgement, and commit the Setup record before other changes.
3. Confirm Jarvis `>= 0.42.0` and actually offered callable tools. If
   `jarvis_createActor` is absent from the Admin chat, record that root
   `Project Manager` and `Research` permit the manual ACTORS `+` fallback, but
   `Role@Crew1` creation will block until the User opens the Admin workspace
   window and enables `#jarvis_core_createActor`.
4. Keep Bootstrap's Actors-folder scan as the before state.

## Phase 2: Preflight And Draft The Plan

Inspect target state without modifying it. Run these checks:

- Python 3.13+, `uv`, and Sphinx-Needs 4.1.0+ in a fresh process; reuse suitable
  tools and record any missing-host-tool installation needed;
- existing branch topology, Crew1, worktrees, remotes, coding guidelines,
  documentation build, dependencies, ontology, `.gitignore`, and Actor paths;
  inspect local trunks and every configured remote for the proposed release and
  integration branches;
- destination collisions, ignored outputs, and Bootstrap Jarvis side effects:
  `# BEGIN JARVIS MANAGED`, `.github/agents/*.agent.md`, and untracked
  `<jarvis-actors-folder>/Admin/`;
- pre-write `git check-ignore` for `.github/instructions/`,
  `.syspilot/LICENSE`, and conditional `.syspilot/NOTICE`;
- clean-tree disposition allowing only Setup records and the recorded Bootstrap
  Jarvis side effects above;
- available profile Contracts and all required source files.

Generate one temporary platform-appropriate setup script from this inventory.
Run `--dry-run` through the same operation path used for execution and report
every create, retain, collision, approved integration, verification, and blocked
output. Only then prepare one consolidated plan with:

- project name (folder name proposed);
- release/integration branches (detected trunk + `development`; fresh Git uses
  `main` + `development`; override remains available) and the selected
  integration-branch execution path: use an existing local branch, create a
  local tracking branch from one agreeing remote-only reference, or create it
  from the release branch only when absent locally and on every inspected
  remote;
- all profile Contracts by default (`contract-documents.md`, `change.md`,
  `release.md`, `process-change.md`, `model-considerations.md`);
- existing coding guidelines or `docs/coding-guidelines.md`;
- Sphinx-Needs environment and dependency plan;
- profile assets, Actors, Crew1, resources, and the observed deviations;
- the dry-run result and every required additive integration or collision
  disposition;
- one authorization covering final execution, commit, merge into
  `{integration branch}`, Crew1 synchronization, and the PM handoff.

Ask the User once to confirm or edit this plan. Missing required host tools are
authorized in this plan. Unresolved collisions or material deviations are
shown there and block only if not approved.

## Phase 3: Confirm And Execute

1. Confirm or edit the plan once. The confirmation authorizes only the recorded
   dry-run operations and dispositions.
2. Before execution, require a material-difference decision if the target
   changed since the dry-run. Otherwise execute the same operation path without
   another normal-path prompt.
3. Preserve existing project files. Commit only declared Setup outputs, both
   Setup records, and approved additive edits.

## Installation Inventory

| Job | Mode | Source | Destination | Required verification |
|---|---|---|---|---|
| Actor role cards | copy 8 | `actors/` | `docs/<Project name> Actors/` | exact role set and generated registry |
| Contracts | copy selected | `contracts/` | `docs/<Project name> Contracts/` | mandatory dependencies; branch placeholders substituted only in `change.md`/`release.md`; `model-considerations.md` is copied without substitution |
| Contract registry | generate | `contracts/index.md` preamble + selection | `docs/<Project name> Contracts/index.md` | links exactly installed Contracts |
| Coding guidelines | preserve or copy | confirmed path or `scaffold/coding-guidelines.md` | confirmed path or `docs/coding-guidelines.md` | existing byte state or source-identical copy |
| Profile skills | additive copy | `skills/` | `<jarvis-actors-folder>/skills/` | six skills, including `syspilot.retro`; zero profile skills in `.github/skills/` |
| Instructions | additive copy | `instructions/` | `.github/instructions/` | `syspilot.contract-handling.instructions.md` exists |
| Ontology | preserve or copy | existing binding or `ontology/` | existing path or `docs/<Project name> Ontology/` | no overwrite; strict zero-warning build |
| Documentation | preserve or create absent files | `scaffold/docs-build.py` + defined `conf.py`/`index.rst` scaffold | `docs/` | no overwrite; strict zero-warning build |
| Environment | preserve/install | existing environment or `scaffold/requirements.txt` | `.venv` and Crew1 environment | Python 3.13+, `uv`, Sphinx-Needs 4.1.0+, fresh-process verification |
| Statistics | create/ignore | target root | `.syspilot/stats/` + `.gitignore` | ignored without duplication |
| License/notice | retain/copy | pinned Core tree | `.syspilot/LICENSE` and optional `.syspilot/NOTICE` | source-identical, committed persistence |
| Setup records | retain | Bootstrap + this record | `.syspilot/setup-contract.md`, `.syspilot/setup-admin-contract.md` | neither installed as a Contract |
| Actors | create/retain | role cards + `seeds/` | 3 root + 6 Crew1 Actors | exact rendered seed and role path |
| Baseline | generate | recorded plan/Core/profile source | `.syspilot/project.toml` | parseable, `flight_profile = "tool-dev"`, matching branches and sources |

Generate `.syspilot/project.toml` with:

```toml
schema_version = 1
source_repo = "https://github.com/enthali/syspilot"
source_tag = "{provided tag}"
source_commit = "{full Core commit SHA}"
flight_profile = "tool-dev"
project_name = "{confirmed project name}"
release_branch = "{confirmed release branch}"
integration_branch = "{confirmed integration branch}"
installed_contracts = ["contract-documents.md", "change.md", "release.md", "process-change.md", "model-considerations.md"]
baseline_status = "preparing"
```

## Phase 4: Actors, Crew, And Resources

1. Create or retain root `Project Manager`, `Research`, and `Admin`, plus
   `Architect@Crew1`, `Admin@Crew1`, `Developer@Crew1`,
   `Technical Writer@Crew1`, `Tester@Crew1`, and `Quality@Crew1`.
2. Pass each created Actor its rendered seed as one physical-line summary.
   Replace project paths and `{skills relpath}` (`../skills` root,
   `../../skills` crew). The only profile skill links are those declared by the
   corresponding seed.
3. Verify new Admin from `{ created: true, path }` and disk readback. Replace a
   Bootstrap-created Admin's temporary context with its Tool Development seed;
   preserve a pre-existing Admin's memory and let it perform only the deferred
   role-card self-check.
4. For other pre-existing Actors, compare expected seed references read-only.
   Send one onboarding request only for a missing reference and only with the
   User consent already represented in the plan.
5. Probe each Actor directory's actual enclosing Git worktree. Add or verify its
   ignore rule additively; add `.github/agents/` to the target checkout's
   `.gitignore` unless already tracked. Never silently change another worktree.
6. Declare/reuse `Crew1`, `{integration branch}`, `{release branch}`, and
   `release-slot`, omitting duplicate single-branch names. Acquire none.
7. Prepare Crew1's `.venv` from this profile's
   `profiles/tool-dev/scaffold/requirements.txt` for a pristine target; reuse a
   suitable shared/external environment, or derive it from the target's
   declared dependency source plus approved profile additions.
8. When `jarvis_createActor` is unavailable, offer ACTORS `+` only for absent
   root `Project Manager` and `Research`, using each exact name and rendered
   one-line seed summary and requiring name-by-name User confirmation plus path
   readback. Never offer it for `Role@Crew1`; stop with the open-window and
   `#jarvis_core_createActor` blocker until worktree creation is available.

## Phase 5: Verify

Initialize every mandatory gate as `pending`. Record evidence and exactly one
terminal `passed` or `failed` status:

| Gate | Owner | Status | Pass condition and evidence |
|---|---|---|---|
| Integrity | Admin | pending | release-owned and seeded copies match their declared sources, with only approved substitutions |
| Inventory | Admin | pending | every written destination is declared; no unapproved extra output |
| Structure | Admin | pending | instruction, six skills, selected Contracts, ontology, registries, and both project folders exist |
| Actors | Admin | pending | 3 root + 6 crew Actors, Crew1 registration, exact created seeds, preserved pre-existing memory, and resolved skill links |
| Documentation | Admin | pending | target strict build succeeds with the recorded warning count zero |
| Project preservation | Admin | pending | only both Setup records, the allowed Bootstrap Jarvis side effects, declared outputs, and approved integrations changed |

Keep delivery outside the mandatory gate set:

| Delivery | Owner | Status | Condition and evidence |
|---|---|---|---|
| PM handoff | Admin / Project Manager | pending | Admin sends only after verified integration; Project Manager's first refreshed ACK commit sets delivery `passed` and the record `handed off` |

Admin alone records each gate. Any `pending` or `failed` gate keeps the Contract
`blocked`, records a named gate/action blocker, keeps
`baseline_status = "preparing"`, and prevents handoff. After every mandatory
gate is `passed`, record status `verified` in this Contract and
`.syspilot/project.toml`, then re-read both and compare source, profile,
branches, project, Contracts, and baseline. Stop on any disagreement.

## Phase 6: Integrate

With the previously confirmed authorization, commit the Setup outputs and both
records, then realize the confirmed integration-branch path: use the existing
local branch; for a unique remote-only branch, create a local tracking branch
from that remote reference; or create it from `{release branch}` only when truly
absent. Stop with a named blocker if configured remotes disagree, the confirmed
release branch is missing, or a branch/merge conflict occurs. Merge into
`{integration branch}` and leave a distinct `{release branch}` untouched.
Verify committed `.syspilot/LICENSE` and optional `NOTICE` with `git ls-tree`,
then synchronize Crew1 to the integrated detached commit and run the target
strict build there with zero warnings.

## Phase 7: Handoff

Re-read this record, Bootstrap, and `.syspilot/project.toml`; stop on any
disagreement. Keep status `verified`, set `Current responsibility` to
`Project Manager`, append the handover log, commit on `{integration branch}`,
and leave the separate `PM handoff` delivery row `pending` with a send evidence
field. Send `Installation complete, welcome to this project` with profile,
branches, Crew1, installed Contracts, selected ontology, and its fit-review
request. A failed send leaves the handoff commit unchanged, changes no delivery
status, and gives the User the manual Project Manager chat, record path, and
refresh route. Until the Project Manager's first refreshed authority/ACK commit
sets `handed off` and the delivery row `passed`, report only sent/awaiting, not
completion.

## Failure And Resume

Failure before target writes leaves only the two records and `blocked`.
After writes it leaves a concrete blocker, exact disposition, and the dedicated
Setup branch. Cleanup is Git-only; never delete pre-existing or User-owned
files.
