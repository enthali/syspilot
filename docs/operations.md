# Operating Syspilot

Syspilot defines a release-bound Pristine Setup process alongside product
development and repository preview workflows. The User has reported successful
Setup runs; this does not establish coverage of every practical scenario.

## Current Tooling

For actor model choices, see the dated
[model considerations](model-considerations.md). The Technical Writer reviews
them monthly; the User agrees changed recommendations before the Admin updates
agent files. Prices and cache reuse need checking in the project's own environment.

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
Needs graph, and writes the site to `docs/_build/html`.

Run the focused documentation tests with Python's built-in test runner:

```powershell
python docs/test_docs_build.py -v
```

## Pristine Installation

The Bootstrap Contract (`bootstrap/setup.md`) runs in the initiating
Copilot chat and records its work in `.syspilot/setup-contract.md`. It pins the
release, opens the record for Setup branch approval, checks Jarvis Core 0.42.0
or newer in the hosting VS Code instance, offers optional Jarvis Flow, and
discovers available Flight Profiles from `profiles/*/profile.toml` (or accepts
an external profile path) so the User can select one profile (`tool-dev` by
default, or `generic` for ontology-free CDD). It then establishes Admin and
queues the continuation without waiting for a reply. For an existing Admin, a
direct queue append requires consent and can lose concurrent writes. Bootstrap
never changes automatic delivery.

Before creating a new Admin, Bootstrap selects the newest Copilot Terra
offered by the target host by numeric version, or Haiku 5.5 if no Terra
model is offered. It stops rather than using the host default if neither is
available or it cannot establish the choice. If the host exposes only raw
catalog IDs, Bootstrap asks the User to confirm the exact `model:` value.
It checks for conflicting agent definitions and stops on an unresolved
conflict rather than overwriting a different model line. Bootstrap writes or
preserves the matching line in `.github/agents/Admin.agent.md` before
creation and records the readback in the `Admin bootstrap model` row of
`.syspilot/setup-contract.md`. Readback verifies the file, not the model
actually used in the first Admin session. An existing Admin's model is
unchanged.

