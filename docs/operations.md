# Operating Syspilot

Syspilot defines a release-bound Pristine Setup process alongside product
development and repository preview workflows. The User has reported successful
Setup runs; this does not establish coverage of every practical scenario.

## Current Tooling

For actor model choices, see the
[Model Considerations Contract](Syspilot%20Contracts/model-considerations.md).
The Admin owns its `Decision` and `Agent files` Goals and applies model
assignments only after the User checks `Decision`. Prices and cache reuse need
checking in the project's own environment.

For local development and documentation builds, use:

- VS Code with GitHub Copilot;
- the `enthali.jarvis-core` extension, version 0.42.0 or newer, for worktree Actors, resource locks, actor identity
  and messaging;
- `uv` available on your `PATH`;
- Python 3.13 or newer; and
- the Python packages in `docs/requirements.txt`.

Build from the repository root:

```powershell
python docs/docs-build.py clean
```

The command runs a strict Sphinx build, validates the Needs schema, exports the
Needs graph, and writes the site to `docs/_build/html`. Open
`docs/_build/html/index.html` in a browser to read it locally.

Run the focused documentation tests with Python's built-in test runner:

```powershell
python docs/test_docs_build.py -v
```

## Pristine Installation

Bootstrap (`profiles/bootstrap.md`) runs in the initiating Copilot chat and
records its work in `.syspilot/bootstrap.md`. It verifies Git and workspace
state, resolves the supplied or latest published SemVer tag, and selects
`setup/syspilot-<tag>`. Before committing Setup records, it commits
uncommitted project changes, respecting `.gitignore`, in a separate pre-Setup
commit. An existing `.syspilot/project.toml` requires User confirmation before
proceeding, including before that project commit. Bootstrap establishes
`enthali.jarvis-core` 0.42.0 or newer and `enthali.jarvis-flow` in the hosting
VS Code instance. It checks the callable `jarvis_createActor` and
`jarvis_listModels` tools. It
lets the User select one qualifying Flight Profile from the pinned Core source
or an explicitly supplied external source. Conflicts and failures may require
a decision.

Bootstrap preserves an existing root `Admin` and asks before reuse; refusal
stops the transfer. Bootstrap commits the selected profile's entry as
`.syspilot/setup-admin-contract.md`, and the `Initiator -> Admin` Handover
entry and Setup Decision Records in `.syspilot/bootstrap.md`, **before**
creating Admin or offering continuation. Bootstrap creates a new Admin through
Jarvis, requests a listed Terra or Sonnet model, and supplies the continuation
as its initial message; the initiating session reports the path and requested
model. That does not prove the inference model or receipt. If no suitable model
is available, Bootstrap reports a blocker. For an approved existing Admin, it
gives the User a continuation prompt for manual delivery.

The User switches to Admin and enables the Jarvis tools there (the workspace
window running Jarvis must remain open for extension LM tools to reach the Actor
chat). Admin verifies the handoff and executes the committed
`.syspilot/setup-admin-contract.md`, copied by Bootstrap from the selected
profile's recorded source — the pinned Core commit for shipped profiles, or
the recorded external source for an external profile. Core release identity
stays pinned to the Core commit. Only Admin's committed acknowledgement in
`.syspilot/setup-admin-contract.md` demonstrates continuation. Both records
stay with the project; neither Setup template is installed as a project
Contract. Setup records `flight_profile` in `.syspilot/project.toml`.

