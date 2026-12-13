# Generic Admin Setup

**Status:** preparing | blocked | verified | handed off<br>
**Executor:** Admin<br>
**Current responsibility:** Admin | Project Manager<br>
**Current blocker:** none | {unmet condition and required action}<br>
**Target project root:** {path}<br>
**Provided release tag:** {exact SemVer tag}<br>
**Pinned Core commit:** pending | {full SHA}<br>
**Profile source:** pending | {pinned Core commit for `generic`}<br>
**Project name:** pending | {confirmed project name}<br>
**Flight profile:** `generic`<br>

This is the lean ontology-free Stage 2 Contract recorded by Bootstrap in
`.syspilot/setup-contract.md`. Materialize it as
`.syspilot/setup-admin-contract.md` from the recorded profile source. Core
release identity and license/notice assets remain pinned to the Core commit.

## Handover Log

Append one line in the commit that changes `Current responsibility` to
`Project Manager`.

| Date | Time | From | To | Note |
|--|--|--|--|--|

## Phase 1: Verify Continuation

1. Read Admin's `context.md`, the Bootstrap record, and this Contract. Verify
   Admin authority, next Contract, `generic`, pinned Core commit, profile source,
   release tag, and target root. Stop on disagreement.
2. Materialize this runbook from the recorded profile source, verify the Core
   release tag, record `Continuation acknowledgement`, and commit it before
   modifying the target.
3. Confirm Jarvis `>= 0.42.0` and the actually offered session tools. If
   `jarvis_createActor` is absent from the Admin chat, record that root
   `Project Manager` and `Research` permit the manual ACTORS `+` fallback, but
   `Role@Crew1` creation will block until the User opens the Admin workspace
   window and enables `#jarvis_core_createActor`.
4. Keep Bootstrap's Actors-folder scan as the before state. Do not rescan for
   the continuation baseline.

## Phase 2: Preflight And Draft The Plan

Read target state without modifying it. Inspect local trunk branches and every
configured remote for the proposed release and integration branches. Run
pre-write `git check-ignore` on
`.github/instructions/`, `.syspilot/LICENSE`, and conditional
`.syspilot/NOTICE`. The clean-tree check allows the two Setup records and
Bootstrap's recorded `# BEGIN JARVIS MANAGED` `.gitignore` block,
`.github/agents/*.agent.md`, and untracked `<jarvis-actors-folder>/Admin/`.
Generate one temporary plan from the same inventory and execution path, run
`--dry-run`, and report every create, retain, collision, approved integration,
verification, and blocked destination. Then draft one consolidated plan:

- project name: target folder name;
- branches: detected release branch and `development`, or `main` + `development`
  after creating the first Git repository when only `master` exists, plus the
  integration-branch execution path: use an existing local branch, track one
  agreeing remote-only reference, or create it from the release branch only
  when truly absent;
- Contracts: all profile Contracts by default (`contract-documents.md`,
  `change.md`, `release.md`, `process-change.md`, `migration.md`,
  `model-considerations.md`), with
  `contract-documents.md` and `change.md` mandatory;
- coding guidelines: preserve an existing accepted path, otherwise
  `docs/coding-guidelines.md`;
- Actor destination, skills, instructions, statistics folder, license/notice,
  resources, Crew1, and commit/merge authorization;
- every dry-run finding and required additive integration or collision
  disposition;
- any collision, ignored destination, pre-existing Actor, missing permission, or
  material deviation discovered from the target.

Ask the User only for the plan's required project name and confirmation, plus
any unresolved exception above. The same confirmation permits execution,
commit, integration into `{integration branch}`, Crew1 synchronization, and the
Project Manager handoff on the normal path. Do not ask those decisions again.
All six profile Contracts are selected by default in that plan.

## Phase 3: Confirm And Execute

1. Confirm or edit the plan once. The confirmation authorizes only the recorded
   dry-run operations and dispositions.
2. Require a material-difference decision if the target changed since the
   dry-run. Otherwise execute the plan without another normal-path question.
3. Install role cards, selected Contracts, generated registries, instructions,
   all three profile skills (`syspilot.contract-statistics`,
   `syspilot.migration-map`, `syspilot.retro`) under
   `<jarvis-actors-folder>/skills/`, statistics
   output, license/notice, and `.syspilot/project.toml`.
4. Preserve existing files. Differing occupied destinations block unless the
   plan already carried explicit integration approval. Run `git check-ignore`
   for generated destinations; the ignored Actor folder and `.syspilot/stats/`
   are the declared exceptions.
5. Generate `.syspilot/project.toml` with:

```toml
schema_version = 1
source_repo = "https://github.com/enthali/syspilot"
source_tag = "{provided tag}"
source_commit = "{full Core commit SHA}"
flight_profile = "generic"
release_branch = "{confirmed release branch}"
integration_branch = "{confirmed integration branch}"
project_name = "{confirmed project name}"
installed_contracts = ["contract-documents.md", "change.md", "release.md", "process-change.md", "migration.md", "model-considerations.md"]
baseline_status = "preparing"
```

If the User deselects an optional Contract, adjust `installed_contracts` to the
confirmed selection. This profile provisions no language toolchain,
specification graph, isolated environment, ontology, or documentation build.

## Installation Inventory

