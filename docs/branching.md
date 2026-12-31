# Branching

A Change states its branch in exactly one place: the `Branch` header field of
the Change Contract. The Project Manager owns `Intent & Release` (which records
the branch) and `Integration & Closure` (which integrates and pushes it).

One place, deliberately. A branch name repeated in a preamble and in a table is
a name that will eventually disagree with itself, and readers have no way to
know which copy was updated last.

A Change that needs no branch records `n/a (<reason>)` in its `Branch` header
field instead of inventing a placeholder.

## What the Change Contract Decides

The [Change Contract](Syspilot%20Contracts/change.md) fixes the branch rules that
matter:

- the Project Manager acquires the assigned crew lock and creates the
  Change's feature branch from `development` in the crew worktree, using
  the change name. The main checkout stays on `development`;
- the branch and the initialized Contract are committed together, before the
  first responsibility transfer (`Intent & Release` becomes `checked @ <sha>`
  by the User);
- once all other active Goals are `checked @ <sha>`, the Project Manager takes
  the `development` lock, squash-integrates the feature branch into
  `development`, commits the closure record, and pushes `development` to its
  configured remote so the integrated Change and its closure record travel
  together. If no remote is configured, the Project Manager records that fact.
  A failed push blocks closure;
- Change authority stops there. Promoting `development` to `main` is release
  publication, executed by Admin under a Release Contract — not
  something a Change may do on its way past.

That last boundary is the reason the others are worth writing down. A Change
that could reach `main` on its own would make every release an accident of
timing.

## The Shape

![Syspilot Branching Topology](branching.svg)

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

Pristine Setup (`profiles/bootstrap.md`) brings stricter branch rules,
because it writes into a project that does not know Syspilot yet:

- Bootstrap selects `setup/syspilot-<tag>` before committing Setup records.
  New repositories start on `main`. Uncommitted project changes, respecting
  `.gitignore`, are committed separately before Setup records. If the Setup
  branch cannot be selected, Setup stops.
- The installation runs only on that branch.
- A failed prerequisite or other actionable blocker leaves the branch in place
  for inspection and the Contract `blocked`; the Contract can remain `active`
  while Goals are unfinished.
- Git is the boundary for committed Setup changes. Setup does not implement a
  separate rollback.
- Admin Setup inspects local and remote trunk branches and proposes the release
  and integration branches inside the single consolidated Stage 2 plan
  confirmation: existing repositories default to the detected trunk +
  `development`, while new repositories start on `main`. Only an explicit
  User choice makes the two names the same.
- Once the User checks the committed Stage 2 plan and verification is
  complete, Admin Setup merges the Setup branch into the
  confirmed integration branch without a second integration prompt. It reuses an
  existing local branch, tracks a remote-only branch from its remote reference
  to preserve its history, or creates an absent branch from the release branch.
  If remotes disagree about a remote-only branch, or the confirmed release
  branch is missing, Setup stops. A separate release branch stays untouched.

## Releases

`main` only ever receives a released state, and the tag on that commit is what
publication reacts to. Pushing a `vMAJOR.MINOR.PATCH` tag creates the GitHub
Release only after validation, the strict documentation build, and release QA
pass; manual workflow runs validate and build without publishing anything.
Documentation can be [rendered locally](operations.md), and a separate manual
workflow (`.github/workflows/pages.yml`) deploys a chosen `vMAJOR.MINOR.PATCH`
release tag to GitHub Pages outside release execution.

That is why `main` is never a working branch. Its history is meant to read as a
list of releases and nothing else.

The [Release Contract](Syspilot%20Contracts/release.md) runs that promotion in
a Release Contract at `docs/releases/v{version}.md`. The Project Manager holds
the crew lock and `release-slot` until closure and prepares `release/v{version}`
from `development` inside the assigned worktree. After the User checks
`Release start` (`checked @ <sha>`), `Admin@<crew>` runs preflight on the
preparation commit P, with the release notes, user documentation, and
content-unchanged moves of shipped Change Contracts into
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

After the preflighted commit P, the Technical Writer presents the release notes
and Contract to the User. Before forming R, record P's full 40-character SHA
under `### Preflight`. Commit the User-checked `Release notes` Goal
(`checked @ <sha>`) and explicit publication authorization evidence in
`### Publication` on `release/v{version}`, changing only that release's
`docs/releases/v{version}.md`. The authorization covers both the publication
branch and tag pushes after all technical gates pass. This combined notes review
and authorization is separate from
`Release start` and any validation-only push permission; it acknowledges local
evidence limits and any triggered validation-only run.

In a two-branch project, `Admin@<crew>` locks `main`, checks it out in the
crew worktree, and **squash-merges** `release/v{version}` into it as a
single-parent release commit R (whose sole parent equals the prior `main` tip;
R does not descend from P). In a single-branch project, root Admin takes the
shared branch lock and performs a normal merge in the main checkout. A dirty
main checkout blocks publication; do not stash or discard changes. In both
cases R carries the matching authorization; in two-branch squash mode,
provenance is verified on `release/v{version}` before forming R because R does
not descend from it. Before either publication push, Admin and Quality each
review the complete, unfiltered `git diff P R` (comparing tree states directly)
and record their dispositions. The diff may contain only publication-evidence
lines inside `docs/releases/v{version}.md`, with no rename, deletion or mode
change. Reviewers confirm that R records P's full SHA and contains the
User-checked `Release notes` Goal and explicit publication authorization; they
review the substance of that authorization. Non-evidence changes or another
changed path are rejected or require a new preflight.

Preflight reuse also depends on the build excluding `docs/releases/` and no
automated build, QA or publication step using those records as inputs.
Before either push, candidate P must have passing preflight and any required
validation-only run, and Quality must record a direct `proceed` judgment with
`No findings`, independently of the diff review.

`main` is pushed first and the tag second, and the tag sits only on the release
commit on `main`, because any pushed `v*.*.*` tag triggers the workflow. The
workflow publishes nothing if validation, the documentation build, or release
QA fails.
Any post-tag failure stops the release with a recorded blocker and is
escalated to the User; the tag stays where it is, and the usual fix is a new
patch version.

R's SHA and tag/workflow/publication outcome are recorded under `### Publication`
after the tag in typically 1–2 post-tag commits on `main` changing only the
release record, without moving, rewriting, or deleting existing published tags
or prior `main` history (the prior `main` tip remains an ancestor of the final
published tip). A successful tag run also records its environment baseline for
the next release.

In either mode, the publishing Admin holds the branch lock through the
post-tag evidence commit, then releases it before handing off. At closure in
two-branch mode, the Project Manager performs a **normal (two-parent) merge**
of `main`'s final post-tag evidence tip back into `development` under the
integration-branch lock and pushes both branches with the record, anchoring R
and the post-tag evidence commits in `development`. Single-branch mode needs
no back-merge; the Project Manager pushes the shared branch's final post-tag
evidence tip at closure while the release tag stays on exact R.
