# Branching

A Change states its branch in exactly one place: the version control row in its
Contract's artifact table. That row is owned by the Project Manager, its
completion evidence is the branch name together with the integration state, and
its status reads `active` while the branch carries the work or `merged` once the
branch has been squash-integrated.

One place, deliberately. A branch name repeated in a preamble and in a table is
a name that will eventually disagree with itself, and readers have no way to
know which copy was updated last.

A Change that needs no branch says so through the `Included` column, like every
other artifact that does not apply. There is no special branch value meaning
"none".

## What the Change Contract Decides

The [Change process](Syspilot%20Contracts/change.md) fixes the branch rules that
matter:

- the Project Manager acquires the assigned crew lock and creates the
  Change's feature branch from `development` in the crew worktree, using
  the change name. The main checkout stays on `development`;
- the branch and the initialized Contract are committed together, before the
  first responsibility transfer;
- at closure the Project Manager takes the `development` lock and
  squash-integrates the feature branch into `development`.
  After committing the closure record, the Project Manager pushes
  `development` to its configured remote so the integrated Change and its
  closure record travel together. If no remote is configured, the Project
  Manager records that fact. A failed push blocks closure.
- Change authority stops there. Promoting `development` to `main` is release
  publication, executed by Admin under a Release Contract — not
  something a Change may do on its way past.

That last boundary is the reason the others are worth writing down. A Change
that could reach `main` on its own would make every release an accident of
timing.

## The Shape

```{mermaid}
gitGraph
    commit id: "previous release" tag: "previous release tag"
    branch development
    checkout development
    branch feature/contract-handling
    checkout feature/contract-handling
    commit id: "specify"
    commit id: "implement"
    commit id: "verify"
    checkout development
    merge feature/contract-handling id: "squash merge"
    checkout main
    merge development id: "next release" tag: "next release tag"
```

## What Each Branch Means

