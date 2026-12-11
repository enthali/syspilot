# Admin Setup

**Status:** preparing | blocked | verified | handed off<br>
**Executor:** Admin<br>
**Current responsibility:** Admin | Project Manager<br>
**Current blocker:** none | {unmet condition and required action}<br>
**Target project root:** {path}<br>
**Provided release tag:** {exact SemVer tag}<br>
**Verified commit:** pending | {full SHA}<br>
**Project name:** pending | {confirmed project name}<br>

This Contract continues the Pristine Syspilot Setup that the Bootstrap Contract `docs/Syspilot Contracts/setup.md` began and recorded in `.syspilot/setup-contract.md`. The Admin Actor is its only executor. It is materialized from the pinned revision as `.syspilot/setup-admin-contract.md`, it is never installed as a Contract, and both records remain with the installed project.

## Handover log

The Admin appends one line as the last act before the handoff to the Project Manager, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the Admin did and the facts that change the next owner's situation; evidence stays in the Evidence Summary. The log explains the transition; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|

## Phase 1: Continue From The Bootstrap Record

Do not modify the target project in this phase, except for the record of this Contract.

1. Re-read the own `context.md`, the Admin role card when it exists, and the Bootstrap record `.syspilot/setup-contract.md`. Verify that its committed header names the Admin as `Current responsibility` and records the next Contract `docs/Syspilot Contracts/setup-admin.md` and the pinned source revision. When it does not, stop without an acknowledgement and report the discrepancy to the User.
2. Materialize this Contract from the tree of the pinned revision as `.syspilot/setup-admin-contract.md`, verify that the provided release tag identifies that same full commit, and set the header fields from the Bootstrap record. Verify that the two Setup records are the only tracked, staged, or untracked working-tree changes.
3. Record the continuation acknowledgement as the Evidence Summary row `Continuation acknowledgement`, with the Bootstrap record path and the commit it was read at, and commit this record before any other step. The committed row is the only evidence of continuation; Admin Setup sends no message for it.
4. Record, per tool name and without assuming any, whether this session offers `jarvis_createActor`, `jarvis_listActors`, `jarvis_sendMessage`, and `jarvis_receiveMessage`, and record the Jarvis version. When one is missing, stop with a recorded blocker before any write other than this record, and tell the User to enable the tools of the Jarvis group in the Chat tool picker of the Admin chat and to continue, or give the manual creation path of Syspilot Actor Setup when only `jarvis_createActor` is missing.
5. Verify Python 3.13 or newer, `uv`, and Sphinx-Needs in a fresh process. Reuse what is suitable. When one is absent, tell the User what would be provisioned, with which tool and into which location, and provision it only after the User explicitly authorizes it; with no authorization record a blocker and the manual path. After provisioning, verify the result again in a fresh process and record the observed versions. A failed provisioning is recorded with its exit status and output and is never reported as success.
6. Confirm the project name before any destination is verified or written and before any crew `summary` is composed, so that every `summary` the manual Actor path shows is composed with the confirmed name. Propose the name of the target project folder, ask the User to confirm or change it, and record the confirmed name in the `Project name` header field of this record. Accept only letters, digits, spaces, hyphens, underscores, and dots that are neither leading nor trailing; no name that consists of dots only; and no reserved Windows device name (`CON`, `PRN`, `AUX`, `NUL`, `COM1` to `COM9`, `LPT1` to `LPT9`, with or without an extension). The name becomes a folder name, a Sphinx table-of-contents entry, and a Markdown path on every platform. A name that is not accepted is asked for again and never altered. The name is the one source for the folders `docs/<Project name> Actors/` and `docs/<Project name> Contracts/`, the documentation scaffold, and every reference that follows from it. A resumed Setup keeps the recorded name. The name stays fixed once the first write to an installed destination in Phase 4 has happened, and not before: the branch, the header of this record, and the dry run are not such a write. A later change is a widened scope, after which the affected gates are set back to `pending` as the Failure And Resume Rules state. In the same step, confirm the coding guidelines path as the section Coding Guidelines Path states, because the manual Actor path shows summaries that name it.
7. Keep the Actors folder scan that Bootstrap recorded before its tool check as the before state, and do not scan again for it.
8. Run `git check-ignore` on `.github/instructions/`, `.github/skills/`, `.syspilot/LICENSE` and, only when the pinned commit contains a root `NOTICE`, `.syspilot/NOTICE`. An existing ignore rule that would silently exclude a generated destination is a blocker, and for `.syspilot/LICENSE` and `.syspilot/NOTICE` Setup stops until the User explicitly approves an additive ignore-policy adjustment, never overriding `.gitignore` silently and never force-adding an ignored file, with one exception: `.syspilot/stats/` is meant to be ignored and is not a generated destination; an occupied destination with unrelated existing files is not — those files are preserved during the additive copy.

9. Confirm the branch topology as the section Branch Topology states, before the script is generated, and record it in the Evidence Summary row `Branch topology`. This step only reads Git state; no branch is created here.