Admin Setup copies Syspilot's MIT license from the pinned Core commit to
`.syspilot/LICENSE`. If that Core commit contains a root `NOTICE`, Setup also
copies it to `.syspilot/NOTICE`; otherwise it creates no notice. These are
release-owned copies, separate from the project's own root `LICENSE` and
`NOTICE`, which Setup neither creates nor changes. Admin Setup also additively
ignores `.github/agents/` in `.gitignore` unless already tracked, and Stage 2
clean-tree checks allow Bootstrap's Jarvis Core side effects (`# BEGIN JARVIS
MANAGED` in `.gitignore`, `.github/agents/*.agent.md`, and untracked
`<jarvis-actors-folder>/Admin/`).

Setup retains identical files. Differing release-owned license assets block;
other differing destinations require an approved integration. If Git would
ignore a required destination, Setup blocks until a policy change is approved.
After merging, Setup verifies committed license assets in the integration
branch against the pinned Core source.

Admin reports missing chat tools as blockers. Stage 2 runs preflight and
`--dry-run` on the execution path, commits a reviewable **Setup Plan**, and
asks the User to check it once. The plan includes the project name (and, under
`tool-dev`, Python 3.13+, `uv`, and
Sphinx-Needs tooling/environment confirmation (`7.0.0+` when installing the
shipped modern `fields`/`links` ontology and creating its binding; existing
compatible configurations are preserved without forced migration), installing
missing host
tools only with that authorization and verifying in a fresh process or via a
verified absolute executable), while proposing defaults for branch topology,
all profile Contracts (`tool-dev`: 6; `generic`: 7 including `migration.md`; both
include `update.md` and `model-considerations.md`),
coding guidelines, any `--dry-run` additive integrations or collisions, and
up-front authorization for commit, merge into `{integration branch}`, `Crew1`
sync, and PM handoff. Material changes require approval of a revised committed
plan. The baseline stays `preparing` until Continuation, the User-checked
Setup Plan, Project Installation and Actors, Crew & Resources are complete and
verification evidence is satisfied. `Verification & Baseline` records
`baseline_status = "verified"` in `.syspilot/project.toml`; Admin verifies
agreement with the Contract before integration. A later integration failure
blocks handoff without reverting the verified baseline.

After integration and `Crew1` synchronization, Admin commits the handoff
evidence. In one subsequent transfer commit, it marks `Handoff Readiness`
`done @ <evidence-sha>`, appends the Handover log, and assigns responsibility
to Project Manager. Notification follows; a failed send leaves the transfer
unchanged and provides a manual recovery route. Only the Project Manager's
refreshed ACK checks `Handoff Readiness` and closes the Contract; until then
Setup reports sent/awaiting when sent or manual recovery when sending fails.
Under `generic`, Admin uses the same Goal-driven flow without Python, `uv`,
Sphinx-Needs, `.venv`, or an ontology build gate, and hands off without an
ontology-fit prompt.

Setup installs profile skills once into `<jarvis-actors-folder>/skills/<name>/`
(leaving `.github/skills/` free of profile skills). Starter seeds link only
the skills used by each role via `context.md`-relative Markdown links
(`../skills/...` for root Actors, `../../skills/...` for crew Actors), and
profile Python scripts resolve the project root from `Path.cwd()` or
`--project-root`.

Admin Setup confirms the release and integration branches in the consolidated
plan (defaulting to the detected trunk + `development`, or `main` +
`development` for a new repository)
and records both in the Admin Setup record, `.syspilot/project.toml` (as
`release_branch` and `integration_branch`), and the Project Manager handoff.
It substitutes only the confirmed branch placeholders when copying `change.md`
(and `release.md` or `generic`'s `migration.md` when selected). The release tag
and commit in `.syspilot/project.toml` still pin the approved baseline. See
[Branching](branching.md) for how Setup preserves existing branch history.

Before preparing Actor starter text, Setup confirms the project's coding
guidelines path in the plan. It preserves an existing document (keeping
`docs/coding-guidelines.md` or a confirmed custom path) or installs the
selected profile's `scaffold/coding-guidelines.md`. Tool Development Setup also
adds the installed copy to the target navigation. Syspilot's
[guidelines](coding-guidelines.md) are its own working copy. Setup reads the
starter texts (`seeds/index.md` in the recorded
profile source, such as `profiles/<selected-id>/seeds/index.md`) rather than
installing the source folder.

Once the target paths resolve, Admin Setup compares each pre-existing target
Actor's memory with its role's starter references: the role card for every
Actor, the Contract registry for the Project Manager, coding guidelines for
Developer, Tester, and Quality, and expected `context.md`-relative skill links
for roles that use profile skills. It reports missing paths without editing
another Actor's memory. An existing Admin checks and updates its own memory
after its role card is installed. For other
Actors with gaps, Admin sends one onboarding request per Actor only with User
consent (covered in the plan or requested `exception-only`). If consent is
withheld or sending fails, Admin gives the User the missing paths for manual
use. The `Pre-existing Actors` evidence records the gaps and the send outcome,
not whether a recipient applied the update.

Setup also installs the `syspilot.contract-statistics` skill, creates
`.syspilot/stats/`, and prepares its Git ignore entry. That edit is additive:
existing `.gitignore` content stays intact, and an existing entry or rule that
already ignores the folder is not duplicated. This intentionally ignored
folder is exempt from the blocker for ignored generated destinations.
The Project Manager uses the skill after validation at Contract checkout;
see [Contract Statistics](contract-statistics.md) for running it and interpreting
the local record.

Stage 2 offers the selected profile's `Model Considerations` Contract
(`model-considerations.md`) in the single Contract selection (selected by
default and copied without branch-placeholder substitution to `docs/<Project
name> Contracts/model-considerations.md`), without a separate prompt, standalone
guide copy, or `model:` line writes during Setup. Syspilot itself keeps
[Model Considerations](Syspilot%20Contracts/model-considerations.md) as its
Contract definition and Part 2 template. When `model-considerations.md` is
installed, the Project Manager handoff includes one optional note suggesting a
refresh after the first Change with own statistics, or when model drift or
offering changes occur.

Under `tool-dev`, the successful handoff identifies the selected ontology and
its configured path. The Project Manager explains its artifact types, statuses,
and relationships and asks the User whether it fits. Acceptance continues normal
project intake without an ontology Change. A requested adjustment starts a
normal Change before modification and uses the existing Ontology skill only as
technical guidance.

Before the split into two Contracts, one live adopting Setup in a fresh
project exercised the installed example guidelines, the starter contexts of
the then-nine-Actor roster, and the bootstrap model. The User
confirmed that the first Admin session used Claude Sonnet 5.5. That run did not
exercise declining Model Considerations or preserving existing guidelines and
Actor memory. Deferred practical scenarios remain undemonstrated. Automated
text, scaffold, and fixture checks are not end-to-end runtime proof, and a
reported Setup run does not establish which individual scenarios passed.
Keep those evidence limits separate from the supported installation steps in
[Getting Started](getting-started.md).

## Worktree Crew and Resource Locks

The main checkout runs Setup on a dedicated branch and stays on the confirmed
integration branch after `Integration & Crew1 Sync`. It hosts root Project
Manager and Admin. Setup places `Research@Lab` in `<repo>.worktrees/Lab` (with
no `Lab` mutex or docs environment) and creates `Crew1` at
`<repo>.worktrees/Crew1`. Use `Role@Crew1` for the six crew Actors;
`Admin` and `Admin@Crew1` share a role card but have different scopes.
Root Admin manages repo-wide infrastructure, worktrees, and the resource
pool; crew Admin manages its worktree and starts Release execution.

Jarvis stores Actor metadata under `jarvis.actors.folder` (`.jarvis/actors/`
by default). Setup checks registered addresses and metadata with
`jarvis_listActors` and independently confirms that the `Lab` and `Crew1`
worktrees are registered with `git worktree list --porcelain`, even for
pre-existing worktree Actors. These checks do not show where a live Actor
session is running.

Setup identifies the actual enclosing Git worktree for every recorded Actor
directory, including paths physically inside the main checkout that belong
to nested repositories. If the enclosing worktree is the main checkout,
Setup adds an ignore entry only if needed and verifies the directory is
ignored. If there is no enclosing worktree, Setup records that the directory
is outside Git and adds no entry. In any other worktree, including a nested
repository, `Lab`, or `Crew1`, Setup checks the ignore state without changing
the rules. Setup blocks if a main-checkout path cannot be ignored or a path in
another worktree is not ignored.

Stage 2 checks deferred tools (e.g. via tool search) before blocking on any
missing Jarvis tool, and creates Actors through `jarvis_core_createActor`
(legacy alias: `jarvis_createActor`). If only the Actor creation tool is
missing, **ACTORS** `+` is a fallback for root Actors (`Admin` and `Project
Manager`) only. `Research@Lab` and `Crew1` creation blocks until you enable
`#jarvis_core_createActor` in the Admin chat tool picker and resume Setup.

Setup declares `Crew1`,
the branch names (one if shared), and `release-slot`, reusing compatible
entries. Because Jarvis propagates resource descriptions into every worktree's
generated resource catalog instruction, the `Crew1` description must name its
worktree path and state that the Project Manager holds the lock for the full
Contract and that `Crew1` members never acquire `Crew1`. Setup reuses an
existing `Crew1` entry only when all three elements are present; otherwise it
blocks and names the missing elements without editing or recreating a held
resource. An incompatible collision or disabled Resource Mutex also blocks
Setup. Setup reports what the User must resolve rather than changing User
settings.

For `tool-dev`, Setup prepares and checks the `Crew1` documentation environment
before verification:

- If no project Sphinx-Needs environment exists, Setup creates `Crew1/.venv`
  from the recorded profile source's `profiles/tool-dev/scaffold/requirements.txt`.
- If `Crew1` can directly use a preserved shared or external environment,
  Setup reuses it unchanged.
- If the preserved environment is local to the main checkout, Setup leaves
  it untouched and creates `Crew1/.venv` from the project's declared
  dependencies plus any User-approved Syspilot additions. Setup blocks and
  asks for guidance if there is no reproducible dependency source or
  provisioning fails.

`Verification & Baseline` checks the build in the main checkout. After
integration, Setup advances the detached `Crew1` worktree to the integrated
commit and runs the project's recorded documentation build there with the
prepared environment. A build failure or warning blocks the handoff.

Keep all Actors in one main VS Code window. A separate worktree window does
not share messaging or locks. Before editing after a crew commit, check the
file's checkout path and reload a stale main-checkout buffer.

The Project Manager holds the crew lock for the full execution Contract and
also holds `release-slot` for a Release. Crew Actors never acquire their own
crew lock. Record holds in `Resources`; if a request is queued, end the turn
and wait for the Jarvis wake-up rather than polling.

## Updates Are Separate Changes

A project does not routinely track the newest Syspilot version. Its approved
baseline stays pinned until a separately reviewed update. Both shipped profiles
provide an Update Contract (`profiles/tool-dev/contracts/update.md` or
`profiles/generic/contracts/update.md`). Use the installed `update.md` and
`contract-documents.md` when both exist. If either is missing, the User may
approve both files from the corresponding profile at the same configured
trusted target repository (never a local sibling checkout), tag and resolved
commit as read-only governing references. Record the pin, both
repository-relative source paths and the User's approval in the Update
instance's `Governing References` table, and point its `Definitions` field to
that table. Read governing references and baseline sources from their pinned
commit objects (`git show` / `git archive`), never from an unchecked working
tree; the pinned `update.md` resolves its method link at the same source.

For the pinned pair, stop if either target file is missing or the User has not
approved the binding; do not silently switch releases or profiles. Binding
approval does not authorize installing or replacing either file or changing
the project registry: those edits require Delta and Pin Check approval. An
independently maintained profile decides its own update policy.

The Update Contract records the installed baseline and exact target pin
(configured trusted repository, tag, and resolved 40-character commit; an
untagged target pin requires explicit User approval, records `source_tag = ""`,
and verifies which branch or ref contains the commit). The delta starts with
`git diff --stat <baseline> <target> -- profiles/<id>`, summarizes non-profile
changes in one line, compares each installed artifact and target addition,
distinguishes `project-owned equivalent` artifacts with a short behavior
comparison, allows grouping unchanged-upstream items with retained local
deviations, and identifies affected checks and proposed deviations.

Admin walks the User through every non-mechanical decision in chat with
background, diff context, concrete implications, and a clear recommendation
(one by one when several exist), rather than dumping only a raw delta table or
bulk approval form. `Delta and Pin Check` = `checked @ <sha>` by the User is
the single authoritative approval gate before target edits and handoff to
Developer, with per-row decisions and deviation reasons recorded in the table.
Shipped content is adopted unchanged by default, with approved deviations and
their reasons recorded; upstream changes to User-owned parameters (such as
`Min Index` in `model-considerations.md`) always require an explicit User
decision, never a default 1:1 adoption. Historical Contracts and Release
records remain untouched. Revalidation checks the result, and the verified
baseline records the target only after agreed checks succeed. A suspected
inherited failure is checked on the exact update branch base under comparable
conditions and, if reproduced, recorded separately and sent to the Project
Manager for disposition.

Jarvis installation, compatibility, and extension updates have their own
lifecycle and are outside Syspilot's project-update policy.

A project moving from an earlier setup to Contract-driven actors can use the
[upgrade checklist](upgrade.md) as input to its Update Contract. The checklist
does not replace the Contract or its User authorization.

## Release Responsibility

The Project Manager owns the Release Contract, including scope and closure.
Immediately after the User checks `Release start` (`checked @ <sha>`), the
Project Manager hands off to `Admin@<crew>`, who prepares the inventory and
version, owns archiving, infrastructure, and preflight, and publishes in
two-branch mode. In single-branch mode root Admin publishes from the clean main
checkout under the shared branch lock. The Technical Writer owns the release notes as well as the
guides and portal. Quality verifies the release independently. Checking
`Release start` does not authorize publication; the User's separate check of
`Release notes` combines notes review with authorization to publish after the
technical gates pass.

Admin lists and classifies every included Change and archives them all,
including Process Change Contracts and purely internal Changes. The Project
Manager retains scope authority; including an open Change requires a recorded
User decision. The release notes cover only included user-facing Changes: those
that alter what an adopter sees or does. During Release verification, Quality
checks coverage against that classification, not against the whole inventory;
the User checks the `Release notes` Goal for review and publication authorization.

Each publication runs under a Release Contract, defined by the
[Release Contract](Syspilot%20Contracts/release.md). Its preflight runs on
`release/v{version}` in the assigned crew worktree, with release notes, user documentation, and
the content-unchanged archive moves of shipped Change Contracts to
`docs/changes/v{version}/` already committed. Four local checks run in order:
documentation tests, the strict clean documentation build, release QA suites,
and the version check (`uv run python scripts/check_release_version.py v{version}`).
The first failure stops the release before `main` or a tag moves and becomes an
open quality issue for its owner.

The newest release-notes version heading is the version source.
`docs/conf.py` derives the documentation's `release` from it. The same checker
is used locally and by the tag workflow to reject a malformed tag, a missing or
duplicate heading, an older heading, or inconsistent documentation metadata.

A separate validation-only workflow run is required only when workflow inputs
changed since the last successful tag run or Admin records an environment change
since that run; when no successful tag run exists to compare against, both
triggers count as fired. Admin records the trigger list and environment
evidence at release start; Quality reviews their sufficiency. A triggered run
needs a pushed branch and the User's prior explicit permission naming that run,
separate from `Release start` and `Release notes` authorization. Local checks do
not prove execution on the Linux runner or publication; platform-specific
failures may first appear after the tag exists. The User's publication
authorization acknowledges that trade-off. For Syspilot, a successful tagged
run creates a GitHub Release after validation, the strict documentation build,
and release QA pass; manual runs do not publish. Failed validation,
documentation-build, or release QA prerequisites publish nothing. Any failure
after the tag stops the release, becomes a recorded blocker and is escalated to
the User; the tag stays in place.

A separate manual workflow (`.github/workflows/pages.yml`, triggered only by
`workflow_dispatch`) builds and deploys a chosen `vMAJOR.MINOR.PATCH` release
tag to GitHub Pages on demand. It validates the tag input before checkout, runs
the strict documentation build, and restricts `pages: write` and
`id-token: write` to the `deploy` job, using full commit-SHA-pinned actions
across both workflows. It is decoupled from `.github/workflows/release.yml` and
is not Release Contract evidence. Because the `github-pages` environment policy
allows only `main` and `v*` tags, manual dispatch runs from `main` after the
workflow reaches `main`.

After preflighted commit P, the Technical Writer presents both the release
notes and Contract for the User's combined review and publication
authorization. Before merging to release commit R, record P's full SHA in a
`Preflighted commit P` row under `### Preflight`, then commit the User-checked
`Release notes` Goal (`checked @ <sha>`) and explicit authorization evidence
in `### Publication` on `release/v{version}`. The authorization covers both
the publication branch and tag pushes after all technical gates pass. Do not
add release content after P. Before either publication push, Admin and Quality each review the complete,
unfiltered `git diff P R` (comparing tree states directly) and record their
dispositions. In two-branch mode, R is a single-parent squash-merge whose sole
parent equals the prior `main` tip (R does not descend from P, so
authorization provenance is verified on `release/v{version}` before forming
R). In single-branch mode, R is a normal merge. In both modes, the diff may
contain only publication-evidence lines inside `docs/releases/v{version}.md`,
with no rename, deletion or mode change.
Reviewers confirm that R records P's full SHA and contains the User-checked
`Release notes` Goal and explicit publication authorization, and review the
substance of that authorization. Non-evidence changes or another changed path
are rejected or require a new preflight.
Reusing preflight depends on the build excluding `docs/releases/` and no
automated build, QA or publication step using those records as inputs.
Candidate P must also have passing preflight and any required validation-only
run; Quality's direct `proceed` judgment with `No findings` is separate from
the diff review. R's SHA and tag/workflow/publication
outcome are recorded under `### Publication` after the tag in typically 1–2
post-tag record-only commits, without moving, rewriting, or deleting existing
published tags or prior `main` history. The publishing Admin then hands off to
the Project Manager, who closes the `Closure` Goal by performing a normal
(two-parent) merge of `main`'s final post-tag evidence tip back into
`development` under the integration lock in two-branch mode, pushing both
branches with the post-release evidence and closure record, and running
`syspilot.contract-statistics`. Single-branch mode skips the back-merge and
pushes the shared branch's final post-tag evidence tip at closure while the
release tag stays on exact R. The Project
Manager records administrative `Closure` as `done @ <sha>` after all prior
active Goals are checked; it is not self-checked.
[Branching](branching.md) explains the sequence and comparison in more detail.

Quality's five-round limit applies to findings about Release work itself, such
as archiving or release documentation. If findings remain open after Round 5,
Quality stops, sets `Current blocker`, and escalates a current status report of
open and identified issues to Project Manager and User. A product or code
defect outside Release scope instead blocks and escalates immediately to the
Project Manager to abort the Release for remediation through a Change Contract;
it is not fixed inside the Release.

## When the Documentation Build Fails

Start with the first warning or error, not the final cascade.

Common checks:

1. Confirm the virtual environment is active and dependencies are installed.
2. Run the clean build so stale generated output cannot hide the real state.
3. For an unknown Need ID, inspect the source directive and its link fields.
4. For a schema warning, check the `ontology.toml` that `needs_from_toml` in `docs/conf.py` names, and the relevant Need
   type rather than patching generated output.
5. For a broken page, confirm it appears in a toctree and its links are relative
   to the source file.

Generated files under `docs/_build/` are evidence, not source. Fix the source
and rebuild.

### Missing or Mistyped Mandatory Links

Syspilot's ontology and the `tool-dev` starting ontology (`profiles/tool-dev/ontology/`)
use `[needs.warnings]` filters for
minimum link presence and `[[needs.schema_definitions.schemas]]` rules for the
source and target types of mandatory links. Both kinds of violation fail the
strict build. The non-quiet output names the offending Need and a rule key or
schema ID, such as `req_lacks_incoming_verifies` or `validates_from_ac`.
For a missing-link filter, if a quiet run shows only
`warnings were raised [needs.warnings]`, rerun without `-q` to see the details.

Stories need incoming `validates` and `implements`; requirements need incoming
`verifies` and outgoing `implements`. In the `tool-dev` starting ontology,
detailed designs also need incoming `verifies` and outgoing `details`, and
documentation surfaces (`doc`) need outgoing `includes`. Each
needs at least one link of each named kind; `specializes` and `relates_to`
remain optional.

For an incoming-link warning, edit the linking Need, not a generated backlink.
For example, a requirement missing incoming `verifies` needs a `vc` whose
`verifies` points to that requirement. Restore meaningful traceability and rerun
the strict build rather than adding a placeholder link to silence the warning.
For a type violation, check both the linking Need and its target against the
starting ontology's link table (`profiles/tool-dev/ontology/ontology.md`): `validates` runs
from `ac` to `story`, `implements` from `req` to `story`, `verifies` from `vc` to
`req` (or `design` in `tool-dev`), and `details` from `design` to `req`.
The checks establish presence and permitted endpoint types, not semantic
correctness. An existing project ontology gains none of these checks from Setup.

## When Actor Messaging Fails

Check that Jarvis Core 0.42.0 or newer is installed in the VS Code instance and
profile that host the session; an extension list read through another `code`
command is not evidence. An installed extension does not guarantee that the
session offers its tools; a window reload may be needed. An ordinary chat session
does not offer the Jarvis messaging tools; Actor chats do. Confirm the
destination uses the exact actor name. A message queued for automatic delivery
is announced to the Actor's chat once Jarvis marks its entry `notified`; that does
not show that the Actor has acted on it. A failed message does not
authorize editing another actor's memory or pretending a handoff occurred.

## Operational Ownership

- The release-bound Setup Contract owns pristine installation behavior while
   its initiating Copilot session or, after a transfer, the Admin executes the
   current instance.
- The Project Manager owns what the release gate checks and publishes. Admin
  consults the Project Manager on every proposed release workflow or gate
  change; the Project Manager decides whether it is acceptable, and Quality
  reviews it independently. The User still authorizes actual publication.
- Admin owns build, test, and documentation tooling, workflow and CI
  definitions, and repository conflicts outside the development flow. That
  includes the wiring of release workflows: jobs, steps, runners, and
  dependencies.
- The process owner owns each canonical Contract template.
- The Technical Writer owns these user guides and their `doc` Needs.
- The factual owner of a source artifact remains the authority on its behavior.

This division is useful during incidents: route the problem to the owner of the
affected outcome, keep the current blocker visible, and resist the urge to fix
an authority problem with a longer troubleshooting page.