# Tool Development Admin Setup

**Status:** active<br>
**Definitions:** inline below<br>
**Current responsibility:** Admin<br>
**Current blocker:** none<br>
**Target project root:** {path}<br>
**Flight profile:** `tool-dev`<br>

## Definitions

- **Source:** Bootstrap's `.syspilot/bootstrap.md` contains the Setup Decision
  Records. This Contract is the committed `.syspilot/setup-admin-contract.md`
  copied from the selected profile's `entry`.
  Core license assets come from the pinned Core commit. The profile's
  `profile.toml` defines its Card, entry and installable Contracts. Detailed
  installation and preservation requirements are in
  `docs/syspilot/core/lifecycle/setup.rst` in the pinned Core source.
- **Status:** `open` is pending, `done @ <sha>` cites the Owner's evidence
  commit, `checked @ <sha>` records the named checker's acceptance, `reopened`
  records a finding, and `n/a` requires a reason. The Contract is `active`,
  `blocked` with a concrete blocker, or `closed` after Project Manager's ACK.
  Preserve the Setup branch and existing project files for recovery.
- **Plan:** Inspect the target, configured Actor folder, session tools, local
  and remote branches, occupied and ignored destinations, and the clean-tree
  state. Missing required file, terminal, Actor or messaging tools are explicit
  blockers with enablement guidance. Run pre-write `git check-ignore` for
  `.github/instructions/`, `.syspilot/LICENSE` and conditional
  `.syspilot/NOTICE`. An audited,
  platform-appropriate script uses the same operations for `--dry-run` and
  execution; the dry run reports all creates, retains, collisions, approved
  integrations, verification and blockers before confirmation.
- **Plan defaults:** Propose the project folder name, existing release trunk
  and `development` integration branch, or `main` and `development` for a new
  repository. Single-branch mode is an explicit User choice. Inspect each
  remote: use a local integration branch, track an agreeing remote-only
  branch, or create it from the release branch only when absent. Conflicting
  remotes or unresolved collisions block. Default to every Contract in
  `profile.toml`; `contract-documents.md` and `change.md` are mandatory.
  Preserve existing coding guidelines or propose
  `scaffold/coding-guidelines.md`. Record project name, branches, Contracts,
  guidelines, toolchain, collisions, additive integrations and authorization
  for execution, commit, merge, Crew1 sync and handoff in one plan. Commit
  the plan for the User's single confirmation (`checked @ <plan-sha>`).
  Material changes require approval of the revised committed plan.
- **Tools and documentation:** The plan identifies Python 3.13+, `uv` and
  Sphinx-Needs 7.0.0+ (for installing the shipped modern `fields`/`links`
  ontology), their paths and versions, and any installation method
  and destination. Reuse suitable environments; authorize additions before
  installation and verify them in a fresh process. Preserve an existing
  ontology and documentation environment independently; otherwise install the
  profile ontology and neutral documentation scaffold. Use a literal
  `needs_from_toml` binding only with a supported version, and approve existing
  documentation integrations additively. Provision or reuse the Crew1
  environment from a reproducible source without changing a preserved main
  environment; record its executable and version before verification.
- **Installation:** Install the approved profile role cards, Contracts and
  generated registries in project-named folders, coding guidelines, instructions
  in `.github/instructions/`, all profile skills in
  `<jarvis-actors-folder>/skills/`, and ignored `.syspilot/stats/`. No profile
  skills go in `.github/skills/`. Substitute confirmed branch placeholders only
  in `change.md` and `release.md`; keep `model-considerations.md` unchanged.
  Retain identical files; differing release-owned license assets block and other
  differing destinations require approved integration. Ignored required outputs
  block without an approved policy change. Preserve both Setup records outside
  the installed Contracts.
- **Baseline:** `.syspilot/project.toml` records `schema_version = 1`,
  `source_repo`, `source_tag`,
  `source_commit`, `flight_profile = "tool-dev"`, `project_name`,
  `release_branch`, `integration_branch`, `installed_contracts` and
  `baseline_status`. Copy the pinned `LICENSE` and conditional `NOTICE` to
  `.syspilot/`, preserving root license files. The baseline stays `preparing`
  until Continuation, the User-checked Setup Plan, Project Installation and
  Actors, Crew & Resources are complete and verification evidence is satisfied.
  Verification & Baseline sets it to `verified`; a later integration failure
  blocks handoff without reverting it.