Existing committed project content is allowed and remains untouched unless the User approves an additive integration edit.

## Phase 2: Verify Contract Inventory

Read the installation inventory below. Verify that every destination is unique and stays inside the target root, every copied source belongs to the verified commit, every generated artifact has a complete definition, and every mandatory entry is present.

## Phase 3: Generate And Audit Setup Script

Generate a release-specific Setup script from the Contract inventory and the Contract selection. The script must support `--dry-run` and use the same planning and execution path in both modes; dry-run suppresses writes but reports every planned create, copy, generation, verification, and collision.

### Branch Topology

Inspect the existing trunk branches read-only: the local branches with `git for-each-ref refs/heads`, and for every remote its branches with `git ls-remote --heads {remote}` when the remote is reachable, otherwise its remote-tracking refs, recording which of the two was used. Typical trunk names are `main`, `master`, `development` and `develop`. Show the result to the User and confirm two names:

- `{release branch}`: the branch that carries releases. Propose the existing trunk of the project and let the User change it.
- `{integration branch}`: the branch that receives the Setup branch and the project's Changes. It defaults to `development`. The User may explicitly select single-branch mode, in which `{integration branch}` equals `{release branch}`; Setup never selects that mode on its own.

In two-branch mode distinguish three states of `{integration branch}` and record which one holds: **local** (a local branch exists: use it); **remote-only** (it exists on a remote and not locally: Phase 6 creates a local tracking branch from that remote reference, so its history is preserved, and not a new branch from `{release branch}`; when two remotes carry it at different commits, stop with a recorded blocker for the User to resolve); **absent** (neither locally nor on an inspected remote: Phase 6 creates it from `{release branch}`). When `{release branch}` itself does not exist, stop with a recorded blocker. A branch name the User gives is checked with `git check-ref-format --branch` and is never altered.

Both names are recorded in the Evidence Summary row `Branch topology`, in `.syspilot/project.toml` as `release_branch` and `integration_branch`, and in the handoff to the Project Manager. They are bound into the seeded `change.md` and, when selected, `release.md` as the section Contract Selection states. A later change of either name is a widened scope after which the affected gates are set back to `pending`.

### Contract Selection

Before generating the script, ask the User which example Contracts to install, recommend starting with the Change Process alone, and say that adding the others later is the project's own task, starting from `docs/Example Contracts/` of its pinned release. Contract Documents is always installed, because every Contract process links to it as its method. When a selected Contract requires another, add the required Contract to the selection and tell the User which one was added; the reason is that the target's zero-warning documentation build reports a link that does not resolve. Record the final selection in the Evidence Summary.

| Contract | File in `docs/Example Contracts/` | Selection | Requires |
|---|---|---|---|
| Contract Documents | `contract-documents.md` | always installed | none |
| Change Process | `change.md` | recommended first | Contract Documents |
| Release Process | `release.md` | optional | Contract Documents |
| Process Change | `process-change.md` | optional | Contract Documents, Change Process |

The seeded `change.md` and `release.md` carry the placeholders `{integration branch}` and `{release branch}`. When the script copies them, it replaces every occurrence of each placeholder with the branch name confirmed in Branch Topology and changes no other byte; every other seeded file is copied without any substitution, and neither the project name nor any other value is substituted. A selection without `release.md` binds the placeholders of `change.md` only.

The eight role cards are installed whichever Contracts are selected, because the role cards are the same for every project. A role card may name an optional Contract process, such as the Release Process in the cards of the Project Manager, Admin and Technical Writer; when that Contract is not installed, the assignment has no effect until the project adopts it.

### Model Considerations Adoption

In the same step, ask the User whether to adopt `docs/model-considerations.md`, the dated guide that explains which Copilot model fits which Syspilot actor and how the Technical Writer refreshes that choice monthly. Say that a yes places only the guide in the project's documentation and asks the Technical Writer to run steps 1 to 3 of the guide and to set a monthly heartbeat, and that, so that the Technical Writer can carry out the guide, Admin Setup writes the `model:` line `Claude Sonnet 5.5` into the Technical Writer's agent file before creating that Actor, keeps the Admin's agent file and the model that Bootstrap wrote for a new Admin, sets no other `model:` line, never replaces an existing one, and pre-approves no later model switch. Install the guide only on a yes, and record the answer in the Evidence Summary row `Model Considerations`. A no, or no answer, installs nothing and sends nothing; the project can adopt the guide later by copying it from `docs/` of its pinned release.

### Coding Guidelines Path