| Branch | What lives there |
|---|---|
| `feature/<change-name>` | One Change, from its first commit to its last. The name matches the Contract in `docs/changes/` (moved to `docs/changes/v{version}/` before a release's preflight). |
| `development` | The integration branch. Each completed Change arrives as one squashed commit. |
| `main` | Released state only. Every commit is a release and carries its version tag. |

The one-Change-per-branch rule is what makes a Contract findable from history
and history findable from a Contract. Both directions matter: reviewers arrive
from either side.

## What This Repository Practices

The rest is how the Syspilot repository works today rather than something a
process prescribes. A project adopting Syspilot may reasonably decide otherwise.

Feature branches stay local and are not pushed. What other actors need in order
to continue is the committed Contract, and later the squashed commit that lands
on `development` — not a remote copy of work that is still moving.

Merged feature branches are kept rather than deleted. Squashing gives
`development` a readable history, but it also collapses the steps that produced
the result — and those steps are frequently the interesting part when something
turns out to be wrong months later. The branch keeps them available for
`git bisect` and for reading the actual sequence of decisions.

## Setup Uses Its Own Branch

Pristine Setup (`bootstrap/setup.md`) brings stricter branch rules,
because it writes into a project that does not know Syspilot yet:

- Bootstrap creates `setup/syspilot-<tag>` automatically from verified clean
  `HEAD` without a separate branch-approval prompt, stopping only on branch
  collision or creation failure.
- The installation runs only on that branch.
- A failed mandatory gate leaves the branch in place for inspection and the
  Contract `blocked`.
- Git is the cleanup boundary. Discarding the Setup branch returns the project
  to its exact starting state, which is why Setup deliberately implements no
  rollback mechanism of its own.
- Admin Setup inspects local and remote trunk branches and proposes the release
  and integration branches inside the single consolidated Stage 2 plan
  confirmation: existing repositories default to the detected trunk +
  `development`, and freshly initialized repositories with only `master` rename
  `master` to `main` and create `main` + `development`. Only an explicit User
  choice makes the two names the same.
- Once the consolidated Stage 2 plan authorizes execution and integration and
  every mandatory gate passes, Admin Setup merges the Setup branch into the
  confirmed integration branch without a second integration prompt. It reuses an
  existing local branch, tracks a remote-only branch from its remote reference
  to preserve its history, or creates an absent branch from the release branch.
  If remotes disagree about a remote-only branch, or the confirmed release
  branch is missing, Setup stops. A separate release branch stays untouched.

## Releases

`main` only ever receives a released state, and the tag on that commit is what
publication reacts to. Pushing a `vMAJOR.MINOR.PATCH` tag publishes the
documentation and then creates the GitHub Release; manual workflow runs validate
and build without publishing anything.

That is why `main` is never a working branch. Its history is meant to read as a
list of releases and nothing else.

The [Release process](Syspilot%20Contracts/release.md) runs that promotion in a
Release Contract at `docs/releases/v{version}.md`. The Project Manager holds
the crew lock and `release-slot` until closure and prepares `release/v{version}`
from `development` inside the assigned worktree. `Admin@<crew>` runs preflight
on the preparation commit P, with the release notes, user
documentation, and content-unchanged moves of shipped Change Contracts into
`docs/changes/v{version}/` already committed there, before `main` or a tag
moves: the documentation tests, the strict documentation build, the release QA
suites, and the automated version check. The newest release-notes heading
supplies the version, and the documentation metadata is derived from it.
The archive retains every included Change; the release notes cover only
user-facing Changes.

The validation-only workflow run is conditional: it is required when the files
Admin lists as inputs of the Linux run changed since the last successful tag
run, or Admin records an environment change since that run; when no successful
tag run exists to compare against, both triggers count as fired. Admin records
the trigger evidence and Quality assesses it during verification. That run
exercises validation and the documentation build, not publication. It needs a pushed branch, which is the
exception to keeping feature branches local and needs the User's explicit
authorization naming the run.

Before the merge, commit the User's explicit authorization to push `main` and
the tag on `release/v{version}`, after the preflighted commit P, changing only that
release's `docs/releases/v{version}.md`. This authorization is separate
from permission to start the release and acknowledges the local evidence
limits and any triggered validation-only run.

In a two-branch project, `Admin@<crew>` locks `main`, checks it out in the
crew worktree, and merges `release/v{version}` into it as R. In a single-branch
project, root Admin takes the shared branch lock and performs the merge in
the main checkout. A dirty main checkout blocks publication; do not stash
or discard changes. In both cases R contains the authorization. Run
`uv run python scripts/check_release_record.py P R v{version}` with the two
commit references. It reads committed state and writes nothing. P must be an
ancestor of R, with exactly that record changed and no rename, mode change or
deletion. Both records must exist; R must contain P's full SHA in an evidence
row, a version matching the tag and newest release-notes heading, and every
second-level heading of the Release Contract template. The heading check
establishes presence, not order or content. Non-applicable artifact sections
stay with status `not applicable` and the reason in their artifact row. The
protected-content comparison covers scope, version, inventory, artifact owners,
start authorization, preflight commands, and verification version/tag. A failing check exits with
status 1 and names its condition on stderr.

This is bounded automation, not proof that every difference is evidence.
Quality and Admin must review the complete P-to-R diff before publication,
including the push authorization and unprotected procedure, failure-rule and
narrative text. A change to release content, a procedure or a failure rule is
rejected or requires a new preflight; it cannot inherit the earlier results.

`main` is pushed first and the tag second, and the tag sits only on the release
commit on `main`, because the workflow publishes any pushed `v*.*.*` tag. The
workflow publishes nothing if validation or the documentation build fails.
Later failures can leave a partial publication: Pages may be deployed even
though GitHub Release creation fails. In either case the release stops with a
recorded blocker and the User decides; the tag stays where it is, and the usual
fix is a new patch version.

Evidence unavailable in R, such as R's SHA and the workflow/publication outcome,
is recorded after the tag in a later commit changing only the release record.
That commit does not move the tag. A successful tag run also records its
environment baseline for the next release.

In either mode, the publishing Admin holds the branch lock through the
post-tag evidence commit, then releases it before handing off. The Project
Manager back-merges under the integration-branch lock in two-branch mode and
pushes both branches with the record. Single-branch mode needs no
back-merge and pushes the shared branch once at closure.
