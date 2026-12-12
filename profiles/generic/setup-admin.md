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

This Contract continues the Core Bootstrap recorded in
`.syspilot/setup-contract.md`. Admin is its only executor. It is materialized
as `.syspilot/setup-admin-contract.md` from the recorded profile source, while
Core release identity and Core license/notice assets remain pinned to the Core
commit. Both records remain with the installed project. This profile performs
Contract-Driven Development without a specification graph, language runtime,
or documentation-build gate.

## Handover Log

Append one line as the last act before handoff, in the same commit that changes
`Current responsibility`.

| Date | Time | From | To | Note |
|--|--|--|--|--|

## Phase 1: Verify Continuation And Inputs

1. Read Admin's `context.md`, the Bootstrap record, and this profile Contract.
   Verify that Bootstrap names Admin as `Current responsibility`, records this
   exact next Contract, the selected `generic` profile, the pinned Core commit,
   and recorded profile source. Stop and report a discrepancy to the User.
2. Materialize this runbook as `.syspilot/setup-admin-contract.md` from the
   recorded profile source (the pinned Core commit for shipped `generic`),
   record the continuation acknowledgement, and commit it before any
   installation. Verify the provided Core release tag identifies the pinned
   Core commit used for release identity and `.syspilot/LICENSE`/`NOTICE`.
3. Confirm the available Jarvis messaging and Actor tools and Jarvis Core
   `>= 0.42.0` (`K110`). Missing tools or an older Core are a recorded blocker.
4. Confirm the project name with the User. Accept letters, digits, spaces,
   hyphens, underscores, and dots only when the name does not lead or trail
   with dots and is not a reserved Windows device name. Record the name.
5. Inspect local and reachable remote branch topology. Ask the User to confirm
   `{release branch}` and `{integration branch}`; default Crew1 and record
   single-branch mode only when the User explicitly selects it.
6. Ask the User for an existing project-root-relative coding-guidelines path or
   approval to install `scaffold/coding-guidelines.md` as
   `docs/coding-guidelines.md`. Preserve a confirmed existing file.
7. Ask whether to install `scaffold/model-considerations.md`. Install nothing
   for a no answer.
8. Confirm the Contract selection. Contract Documents and Change are mandatory;
   Release, Process Change, and Migration are optional. Resolve all dependencies,
   disclose added selections, and record the final list.

## Phase 2: Verify Installation Inventory

Every copied source must come from the verified profile tree. `--dry-run` and
execution share one planning path. Differing occupied destinations block unless
the User approves an additive integration.

| Job | Mode | Source | Destination | Required verification |
|---|---|---|---|---|
| Role cards | copy eight files | `actors/` | `docs/<Project name> Actors/` | exactly eight cards plus generated `index.md` |
| Contracts | copy selected files | `contracts/` | `docs/<Project name> Contracts/` | required Contracts and selected optional Contracts, with `{integration branch}` substituted in `change.md`, `release.md`, and `migration.md`, and `{release branch}` in `release.md` only |
| Contract registry | generate | `contracts/index.md` preamble and selection | `docs/<Project name> Contracts/index.md` | links exactly the installed Contracts |
| Coding guidelines | preserve or copy | confirmed path or `scaffold/coding-guidelines.md` | confirmed path or `docs/coding-guidelines.md` | existing content unchanged, or source-identical seeded copy |
| Model guide | optional copy | `scaffold/model-considerations.md` | `docs/model-considerations.md` | source-identical only on approval |
| Instruction | additive copy | `instructions/syspilot.contract-handling.instructions.md` | `.github/instructions/syspilot.contract-handling.instructions.md` | instruction exists and unrelated files remain |
| Profile skills | additive copy | `skills/` | `<jarvis-actors-folder>/skills/` | all profile skills, including `syspilot.contract-statistics`, `syspilot.migration-map`, and `syspilot.retro`, are Actor-scoped; zero profile skills are installed into `.github/skills/` |
| Statistics output | create and ignore | target root | `.syspilot/stats/` plus `.gitignore` entry | folder ignored; existing ignore entries unchanged |
| License | copy | root `LICENSE` at the pinned commit | `.syspilot/LICENSE` | identical retained copy; target-root `LICENSE` untouched |
| Notice | conditional copy | root `NOTICE` at the pinned commit | `.syspilot/NOTICE` | copy only when present; target-root `NOTICE` untouched |
| Baseline | generate | verified inputs | `.syspilot/project.toml` | parseable and contains the values below |
| Setup records | retain | Bootstrap and this record | `.syspilot/setup-contract.md`, `.syspilot/setup-admin-contract.md` | both records remain available |
| Actor instances | create or find | eight roles and `seeds/` | Jarvis Actors folder and `Crew1` worktree | three root and six crew Actors exist with rendered seeds |

