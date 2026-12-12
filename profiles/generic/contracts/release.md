# Release Process

Use this process for every publication of a release of this project. A release takes a state of `{integration branch}` whose Changes are already closed and makes it public. Publication is irreversible: pushing a `{tag form}` tag on `{release branch}` triggers `{publication workflow}`, which publishes `{publication target}`. Everything this process checks is therefore true before the tag is pushed. The Project Manager owns this process and its canonical template. Tailor every `{...}` value to the project when adopting this example.

This process applies the [Contract Documents](contract-documents.md) method. Part 1 defines the rules once; Part 2 is the runtime template copied to `docs/releases/v{version}.md`.

## Process Definition

- **Applicability:** Every publication of a project version, meaning every promotion of `{integration branch}` to `{release branch}` together with a version tag.
- **Canonical template:** The `Canonical Release Contract Template` section in this document.
- **Concrete instances:** `docs/releases/v{version}.md`.
- **Initial responsibility:** Project Manager, who creates the Release Contract, completes its objective and scope, and prepares it for the User-owned `Release start` gate.
- **First handoff:** `Admin@<crew>`.
- **Closure responsibility:** Project Manager.
- **Closure conditions:** The checklist in the template's `Closure` section, including the required order after publication: in two-branch mode, back-merge under the integration-branch lock and push both branches with the post-release evidence and closure record. In single-branch mode, push the shared branch once with no back-merge. Record the closure outcome.

Release work starts only after the User sets the `Release start` gate to `approved`. The preflight is the final check before publication: when it passes and Quality has recorded `proceed`, Admin publishes with the User's separate authorization. When the preflight fails, Admin records the failure as an open quality issue and transfers responsibility to the owner of the affected artifact; the release continues once the issue is resolved.

## Contract Rules

These rules apply to each instance and stay in Part 1.

- **Handover log.** Append one line last in the commit changing `Current responsibility`, taking `YYYY-MM-DD` and `HH:MM` in 24-hour local time from the system clock. State the outcome and facts that change the next owner's situation; evidence stays in the owner's section and remaining work in open rows. The header is authoritative.

- **Ownership.** The artifact table alone names owners; each decides its row's applicability and updates it.
- **Workflow and gate changes.** The Project Manager owns what the release gate checks and publishes and is the mandatory consultee who decides whether a change to a release workflow definition or gate is acceptable; Admin owns the workflow wiring and Quality independently reviews the change.
- **Scope change.** If the approved objective or included Changes widen after a row is terminal, return `Objective and scope` to `draft` for renewed approval. Each affected owner reopens its terminal row or records why its evidence still holds.

- **Change inventory.** A Change must be closed or have the User's inclusion decision recorded in the inventory. The Project Manager classifies each included Change. A Change is `user-facing` if it alters what an adopter sees or does; every Process Change and other Change without user-facing impact is `internal` and carries the reason. Keep both classifications in the inventory. Before preflight, `Admin@<crew>` moves every listed Contract unchanged to `docs/changes/v{version}/` in a commit on `release/v{version}`. Do not rewrite relative links in historical records. P then carries the archive layout, leaving only this record to differ between P and R.

- **Version.** Use semantic versioning unless the project adopts another scheme. The tag supplies the version and must match `{tag form}` or `{publication workflow}` rejects it. The matching version heading in `{release notes file}` must be unique and newest. `{documentation configuration}` takes its metadata from that heading. The same checker verifies all three in preflight and in the tag run, which publishes the matching entry. The instance's `Version`, `Change Inventory`, and `Objective And Scope` sections are final before preflight and protected by the record comparison.

- **Preflight.** Put the release notes with version heading, user documentation, and archive in the crew preparation branch `release/v{version}` before testing P. Run the instance's protected command list in order on P, the preparation commit to be released, before moving `{release branch}` or a tag. Stop at the first failure, record it in Open Quality Issues, and hand off to the affected owner. Any difference between P and R beyond this record requires a new preflight.
- **Build-time network requirements.** {External inventories or other build resources, or none.} Record unavailable resources as environment failures, not content failures.

- **Release notes.** The Technical Writer is the only writer of `{release notes file}`. Add one entry per included `user-facing` Change, in integration order, stating what changed and why it matters to a user. A Change classified `internal` in the `Change Inventory`, including every Process Change, gets no entry.

- **Release verification.** Quality independently checks closure of every included Change, exact release-note coverage of `user-facing` Changes, accurate release documentation, and complete, current preflight evidence. It reruns a check only if recorded evidence cannot support its judgment, records why, and communicates its judgment directly to Admin.

