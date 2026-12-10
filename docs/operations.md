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
- the `enthali.jarvis-core` extension, version 0.32.0 or newer, for actor identity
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

The [Bootstrap Contract](Syspilot%20Contracts/setup.md) runs in the initiating
Copilot chat and records its work in `.syspilot/setup-contract.md`. It pins the
release, opens the record for Setup branch approval, checks Jarvis Core in
the hosting VS Code instance, and offers optional Jarvis Flow. It then
establishes Admin and queues the continuation without waiting for a reply.
For an existing Admin, a direct queue append requires consent and can lose
concurrent writes. Bootstrap never changes automatic delivery.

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
the [Admin Setup Contract](Syspilot%20Contracts/setup-admin.md) from the same
pinned revision. Only Admin's committed acknowledgement in
`.syspilot/setup-admin-contract.md` demonstrates continuation. Both records
stay with the project; neither Setup template is installed as a project
Contract.

Admin Setup copies Syspilot's MIT license from the pinned release to
`.syspilot/LICENSE`. If that revision contains a root `NOTICE`, Setup also
copies it to `.syspilot/NOTICE`; otherwise it creates no notice. These are
release-owned copies, separate from the project's own root `LICENSE` and
`NOTICE`, which Setup neither creates nor changes.

Setup retains identical files and stops if an applicable destination already
contains different content. If Git would ignore an applicable destination,
Setup stops until the User approves an additive change to the ignore rules;
it never force-adds the file. After merging, Setup checks the integration
branch's committed tree to verify that each applicable copy matches its
pinned source.

Admin reports missing chat tools as blockers. It checks Python 3.13 or newer,
`uv`, and Sphinx-Needs on the execution host, reuses suitable tools, and
installs missing tools only with authorization. It verifies provisioned tools
in a fresh process or via a verified absolute executable. Admin audits a dry
run, preserves project-owned configuration, provisions the remaining crew,
validates the target build, and completes User-guided Git integration before
handoff. Every mandatory gate must pass. If approved scope widens after a
gate passes, Admin reopens and reruns the affected gates.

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
navigation. Setup reads the [starter texts](Example%20Actor%20Memory%20Seeds/index.md)
from the pinned release rather than installing the source folder.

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
Adoption can set the initial model only for a newly created Technical Writer;
it never changes Admin's model. Admin records the decision, model changes,
and Technical Writer follow-up in the Admin Setup record.

The successful handoff identifies the selected ontology and its configured
path. The Project Manager explains its artifact types, statuses, and
relationships and asks the User whether it fits. Acceptance continues normal
project intake without an ontology Change. A requested adjustment starts a
normal Change before modification and uses the existing Ontology skill only as
technical guidance.

Before the split into two Contracts, one live adopting Setup in a fresh
project exercised the installed example guidelines, the nine Actor starter
contexts, and the bootstrap model. The User
confirmed that the first Admin session used Claude Sonnet 5.5. That run did not
exercise declining Model Considerations or preserving existing guidelines and
Actor memory. Deferred practical scenarios remain undemonstrated. Automated
text, scaffold, and fixture checks are not end-to-end runtime proof, and a
reported Setup run does not establish which individual scenarios passed.
Keep those evidence limits separate from the supported installation steps in
[Getting Started](getting-started.md).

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

The Release actor owns packaging, release delivery, preflight verification, and
the release notes. The Technical Writer owns the guides and project portal;
Release checks that owner's completed artifact rather than writing it. A release
should not move because the calendar is impatient; it moves when its artifacts
and evidence say it is ready.

Release lists and archives every included Change, including Process Change
Contracts and purely internal Changes. The release notes cover only included
user-facing Changes: those that alter what an adopter sees or does. Quality
checks release-notes coverage against that classification, not against the
whole inventory.

Each publication runs under a Release Contract, defined by the
[Release process](Syspilot%20Contracts/release.md). Its preflight runs on the
`development` commit to be released, with release notes, user documentation, and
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
triggers count as fired. Release checks Admin's trigger list and environment
evidence at release start. A triggered run needs a pushed branch and the User's
explicit authorization. Local checks do not prove execution on the Linux runner
or publication; platform-specific failures may first appear after the tag exists.
The User's push authorization acknowledges that trade-off. Failed validation or
documentation-build prerequisites publish nothing, but publication is not
atomic: Pages may already be deployed when GitHub Release creation fails. Any
failure after the tag, including partial publication, stops the release, becomes
a recorded blocker and is escalated to the User; the tag stays in place.

Commit the push authorization in the release record after the preflighted
commit P and before merging to release commit R. The separate, write-free check
`uv run python scripts/check_release_record.py P R v{version}` checks the
ancestor/path rule, protected content, version, P's full SHA and required
template headings. It does not establish evidence-only changes: Quality and
Release must review the complete P-to-R diff before publication, including
unprotected procedure and failure-rule text. Non-evidence changes are rejected
or require a new preflight. Evidence unavailable in R is recorded after the tag
in a later record-only commit, without moving the tag. Release closes only after
merging the release state on `main` back into `development`, pushing both `main`
and `development` so both remote branches contain the post-release evidence and
closure record, and sending the closure outcome to the Project Manager, in that
order. [Branching](branching.md) explains the sequence and comparison in more
detail.

Release notes remain release-facing documentation rather than part of the
Technical Writer's documentation ownership map. The Technical Writer may still
review linked explanations for clarity when a Change includes user
documentation.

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

Syspilot's ontology and the Example Ontology use `[needs.warnings]` filters for
minimum link presence and `[[needs.schema_definitions.schemas]]` rules for the
source and target types of mandatory links. Both kinds of violation fail the
strict build. The non-quiet output names the offending Need and a rule key or
schema ID, such as `req_lacks_incoming_verifies` or `validates_from_ac`.
For a missing-link filter, if a quiet run shows only
`warnings were raised [needs.warnings]`, rerun without `-q` to see the details.

Stories need incoming `validates` and `implements`; requirements need incoming
`verifies` and outgoing `implements`. In the Example Ontology, detailed designs
also need incoming `verifies` and outgoing `details`. Each needs at least one
link of each named kind; `includes` and `specializes` remain optional.

For an incoming-link warning, edit the linking Need, not a generated backlink.
For example, a requirement missing incoming `verifies` needs a `vc` whose
`verifies` points to that requirement. Restore meaningful traceability and rerun
the strict build rather than adding a placeholder link to silence the warning.
For a type violation, check both the linking Need and its target against the
[Example Ontology's link table](Example%20Ontology/ontology.md): `validates` runs
from `ac` to `story`, `implements` from `req` to `story`, `verifies` from `vc` to
`req` (or `design` in the Example Ontology), and `details` from `design` to `req`.
The checks establish presence and permitted endpoint types, not semantic
correctness. An existing project ontology gains none of these checks from Setup.

## When Actor Messaging Fails

Check that Jarvis Core 0.32.0 or newer is installed in the VS Code instance and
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
- Release owns packaging, delivery, and what the release gate checks and
  publishes. It is the mandatory consultee on every change to a release
  workflow definition and decides whether a gate change is acceptable.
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