Generate `.syspilot/project.toml` as:

```toml
schema_version = 1
source_repo = "https://github.com/enthali/syspilot"
source_tag = "{provided tag}"
source_commit = "{full commit SHA for provided tag}"
flight_profile = "generic"
release_branch = "{confirmed release branch}"
integration_branch = "{confirmed integration branch}"
project_name = "{confirmed project name}"
installed_contracts = ["contract-documents.md", "change.md"]
baseline_status = "preparing"
```

Append selected optional Contract names without changing the mandatory pair.

## Phase 3: Actor And Crew Setup

Setup creates the root Actors `Project Manager`, `Research`, and root `Admin`
when Bootstrap did not already create it. It creates `Architect@Crew1`,
`Admin@Crew1`, `Developer@Crew1`, `Technical Writer@Crew1`, `Tester@Crew1`, and
`Quality@Crew1` in the default `Crew1` worktree. Pre-existing Actors remain
untouched.

For each new Actor, render its seed as one physical line. Resolve project-root
code spans from the confirmed project name and replace `{skills relpath}` with
`../skills` for the root Project Manager and `../../skills` for crew Actors. The
Project Manager seed alone links
`[syspilot.contract-statistics](../skills/syspilot.contract-statistics/SKILL.md)`
and `[syspilot.retro](../skills/syspilot.retro/SKILL.md)`.
The Architect, Developer, and Quality seeds link
`[syspilot.migration-map]({skills relpath}/syspilot.migration-map/SKILL.md)`.
Create each Actor through `jarvis_createActor` with no `initialMessage`, passing
the rendered seed as its summary. Verify `actor.yaml` and `context.md` read back
as that one line with every referenced repository path resolving.

Once the Generic role card `docs/<Project name> Actors/Admin.md` is installed,
replace the temporary Bootstrap context only when the Bootstrap record proves
that Admin was created by Bootstrap: write Admin's rendered Generic seed to its
own `context.md` and record the before/after readback. When Admin pre-existed
Bootstrap, do not overwrite its `context.md`; apply the deferred role-card
self-check by adding only the resolved role-card path when missing, preserving
all existing memory.

Probe every recorded Actor directory with Git. Ignore the Actors folder as one
private runtime unit when it belongs to the target checkout; do not version
Actor memory. A different enclosing repository must already ignore its Actor
directories or the Setup blocks for User guidance. The Actor-Skills folder is
installed below that runtime directory and does not pollute `.github/skills/`.

Create the Jarvis Resource Mutex declarations `Crew1`, `{integration branch}`,
`{release branch}`, and `release-slot`, omitting the duplicate branch name in
single-branch mode. Reuse compatible resources and block on collisions. Acquire
none for Setup. Run all Actors from the same main VS Code window so messaging
and resource state remain shared.

## Phase 4: Execute And Verify

1. Run the audited plan in `--dry-run` mode and record every operation.
2. After User review, execute the same plan on the dedicated Setup branch.
3. Verify the inventory and collision results, Actor discovery, rendered seeds,
   installed paths, branch resources, and parseable baseline.
4. After every mandatory gate passes, set this record and
   `.syspilot/project.toml` to `verified`/`baseline_status = "verified"` and
   verify those states agree before any integration.
5. Integrate the Setup branch into `{integration branch}` while leaving
   `{release branch}` untouched when distinct. Commit the installed state and
   synchronize `Crew1`.

| Gate | Owner | Pass condition |
|---|---|---|
| Discovery | Admin | selected profile and source identity are recorded |
| Source | Admin | pinned release and full commit match the Bootstrap record |
| Installation | Admin | declared destinations exist, collisions are resolved, and unrelated content is preserved |
| Actors | Admin | three root and six crew Actors exist with exact rendered seeds and scoped skill link |
| Baseline | Admin | `.syspilot/project.toml` parses and contains `flight_profile = "generic"` and the confirmed values |

Admin alone records and passes these gates. There is no documentation or
specification-graph fitness prompt.

## Phase 5: Hand Off

Re-read the Bootstrap record, this record, and `.syspilot/project.toml`.
Stop unless all gates pass, this record is `verified`, and
`baseline_status = "verified"` agrees. Set `Current responsibility` to
`Project Manager`, append the handover line, and commit on `{integration branch}`
before messaging. Send `Installation complete, welcome to this project` and
name profile `generic`, the confirmed branches, and installed Contracts.

## Failure And Resume

A failed precondition, collision, installation, Actor operation, or verification
is an explicit blocker. Keep the dedicated branch for inspection; cleanup is
performed by discarding that branch, never by a destructive rollback script.