- **Open Quality Issues.** Keep this table synchronized with currently open issues. For each issue, Quality transfers current responsibility to the owner of the affected artifact. When Quality confirms the required outcome, remove the row. At publication this table contains `None`.

### What local evidence does not show

Local preflight does not prove execution on the publication workflow's platform. Differences such as path case, line endings, or tools available only on the runner may fail first after the tag exists, and publication is not exercised. The User's authorization in Publication acknowledges this trade-off. Publication follows successful validation and build, so failed prerequisites publish nothing. A later failure can leave a partial publication, for example when `{publication target}` was updated but the release was not created. Publication is not atomic; the failure path in Publication handles that outcome.

### Revalidation triggers

At release start Admin records the workflow facts, trigger path list, environment-change comparison, and which triggers fired. Quality reviews their sufficiency in Release verification. Record the concrete inputs below when adopting this example; an earlier successful run is not assumed to cover future releases.

**Trigger path list:** {workflow definition, version checker, dependency and lock files, files fixing language and documentation-tool versions, and every file read by the documentation configuration}

Except `{release notes file}` from that list: it changes with every release, and the version checker verifies its heading format. This exception holds only while release-heading parsing stays in the checker behind `{version check command}` and in `{documentation configuration}`; a file that takes over that parsing joins the trigger list.