Ask in Phase 1 step 6, before any crew `summary` is composed, whether the project already has coding guidelines and where they are. A confirmed existing file is the guidelines path: record its project-root-relative path in the Evidence Summary row `Coding guidelines`, use it unchanged, and edit nothing in it. Otherwise the guidelines path is `docs/coding-guidelines.md`, installed as a seeded copy of the release page of that name, which the project owns and adapts after handoff. There is no decline, because the summaries of the Developer, the Tester and Quality name the path and it must resolve. A destination `docs/coding-guidelines.md` that exists and is identical to the source is retained; any other existing file there is never overwritten, and the User either names it as the existing guidelines or approves an integration. A confirmed path that contains a control character, a line break included, or a backtick is not accepted: ask again and never alter it, because a line break is not kept in `actor.yaml` and a backtick ends the code span in the summary. Without a resolving guidelines path the Actor gate stays blocked until the User names one.
### Installation Jobs

The following list is the Contract-owned installation inventory. The `Class` column is the only statement of who owns an installed artifact, and section headings name no artifact owner; the Admin holds this record until handoff. A `seeded copy` is copied from the example folders of the verified commit, is identical to its source when Setup verifies it, and belongs to the project from the handoff on; later adaptation is not a deviation, and Setup does not check it again. Directory jobs recurse over all release-owned or seeded files below the source path while excluding generated build output, virtual environments, caches, and Change instances.

| Job | Mode | Source or input | Destination | Class | Required verification |
|---|---|---|---|---|---|
| Actor role cards | copy eight files | The eight role cards listed below, taken from `docs/Example Actors/` | `docs/<Project name> Actors/` | seeded copy | Exactly the eight listed persistent role cards exist, each identical to its source |
| Actor registry | generate | Eight-actor list below | `docs/<Project name> Actors/index.md`, titled `<Project name> Actors` | generated instance | Registry links exactly the eight installed role cards and carries a hidden table of contents naming exactly those cards |
| Contract processes | copy selected files | The files named by the Contract selection, directly below `docs/Example Contracts/`; `index.md`, `setup.md`, and `setup-admin.md` of `docs/Syspilot Contracts/` are not among them | `docs/<Project name> Contracts/`, each under its own file name | seeded copy | `contract-documents.md` and every selected Contract exist, each identical to its source, except that `change.md` and `release.md` equal their source with exactly the two branch placeholders replaced by the confirmed names; no unselected Contract file exists |
| Contract registry | generate | Preamble of `docs/Example Contracts/index.md` above its `Processes` heading, and the Contract selection | `docs/<Project name> Contracts/index.md`, titled `<Project name> Contracts` | generated instance | Registry links exactly the installed Contracts and carries a hidden table of contents naming exactly those Contracts |
| Model Considerations guide | copy one file, only when the User adopted it | `docs/model-considerations.md` | `docs/model-considerations.md` | seeded copy | On a yes the file exists and is identical to its source and the table of contents of the target `docs/index.rst` lists `model-considerations`; on a no the file does not exist; only the `model:` line of the Technical Writer agent file changed, and only on a yes; the Admin agent file carries only the model that Bootstrap wrote |
| Coding guidelines | copy one file, only when the User confirmed no existing guidelines | `docs/coding-guidelines.md` | `docs/coding-guidelines.md` | seeded copy | With no confirmed guidelines the file exists, is identical to its source and the table of contents of the target `docs/index.rst` lists `coding-guidelines`; with confirmed guidelines that file is byte-identical to before and no file is added; no seed file is installed in either case |
| Syspilot skills | copy directory, additive | `.github/skills/` | `.github/skills/` | release-owned | Every release skill contains `SKILL.md` and declared supporting files; existing unrelated files in an occupied directory are preserved |
| Statistics folder | create folder, add ignore entry | Target root | `.syspilot/stats/` and one `.syspilot/stats/` line in the target `.gitignore`, added only when no existing rule already ignores that folder | generated instance | The folder exists; `git check-ignore .syspilot/stats/x` reports it ignored; existing `.gitignore` lines are unchanged and the entry is not duplicated on a second run |
| Syspilot license | copy one file | Root `LICENSE` of the verified commit | `.syspilot/LICENSE` | release-owned | The file exists and is identical to its source; an existing identical file is retained and a differing one blocks; no `LICENSE` at the target root is created, modified or overwritten; after Phase 6 the file exists in the committed tree of `{integration branch}` |
| Syspilot notice | copy one file, only when the verified commit has a root `NOTICE` | Root `NOTICE` of the verified commit | `.syspilot/NOTICE` | release-owned | With a root `NOTICE` the file exists and is identical to its source, an existing identical file is retained and a differing one blocks, and it exists in the committed tree of `{integration branch}` after Phase 6; without one no `.syspilot/NOTICE` is created and Setup does not fail; no `NOTICE` at the target root is created, modified or overwritten |
| Syspilot instructions | copy directory, additive | `.github/instructions/` | `.github/instructions/` | release-owned | Every release instruction matches its verified-commit source identity and `syspilot.contract-handling.instructions.md` exists; existing unrelated files in an occupied directory are preserved |
| Setup records | retain two materialized files | The Bootstrap record `.syspilot/setup-contract.md`, and this runbook | `.syspilot/setup-contract.md` and `.syspilot/setup-admin-contract.md` | generated instance | Both records remain with the installed project, neither Setup Contract is installed as a Contract, and status, responsibility, blockers, and evidence of each remain available |
| Documentation build | inspect, then preserve or generate | Existing project build, or verified-commit `docs/docs-build.py` and the scaffold definitions below | Existing build paths, or `docs/docs-build.py`, `docs/conf.py`, and `docs/index.rst` | user-owned or generated instance | The recorded target build command succeeds with the configured ontology and zero warnings; a generated `docs/conf.py` and `docs/index.rst` match the scaffold definitions |
| Sphinx-Needs environment | preserve or install | Existing project environment, or verified-commit `docs/requirements.txt` | Existing environment, or project-local `.venv/` | user-owned or generated instance | Existing Sphinx-Needs remains unchanged, or `uv venv .venv` and `uv pip install --python .venv -r {verified commit tree}/docs/requirements.txt` succeed; the Sphinx-Needs version of the environment in use is recorded |
| Project baseline | generate | Provided release tag, verified commit, confirmed branch names, and Contract state | `.syspilot/project.toml` | generated instance | Required baseline fields parse and match the provided release, and `release_branch` and `integration_branch` equal the confirmed names |
| Syspilot actor persistence | inspect then ask | Git ignore result and User decision | Project Git policy | user-owned | User explicitly decides whether the eight generated Syspilot actor directories are versioned; resulting rules match that decision |
| Project ontology | detect, then preserve or copy folder | Existing configured ontology, or `docs/Example Ontology/` | Existing configured path, or `docs/<Project name> Ontology/` | user-owned or seeded copy | Existing ontology remains unchanged, or the folder with `ontology.toml` and `ontology.md` is copied only when no ontology exists, identical to its source; the target documentation build succeeds |
| Setup script | generate temporarily | This inventory and Contract rules | Admin-selected system temporary path | transient | Platform-appropriate script supports `--dry-run`; dry-run and execution share one planning path; file remains available for inspection |
| Syspilot actors | create the seven crew Actors through Jarvis; the Admin exists from Bootstrap | Actor definitions below and the eight seeds of `docs/Example Actor Memory Seeds/` of the verified commit, read and not installed | The Actors folder, at the path `jarvis_createActor` returns for each Actor it creates or finds, or the path the second folder scan finds for an Actor the User created | generated instance | Eight Actors exist, each recorded as created or pre-existing with its recorded path; the summary of each crew Actor created in this Setup equals its rendered seed, a newly created Admin has its `context.md` updated to its rendered seed once its role card is installed, a pre-existing Admin is not edited by Setup, every pre-existing Actor is inspected read-only and each missing starter reference is surfaced, and the paths in each seeded `context.md` resolve to installed or confirmed files; Jarvis lists all eight |