| Job | Mode | Source | Destination | Required verification |
|---|---|---|---|---|
| Actors | copy/generate | `actors/` | `docs/<Project name> Actors/` | eight role cards plus generated registry |
| Contracts | copy/generate | `contracts/` | `docs/<Project name> Contracts/` | selected Contracts including `migration.md` and `model-considerations.md`; `{integration branch}` substituted in `change.md`, `release.md`, and `migration.md`; `{release branch}` only in `release.md`; `model-considerations.md` is copied without substitution |
| Profile skills | additive copy | `skills/` | `<jarvis-actors-folder>/skills/` | all three profile skills exist, including `syspilot.retro`; zero profile skills are installed in `.github/skills/` |
| Instructions | additive copy | `instructions/` | `.github/instructions/` | Contract-handling instruction exists |
| Coding guidelines | preserve/copy | confirmed path or `scaffold/coding-guidelines.md` | confirmed path or `docs/coding-guidelines.md` | existing state preserved or source-identical copy |
| Statistics | create/ignore | target root | `.syspilot/stats/` + `.gitignore` | ignored without duplication |
| License/notice | retain/copy | pinned Core tree | `.syspilot/LICENSE` / `.syspilot/NOTICE` | source-identical and committed |
| Baseline | generate | verified inputs | `.syspilot/project.toml` | parseable and matching plan |

## Phase 4: Actors And Resources

1. Create or retain the three root Actors and six `Role@Crew1` Actors.
   `jarvis_createActor` is the callable tool; `#jarvis_core_createActor` is the
   Chat picker label and requires the Actor workspace window to remain open.
2. Render each created Actor's seed as one physical line. Root Project Manager
   uses `../skills`; crew Actors use `../../skills`.
3. Verify new Admin creation from the returned `{ created: true, path }` and
   disk readback. Replace Bootstrap-created Admin's temporary context with its
   rendered Generic seed. A pre-existing Admin performs only the deferred
   role-card self-check, preserving existing memory.
4. For other pre-existing target Actors, compare the expected seed references
   read-only. Ask for one onboarding send only when a missing reference is
   found and User consent is not already in the plan.
5. Probe every Actor path's enclosing Git worktree. Add the Actor-folder ignore
   rule only when needed in the main checkout; verify other worktrees' existing
   ignore state and block on conflict. Add `.github/agents/` to the target
   checkout's `.gitignore` unless already tracked.
6. Inspect and declare `Crew1`, `{integration branch}`, `{release branch}`, and
   `release-slot`, omitting duplicate single-branch names. Reuse compatible
   resources and acquire none.
7. When `jarvis_createActor` is unavailable, offer ACTORS `+` only for absent
   root `Project Manager` and `Research`, using each exact name and rendered
   one-line seed summary and requiring name-by-name User confirmation plus path
   readback. Never offer it for `Role@Crew1`; stop with the open-window and
   `#jarvis_core_createActor` blocker until worktree creation is available.

## Phase 5: Verify, Integrate, And Hand Off

Pass every gate and then set both this record and `.syspilot/project.toml` to
verified state before integration. Initialize each gate as `pending`, record
evidence, and assign exactly one terminal `passed` or `failed` status:

| Gate | Owner | Status | Pass condition and evidence |
|---|---|---|---|
| Discovery | Admin | pending | selected profile, profile source, pinned Core commit, project, branches, and plan are recorded |
| Source | Admin | pending | Core release identity and profile source match Bootstrap |
| Installation | Admin | pending | all declared outputs exist; collisions and integrations are accounted for; clean-tree review admits only Setup records and the recorded Bootstrap Jarvis side effects |
| Actors | Admin | pending | 3 root + 6 crew Actors exist; created seeds, pre-existing memory boundaries, worktree registration, and skill links are verified |

Keep delivery outside the mandatory gate set:

| Delivery | Owner | Status | Condition and evidence |
|---|---|---|---|
| PM handoff | Admin / Project Manager | pending | Admin sends only after verified integration; Project Manager's first refreshed ACK commit sets delivery `passed` and the record `handed off` |

Any `pending` or `failed` gate keeps the record `blocked`, preserves
`baseline_status = "preparing"`, and records a named gate/action blocker.
After all installation gates pass, set the record and baseline to `verified`,
then re-read and compare source, profile, branches, project, Contracts, and
baseline before integration. Commit the Setup outputs and both records, realize
the confirmed integration-branch path by reusing a local branch, tracking one
agreeing remote-only reference, or creating from the release branch only when
truly absent. Stop on disagreeing remotes, a missing release branch, or a
merge conflict. Merge into `{integration branch}`, leave a distinct
`{release branch}` untouched, verify `.syspilot/LICENSE`/`NOTICE` with
`git ls-tree`, and synchronize Crew1. Re-read the integrated
`.syspilot/setup-admin-contract.md` and `.syspilot/project.toml`, confirm all
mandatory gates remain `passed`, both records remain `verified`, and their
source, profile, branches, project, Contracts, baseline, and integrated commit
agree; stop before transfer on any mismatch. Keep status `verified`, set
`Current responsibility` to `Project Manager`, append the handover line,
commit, and leave the separate `PM handoff` delivery row `pending`. Send
`Installation complete, welcome to this project` naming profile, branches,
installed Contracts, and no ontology-fit prompt. On send failure leave the
handoff commit unchanged and provide the manual Project Manager chat, record
path, and refresh route. Claim sent/awaiting until the Project Manager's first
refreshed ACK commit sets `handed off` and delivery `passed`.

## Failure And Resume

Failure records a concrete blocker and exact path disposition. Keep the Setup
branch for inspection; cleanup is Git branch deletion, not a destructive
rollback script.