The User switches to Admin and enables the Jarvis tools there. Admin loads
the recorded next Contract (`profiles/<selected-id>/setup-admin.md` or an
external profile's entry path) from the validated profile source recorded in
Bootstrap — the pinned Core commit for shipped profiles, or the recorded
external source for an external profile — while Core release identity stays
pinned to the Core commit. Only Admin's committed acknowledgement in
`.syspilot/setup-admin-contract.md` demonstrates continuation. Both records
stay with the project; neither Setup template is installed as a project
Contract. Setup records `flight_profile` in `.syspilot/project.toml`.

Admin Setup copies Syspilot's MIT license from the pinned Core commit to
`.syspilot/LICENSE`. If that Core commit contains a root `NOTICE`, Setup also
copies it to `.syspilot/NOTICE`; otherwise it creates no notice. These are
release-owned copies, separate from the project's own root `LICENSE` and
`NOTICE`, which Setup neither creates nor changes.

Setup retains identical files and stops if an applicable destination already
contains different content. If Git would ignore an applicable destination,
Setup stops until the User approves an additive change to the ignore rules;
it never force-adds the file. After merging, Setup checks the integration
branch's committed tree to verify that each applicable copy matches its
pinned Core or recorded profile source.

Admin reports missing chat tools as blockers. Under `tool-dev`, it checks
Python 3.13 or newer, `uv`, and Sphinx-Needs on the execution host, reuses
suitable tools, and installs missing tools only with authorization. It verifies
provisioned tools in a fresh process or via a verified absolute executable.
Admin audits a dry run, preserves project-owned configuration, provisions the
remaining crew, validates the target build, and completes User-guided Git
integration before handoff. Every mandatory gate must pass. If approved scope
widens after a gate passes, Admin reopens and reruns the affected gates. Under
`generic`, Admin runs a lean Stage 2 Setup with no Python, `uv`, Sphinx-Needs,
`.venv`, or ontology build gate, and hands off after integration without an
ontology-fit prompt.

Setup installs profile skills once into `<jarvis-actors-folder>/skills/<name>/`
(leaving `.github/skills/` free of profile skills). Starter seeds link only
the skills used by each role via `context.md`-relative Markdown links
(`../skills/...` for root Actors, `../../skills/...` for crew Actors), and
profile Python scripts resolve the project root from `Path.cwd()` or
`--project-root`.

Admin Setup confirms the release and integration branches with the User and
records both in the Admin Setup record, `.syspilot/project.toml` (as
`release_branch` and `integration_branch`), and the Project Manager handoff.
It substitutes only the confirmed branch placeholders when copying `change.md`
and, if selected, `release.md`. The release tag and commit in
`.syspilot/project.toml` still pin the approved baseline. See
[Branching](branching.md) for how Setup preserves existing branch history.

Before preparing Actor starter text, Setup confirms the project's coding
guidelines path. It preserves a confirmed existing document or installs the
[example guidelines](coding-guidelines.md) and adds the installed copy to the target
navigation. Setup reads the starter texts (`seeds/index.md` in the recorded
profile source, such as `profiles/<selected-id>/seeds/index.md`) rather than
installing the source folder.

Once the target paths resolve, Admin Setup compares each pre-existing target
Actor's memory with its role's starter references: the role card for every
Actor, the Contract registry for the Project Manager, and coding guidelines
for Developer, Tester, and Quality. It reports missing paths without editing
another Actor's memory. Bootstrap's continuation tells an existing Admin to
check and update its own memory after its role card is installed. For other
Actors with gaps, Admin sends one onboarding request per Actor only with User
consent. If consent is withheld or sending fails, Admin gives the User the
missing paths for manual use. The `Pre-existing Actors` evidence records the
gaps and the send outcome, not whether a recipient applied the update.

Setup also installs the `syspilot.contract-statistics` skill, creates
`.syspilot/stats/`, and prepares its Git ignore entry. That edit is additive:
existing `.gitignore` content stays intact, and an existing entry or rule that
already ignores the folder is not duplicated. This intentionally ignored
folder is exempt from the blocker for ignored generated destinations.
The Project Manager uses the skill after validation at Contract checkout;
see [Contract Statistics](contract-statistics.md) for running it and interpreting
the local record.

Admin Setup offers the [Model Considerations guide](model-considerations.md).
If adopted, Setup prepares the agent file for a new `Technical Writer@Crew1`
at the canonical path in `Crew1`, not in the main checkout. It preserves any
existing model line and does not scan for alternative definitions. Setup records the file readback,
which does not prove which model a live session used; it never changes Admin's model.
See the guide for the creation order and the limits of this check.

The successful handoff identifies the selected ontology and its configured
path. The Project Manager explains its artifact types, statuses, and
relationships and asks the User whether it fits. Acceptance continues normal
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
integration branch after Phase 6 merges Setup into it. It hosts root Project
Manager, Research, and Admin. Setup creates `Crew1` at
`<repo>.worktrees/Crew1`. Use `Role@Crew1` for the six crew Actors;
`Admin` and `Admin@Crew1` share a role card but have different scopes.
Root Admin manages repo-wide infrastructure, worktrees, and the resource
pool; crew Admin manages its worktree and starts Release execution.

Jarvis stores Actor metadata under `jarvis.actors.folder` (`.jarvis/actors/`
by default). Setup checks registered addresses and metadata with
`jarvis_listActors` and independently confirms that `Crew1` is registered
with `git worktree list --porcelain`, even for pre-existing crew Actors.
These checks do not show where a live Actor session is running.

Setup identifies the actual enclosing Git worktree for every recorded Actor
directory, including paths physically inside the main checkout that belong
to nested repositories. If the enclosing worktree is the main checkout,
Setup adds an ignore entry only if needed and verifies the directory is
ignored. If there is no enclosing worktree, Setup records that the directory
is outside Git and adds no entry. In any other worktree, including a nested
repository or `Crew1`, Setup checks the ignore state without changing the
rules. Setup blocks if a main-checkout path cannot be ignored or a path in
another worktree is not ignored.

If only the Actor creation tool is missing, **ACTORS** `+` is a fallback
for root Actors only. Crew creation blocks until you enable
`jarvis_core_createActor` in the Admin chat tool picker and resume Setup.

Setup declares `Crew1`,
the branch names (one if shared), and `release-slot`, reusing compatible
entries. An incompatible collision or disabled Resource Mutex blocks Setup.
Setup reports what the User must resolve rather than changing User settings.

Setup prepares and checks the `Crew1` documentation environment before the
mandatory gates:

- If no project Sphinx-Needs environment exists, Setup creates `Crew1/.venv`
  from the recorded profile source's `profiles/tool-dev/scaffold/requirements.txt`.
- If `Crew1` can directly use a preserved shared or external environment,
  Setup reuses it unchanged.
- If the preserved environment is local to the main checkout, Setup leaves
  it untouched and creates `Crew1/.venv` from the project's declared
  dependencies plus any User-approved Syspilot additions. Setup blocks and
  asks for guidance if there is no reproducible dependency source or
  provisioning fails.

The Documentation gate checks the build in the main checkout. After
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
baseline remains pinned for the project lifetime. A later update requires a
separate project-specific Change containing the old and proposed baselines,
impact analysis, revalidation scope, User authorization, and an assigned
technical executor.

Jarvis installation, compatibility, and extension updates have their own
lifecycle and are outside Syspilot's project-update policy.

A project moving from an earlier setup to Contract-driven actors can use the
[upgrade checklist](upgrade.md) as input for that Change. The checklist does
not replace the Change: the Change still owns the baselines, the impact
analysis, and the User's authorization.

## Release Responsibility

The Project Manager owns the Release process, including scope, inventory,
version, and closure. The User approves `Release start` before the Project
Manager hands off to `Admin@<crew>`, who owns archiving, infrastructure, and
preflight, and publishes in two-branch mode. In single-branch mode root Admin
publishes from the clean main checkout under the shared branch lock. The
Technical Writer owns the release notes as well as the guides
and portal. Quality verifies the release independently. Permission to start
does not authorize publication; only the User can authorize the push.

The Project Manager lists and classifies every included Change, and Admin
archives them all, including Process Change Contracts and purely internal
Changes. The release notes cover only included user-facing Changes: those
that alter what an adopter sees or does. Quality checks coverage against
that classification, not against the whole inventory.

Each publication runs under a Release Contract, defined by the
[Release process](Syspilot%20Contracts/release.md). Its preflight runs on
`release/v{version}` in the assigned crew worktree, with release notes, user documentation, and
the content-unchanged archive moves of shipped Change Contracts to
`docs/changes/v{version}/` already committed. Four local checks run in order:
documentation tests, the strict clean documentation build, release QA suites,
and the version check (`uv run python scripts/check_release_version.py v{version}`).
The strict build needs network access to `docs.python.org`. The first failure
stops the release before `main` or a tag moves and becomes an open quality issue
for its owner.

The newest release-notes version heading is the version source.
`docs/conf.py` derives the documentation's `release` from it. The same checker
is used locally and by the tag workflow to reject a malformed tag, a missing or
duplicate heading, an older heading, or inconsistent documentation metadata.

A separate validation-only workflow run is required only when workflow inputs
changed since the last successful tag run or Admin records an environment change
since that run; when no successful tag run exists to compare against, both
triggers count as fired. Admin records the trigger list and environment
evidence at release start; Quality reviews their sufficiency. A triggered run
needs a pushed branch and the User's explicit authorization. Local checks do not prove execution on the Linux runner
or publication; platform-specific failures may first appear after the tag exists.
The User's push authorization acknowledges that trade-off. Failed validation or
documentation-build prerequisites publish nothing, but publication is not
atomic: Pages may already be deployed when GitHub Release creation fails. Any
failure after the tag, including partial publication, stops the release, becomes
a recorded blocker and is escalated to the User; the tag stays in place.

Commit the push authorization in the release record on `release/v{version}`
after the preflighted commit P and before merging to release commit R. The separate, write-free check
`uv run python scripts/check_release_record.py P R v{version}` checks the
ancestor/path rule, protected content, version, P's full SHA and required
template headings. It does not establish evidence-only changes: Quality and
Admin must review the complete P-to-R diff before publication, including
unprotected procedure and failure-rule text. Non-evidence changes are rejected
or require a new preflight. Evidence unavailable in R is recorded after the tag
in a later record-only commit, without moving the tag. Admin then hands off
to the Project Manager, who merges the release state on `main` back into
`development` under the integration lock in two-branch mode, pushes both
branches with the post-release evidence and closure record, and records the
outcome. Single-branch mode skips the back-merge and pushes the shared branch
once at closure. [Branching](branching.md) explains the
sequence and comparison in more detail.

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
detailed designs also need incoming `verifies` and outgoing `details`. Each
needs at least one link of each named kind; `includes` and `specializes`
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