Generate `.syspilot/project.toml` as:

```toml
schema_version = 1
source_repository = "https://github.com/enthali/syspilot"
release_tag = "{provided tag}"
commit_sha = "{full commit SHA for provided tag}"
release_branch = "{confirmed release branch}"
integration_branch = "{confirmed integration branch}"
baseline_status = "preparing"
```

Inspect the target independently for its configured ontology, Sphinx-Needs availability, dependency files, documentation structure, and build command.

1. Detect an ontology in `conf.py`, `ubproject.toml`, or another TOML source. Preserve it unchanged when present. Only when no ontology exists, copy `docs/Example Ontology/` of the verified commit to `docs/<Project name> Ontology/` and bind its `ontology.toml`; copy no Syspilot-owned ontology.
2. Detect Sphinx-Needs independently. Preserve its environment when available. When unavailable, run `uv venv .venv` and `uv pip install --python .venv -r {verified commit tree}/docs/requirements.txt`. Record the Sphinx-Needs version of the environment in use. When Setup itself has to bind an ontology through `needs_from_toml`, namely in a generated `docs/conf.py` or an approved additive edit, and that version is older than 4.1.0, the first release with that configuration, stop with a recorded blocker and User guidance, and bind nothing against that environment. An existing configured ontology and its environment stay untouched whatever the version.
3. Preserve existing dependency and documentation files. Ask the User to approve the exact additive dependency, configuration, and navigation edits required to use the selected environment and ontology and expose installed Syspilot documentation; in the same step show the confirmed project name from the header of this record, which the scaffold uses, and let the User change it only as Phase 1 step 6 allows. Copy `docs/docs-build.py` and generate `docs/conf.py` or `docs/index.rst` from the scaffold definitions below only where those build or documentation files are absent. Never overwrite an existing file.
4. Run the target documentation build with the selected ontology and require zero warnings.

Ontology evaluation or modification is not part of Setup.

### Documentation Scaffold