- **Actors and resources:** Create or retain root Admin and Project Manager,
  `Research@Lab` in `<repo>.worktrees/Lab` (no `Lab` mutex or docs env), plus
  Architect, Admin, Developer, Technical Writer, Tester and Quality in the
  `Crew1` worktree. Created Actor summaries are the profile seeds rendered as
  single lines (`../skills` for root, `../../skills` for crew). Replace a newly
  created Admin's temporary context with its seed; a pre-existing Admin
  self-checks its role-card reference. Inspect other pre-existing memory
  read-only and request consent before onboarding an Actor with missing
  references. Verify each Actor's enclosing worktree and ignore state; add
  `.github/agents/` to the target `.gitignore` unless tracked. Declare
  compatible `Crew1`, release and integration branch, and `release-slot`
  resources without acquiring them; the `Crew1` description must name its
  worktree path and state that Project Manager holds the lock for the full
  Contract and that `Crew1` members never acquire `Crew1` (for example,
  `"Crew1 worktree (<worktree path>) and its execution crew; held by Project
  Manager for the full Contract to exclude external Actors — Crew1 members
  never acquire Crew1"`). Reuse an existing `Crew1` resource only when its
  description states all three elements; otherwise stop with a concrete blocker
  naming the missing element(s) without editing or recreating a held resource
  or completing Setup with a nonconforming description. Verify registered Actor addresses and the
  `Lab` and `Crew1` worktrees separately. Stage 2 checks deferred tools (e.g.
  via tool search) before blocking on any missing Jarvis tool, and creates
  Actors through `jarvis_core_createActor` (legacy alias: `jarvis_createActor`)
  without an `initialMessage` or explicitly opening chats. Disclose and leave
  `jarvis.actors.openSessionOnCreate` unchanged; a chat opened by Jarvis under
  the effective setting does not block Setup. Do not edit other Actors' memory
  or model settings. Root Actor manual creation (`ACTORS +`) may be offered
  only for root Admin and Project Manager when the tool is missing, with
  name-by-name User confirmation; missing `jarvis_core_createActor` after the
  deferred-tool check blocks continuation for `Research@Lab` and `Crew1`.
- **Verification and integration:** Verify source integrity, declared output
  inventory, installed structure, Actor registration and project preservation.
  The allowed changes are the two Setup records, recorded Bootstrap Jarvis
  side effects, declared outputs and approved integrations. Record the strict
  documentation warning count; it must be zero. After Verification & Baseline
  is done and the record agrees with the baseline, commit and merge into the
  confirmed integration branch, leaving a distinct release branch untouched.
  Verify committed license assets, sync Crew1 to the integrated detached commit
  and run the target strict build there with zero warnings.
- **Handoff:** Record the integrated state, Crew1 sync evidence and handoff
  summary in a pre-transfer commit. Mark Handoff Readiness `done @ <sha>`
  using that evidence commit, set `Current responsibility` to Project Manager
  and append the Handover log in one commit on the integration branch. Send
  `Installation complete, welcome to this project`
  with profile, branches, installed Contracts, selected ontology and path,
  and a request for Project Manager to review ontology fit. If
  `model-considerations.md` is installed, include one optional note suggesting
  a refresh after the first Change with own statistics, or when model drift or
  offering changes occur. On send failure,
  preserve the transfer commit and provide the User the manual chat, record
  path and refresh route. Report sent/awaiting until Project Manager refreshes
  context, verifies the transfer and readiness, records `checked @ <sha>` in
  its ACK commit and closes the Contract.

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|

## Intent

**Intent:** Install the selected Tool Development profile and transfer the verified project and Crew1 to Project Manager.<br>
**Oracle:** Installed profile artifacts, Actors, Crew1, and verified baseline are committed and handed off to Project Manager.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Continuation** | Admin | Admin's context and role are refreshed; the Bootstrap handover, Setup Decision Records and this record agree; acknowledgement is committed before other target writes. | — | open |
| **Setup Plan** | Admin | Preflight, execution-path dry run, dispositions and authorization scope are recorded in a reviewable consolidated plan. | User | open |
| **Project Installation** | Admin | The approved profile inventory is installed and matches the plan and pinned sources. | — | open |
| **Actors, Crew & Resources** | Admin | The declared Actors, Crew1 and resources are established; seeds, existing memory and ignore boundaries are verified. | — | open |
| **Verification & Baseline** | Admin | Integrity, inventory, preservation and the zero-warning documentation build pass; the verified baseline agrees with this record. | — | open |
| **Integration & Crew1 Sync** | Admin | The approved outputs are integrated, committed license assets verified, and Crew1 synced with a zero-warning build. | — | open |
| **Handoff Readiness** | Admin | Verified Setup is integrated, Crew1 is synchronized, and the handoff summary is recorded. | Project Manager | open |

## Records

### Continuation acknowledgement

### Setup Plan

### Project Installation

### Actors, Crew & Resources

### Verification & Baseline

### Integration & Crew1 Sync

### Handoff Readiness