**Environment-change comparison:** {observable comparison with the last successful tag run's baseline, including floating runner images and resolved dependencies; state inputs that cannot be compared}

A validation-only run of `{publication workflow}` on a pushed branch of P is required only when a trigger below fired. It must not publish. State which validation and build jobs it exercises; a passing run does not prove tag-only validation or publication. Pushing the branch requires the User's explicit authorization naming the run, recorded before the push.

When no successful tag run exists to compare against, triggers 1 and 2 count as fired.

### Publication

Publish only when `Release verification` is `proceed` and Open Quality Issues is `None`.

1. Record the User's explicit authorization to push `{release branch}` and the tag in the table below, separately from `Release start`, which does not authorize a push. Commit it on `release/v{version}` after P and before the merge, changing only this record, so R contains it and the review in step 2 covers it. The authorization states that tests ran locally on the preparing platform only, that execution on the workflow's platform is first proven by the tag run, that a failed tag run is corrected by a new version and the tag is not moved, and, when a trigger fired, the validation-only run that precedes the push. This acknowledgement must be present in the record at R and is reviewed by Quality; it is not an append-only mechanism.
2. In two-branch mode, `Admin@<crew>` takes the `{release branch}` lock, checks out that branch in the crew worktree, and merges `release/v{version}` into it as R. In single-branch mode, hand off to root `Admin`, who acquires the shared branch lock and verifies the main checkout is clean before merging `release/v{version}` as R. If dirty, record a blocker; never stash or discard existing changes. Then verify the record rule with `{release-record check command} P R {tag form}`. The project-tailored checker reads committed state with `git`, writes nothing, exits 0 on success or 1 on failure, and begins its stderr diagnostic with the failing condition. P is an ancestor of R, and the difference from P to R is exactly `docs/releases/v{version}.md`, with no other file, rename, mode change, or deletion. The automated comparison of this record at P and R rejects changes to protected content: Operation Mode; the sections `Objective And Scope`, `Version`, and `Change Inventory`; the columns `Artifact or gate`, `Included`, and `Owner` of every artifact-table row; every cell of the rows `Objective and scope`, `Release start`, and `Version`; the list of preflight commands; and the version/tag text of `Release Verification`. The checker also fails if the record is absent at P or R, the full SHA of P is missing from an evidence row at R, the `**Version:**` line of its Version section disagrees with the tag's version or the newest release-notes heading, any second-level heading of the project's Release Contract template at R is missing (presence only, not order or content), or expected headings and rows read by the check are missing; it names a missing heading or changed protected block. Any failure stops the release. Header status, responsibility and blocker, Handover log, preflight results, Release Verification and Open Quality Issues, publication evidence, Closure, status/evidence cells of other rows, and narrative in unprotected sections may differ at R. This is bounded automation: it cannot detect changed procedures, failure rules or narrative in unprotected text, and does not prove evidence-only differences. Quality and Admin must review the complete P-to-R diff before publication. A change that alters release content, a procedure or a failure rule is rejected or requires a new preflight and cannot inherit the earlier results.
3. Keep the branch lock held. Push `{release branch}` first, then tag R with the version in `{tag form}` and push the tag. The tag sits only on the release commit on `{release branch}`, because `{publication workflow}` publishes any pushed tag of the form `{tag form}`. The workflow's own validation and build then run on the tagged commit, after the push, and do not replace the preflight.
4. Watch `{publication workflow}` to completion.
5. Verify that the published release text is the version's release-notes entry and that `{publication target}` shows the version.
6. After the tag run, record evidence that cannot exist in R (R's commit, the tag, workflow run, published release, publication target and outcome) in a later commit changing only this record. It does not move the tag. After a successful tag run, also record its baseline below: run id, commit, runner image version, resolved dependency list, and language/build-tool versions. Admin's environment comparison for the next release reads this record rather than relying on an old run log remaining available.
7. After committing the post-tag evidence, the publishing Admin releases the branch lock and transfers responsibility to the Project Manager for Closure. The Project Manager holds `release-slot` and the crew lock through closure and releases both then.

If `{publication workflow}` fails after the tag is pushed, stop, record the failure as the Contract's blocker, and escalate to the User. This includes a partial publication in which a publication target was updated and a later job failed. The tag stays where it is; moving or deleting it and any force-push need the User's explicit decision, and the usual fix is a new patch version.

## Release Contract Initialization

The Project Manager acquires `release-slot` and an idle crew lock (`Crew1` by default) through the Jarvis Resource Mutex. If queued, end the turn and wait for the wake-up. In `<repo>.worktrees/<crew>`, create `release/v{version}` from `{integration branch}` without switching the main checkout. Record the assigned crew and all resource states; use one branch row when both branch names match.

1. Copy the canonical template from `# Release Contract: {VERSION}` through the end of this file to `docs/releases/v{version}.md`, using the intended version.
2. Fill `Process` with the project-root-relative path to this adopted document. Select the agreed Operation Mode, remove the template note and the non-applicable mode rule, and complete the header, `Objective And Scope`, and the list of included Changes.
3. Ask the User to set the User-owned `Release start` gate to `approved`, and in that same step open the Contract document in the User's editor, because the User reviews it before deciding; no other actor may set the gate, and release work remains blocked until it reads `approved`.
4. Commit the initialized Release Contract on `release/v{version}`.
5. Transfer current responsibility to `Admin@<crew>`.

Run all Actors from the main VS Code window; a separate crew window does not share messaging or locks. Verify paths and refresh buffers opened from the main checkout after crew commits.

## Canonical Release Contract Template

# Release Contract: {VERSION}

**Status:** proposed | approved | active | blocked | published | closed<br>
**Process:** {project-root-relative path to the adopted Release process document}. Read it first; its rules apply to this Contract.<br>
**Assigned crew:** {crew, e.g. Crew1}<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none | {decision or action currently needed}<br>
**Created:** {DATE}<br>
- **Operation Mode**: autonomous | user-guided; select one with the User before `Release start`

*(Template note - delete this line and the non-applicable mode bullet once the mode is picked. A release ends in an irreversible publication, so it always runs with the User reachable and offers no unattended mode.)*

- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.
- **user-guided** - every actor involves the user in its decision-making before proceeding.

## Handover log

| Date | Time | From | To | Note |
|--|--|--|--|--|

## Resources

| Resource | Held by | Status |
|---|---|---|
| release-slot | Project Manager | held / released |
| {crew, e.g. Crew1} | Project Manager | held / released |
| `{integration branch}` | Project Manager at two-branch closure / root Admin at single-branch publication | not held / held / released |
| `{release branch}` (omit if shared) | `Admin@<crew>` at two-branch publication | not held / held / released |

## Objective And Scope

**Status:** draft | approved<br>
**Approval evidence:** pending | {reference}

### Objective

{Purpose and user outcome.}

### Included Changes

{Included Change Contracts in integration order.}

### Known Limitations

{Remaining constraints.}

## Artifacts, Ownership And Process Gates

**Status:** pending | complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Objective and scope | yes | Project Manager | Objective, included Changes, and known limitations are explicit and approved | draft / approved |
| Release start | yes | User | User authorization to start the release; no other actor may set this gate | pending / approved |
| Change inventory | yes | Project Manager | Every included Change Contract is closed and integrated into `{integration branch}`, and its release-notes classification is recorded | pending / complete |
| Version | yes | Project Manager | The version is the tag under the project's versioning scheme; the tag form and the release-notes heading agree | pending / complete |
| Preflight | yes | Admin | The project's build, test, and version checks pass on the preflighted commit, with commands, commit, and results recorded; a validation-only workflow run is recorded only when a revalidation trigger fired | pending / passed / failed |
| Release notes | yes | Technical Writer | `{release notes file}` holds exactly one heading for the version and covers every included user-facing Change and no Process Change or purely internal Change | pending / complete |
| User-facing documentation | yes / not applicable: {reason; keep the section with status `not applicable`} | Technical Writer | User-facing documentation describes what this release ships, including its version | pending / complete / not applicable |
| Infrastructure impact | yes / not applicable: {reason; keep the section with status `not applicable`} | Admin | The publication workflow validates and publishes everything this release ships | pending / complete / not applicable |
| Release verification | yes | Quality | Quality reviewed the recorded preflight commands and results; current judgment is `proceed` and no open quality issue remains | pending |
| Publication | yes | Admin | `{release branch}` and the tag pushed with the User's recorded authorization, the publication workflow succeeded, and `{publication target}` shows the version | pending / published |
| Closure | yes | Project Manager | Closure checklist complete | pending |

## Change Inventory

**Status:** pending | complete

| Change | Integrated commit | Contract closed | Release notes |
|---|---|---|---|
| {change} | {sha} | yes / no | user-facing / internal: {reason} |

## Version

**Status:** pending | complete

**Version:** {version} - {reason}

## Preflight

**Status:** pending | passed | failed

**Preflighted commit P:** {sha}

1. `{documentation build check command}`
2. `{strict documentation build command}`, which builds with zero warnings
3. `{test suite command}`
4. `{version check command} {tag form}`, the automated version check, which verifies the tag form, exactly one matching heading that is also the newest version heading, and consistent documentation release metadata, and writes nothing; the tag-triggered workflow runs the same check

| Check | Command and commit | Result |
|---|---|---|
| {check} | {command} @ {sha} | pass / fail: {failing item} |

### What local evidence does not show

### Revalidation triggers

| Trigger | Observable test | Fired |
|---|---|---|
| Workflow input changed | `git diff --name-only {last tag-run commit} P -- {trigger path list}` | yes / no |
| Environment change | Admin's recorded environment-change comparison with the last tag-run baseline | yes / no |

| Validation-only run | Authorization | Result |
|---|---|---|
| {run id, or not required} | {User authorization reference, or not required} | {result and exercised jobs} |

## Release Notes

**Status:** pending | complete

## User-Facing Documentation

**Status:** pending | complete | not applicable

| Document | Required update | Evidence |
|---|---|---|
| {path} | {what this release makes true or false in it} | {commit or review result} |

## Infrastructure Impact

**Status:** pending | complete | not applicable

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| `{publication workflow}` | {new or removed publication target, permission, or build step} | {action and evidence, including the Project Manager's decision and Quality's review for workflow or gate changes} |

## Release Verification

**Status:** pending | in progress | proceed | blocked

**Current judgment:** {holistic assessment}

**Version and tag:** {version} / {tag form} (protected content: not changed after the preflighted commit)

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| {artifact} | {observable issue} | {positive condition needed for proceed} |

## Publication

**Status:** pending | published

Recorded before R, in the commit of step 1 or earlier (P as its full SHA):

| Evidence | Value |
|---|---|
| Preflighted commit P | {sha} |
| User authorization to push `{release branch}` and the tag, with the acknowledgement required by Part 1 | {reference} |

Recorded after the tag, in the record-only commit of step 6:

| Evidence | Value |
|---|---|
| Release commit R on `{release branch}` | {sha} |
| Tag | {tag form} |
| Workflow run | {link or id} |
| Published release | {link} |
| Publication target | {link} |
| Tag-run baseline (run id, commit, runner image, resolved dependencies, language/build tools) | {baseline} |

## Closure

**Status:** pending | closed

- [ ] Every included artifact or gate has terminal status and completion evidence.
- [ ] Preflight passed on P, R differs from P only in this record with no change in protected content, and Quality and Admin reviewed the complete P-to-R diff.
- [ ] Quality has recorded `proceed`.
- [ ] Open Quality Issues contains `None`.
- [ ] Publication evidence is recorded after the tag, including the tag-run baseline.
- [ ] Current blocker is `none`.
- [ ] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.
- [ ] Two-branch releases are back-merged under the integration lock.
- [ ] Applicable branches carry the pushed evidence and closure record.
- [ ] The Project Manager recorded the closure outcome.

**Final outcome:** {published version and workflow run}