The generated `docs/conf.py` carries no Syspilot project name, author, release, copyright, logo, or other Syspilot metadata, and refers only to files and settings that the target has after installation: no template folder, static folder, logo, stylesheet, source-project path, or intersphinx inventory fetched from the network. It loads only `myst_parser`, `sphinx_needs` and `sphinxcontrib.mermaid`, which the installed `docs/requirements.txt` provides. Mermaid is loaded because it renders the link diagram of the installed ontology page, which a plain code block would not. The file has no hook that writes `docs/Syspilot Ontology/ontology.md`; that page is Syspilot's own hand-maintained reference, and the closed Change `sphinx-needs-graph-alignment` decided not to deliver it to installed projects. `needs_from_toml` is a literal string assignment, because the shipped Impact, MECE, and Trace skills read that literal without executing `conf.py` and fail on a computed binding. `changes/*` is excluded, because Change Contracts are process records and not pages. `needs.deprecated` is suppressed, because the Example Ontology uses Needs options that Sphinx-Needs reports as deprecated and the strict build would fail on them, as Syspilot's own `docs/conf.py` also suppresses.

```python
project = "{confirmed project name}"

extensions = ["myst_parser", "sphinx_needs", "sphinxcontrib.mermaid"]

exclude_patterns = ["_build", "Thumbs.db", ".DS_Store", ".venv", "venv", "changes/*"]

needs_from_toml = "{ontology path relative to conf.py}"

suppress_warnings = ["needs.deprecated"]
```

The generated `docs/index.rst` has the project name as title and one table of contents that lists exactly `<Project name> Actors/index`, `<Project name> Contracts/index` and, when Setup installed the ontology, `<Project name> Ontology/ontology`, plus `model-considerations` when the User adopted the guide and `coding-guidelines` when Setup installed the example guidelines, with the recorded name and its space in each entry. Each generated registry has the title `<Project name> Actors` or `<Project name> Contracts` and also carries a hidden table of contents, so the build with `-W` has no orphaned page:

````markdown
```{toctree}
:hidden:

{one entry per installed role card, or per installed Contract}
```
````

Install no `docs/Syspilot Ontology/ontology.md`. For a target that already has a documentation build, offer the registries, the changed navigation entries, the entries for an adopted `model-considerations` guide and an installed `coding-guidelines` example and, for the installed ontology page, the `sphinxcontrib.mermaid` extension only as additive edits that the User approves.

### Syspilot Actor Setup

Admin Setup creates the seven crew Actors through Jarvis; the eighth, the Admin, exists from Bootstrap. Each public role card is the seeded copy of `docs/Example Actors/<name>.md`:

| Actor name | Domain | Public role card |
|---|---|---|
| Project Manager | Strategy, intake, portfolio management | `docs/<Project name> Actors/Project Manager.md` |
| Architect | Technical architecture, design guidelines | `docs/<Project name> Actors/Architect.md` |
| Developer | Implementation, unit testing | `docs/<Project name> Actors/Developer.md` |
| Tester | Adversarial testing | `docs/<Project name> Actors/Tester.md` |
| Quality | Quality review | `docs/<Project name> Actors/Quality.md` |
| Research | Investigation, technical due diligence | `docs/<Project name> Actors/Research.md` |
| Technical Writer | User-facing product documentation | `docs/<Project name> Actors/Technical Writer.md` |
| Admin | Tools, repository infrastructure, process change | `docs/<Project name> Actors/Admin.md` |

`<Project name>` is the name recorded in the header of this record under Phase 1 step 6; every path above and below carries that name, followed by one space and `Actors` or `Contracts`. Setup writes no `actor.yaml` or `context.md` itself. Jarvis writes the `summary` as the body of the new `context.md` and offers no other input for its content, so the starter text of an Actor travels in the `summary`. The `summary` of each Actor is the paragraph of its seed in `docs/Example Actor Memory Seeds/` of the verified commit, which is the file without its title line and the blank line after it, with every placeholder replaced by a project-root-relative path with the recorded name and with nothing added or removed, so that automatic and manual creation show the same text: `{role card path}` becomes the role card path from the table, `{coding guidelines path}` becomes the guidelines path of the section Coding Guidelines Path, and `{contract registry path}` becomes `docs/<Project name> Contracts/index.md`. Only the Project Manager seed names the registry; no other Actor is told to read it. The seed text already puts each placeholder in a code span, so each replaced path is a project-root-relative code span and never as relative links, because the depth of an Actor folder below the project root depends on `jarvis.actors.folder`. The `summary` is one physical line, because the manual path takes a single-line input and a line break is not kept in `actor.yaml`. The summary contains no machine-specific path, session history, or preloaded project decisions.

Perform Actor setup in Phase 4, after the audited script has run, so that the role cards and the registry exist, in this order:

1. Show the User every target Actor that already exists in the before scan. Unrelated Actors remain untouched, and an existing Admin is left untouched, with its `context.md` and agent file unchanged.
2. Call `jarvis_createActor` once per crew Actor, from this session, with the exact name and the rendered seed as `summary`, and without `initialMessage`; skip an Actor that the manual creation path below has created. When the User adopted the Model Considerations guide, write `.github/agents/Technical Writer.agent.md` with front matter `name: "Technical Writer"` and `model: Claude Sonnet 5.5` immediately before creating that Actor, only when the before scan names no such Actor; when the file already exists without its Actor, add only a missing `model:` line, and never replace a `model:` line a file already carries. Jarvis keeps the front matter of an agent file that exists, so the first session of the Actor starts on that model. When the User adopted the guide and the Technical Writer was created by Setup, by Jarvis or by the manual path, and its agent file still lacks a `model:` line after creation, add `model: Claude Sonnet 5.5` before the Technical Writer receives its task, never replace an existing line, and record that it applies from the next session start; leave the agent file of a Technical Writer that existed before Bootstrap unchanged. Set no other `model:` line while creating Actors. An Actor reported as `created: false` is left unchanged and recorded as pre-existing with its returned path; it is not claimed as configured by Setup and receives no seed; it keeps its own `context.md` and its agent file stays unchanged. Record the result.
3. Record per Actor whether it was created or pre-existing, and its path: the path `jarvis_createActor` returned for an Actor it created or found, the path of the Admin from the Bootstrap record, and the path the second folder scan finds for an Actor the User created. Use these recorded paths, not assumed ones, for every later step.
4. Use `git check-ignore` on each recorded Actor directory, show the result, and ask the User whether the complete eight Actor directories shall be versioned or kept private and ignored. If the User chooses persistence, add only the specific Git negation rules required; if the User declines, preserve an existing ignore rule or add ignore rules for exactly those eight directories when none applies. The Admin directory is checked against the same decision.
5. When the Admin was created by Bootstrap, and not before, once `docs/<Project name> Actors/Admin.md` is installed, update the Admin's own `context.md` to its rendered seed, the one physical line composed as above with the Admin role card path and the guidelines path of this Setup. A pre-existing Admin is not updated by this step: Bootstrap's continuation request carries the instruction that it compares its own `context.md` with the resolved role-card path now and adds the path when missing, preserving its existing memory; it does so itself, and Setup does not edit its `context.md`. Leave the agent file of the Admin unchanged: the Admin's model was chosen by Bootstrap independently of the Model Considerations decision, a `model:` line the file carries is never replaced, and the agent file of an Admin that existed before Setup is never touched; no `model:` line of the Admin is written here, whether the guide was adopted or declined.
6. Verify for each Actor created or updated in this Setup that the `summary` field of its `actor.yaml` and its `context.md`, read back, equal the rendered seed as one physical line with no placeholder left and with each code span holding exactly the resolved path, and that every path it names resolves against the project root to an installed or confirmed file. For a newly created Admin, the `context.md` read back equals its rendered seed; its `actor.yaml` summary still holds the Bootstrap text, which Jarvis writes only at creation, and is recorded as such.
7. Inspect every pre-existing target Actor, meaning every one reported as `created: false` or present in the before scan, once the target paths are resolved. Read its `context.md` only, and compare it with the references of its role's seed in `docs/Example Actor Memory Seeds/` of the verified commit: the role card path for all eight, the Contract registry path for the Project Manager only, and the guidelines path for the Developer, the Tester and Quality only. Show every missing reference to the User with its Actor and the exact path, and record them in the Evidence Summary row `Pre-existing Actors`. Never write or edit the `context.md` of another Actor: it belongs to that Actor. For each pre-existing crew Actor with a missing reference, ask the User whether Admin Setup may send it one onboarding message that names the missing starter paths and asks it to update its own `context.md` while preserving its existing memory, and send it with `jarvis_sendMessage` only after that consent. Record a send as `queued` or `sent`, as the tool reports it, and never as proof that the Actor has applied the update. Without consent, or when the send fails, send nothing more, record the failure, and give the User the missing paths for manual use. A pre-existing Actor that carries every expected reference receives no message. The pre-existing Admin is covered by step 5 and receives no message from itself.
8. Record the paths, Git treatment, and any blocker as Contract evidence. The after state comes from `jarvis_listActors`, with up to 60 seconds allowed for the Jarvis rescan, recorded by this session; unrelated Actors are allowed in both states.

Manual creation path, offered when the session does not offer `jarvis_createActor`, in this order: Admin Setup keeps the before scan that Bootstrap recorded, then stops with the blocker of Phase 1 step 4 and shows the User the exact names of the seven crew Actors with their rendered `summary` paragraphs, the same text as the automatic path. The User creates each Actor with the `+` command of the Jarvis ACTORS view, which uses the same routine, and enters the paragraph at its Summary prompt. The resumed Setup keeps the recorded before scan, scans the folder again for the after observation, and writes no `actor.yaml` or `context.md` to these Actors, because Jarvis leaves the `context.md` of an Actor to the Actor itself. The path that the folder scan finds for each Actor the User created serves as its recorded path for the persistence decision and the ignore check. Setup counts an Actor as created for this Setup only when it was absent from the before scan, has one of the seven crew names, its `context.md` names every path of its rendered summary, and the User confirms explicitly, name by name, that the User created it for this Setup. Any other Actor, and any ambiguous or colliding state, is a recorded blocker and is not claimed. A `context.md` without every path of its rendered summary fails the Actor gate and the correction stays with the User.

Admin Setup opens no Actor session itself. Its only messages are the consented onboarding messages of step 7, the Technical Writer's task and the handoff to the Project Manager, which it sends with its own messaging tools in Phases 6 and 7. Setup creates no Setup actor.

Apply the persistence choice to each of the eight Actor directories as one unit, including `actor.yaml`, `context.md`, and all memory files stored below that directory.

Run `--dry-run` and classify every destination: create absent files, retain identical files, apply only User-approved additive integration edits, and block on other differing files. Audit the generated script and complete plan before execution.

## Phase 4: Execute Setup Script

Execute the audited platform-appropriate temporary script without `--dry-run` on the dedicated Setup branch. Record its exit status and every created, retained, skipped, and failed destination as Contract evidence. Then perform the Actor setup of Syspilot Actor Setup.

On script failure, stop and keep the branch for inspection. Git is the cleanup boundary: the user may discard the Setup branch to return to the exact starting project state. The script must not implement a second destructive rollback mechanism.

## Phase 5: Verify Installed Outcome

| Gate | Status | Pass condition |
|---|---|---|
| Integrity | pending | Every release-owned destination matches the source identity or verification rule declared by the Contract inventory, and every seeded destination is identical to its example source at this verification, except that seeded `change.md` and `release.md` equal their source with exactly the two branch placeholders replaced |
| Inventory | pending | Compare the script operation log with the inventory; every declared destination exists and every written path is declared or an approved integration edit |
| Structure | pending | Required Syspilot instruction, skill, process, ontology, and documentation integration entry points exist, including the two folders `docs/<Project name> Actors/` and `docs/<Project name> Contracts/` and no folder named after Syspilot; `syspilot.contract-handling.instructions.md` is installed |
| Jarvis actor discovery | pending | Compare the recorded folder scan with `jarvis_listActors`, allowing up to 60 seconds for the Jarvis rescan: the listing includes all eight expected Syspilot Actors, no Setup actor was generated, and Admin Setup wrote no message except the consented onboarding messages, the Technical Writer task and the handoff; the Bootstrap queue write, when consented, is evidence of the Bootstrap record |
| Actor files | pending | Each of the eight Actors is recorded as created or pre-existing with its recorded path, the summary of each created Actor equals its rendered seed and every path it names resolves to an installed or confirmed file, a pre-existing Actor received no seed and its `context.md` was not edited by Setup, a newly created Admin's `context.md` equals its rendered seed, and no other Syspilot Actor files exist |
| Documentation | pending | The target project's documentation builds successfully with its selected ontology; the observed number of warnings is recorded as evidence and must be zero |
| Baseline | pending | `project.toml` reads back the provided SemVer tag, the corresponding commit, and the confirmed `release_branch` and `integration_branch` |
| Project preservation | pending | Git status and approved integration evidence show only the two Setup records, declared Setup outputs, and approved integration edits changed from the starting commit |

The Admin owns every gate in this table and alone records its evidence and passes it; the User owns none of them.

Each gate has exactly one status: `pending`, `passed`, or `failed`, recorded in the Evidence Summary with its command, exit status, and concise result. The mandatory gates are exactly the rows of the table above; the Evidence Summary row `PM handoff` is a delivery row outside them, so status `verified` with the Project Manager named and `PM handoff` `pending` does not contradict the rule that every mandatory gate is `passed`. No other status exists, such as `conditional`. While any gate is `pending` or `failed`, including the discovery gate while the Actors are not listed after the allowed wait and the documentation gate with a warning count above zero, the Contract status stays `blocked`, `baseline_status` stays `"preparing"`, and `Current blocker` names the gate and the required action; Setup does not mark the baseline verified or continue to handoff. A blocker stays visible in the header.

## Phase 6: Seal Project State

1. Re-read this record, the Bootstrap record, and `.syspilot/project.toml`. Stop when they disagree about the baseline status or when a gate is not `passed`.
2. Set the Contract status to `verified` and `baseline_status = "verified"` only after every gate is `passed`.
3. Ask the User how to commit and merge the installation into `{integration branch}`.
4. Stage only declared Setup outputs, both Setup records, and approved integration edits, and commit them. Then bring `{integration branch}` into existence as the recorded state says: use the local branch, create a local tracking branch from the remote reference for a remote-only branch, or create it from `{release branch}` when it is absent. Merge the Setup branch into `{integration branch}` without absorbing unrelated changes. `{release branch}` stays untouched when it differs from `{integration branch}`; in single-branch mode the merge goes into it by the User's explicit choice.
5. Verify committed persistence in the tree of `{integration branch}` after the merge, not on disk: `git ls-tree` shows `.syspilot/LICENSE` and, when the verified commit has a root `NOTICE`, `.syspilot/NOTICE`, and each blob equals the source blob of the verified commit. A missing or differing entry is a blocker; Setup does not force-add or edit `.gitignore` to resolve it without the User's approval.

## Phase 7: Hand Off To Project Manager

1. Complete the Git integration of Phase 6. Then re-read this record and `.syspilot/project.toml` and stop when they disagree about the baseline status or when a gate is not `passed`. Otherwise keep Contract status `verified`, set `Current responsibility` to `Project Manager`, append the Handover-log entry, record the Evidence Summary row `PM handoff` as `pending`, and commit the Setup record on `{integration branch}` in one commit, which Contract handling requires before the message is sent. Status `handed off` is not set here, because it claims a receipt that does not yet exist; `PM handoff` is a delivery row and not a Phase 5 gate, so it stays `pending` while the status is `verified`. The Admin does this with its own messaging tools.
2. Send `Installation complete, welcome to this project` to the Project Manager with:
	- the installation completion summary;
	- the confirmed `{release branch}` and `{integration branch}`;
	- the selected ontology and its configured path;
	- the installed Contracts and the actors that have no installed process yet;
	- the project-root-relative paths of the two installed folders, `docs/<Project name> Actors/` and `docs/<Project name> Contracts/`, with the recorded name; and
	- instructions to explain the selected ontology's artifact types, statuses, and relationships to the User and ask whether it fits the project.
3. When the User adopted the Model Considerations guide, send the Technical Writer a message with the task to run steps 1 to 3 of `docs/model-considerations.md` and to set a monthly heartbeat, and the statement that every changed model choice is agreed with the User before the Admin changes a `model:` line. Record the message, and each `model:` line with its file and result, in the Evidence Summary row `Model Considerations`; the Technical Writer's acknowledgement is not a gate of this record. A failed send is recorded there and does not block the handoff to the Project Manager; tell the User to give the Technical Writer's chat that task manually.
4. The Project Manager re-reads its `context.md`, its role card, and this Setup record, and verifies that the committed header names it, before it acts on the message. After it has acknowledged the message, the Project Manager's own first commit on the record sets Contract status `handed off` and the row `PM handoff` to `passed`.
5. The Admin reports completion to the User only after that acknowledgement. Before it, the Admin says that the message was sent and that the acknowledgement is awaited.
6. If the User accepts the selected ontology, continue normal project intake without creating an ontology Change.
7. If the User requests an adjustment, start a normal Change before modifying the ontology. Use the existing `syspilot.ontology` skill only as technical guidance inside that Change.
8. If sending the message fails, leave the record unchanged, because the Admin makes no change to a record it no longer holds: status `verified` with the Project Manager named and `PM handoff` `pending` is the visible state of an unacknowledged handoff. Report the failure to the User with the manual path: tell the chat of the Project Manager the path of this Setup record, `.syspilot/setup-admin-contract.md`, and ask it to perform the refresh and header check. Keep the verified integrated installation.

## Failure And Resume Rules

- Before target writes, failure leaves only the two materialized records and status `blocked`.
- After target writes, failure leaves status `blocked`, an exact path disposition, and the dedicated branch for inspection or deletion.
- Open mandatory gates prohibit `verified`, success messaging, and PM handoff. The statuses `pending` and `failed` both block; no `conditional` result exists.
- A failed Actor creation, automatic delivery, or continuation records a blocker and gives the User the manual path of Phase 1 step 4 or the manual creation path of Syspilot Actor Setup; it is never reported as done.
- When a User decision widens the approved scope after a gate has passed, such as an additional integration edit, a changed persistence choice, a changed Contract selection, or a changed project name, the Admin sets the affected gates back to `pending` and passes them again before sealing the project state.
- Cleanup discards the dedicated Setup branch for versioned changes and removes only untracked Actor paths that this Setup run demonstrably created; it never deletes pre-existing or user-owned content. Actors created through Jarvis are removed by the User from the ACTORS view.

## Evidence Summary

The mandatory gates are the Phase 5 rows. The row `PM handoff` is a delivery row outside them: the Admin leaves it `pending` in the handoff commit, and the Project Manager sets it `passed` with status `handed off` after its acknowledgement.

| Area | Result | Evidence or blocker |
|---|---|---|
| Continuation acknowledgement | pending | pending |
| Admin tool check | pending | pending |
| Python, uv, and Sphinx-Needs | pending | pending |
| Project name | pending | pending |
| Branch topology | pending | pending |
| Actors folder scan before | pending | pending |
| Contract inventory | pending | pending |
| Contract selection | pending | pending |
| Model Considerations | pending | pending |
| Coding guidelines | pending | pending |
| Script dry-run and audit | pending | pending |
| Script execution | pending | pending |
| Actor creation | pending | pending |
| Pre-existing Actors | pending | pending |
| Mandatory verification | pending | pending |
| Project commit | pending | pending |
| PM handoff | pending | pending |
